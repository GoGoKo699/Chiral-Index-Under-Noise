# Project understanding map

The first 12 milestones build from observable coordinates to the model for the noisy local experiment. The remaining 18 follow the result from support-algebra contraction through rank recovery, finite-data precision and the limits of the interface. This split leaves room for the exact diagnostic and its statistical and physical boundaries.

The [Watrous bridge](README.md) gives the educational source, section mapping and a worked example. Follow the proof and verification links for the project's results.

| Milestones | Connection established |
|---|---|
| [M01](#m01-operator-coordinates)–[M06](#m06-ranks-and-singular-values) | Operator directions, physical channels and matrix rank |
| [M07](#m07-locality-of-a-qca)–[M12](#m12-the-complete-identification-question) | The full local identification problem |
| [M13](#m13-clean-support-factorization)–[M18](#m18-entanglement-breaking-and-rank) | Exact recovery of the index from noisy data |
| [M19](#m19-conditioning-the-clean-reduction)–[M25](#m25-the-matching-lower-bound) | Stable rank recovery and matching precision bounds |
| [M26](#m26-erasing-a-shifted-factor)–[M30](#m30-the-complete-diagnostic) | Indistinguishability, interface limits and synthesis |


## Background and preliminaries

### M01 Operator coordinates

**Central question.** How many independent observable directions live on a cell?

**Understanding target.** Count the identity and traceless Hermitian coordinates on a cell of dimension $`d`$. Use dimension $`d^2`$ when the object is a whole matrix algebra.

**Prerequisites.** Starts the map.

**Conceptual connection.** Counting directions on composite cells means multiplying their operator-space dimensions.

**Sources.** [Experimental model](../science/model.md), [Watrous §§1.1.2–1.1.3, 2.1.2](README.md#educational-anchor).

### M02 Tensor products and fixed states

**Central question.** What does it mean to vary one input while holding another fixed?

**Understanding target.** Represent the two input parts by a product of an arbitrary fixed density operator on the left and a controllable density operator on the right. Allow correlations among the cells within the fixed part.

**Prerequisites.** [M01](#m01-operator-coordinates).

**Conceptual connection.** Predict when changing the right setting can inadvertently change the left marginal and invalidate this representation.

**Sources.** [Experimental model](../science/model.md), [Watrous §§2.1.2–2.1.3](README.md#educational-anchor).

### M03 Channel adjoints

**Central question.** Why can a measurement be propagated backward instead of the state forward?

**Understanding target.** Move a channel across the trace pairing. Identify the state and observable maps in the same experiment, and explain why the adjoint of a trace-preserving map preserves the identity.

**Prerequisites.** [M02](#m02-tensor-products-and-fixed-states).

**Conceptual connection.** Compose the observable maps in the reverse order of the physical layers before a measurement.

**Sources.** [Experimental model](../science/model.md), [Watrous §§1.1.2, 2.2.1–2.2.2](README.md#educational-anchor).

### M04 Reduced process data

**Central question.** How does a held state enter a map on the varied inputs?

**Understanding target.** Derive the reduced adjoint by contracting the backward observable with the fixed-state functional. Explain why its value on the left identity is one.

**Prerequisites.** [M02](#m02-tensor-products-and-fixed-states), [M03](#m03-channel-adjoints).

**Conceptual connection.** If the backward observable factors as a left and a right operator, the left operator contributes a scalar and the right one remains observable.

**Sources.** [Experimental model](../science/model.md), [Watrous §§2.1.3, 2.2.2](README.md#educational-anchor).

### M05 Linear invertibility of noise

**Central question.** What property of local noise preserves observable directions?

**Understanding target.** Distinguish an invertible linear map of all operators from a channel with a physical inverse. Track the identity and traceless parts through a nonzero depolarizing channel.

**Prerequisites.** [M01](#m01-operator-coordinates), [M03](#m03-channel-adjoints).

**Conceptual connection.** Precise but small responses can preserve dimension in exact data and still make inference expensive.

**Sources.** [Experimental model](../science/model.md), [Finite-data precision](../science/precision.md), [Watrous §§1.1.2, 2.2.1–2.2.3](README.md#educational-anchor).

### M06 Ranks and singular values

**Central question.** What does the matrix of an observable map reveal?

**Understanding target.** Use an orthonormal operator basis to represent a linear map, count its positive singular values, and identify its smallest nonzero singular value.

**Prerequisites.** [M01](#m01-operator-coordinates), [M03](#m03-channel-adjoints), [M05](#m05-linear-invertibility-of-noise).

**Conceptual connection.** The positive singular values distinguish exact support from the detectability of its weakest direction.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §§1.1.2–1.1.3](README.md#educational-anchor).

### M07 Locality of a QCA

**Central question.** Where can a backward-propagated local observable have support?

**Understanding target.** Use a verified locality bound to group the line into nearest-neighbor cells. Keep physical addresses, blocked addresses, and input and output times distinct.

**Prerequisites.** [M01](#m01-operator-coordinates), [M03](#m03-channel-adjoints).

**Conceptual connection.** The output pair has a four-cell causal cone even though the varied inputs and measured outputs use only three distinct addresses.

**Sources.** [Experimental model](../science/model.md).

### M08 The two input halves

**Central question.** Why is the four-cell cone divided at this cut?

**Understanding target.** Locate the left input pair, right input pair, and centered output pair. Explain why the centered pair overlaps each input half in one address.

**Prerequisites.** [M02](#m02-tensor-products-and-fixed-states), [M04](#m04-reduced-process-data), [M07](#m07-locality-of-a-qca).

**Conceptual connection.** The disjoint input halves define the contraction, and the centered output pair defines which algebra is pulled back.

**Sources.** [Experimental model](../science/model.md), [Rank recovery](../science/recovery.md).

### M09 Support algebras

**Central question.** How do we describe the operator directions carried across a cut?

**Understanding target.** Understand the smallest unital matrix subalgebra needed on each side to contain the image of the output algebra. Relate the Hilbert dimension of its matrix factor to the dimension of its operator space.

**Prerequisites.** [M01](#m01-operator-coordinates), [M07](#m07-locality-of-a-qca), [M08](#m08-the-two-input-halves).

**Conceptual connection.** A tensor factor may be embedded nontrivially inside a pair of cells. A count of addresses alone does not give its dimension.

**Sources.** [Rank recovery](../science/recovery.md).

### M10 The index convention

**Central question.** Which direction of a shift gives an index larger than one?

**Understanding target.** Use the Heisenberg convention of the model to trace a physical shift on states. For the right input support isomorphic to the algebra of $`r`$ by $`r`$ matrices, relate the index to $`d_1/r`$.

**Prerequisites.** [M07](#m07-locality-of-a-qca), [M08](#m08-the-two-input-halves), [M09](#m09-support-algebras).

**Conceptual connection.** An output arriving from the held side has trivial right support, and a shift in the opposite direction gives maximal right support.

**Sources.** [Experimental model](../science/model.md), [Rank recovery](../science/recovery.md).

### M11 Measurements as matrix data

**Central question.** What does the trusted laboratory interface report?

**Understanding target.** Associate product preparation settings and measured observables with mean values. Understand how informationally complete settings determine all entries of a fixed reduced map.

**Prerequisites.** [M01](#m01-operator-coordinates), [M03](#m03-channel-adjoints), [M04](#m04-reduced-process-data), [M06](#m06-ranks-and-singular-values).

**Conceptual connection.** A single shot is one bounded statistic. Recovering an entire operator-space matrix requires many settings and repeated shots.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §§1.1.2, 2.3.1](README.md#educational-anchor).

### M12 The complete identification question

**Central question.** Which properties and resources are supplied before any rank is extracted?

**Understanding target.** Assemble the fixed-state, locality, input-noise, output-noise and trusted-tomography assumptions. Distinguish the unknown clean index from the quantum transmission properties of the noisy channel.

**Prerequisites.** [M05](#m05-linear-invertibility-of-noise), [M06](#m06-ranks-and-singular-values), [M08](#m08-the-two-input-halves), [M09](#m09-support-algebras), [M10](#m10-the-index-convention), [M11](#m11-measurements-as-matrix-data).

**Conceptual connection.** Choose the correct observable map for the experiment and identify which assumptions are needed for exact rank and which enter only a finite-sample guarantee.

**Sources.** [Experimental model](../science/model.md), [Rank recovery](../science/recovery.md), [Finite-data precision](../science/precision.md).


## Narrative and innovation

### M13 Clean support factorization

**Central question.** What more does the GNVW theorem give than support containment?

**Understanding target.** Read the image of the measured pair's algebra as the full tensor product of its left and right support algebras. Identify this factorization as the imported step.

**Prerequisites.** [M08](#m08-the-two-input-halves), [M09](#m09-support-algebras), [M12](#m12-the-complete-identification-question).

**Conceptual connection.** Surjectivity onto the product lets us choose the left identity independently of each desired right operator.

**Sources.** [Rank recovery](../science/recovery.md).

### M14 Surviving contraction

**Central question.** Why does averaging the held side leave all of the right algebra?

**Understanding target.** Contract a general sum of left and right operator products. Show that every right support operator has a preimage using the left identity, including when the held state is singular.

**Prerequisites.** [M04](#m04-reduced-process-data), [M09](#m09-support-algebras), [M13](#m13-clean-support-factorization).

**Conceptual connection.** The argument uses the value on the identity and so tolerates unknown noise and correlations internal to the fixed side.

**Sources.** [Rank recovery](../science/recovery.md), [Watrous §2.1.3](README.md#educational-anchor).

### M15 The noisy transfer product

**Central question.** Where does each unknown map appear in the reduced adjoint?

**Understanding target.** Follow an output observable through the readout adjoint, ideal pullback, fixed-state contraction and input adjoint. Explain which precomposition and postcomposition preserve the resulting rank.

**Prerequisites.** [M03](#m03-channel-adjoints), [M05](#m05-linear-invertibility-of-noise), [M12](#m12-the-complete-identification-question), [M14](#m14-surviving-contraction).

**Conceptual connection.** These two matrices can be unknown because the method retains their rank effect and needs no reconstruction of either noise layer.

**Sources.** [Experimental model](../science/model.md), [Rank recovery](../science/recovery.md), [Watrous §§1.1.2, 2.2.2](README.md#educational-anchor).

### M16 Decoding the index from rank

**Central question.** How is an observable direction count converted to a chiral index?

**Understanding target.** Combine the rank equal to $`r^2`$ and the convention $`d_1/r`$. Use the known Hilbert dimension of the corresponding output cell.

**Prerequisites.** [M06](#m06-ranks-and-singular-values), [M10](#m10-the-index-convention), [M13](#m13-clean-support-factorization), [M14](#m14-surviving-contraction), [M15](#m15-the-noisy-transfer-product).

**Conceptual connection.** An index can be a rational number even though the measured rank is an integer square.

**Sources.** [Rank recovery](../science/recovery.md).

### M17 The three reference updates

**Central question.** What rank and index do the identity and the two shifts give?

**Understanding target.** Propagate both output addresses backward in each qubit example. Count how many of those input qubits are varied and recover ranks 4, 1 and 16.

**Prerequisites.** [M08](#m08-the-two-input-halves), [M10](#m10-the-index-convention), [M16](#m16-decoding-the-index-from-rank).

**Conceptual connection.** Use the example to catch a reversed shift convention or a missing square root in the index formula.

**Sources.** [Rank recovery](../science/recovery.md), [Verification examples](../verification/README.md).

### M18 Entanglement breaking and rank

**Central question.** How can the diagnostic work when a channel cannot transmit entanglement?

**Understanding target.** Recognize that a measure-and-prepare channel can still leave a nonzero attenuated response in every operator direction. Identify where invertible entanglement-breaking noise can be inserted.

**Prerequisites.** [M05](#m05-linear-invertibility-of-noise), [M12](#m12-the-complete-identification-question), [M15](#m15-the-noisy-transfer-product), [M16](#m16-decoding-the-index-from-rank).

**Conceptual connection.** The quantitative task is inference of a latent index from classical measurement outcomes. The actual map's ability to preserve entanglement is a different physical property.

**Sources.** [Rank recovery](../science/recovery.md), [Access limits](../science/boundaries.md), [Watrous §2.2.3 and Exercise 6.1](README.md#educational-anchor).

### M19 Conditioning the clean reduction

**Central question.** Can the unknown held state itself collapse the positive singular gap?

**Understanding target.** Use the isometry of the clean algebra embedding for normalized traces. Relate the contracted Gram operator to its right-support projector and the norm of the held functional on the left support.

**Prerequisites.** [M04](#m04-reduced-process-data), [M06](#m06-ranks-and-singular-values), [M13](#m13-clean-support-factorization), [M14](#m14-surviving-contraction).

**Conceptual connection.** The left identity supplies a norm lower bound of one. The preparation and readout conditioning can still reduce the observed gap.

**Sources.** [Rank recovery](../science/recovery.md), [Finite-data precision](../science/precision.md), [Watrous §1.1.3](README.md#educational-anchor).

### M20 Stable rank rounding

**Central question.** How much matrix error can the rank test tolerate?

**Understanding target.** With a known lower bound $`g`$ on the observed positive gap, compare every estimated singular value with $`g/2`$ when the spectral-norm error is less than $`g/2`$.

**Prerequisites.** [M06](#m06-ranks-and-singular-values), [M16](#m16-decoding-the-index-from-rank), [M19](#m19-conditioning-the-clean-reduction).

**Conceptual connection.** The same perturbation inequality separates spurious singular values from real ones. Without a positive known margin, exact identifiability gives no uniform finite number of samples.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §1.1.3](README.md#educational-anchor).

### M21 Product tomography

**Central question.** Which local preparations and measurements implement the matrix estimate?

**Understanding target.** Use spectral mixtures or randomized signs of single-block Hermitian basis elements and product readout data to estimate entries of the reduced transfer matrix.

**Prerequisites.** [M03](#m03-channel-adjoints), [M11](#m11-measurements-as-matrix-data), [M15](#m15-the-noisy-transfer-product), [M20](#m20-stable-rank-rounding).

**Conceptual connection.** Trusted control outside the unknown maps is sufficient. The estimator can use fresh preparations and classical scores.

**Sources.** [Finite-data precision](../science/precision.md), [Verification examples](../verification/README.md), [Watrous §§2.2.2, 2.3.1](README.md#educational-anchor).

### M22 From entry errors to channel uses

**Central question.** How do noisy data become a confidence guarantee?

**Understanding target.** Combine bounded-score concentration, a simultaneous entry error bound and the conversion to matrix norm. Report the $`g^{-2}\log(1/\delta)`$ law at fixed blocked dimensions.

**Prerequisites.** [M06](#m06-ranks-and-singular-values), [M11](#m11-measurements-as-matrix-data), [M20](#m20-stable-rank-rounding), [M21](#m21-product-tomography).

**Conceptual connection.** Dimension-dependent tomography costs stay in the accounting. A fixed-dimension exponent gives no efficient scaling claim in growing block size.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §1.1.3](README.md#educational-anchor).

### M23 Two difficult channels

**Central question.** Which pair of different indices tests whether the noise cost is necessary?

**Understanding target.** Hold the left side maximally mixed. Compare a shift drawing entirely from the fixed side with the identity retaining one varied qubit or qudit subject to weak-transmission depolarization.

**Prerequisites.** [M05](#m05-linear-invertibility-of-noise), [M08](#m08-the-two-input-halves), [M17](#m17-the-three-reference-updates), [M20](#m20-stable-rank-rounding).

**Conceptual connection.** One observed channel is a replacer and the other differs by a signal of order $`g`$. They use the same restricted interface.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §§2.2.2–2.2.3](README.md#educational-anchor).

### M24 Reduction of adaptive discrimination

**Central question.** Why do joint processing and quantum memory not improve the worst-case gap exponent?

**Understanding target.** Relate the two channels to teleportation with Choi states and a common simulation. Convert an adaptive discrimination protocol into processing of independent resource states.

**Prerequisites.** [M03](#m03-channel-adjoints), [M22](#m22-from-entry-errors-to-channel-uses), [M23](#m23-two-difficult-channels).

**Conceptual connection.** Bounding the information in the program states bounds any allowed channel-use experiment, including one that stores coherent information between uses.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §§2.2.2, 4.1.2, 6.3.1](README.md#educational-anchor).

### M25 The matching lower bound

**Central question.** How does a quadratic change in distinguishability set the number of uses?

**Understanding target.** Bound the one-copy relative entropy of the neighboring resource states at order $`g^2`$. Relate data processing of the final binary decision to $`\log(1/\delta)`$ and match the upper-bound exponent.

**Prerequisites.** [M22](#m22-from-entry-errors-to-channel-uses), [M23](#m23-two-difficult-channels), [M24](#m24-reduction-of-adaptive-discrimination).

**Conceptual connection.** The instance gives a minimax law for the reduced channel interface. A richer experiment accessing the held inputs is a different task.

**Sources.** [Finite-data precision](../science/precision.md), [Watrous §§5.2.2–5.2.3](README.md#educational-anchor).

### M26 Erasing a shifted factor

**Central question.** Can any amount of data compensate for noninvertible noise?

**Understanding target.** Track a tensor factor that is shifted in one clean dynamics but erased at every cell by the noise. Compare the resulting observable channels to see how different clean indices can become indistinguishable.

**Prerequisites.** [M05](#m05-linear-invertibility-of-noise), [M15](#m15-the-noisy-transfer-product), [M16](#m16-decoding-the-index-from-rank), [M18](#m18-entanglement-breaking-and-rank).

**Conceptual connection.** The exact obstruction identifies the need to retain independent observable directions. Small nonzero singular values and directions erased identically have different consequences.

**Sources.** [Access limits](../science/boundaries.md), [Watrous §§2.2.1–2.2.3](README.md#educational-anchor).

### M27 One observed cell

**Central question.** Why is one fixed output cell sometimes insufficient?

**Understanding target.** Compare a global shift with a local swap at a single observed cell. Trace the cell's full output algebra back to the same input algebra for both clean updates.

**Prerequisites.** [M07](#m07-locality-of-a-qca), [M10](#m10-the-index-convention), [M13](#m13-clean-support-factorization), [M17](#m17-the-three-reference-updates).

**Conceptual connection.** What one fixed probe can distinguish does not imply a converse for collections of probes at many translated sites.

**Sources.** [Access limits](../science/boundaries.md).

### M28 Departures from the interface

**Central question.** What survives imperfect separation of the two input halves?

**Understanding target.** Distinguish the tensor-product model for exact rank recovery from a perturbation bound on the measured transfer matrix. Use a certified matrix error budget and a singular gap when both are available.

**Prerequisites.** [M12](#m12-the-complete-identification-question), [M15](#m15-the-noisy-transfer-product), [M20](#m20-stable-rank-rounding), [M26](#m26-erasing-a-shifted-factor).

**Conceptual connection.** Leakage can inject new small singular values even when the ideal support dimension stays fixed. Interpret the rank threshold using the validated error scale.

**Sources.** [Finite-data precision](../science/precision.md), [Access limits](../science/boundaries.md).

### M29 Comparing and reproducing the claims

**Central question.** What evidence tests each part of the result?

**Understanding target.** Connect known shift conventions, example transfers, the simulated noise cases and the conditioning theorem to their corresponding numerical or analytic checks.

**Prerequisites.** [M17](#m17-the-three-reference-updates), [M18](#m18-entanglement-breaking-and-rank), [M22](#m22-from-entry-errors-to-channel-uses), [M25](#m25-the-matching-lower-bound), [M26](#m26-erasing-a-shifted-factor), [M27](#m27-one-observed-cell), [M28](#m28-departures-from-the-interface).

**Conceptual connection.** Distinguish an executable check on small instances from the theorem giving correctness across all updates in the model.

**Sources.** [Rank recovery](../science/recovery.md), [Finite-data precision](../science/precision.md), [Access limits](../science/boundaries.md), [Verification examples](../verification/README.md).

### M30 The complete diagnostic

**Application.** Expand a reported principal minor by subsets. Identify the invertible operation on moment lists and show why a rank invariant alone is insufficient. [Check the argument](../science/noisy-snapshots.md).

**Central question.** Given a new experiment, when can we report its latent chiral index?

**Understanding target.** Check locality, the partition and the noise model. Assemble the measured transfer, identify the rank with its accuracy assumptions, map to the index, and state the resources and inconclusive cases.

**Prerequisites.** [M12](#m12-the-complete-identification-question), [M16](#m16-decoding-the-index-from-rank), [M19](#m19-conditioning-the-clean-reduction), [M22](#m22-from-entry-errors-to-channel-uses), [M25](#m25-the-matching-lower-bound), [M26](#m26-erasing-a-shifted-factor), [M27](#m27-one-observed-cell), [M28](#m28-departures-from-the-interface), [M29](#m29-comparing-and-reproducing-the-claims).

**Conceptual connection.** Use the same model to explain exact recovery, the finite-data cost and why changes to the interface can remove the guarantee.

**Sources.** [Experimental model](../science/model.md), [Rank recovery](../science/recovery.md), [Finite-data precision](../science/precision.md), [Access limits](../science/boundaries.md), [Verification examples](../verification/README.md).
