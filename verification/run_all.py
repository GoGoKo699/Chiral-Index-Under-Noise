import json
from itertools import product
from pathlib import Path

import numpy as np

I = np.eye(2, dtype=complex)
I4 = np.eye(4)
BELL = np.array([1, 0, 0, 1]) / np.sqrt(2)
BELL_PROJECTOR = np.outer(BELL, BELL)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
PAULIS = (I, X, Y, Z)
PAIR_BASIS = [np.kron(a, b) for a, b in product(PAULIS, repeat=2)]


def permutation(transform):
    matrix = np.zeros((16, 16), dtype=complex)
    for j, bits in enumerate(product(range(2), repeat=4)):
        k = sum(bit << (3 - i) for i, bit in enumerate(transform(bits)))
        matrix[k, j] = 1
    return matrix


def adjoint(kraus, operator):
    return sum(k.conj().T @ operator @ k for k in kraus)


def product_operators(first, second):
    return [np.kron(a, b) for a, b in product(first, second)]


def depolarizing(weight):
    probabilities = [(1 + 3 * weight) / 4] + [(1 - weight) / 4] * 3
    return [np.sqrt(p) * pauli for p, pauli in zip(probabilities, PAULIS)]


def damping(probability):
    return [
        np.diag([1, np.sqrt(1 - probability)]),
        np.array([[0, np.sqrt(probability)], [0, 0]]),
    ]


def reduced_transfer(unitary, fixed_left, prep_noise, read_noise):
    def propagate(observable):
        noisy_observable = adjoint(read_noise, observable)
        embedded = np.kron(np.kron(I, noisy_observable), I)
        clean = unitary.conj().T @ embedded @ unitary
        contracted = np.einsum("ba,arbs->rs", fixed_left, clean.reshape(4, 4, 4, 4))
        return adjoint(prep_noise, contracted)

    return np.array(
        [[np.trace(basis @ propagate(observable)) / 4 for observable in PAIR_BASIS]
         for basis in PAIR_BASIS]
    )


def adjoint_gap(kraus):
    matrix = [
        [np.trace(a @ adjoint(kraus, b)) / 4 for b in PAIR_BASIS]
        for a in PAIR_BASIS
    ]
    return np.linalg.svd(matrix, compute_uv=False)[-1]


def recovered_index(transfer, threshold):
    singular_values = np.linalg.svd(transfer, compute_uv=False)
    rank = int(np.count_nonzero(singular_values > threshold))
    assert rank > 0
    return rank, 2 / np.sqrt(rank), singular_values[rank - 1]


def check_factorized_noise():
    fixed_left = np.diag([0.44, 0.06, 0.11, 0.39])
    prep = product_operators(depolarizing(0.21), damping(0.37))
    readout = product_operators(damping(0.49), depolarizing(0.27))
    lower_bound = adjoint_gap(prep) * adjoint_gap(readout)
    cases = {
        "identity": (np.eye(16), 4, 1),
        "right shift": (permutation(lambda b: (b[3], b[0], b[1], b[2])), 1, 2),
        "left shift": (permutation(lambda b: (b[1], b[2], b[3], b[0])), 16, 0.5),
        "staggered CNOTs": (
            permutation(lambda b: (b[0], b[0] ^ b[1], b[2], b[2] ^ b[3])),
            4,
            1,
        ),
    }
    observed = {}
    for name, (unitary, expected_rank, expected_index) in cases.items():
        transfer = reduced_transfer(unitary, fixed_left, prep, readout)
        rank, index, gap = recovered_index(transfer, lower_bound / 2)
        assert (rank, index) == (expected_rank, expected_index), (name, rank, index)
        assert gap >= lower_bound - 1e-12, (name, lower_bound, gap)
        observed[name] = {"rank": rank, "index": index, "gap": round(float(gap), 6)}
    return {"gap_lower_bound": round(float(lower_bound), 6), "cases": observed}


def check_boundary_cross_talk():
    fixed_left = I4 / 4
    clean = product_operators([I], [I])
    shift = permutation(lambda b: (b[3], b[0], b[1], b[2]))
    cross_swap = permutation(lambda b: (b[0], b[2], b[1], b[3]))
    identity = reduced_transfer(np.eye(16), fixed_left, clean, clean)
    observed = []
    for theta in (0.0, 0.02, 0.2, np.pi / 2):
        pulse = np.cos(theta) * np.eye(16) - 1j * np.sin(theta) * cross_swap
        transfer = reduced_transfer(shift @ pulse, fixed_left, clean, clean)
        weight = np.sin(theta) ** 2
        expected = reduced_transfer(
            np.eye(16), fixed_left, product_operators(depolarizing(weight), [I]), clean
        )
        assert np.allclose(transfer, expected, atol=1e-12)
        rank, _, gap = recovered_index(transfer, 1e-10)
        assert rank == (1 if theta == 0 else 4)
        assert abs(gap - (1 if theta == 0 else weight)) < 1e-12
        threshold_rank, _, _ = recovered_index(transfer, 0.5)
        assert threshold_rank == (4 if weight > 0.5 else 1)
        observed.append({
            "theta": round(float(theta), 6),
            "rank": rank,
            "threshold_rank": threshold_rank,
            "leaked_singular_value": round(float(weight), 6),
        })
    assert np.allclose(transfer, identity, atol=1e-12)
    return observed


def check_depolarizing_examples():
    mixed_left = I4 / 4
    clean = product_operators([I], [I])
    shift = permutation(lambda b: (b[3], b[0], b[1], b[2]))
    observed = []
    for weight in (0.0, 0.001, 0.01, 0.21, 1 / 3):
        local_weak = product_operators(depolarizing(weight), [I])
        identity_channel = reduced_transfer(np.eye(16), mixed_left, local_weak, clean)
        shift_channel = reduced_transfer(shift, mixed_left, local_weak, clean)
        identity_values = np.linalg.svd(identity_channel, compute_uv=False)
        assert np.allclose(identity_values, [1] + [weight] * 3 + [0] * 12)
        assert np.allclose(np.linalg.svd(shift_channel, compute_uv=False), [1] + [0] * 15)
        if weight == 0:
            assert np.array_equal(identity_channel, shift_channel)
        choi = weight * BELL_PROJECTOR + (1 - weight) * I4 / 4
        choi_pt = choi.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
        ppt_min = np.linalg.eigvalsh(choi_pt)[0]
        assert ppt_min >= -1e-12
        assert abs(np.trace(choi @ choi).real * 4 - 1 - 3 * weight**2) < 1e-12
        observed.append({
            "weight": round(weight, 6),
            "identity_rank": int(np.count_nonzero(identity_values > 1e-10)),
            "choi_partial_transpose_min": round(max(0.0, float(ppt_min)), 6),
        })
    return observed


if __name__ == "__main__":
    results = {
        "factorized_noise": check_factorized_noise(),
        "partial_swap": check_boundary_cross_talk(),
        "depolarizing": check_depolarizing_examples(),
    }
    expected = Path(__file__).resolve().parent / "expected" / "reduced_transfer.json"
    assert results == json.loads(expected.read_text(encoding="utf-8")), results
    print(json.dumps(results, indent=2))
