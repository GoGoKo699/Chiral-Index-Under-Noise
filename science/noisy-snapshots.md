# When an unknown readout acts on occupation moments

The [one-dimensional transfer experiment](recovery.md) recovers an index because invertible noise preserves a matrix rank. In a two-dimensional snapshot experiment, invertibility acts on a different object. The observables are probabilities of all occupied subsets, and a detector changes their **entire list** by a triangular linear map. The diagonal of the map on a finite patch consists of products of detector contrasts, so it is invertible for strictly positive contrasts. The coefficients may be unknown.

Suppose each detector has false-positive rate a and true-positive rate $`a+b`$, fixed per orbital type with independent errors. For the occupied-band projection P, the all-positive report on a finite set S has probability

```math
\sum_{T\subseteq S}\det P[T,T]\prod_{i\in T} b_i
                         \prod_{j\in S\setminus T} a_j
=\det (A+\sqrt B P\sqrt B)[S,S].
```

Here A and B are the diagonal matrices of the two parameters. Thus two possible explanations of the same laws can be compared by undoing **one** calibration on both lists. One candidate becomes its clean projection Q. The other becomes the principal-minor list of $`M=E+DPD`$ with E real diagonal and D positive diagonal, both periodic by orbital type. This transformation preserves the rank of every off-diagonal cut block since it multiplies that block by invertible factors on each side.

Rank alone cannot identify the band. Instead all finite principal spectra agree with Q, implying M is a positive contraction. Entry magnitudes agree as well, so the positive difference $`M-M^2`$ has zero diagonal and M is a projection. For a nontrivial periodic two-band system with one filled band the orbital population varies across momentum. Unit trace and zero determinant pointwise then force $`E=0`$ and $`D=I`$. The companion proof applies the clean principal-minor theorem to recover the absolute Chern number.

This transfers an invariance under local invertible readout to a distinct measurement interface. It assumes a finite-range gapped two-band Hamiltonian, translation-invariant error parameters and all finite orbital-resolved laws. It gives neither the sign nor a finite precision guarantee. If the detectors are blind, even exact occupation data after readout can be independent of the band. General cross-talk need not act by the triangular map.

[Overview](../README.md)

[Companion analysis in Chern-Number-from-Snapshots](https://github.com/GoGoKo699/Chern-Number-from-Snapshots/blob/52444aad6077bde9b6ec4e20e866103e3251fe14/science/noisy-snapshots.md). Show that a constant orbital population gives a global section. Use the varying population to force agreement of two candidate detector calibrations.
