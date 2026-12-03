# Verification

Run from the repository root with Python 3.10 or later.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The runner constructs the reduced Heisenberg transfer in a normalized Pauli basis for four qubit-sized blocks. It compares its rounded numerical results with [the expected output](expected/reduced_transfer.json). The two left input blocks are fixed and the two right input blocks are varied. The middle two blocks are read out.

| Check | What the calculation shows |
| --- | --- |
| Factorized preparation and readout | Identity, both translation directions and staggered CNOTs give ranks 4, 1, 16 and 4, respectively. Each observed gap obeys the product conditioning bound for invertible damping and depolarization. |
| Partial SWAP at the input boundary | The shift's reduced process develops three new singular values equal to the squared sine of the interaction angle. At a full SWAP the result is the same reduced process as the identity. |
| Depolarizing active channel | The identity example has singular values 1 and three copies of the depolarizing parameter. The shift is a replacer. The qubit Choi matrices in the tested range have positive partial transpose, which is sufficient for separability in this dimension. |

The [recovery proof](../science/recovery.md), [sample bounds](../science/precision.md) and [access analysis](../science/boundaries.md) establish the general results.
