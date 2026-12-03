# Where recovery remains possible

## Cross-talk with a known error bound

Let $`\Phi`$ be an ideal reference channel from [the model](model.md), with a promised transfer gap at least $`g`$. Let $`\widetilde\Phi`$ be the actual experiment and suppose $`\|\widetilde\Phi-\Phi\|_\diamond\le\epsilon`$. The diamond norm here is the full norm of the channel difference. For the two transfers in normalized Hilbert–Schmidt coordinates,

```math
\|\widetilde W-W\|_{2\to2}
\le \sqrt{D_B}\,\epsilon.
```

Indeed, with $`\Delta=\widetilde\Phi-\Phi`$, trace duality bounds $`\|\Delta^\dagger\|_{\infty\to\infty}`$ by $`\|\Delta\|_\diamond`$. On input $`X\in\mathcal A_B`$ to the transfer, $`\|X\|_\infty\le\sqrt{D_B}\|X\|_2`$. For the transfer output on $`R`$, $`\|\Delta^\dagger(X)\|_2\le\|\Delta^\dagger(X)\|_\infty`$. Both Hilbert–Schmidt norms are normalized on their own cell groups, so the factor is the square root of the dimension of the measured pair.

If tomography of the actual transfer has error at most $`\eta`$ in operator norm, then a threshold at $`g/2`$ still returns the ideal index when

```math
\sqrt{D_B}\,\epsilon+\eta\lt g/2.
```

The required sample precision is obtained from the tomography bound by using an entrywise tolerance whose Frobenius error is smaller than $`g/2-\sqrt{D_B}\epsilon`$. The $`g/2`$ total error radius is optimal under a general operator-norm error promise. In [the lower-bound pair](precision.md#a-matching-lower-bound-in-the-reduced-interface) the transfers are distance $`g`$ from each other, so their midpoint is distance $`g/2`$ from either. The midpoint itself has a channel realization as the mixture of the two reduced channels.

For example, let joint preparation cross-talk act as a channel $`J`$ on $`L\cup R`$ after the ideal factorized preparation and before the QCA. Contractivity under pre- and post-composition gives $`\epsilon\le\|J-\mathrm{id}\|_\diamond`$. If $`J`$ is conjugation by $`e^{-itH}`$, then

```math
\epsilon\le 2|t|\,\inf_{c\in\mathbb R}\|H-cI\|_\infty.
```

For any phase choice, the bound $`2\|e^{-itH}-e^{-itc}I\|_\infty`$ follows by writing the conjugation difference as two terms and using the trace-norm triangle inequality, including on input references. The last inequality follows from the spectral theorem. A preparation that directly changes the cone state can likewise be measured against the ideal map $`\rho_R\mapsto\sigma_L\otimes P_R(\rho_R)`$. An error bound at the reduced channel level also covers a confined readout perturbation. The promise concerns a reference model already known to carry the target index.

## An adjacent partial swap changes raw rank

Take uniform cell dimension $`d`$, fix $`L`$ maximally mixed, and let the clean automaton be a rightward state shift. Make the preparation act jointly on the adjacent cells 0 and 1 by $`e^{-i\theta S}`$, where $`S`$ swaps the cells. Before the shift, input cell 0 now contains an image of the variable state on cell 1. After the shift, output cell 0 is maximally mixed and output cell 1 undergoes $`\mathcal D_{\sin^2\theta}`$ from input cell 1, while input cell 2 is discarded.

To see the depolarization weight, write the partial swap as $`\cos\theta\,I-i\sin\theta\,S`$. After tracing out cell 1, the two diagonal terms give the original mixed state and the variable cell-1 state with weights $`\cos^2\theta`$ and $`\sin^2\theta`$. The cross terms are proportional to the commutator of the two states and vanish because one is maximally mixed. The formula extends to correlated inputs and reference systems by linearity.

At $`\theta=0`$ the raw rank is one. At arbitrarily small nonzero $`\theta`$ it is $`d^2`$, with the new singular values equal to $`\sin^2\theta`$. The gap threshold separates these singular values from the unit singular value of the ideal channel. At $`\theta=\pi/2`$ the observed channel is exactly the channel of an identity QCA with no cross-talk. The underlying indices are $`d`$ and $`1`$. Unrestricted cross-boundary preparation can therefore erase identifiability even if it is unitary.

## Entanglement-breaking noise can keep the index

On a cell of dimension $`d`$, the depolarizing map $`\mathcal D_\lambda`$ is linearly invertible for $`0\lt\lambda\le1`$. For $`0\lt\lambda\le1/(d+1)`$ it is also entanglement-breaking. At the endpoint the map is the average of a measurement and preparation of the same Haar pure state, with the POVM normalized by $`d`$. The Haar second-moment identity gives the channel $`X\mapsto(X+\mathrm{Tr}(X)I)/(d+1)`$. Mixing it with complete replacement gives every smaller nonnegative $`\lambda`$.

Thus independent invertible, entanglement-breaking output noise on both measured cells leaves the transfer rank exactly recoverable. The experiment identifies the index of the underlying clean step through linear dependence among responses. A channel incapable of preserving reference entanglement can still retain those response directions.

## Singular noise can hide the index

Write each site as two factors of dimensions $`a`$ and $`c\ge2`$. Compare the identity with the automaton that shifts only the $`c`$-dimensional factor one cell to the right. Their indices are $`1`$ and $`c`$. Replacing every $`c`$-factor by its maximally mixed state at input makes both channels exactly equal, since the preserved $`a`$-factors are stationary in either case and the shifted mixed product stays fixed. Applying the replacement at output instead also makes them equal. This equality includes all reference correlations.

Some singular maps retain enough information. Without invertibility, the original rank formula still holds for a given $`\alpha`$ if the contracted readout image equals $`S_R`$ and $`A_R`$ is injective on that space. These conditions are also necessary for retaining rank $`\dim S_R`$ because the contracted image is contained in $`S_R`$. The example rules out a uniform guarantee from arbitrary singular noise.

## Why a fixed single output is insufficient

A clean rightward shift and the single swap between sites $`-1`$ and $`0`$ both pull the entire observable algebra of output cell $`0`$ back to the same input cell $`-1`$. Every experiment measuring only that fixed output receives the same reduced action with arbitrary input and reference. The neighboring swap is a finite-depth circuit and has index $`1`$, whereas the shift has index $`d`$. This statement concerns access to one fixed output cell. It does not bound protocols that change the measured location across runs.
