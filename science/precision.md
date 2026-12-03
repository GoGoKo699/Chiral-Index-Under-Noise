# Precision and sample cost

Let $`\gamma`$ be the smallest positive singular value of the measured transfer in normalized Hilbert–Schmidt coordinates. Suppose a lower bound $`g\le\gamma`$ is supplied with the experiment. Count singular values of the estimate $`\widehat W`$ strictly above $`g/2`$. Weyl's singular-value inequality gives the correct rank whenever

```math
\|\widehat W-W\|_{2\to2}\lt g/2.
```

The matrix error is the Euclidean operator norm in the chosen orthonormal coordinates. It is bounded above by the Frobenius error.

## Product preparations and measurements

Choose on each cell a normalized Hilbert–Schmidt orthonormal Hermitian basis containing the identity and traceless elements. Tensor products give basis elements $`F_i`$ on $`R`$ and $`G_j`$ on $`B`$. A transfer entry equals

```math
\langle F_i,\Phi^\dagger(G_j)\rangle
=\mathrm{Tr}\!\left[G_j\,\Phi(F_i/D_R)\right].
```

To obtain an unbiased single-use estimate of this entry, sample an independent fair sign $`s`$ for each traceless local input factor $`F`$. Prepare $`(I+sF/\|F\|_\infty)/d_j`$ on that cell and attach weight $`s\|F\|_\infty`$ to the observation. Averaging the weighted inputs gives $`F/d_j`$. For an identity factor, prepare the maximally mixed state with weight one. On the output cells, measure each local factor of $`G_j`$ in its eigenbasis, multiply the two eigenvalues, and multiply by the input weights. The expectation is the displayed trace.

Each weighted observation has absolute value at most $`M=\sqrt{D_R D_B}`$, since a Hermitian basis element on dimension $`d_j`$ has operator norm at most $`\sqrt{d_j}`$. There are $`m=D_R^2D_B^2`$ entries. Estimate each to within $`g/(4\sqrt m)`$ with failure probability at most $`\delta/m`$. Hoeffding's inequality and a union bound give this accuracy using at most

```math
m\left\lceil
\frac{32 M^2m}{g^2}
\ln\!\left(\frac{2m}{\delta}\right)
\right\rceil
```

uses of the reduced channel. The Frobenius error is then at most $`g/4`$ with probability at least $`1-\delta`$. This simple bound keeps the dimensions explicit and uses fresh product inputs, local measurements, and classical postprocessing. Blocking may make the dimension factor large.

## A matching lower bound in the reduced interface

For equal cell dimension $`d\ge2`$, fix $`0\lt g\le1/2`$ and $`0\lt\delta\le1/4`$. Consider two hypotheses with $`L`$ maximally mixed, ideal readout, and the same preparation depolarization on input cell 1,

```math
\mathcal D_g(X)=
gX+(1-g)\mathrm{Tr}(X)I/d.
```

Under the identity QCA the reduced channel sends input cell 1 through $`\mathcal D_g`$ to output cell 1 and puts the maximally mixed state in output cell 0. Under the rightward state shift it replaces both outputs with the product of maximally mixed states. Input cell 2 is ignored in either case. The two transfer ranks are $`d^2`$ and $`1`$, their positive gaps are $`g`$ and $`1`$, and their indices are $`1`$ and $`d`$. The preparation maps are invertible under both hypotheses.

The two reduced channels can be simulated by the same wrapper using standard qudit teleportation on the active input factor. It discards input cell 2 and appends the same mixed output cell 0. The resource state for the active factor is

```math
\omega_x=(1-x)\frac{I}{d^2}
+x|\Omega\rangle\langle\Omega|,
\qquad x\in\{g,0\},
```

where $`|\Omega\rangle`$ is a normalized maximally entangled state. This Bell-diagonal state yields $`\mathcal D_x`$ in standard teleportation. A tester with adaptive control, quantum memory, and access to input references therefore has a final state that is a common channel of $`\omega_x^{\otimes n}`$ after $`n`$ uses. This follows by composing the wrapper with each step of the tester. [Teleportation with Bell-diagonal resources](https://arxiv.org/abs/quant-ph/0107132)

The resource states commute. The elementary bound $`\ln t\le t-1`$ on their eigenvalue ratios gives

```math
D(\omega_g\Vert\omega_0)
\le d^2\mathrm{Tr}[(\omega_g-\omega_0)^2]
=(d^2-1)g^2.
```

A correct index test with both errors at most $`\delta`$ yields a binary outcome with relative entropy at least $`(1-2\delta)\ln((1-\delta)/\delta)`$. Relative entropy is additive on the resource product and decreases under the wrapper and final measurement. Thus every such test uses at least

```math
n\ge
\frac{(1-2\delta)\ln((1-\delta)/\delta)}
{(d^2-1)g^2}.
```

At fixed equal cell dimensions, the minimax use count in this reduced interface is $`\Theta_d(g^{-2}\ln(1/\delta))`$ in the stated regime. The lower bound permits coherent adaptive testers of that interface. Additional access to the held input cells, measurements at other output locations, and controlled applications of the entire QCA are outside this interface. The same hard pair with $`g`$ tending to zero rules out a bounded uniform use count under invertibility alone for any fixed target error below one half.

See [the stability boundary](boundaries.md) for how bounded model error consumes the same gap budget.
