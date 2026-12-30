# Chiral Index Under Noise

**A local rank measurement recovers the chiral index of a one-dimensional quantum cellular automaton under unknown invertible preparation and readout noise.** The measured channel can be entanglement-breaking.

Block the known causal range to nearest-neighbor form. Hold two input blocks at a fixed state independent of the varied inputs. Prepare two neighboring input blocks and measure the overlapping pair of output blocks. Only three block addresses need variable preparation or readout. The fourth block in the causal support remains fixed.

If the reconstructed Heisenberg transfer is $`W`$ and the right output block has Hilbert-space dimension $`d_1`$, the Gross–Nesme–Vogts–Werner index in the convention used here is

```math
\mathrm{ind}(\alpha)
= \frac{d_1}{\sqrt{\mathrm{rank} W}}.
```

The clean operator image is a product of two support algebras. Fixing one input half contracts out its support algebra while preserving the entire other one. Invertible preparation and readout maps preserve the resulting rank.

| Question | Result |
| --- | --- |
| Which local measurements suffice? | Product informationally complete preparation and readout on the two overlapping pairs. |
| How many uses are needed? | At fixed block dimensions, a known lower bound $`g`$ on the least nonzero singular value gives a minimax cost of order $`g^{-2}\log(1/\delta)`$ for error probability $`\delta`$ in this reduced interface. |
| What does cross-talk change? | An arbitrarily small coupling across the held and varied inputs can increase exact rank. Thresholding still works when the combined transfer perturbation and estimation error are below half the ideal gap. |
| When can different indices give identical data? | A singular noise map can hide a shifted subsystem. A strong cross-boundary SWAP can also make two latent indices indistinguishable through the reduced interface. |

The sampling cost counts fresh uses of the reduced channel. The procedure uses trusted external preparations and measurements and a gap promise for its uniform statistical guarantee.

## Read the science

- [Model and index convention](science/model.md)
- [Reduced transfer and reconstruction](science/recovery.md)
- [Tomography and the matching precision bound](science/precision.md)
- [Cross-talk, singular noise, and access boundaries](science/boundaries.md)
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib)

## Learn the project

The [Watrous bridge](learning/README.md) connects the project to *The Theory of Quantum Information*. The [30 milestones](learning/MILESTONES.md) trace the argument from channel adjoints to the local index, its precision law, and its failure modes. The [reading guide](llms.txt) gives shorter routes by question.

## Reproduce the checks

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The [verification guide](verification/README.md) describes the two shift directions, identity and staggered CNOT checks, the entanglement-breaking examples, and the partial-SWAP test.

## A noisy shift without visible flags

With independent replacement by I/2 at rate 3/4, depth at fixed half-diamond error in (0,1) is asymptotic to ln(n)/ln(7).

The noisy Pauli transfer identifies a Bell statistic for the averaged channel and separates exact index recovery from simulation cost. See also [Quantum-Shift-Erasure-Depth](https://github.com/GoGoKo699/Quantum-Shift-Erasure-Depth). The moving cut bounds transfer through a clean interval and a reverse SWAP sequence implements short runs.

[Result and argument](science/hidden-replacements.md)

## Unknown binary errors in occupation snapshots

All orbital-resolved finite laws still determine the absolute Chern number of a gapped finite-range two-band model with one filled band. Independent positive-contrast readout may be uncalibrated but must repeat by orbital type.

[Derivation](science/noisy-snapshots.md) · [Chern-Number-from-Snapshots](https://github.com/GoGoKo699/Chern-Number-from-Snapshots)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
