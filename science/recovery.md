# Recover the index from rank

For the local channel of [the model](model.md), the GNVW index of the clean step is $`d_1`$ divided by the square root of the measured transfer rank.

```math
\mathrm{ind}(\alpha)=
\frac{d_1}{\sqrt{\mathrm{rank}(W)}}.
```

One can determine the rank from the singular values of a measured transfer matrix. This requires neither a model for the noise maps nor access to the clean dynamics. [Precision and sample cost](precision.md) gives the gap promise needed for a uniform number of experimental uses.

## Why the support algebra survives

Let $`S_L\subset\mathcal A_L`$ and $`S_R\subset\mathcal A_R`$ be the GNVW support algebras of the clean output pair. The support-algebra theorem gives full matrix factors $`S_L\simeq M_{r_L}`$ and $`S_R\simeq M_{r_R}`$ and the exact image identity

```math
V(\mathcal A_B)=S_L\otimes S_R,
\qquad
\mathrm{ind}(\alpha)=\frac{r_L}{d_0}=\frac{d_1}{r_R}.
```

The tensor-product equality and the index convention come from Equations (23)–(28) of Gross, Nesme, Vogts and Werner. In particular, righthand support in the Heisenberg picture corresponds to leftward state transport. [GNVW index theorem](https://arxiv.org/abs/0910.3675)

The functional $`\ell_L`$ acts on the left factor only. It takes $`I_L\otimes b`$ to $`b`$ for every $`b\in S_R`$. Thus the contraction of the clean image is exactly $`S_R`$. Because $`O_B`$ is invertible, it leaves the set of possible observables input to $`V`$ equal to $`\mathcal A_B`$. Because $`A_R`$ is invertible, it takes $`S_R`$ to an operator space of the same dimension. Therefore

```math
\mathrm{im}(W)=A_R(S_R),
\qquad
\mathrm{rank}(W)=\dim_{\mathbb C}(S_R)=r_R^2.
```

It is the dimension of the image that survives. A general noisy image $`A_R(S_R)`$ need not be closed under multiplication. In Hermitian operator bases, $`W`$ is real and its real matrix rank agrees with the complex-linear rank above.

## The singular-value gap

To quantify conditioning, let $`\Pi_L,\Pi_R`$ be the orthogonal projections onto $`S_L,S_R`$ in the normalized Hilbert–Schmidt inner products. A star homomorphism from a full matrix algebra preserves normalized trace because the pullback of normalized trace is a normalized tracial state. Thus $`V`$ is isometric, and $`V V^*=\Pi_L\otimes\Pi_R`$, where $`*`$ denotes the adjoint in these operator-space inner products. Set $`C=(\ell_L\otimes\mathrm{id}_R)V`$. Then

```math
CC^*=\|\ell_L\Pi_L\|^2\Pi_R,
\qquad
\|\ell_L\Pi_L\|\ge|\ell_L(I_L)|=1.
```

The inequality uses $`I_L\in S_L`$ and $`\|I_L\|_2=1`$. Every nonzero singular value of $`C`$ is consequently the same number $`\|\ell_L\Pi_L\|`$. Multiplication on either side by a square invertible matrix bounds each singular value below by the product with that matrix's least singular value. The smallest positive singular value $`\gamma`$ of $`W`$ therefore satisfies

```math
\gamma\ge
\|\ell_L\Pi_L\|\,
s_{\min}(A_R)\,s_{\min}(O_B)
\ge s_{\min}(A_R)\,s_{\min}(O_B).
```

A conditioning promise for finite data can be placed directly on $`\gamma`$ instead of specifying the two noise maps.

## Three clean examples

The two shifts and identity give three distinct ranks when each cell has dimension $`d`$.

| Clean step | Right support matrix size | Rank of measured transfer | Index |
| --- | --- | --- | --- |
| State shift right | $`1`$ | $`1`$ | $`d`$ |
| Identity | $`d`$ | $`d^2`$ | $`1`$ |
| State shift left | $`d^2`$ | $`d^4`$ | $`1/d`$ |

The right shift sends the measured observables entirely into fixed input cells, producing a replacement channel on the varied pair. The left shift sends them entirely into the varied pair. The identity sends one measured cell into each side. The same ranks persist under invertible preparation and readout. [Executable examples](../verification/README.md)
