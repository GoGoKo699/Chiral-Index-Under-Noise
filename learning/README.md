# Learn the local rank test

Picture a line of qubits that moves one cell to the right at each update. Behind a noisy preparation and readout interface, the output can look almost random. Yet there is a distinction you can still test. If changing the inputs at addresses 1 and 2 cannot change the outputs at 0 and 1, those outputs could have come entirely from the held inputs at −1 and 0. If one freely varied qubit appears at those outputs, as with the identity update, the local channel retains four independent observable directions. Counting those directions in the right arrangement recovers the chiral index.

## Educational anchor

Use John Watrous, *The Theory of Quantum Information*, Cambridge University Press, April 2018. The [author's standard-layout manuscript and errata](https://cs.uwaterloo.ca/~watrous/TQI/) provide the exact sections. Chapter 2 is enough to start the project. Read the additional sections when you reach the corresponding proof.

| Section | Use in this project |
|---|---|
| [§§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=8) | Read a transfer matrix as a linear map on operators. Use singular values to separate visible directions from its kernel. |
| [§§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=4) | Read the fixed input state on the left and the operation that retains only the observed output. |
| [§§2.2.1–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) | Translate between a channel, its adjoint, its matrix, and its Choi operator. Work through the distinction between linear invertibility and a physical inverse. |
| [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) | Turn a prepared state and a measured observable into one expectation. This is the primitive used to estimate matrix entries. |
| [§4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf#page=12) | See how Weyl symmetry acts on the depolarizing channel used in the lower bound. |
| [§§5.2.2–5.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=18) | Use relative entropy and its monotonicity to turn channel discrimination into a lower bound on repeated uses. |
| [§6.3.1 and Exercise 6.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) | Connect measure-and-prepare channels to entanglement breaking and understand the teleportation step in the lower bound. |

Watrous describes a channel acting on states. Here the measured matrix represents the adjoint $`W`$, which sends an output observable to an operator on the inputs we vary. The two representations give the same expectation in the trace pairing. The project uses normalized Hilbert–Schmidt inner products for its operator-space coordinates. A cell of Hilbert dimension $`d`$ then contributes $`d^2`$ observable coordinates, including the identity.

## From the source to the result

The prepared input has two disjoint parts. We hold $`L=(-1,0)`$ in a fixed state $`\sigma_L`$ and vary $`R=(1,2)`$. We read the output pair $`B=(0,1)`$. The input and output labels refer to different times, so address 1 may be both varied and measured.

For an observable of the output pair, pull it back through the output noise and clean update. Averaging the resulting operator over the held state leaves an operator on the varied pair. The fixed-state functional $`\ell_L(X)=\mathrm{Tr}(\sigma_L X)`$ takes the identity to one. The GNVW support-algebra theorem says that the image of the clean pullback factors into full matrix subalgebras on the two sides. Consequently the averaging step retains the entire right support. The unknown invertible preparation and readout maps preserve its dimension. The needed support-algebra theorem and the new reduction are developed in [the recovery proof](../science/recovery.md).

For qubits, the physical right shift reads both observed qubits from the held pair. Its reduced channel has rank 1 and index 2 in the convention used here. The identity reads one held qubit and one varied qubit, giving rank 4 and index 1. The physical left shift reads both varied qubits, giving rank 16 and index $`1/2`$. The same ranks hold with the specified invertible noise. You can reproduce them in [the verification examples](../verification/README.md).

Exact rank is a statement about ideal process data. With finite data, the lowest nonzero singular value limits how well a rank can be certified. Start with [the 30 milestones](MILESTONES.md) to connect this example to the full result, or go directly to the [model](../science/model.md), [precision law](../science/precision.md), and [access limits](../science/boundaries.md).

## A noisy shift without visible flags

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2 and 3.3 alongside the existing milestones. Contract the three signed Pauli correlations with a Bell projector. Derive 7/16 and compare rank recovery with detecting a small deficit in many window tests.

[Work through the argument](../science/hidden-replacements.md).

## Unknown binary errors in occupation snapshots

Read J. K. Asbóth, L. Oroszlány and A. Pályi, [*A Short Course on Topological Insulators*](https://arxiv.org/pdf/1509.02295), Chapter 2, especially Eq. (2.62). Expand a reported principal minor by subsets. Identify the invertible operation on moment lists and show why a rank invariant alone is insufficient. Then follow the [joint argument](../science/noisy-snapshots.md).
