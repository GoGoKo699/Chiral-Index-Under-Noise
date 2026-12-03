# The local channel

An oriented one-dimensional lattice has full matrix algebras $`\mathcal A_j=M_{d_j}`$ on cells $`j\in\mathbb Z`$. Assume the clean step is a quantum cellular automaton (QCA), a reversible automorphism $`\alpha`$ of the quasi-local algebra. A known blocking puts its causal range within one cell. In the Heisenberg convention, a clean unitary step acts by $`\alpha(O)=U^\dagger O U`$ when a unitary representative is available. A state shift to the right therefore sends a single-cell observable one cell to the left.

The experiment measures output on $`B=(0,1)`$ and varies the input on $`R=(1,2)`$. The other half of the causal input region is $`L=(-1,0)`$ and has a fixed state $`\sigma_L`$. Input and output labels refer to consecutive times.

| Cell | Input | Output |
| --- | --- | --- |
| $`-1`$ | Fixed as part of $`\sigma_L`$ | Outside the measured pair |
| $`0`$ | Fixed as part of $`\sigma_L`$ | Measured |
| $`1`$ | Varied | Measured |
| $`2`$ | Varied | Outside the measured pair |

The variable preparation and measured output use the three addresses $`0,1,2`$. The fixed block $`L`$ may have internal correlations. Its state is independent of the preparation on $`R`$, including when $`R`$ is entangled with an external reference. Strict locality makes the state outside $`L\cup R`$ irrelevant to the measured output once the marginal on the cone is fixed. We use the index theorem on the infinite chain, with the same local formula on a finite implementation that realizes this cone without wraparound or a boundary defect.

## Preparation and readout noise

Let $`P_R`$ and $`N_B`$ be unknown, fixed, completely positive trace-preserving maps on the varied input pair and measured output pair. Both are invertible as linear maps. An inverse need not be a physical operation and the experiment does not apply either inverse. The maps may act jointly within their respective pairs. For example, arbitrary independent cell noise is allowed if the variable preparation and measured readout maps have full rank. Noise confined to the fixed input pair can be absorbed into $`\sigma_L`$.

The reference experiment applies $`P_R`$ to the requested input on $`R`$, tensors the result with $`\sigma_L`$, performs the clean step, and applies $`N_B`$ on the measured output. At the outer interface the experimenter has trusted, informationally complete input preparations and output measurements. The only channel queried is the resulting reduced channel $`\Phi`$ from $`R`$ into $`B`$.

Write $`D_X=\prod_{j\in X}d_j`$ for the Hilbert-space dimension of a cell group and $`\tau_X(X')=\mathrm{Tr}(X')/D_X`$ for normalized trace. Operator spaces use the inner product $`\langle X',Y'\rangle=\tau_X(X'^\dagger Y')`$. For channels, the dagger denotes the Heisenberg adjoint under the ordinary trace pairing. With $`A_R=P_R^\dagger`$, $`O_B=N_B^\dagger`$, $`V=\alpha|_{\mathcal A_B}`$ and $`\ell_L(X')=\mathrm{Tr}(\sigma_L X')`$, the measured Heisenberg transfer is

```math
W=\Phi^\dagger
=A_R(\ell_L\otimes\mathrm{id}_R)V O_B.
```

Here the range assumption puts $`V(\mathcal A_B)`$ inside $`\mathcal A_L\otimes\mathcal A_R`$. The normalized inner products define matrix coordinates and singular values without changing the definition of the Heisenberg adjoint. The ordinary trace appears in the state functional $`\ell_L`$, so $`\ell_L(I_L)=1`$ regardless of $`D_L`$.

Continue with [the recovery theorem](recovery.md), [precision and sample cost](precision.md), or [departures from the model](boundaries.md).
