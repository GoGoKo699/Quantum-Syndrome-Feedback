# Learning milestones

The first 12 milestones build the background from physical parity checks to an all-trial memory score. The remaining 18 follow the conditional phase through the controller, its converse and its limits. Start with the [Watrous bridge](WATROUS_BRIDGE.md) for channel and measurement notation. The [Preskill worked example](PRESKILL_BRIDGE.md) develops a complete three-qubit round. The [science guide](../science/README.md) gives a direct route through the proofs.

## Background

### M01. What information does a repetition block store?

- **Target.** Encode an arbitrary qubit in the span of the all-zero and all-one words. Apply one local X to see how the code can protect a superposition using redundancy.
- **Dependencies.** Single-qubit states and tensor products.
- **Connection.** The logical qubit that survives the process may be entangled with an untouched reference. [Model](../science/model.md)

### M02. How can parity diagnose faults without reading logical data?

- **Target.** Evaluate the adjacent Z-pair checks on both basis words and on their images under a bit flip. Predict the syndrome for each single-site error at length three.
- **Dependencies.** M01.
- **Connection.** The same parity outcomes can be measured on an unknown logical superposition. [Preskill bridge](PRESKILL_BRIDGE.md) · [Model](../science/model.md)

### M03. Why do two error words give the same full syndrome?

- **Target.** Show that equal adjacent pair parities force two words to agree everywhere or differ everywhere.
- **Dependencies.** M02.
- **Connection.** The ambiguity within a syndrome becomes the logical X term after recovery. [Model](../science/model.md)

### M04. Why is an odd block useful here?

- **Target.** Find the unique lighter word in each complementary pair and explain why it can be chosen without a tie. Identify which physical Pauli direction the repetition code protects in this model.
- **Dependencies.** M03.
- **Connection.** Odd length also forces the two amplitudes in each conditional operator to have imaginary relative phase. [Model](../science/model.md)

### M05. How does a coherent overrotation differ from a bit-flip probability?

- **Target.** Expand a single X rotation into I and X amplitudes and then expand the tensor product into bit-flip words. Keep track of the powers of the imaginary unit.
- **Dependencies.** M01, M03.
- **Connection.** The syndrome can preserve phase information between two words that it cannot distinguish. [Preskill bridge](PRESKILL_BRIDGE.md) · [Model](../science/model.md)

### M06. What operation follows a recorded syndrome?

- **Target.** Project onto its syndrome sector, correct by the lighter error word and write the resulting logical operator as a combination of I and logical X.
- **Dependencies.** M04, M05.
- **Connection.** This operator contains both the probability of the outcome and the change to the encoded state. [Model](../science/model.md)

### M07. When is the syndrome independent of the encoded input?

- **Target.** Multiply the conditional operator by its adjoint and find the cross term. Show why that cross term vanishes and why the argument still applies with a reference.
- **Dependencies.** M06.
- **Connection.** Input-independent syndrome probabilities allow the classical feedback analysis to use independent observations. [Model](../science/model.md)

### M08. What can a boundary Pauli pulse change?

- **Target.** Use anticommutation of logical X and Z to reverse the tracked sign of a logical rotation. Explain how a physical Z on one site represents logical Z in this code.
- **Dependencies.** M01, M06.
- **Connection.** A boundary pulse controls the sign of an upcoming increment, while the syndrome controls its value. [Model](../science/model.md)

### M09. Why use Bell-state entanglement infidelity?

- **Target.** Apply a logical rotation to one half of a Bell pair and compute the squared overlap with the initial Bell pair. Check how a final logical X exchanges the two candidate errors.
- **Dependencies.** M01, M06.
- **Connection.** The metric scores storage of arbitrary quantum information and gives a lower-bound technique even with final Pauli correction. [Model](../science/model.md) · [Bounds](../science/bounds.md)

### M10. What makes an action causal?

- **Target.** Write out the operations and observations of two rounds. Identify the records available when choosing the sign of the second round.
- **Dependencies.** M07, M08.
- **Connection.** The next syndrome has the same distribution for every action chosen from earlier observations. [Model](../science/model.md)

### M11. How does a complex phase summarize average memory error?

- **Target.** Relate the characteristic function of the accumulated angle to the average cosine and hence to entanglement infidelity.
- **Dependencies.** M09, M10.
- **Connection.** Independent increments let an open-loop analysis multiply complex factors exactly. [Bounds](../science/bounds.md)

### M12. What does a short simulation actually check?

- **Target.** Enumerate several light and heavy three-qubit syndrome histories. Reproduce the conditional angles and terminal Bell score before scaling up to a simulation.
- **Dependencies.** M05–M11.
- **Connection.** Small instances check conventions and the implementation. The general statements involve arbitrary storage durations. [Preskill bridge](PRESKILL_BRIDGE.md) · [Verification](../verification/README.md)

## From conditional rotations to feedback

### M13. How often does each conditional angle occur?

- **Target.** Group the complementary-pair probabilities by lighter weight and derive the binomial multiplicity. Sum the grouped probabilities to one.
- **Dependencies.** M03–M07.
- **Connection.** Weight alone is sufficient for the controller under a common angle on all sites. [Model](../science/model.md)

### M14. Which syndromes dominate the mean and variance?

- **Target.** Expand the conditional angle and its probability for each weight at small angle. Identify the common order of the mean contributions and the weight that dominates the second moment.
- **Dependencies.** M05, M13.
- **Connection.** A small mean pushes the controller in a preferred direction, while rare larger increments limit the best possible error. [Model](../science/model.md) · [Control](../science/control.md)

### M15. Why does alternating open-loop control still accumulate error?

- **Target.** Compute the characteristic factor over two rounds with opposite signs. Show how the phase of the mean can cancel while the modulus still contracts.
- **Dependencies.** M11, M14.
- **Connection.** This calculation makes a schedule with balanced signs a meaningful comparator. [Bounds](../science/bounds.md)

### M16. How strong is the open-loop converse?

- **Target.** Condition on the seed of an arbitrary predetermined sign schedule. Bound the terminal fourth harmonic and translate it to the Bell score optimized over final Pauli corrections.
- **Dependencies.** M09, M11, M15.
- **Connection.** Final access to the entire syndrome record does not undo loss accumulated under the open-loop constraint. [Bounds](../science/bounds.md)

### M17. What would a controller do with the true angle?

- **Target.** Track the signed cumulative angle and choose a sign opposite to its current orientation. Identify the drift of the next step conditional on the earlier records.
- **Dependencies.** M08, M10, M14.
- **Connection.** This rule motivates the estimated-angle controller. [Control](../science/control.md)

### M18. Why does the exponential Lyapunov function contract?

- **Target.** Expand the conditional exponential factor at a small fixed coefficient and compare its linear decrease with the quadratic error term.
- **Dependencies.** M14, M17.
- **Connection.** Outside a region whose width is comparable to the physical rotation, inward feedback controls the tail of the accumulated logical angle. [Control](../science/control.md)

### M19. What does a uniform error bound say about storage time?

- **Target.** Turn the one-step drift inequality into a bound on the expected exponential and then on the Bell score at each deterministic horizon.
- **Dependencies.** M09, M18.
- **Connection.** The analysis allows every fixed horizon. It still permits rare trajectories that leave the typical range during a long run. [Control](../science/control.md)

### M20. How can the syndrome record estimate an unknown angle?

- **Target.** Invert the nontrivial-syndrome frequency on a fixed small interval. Explain why the branch probability depends on magnitude and why no estimate of the static sign is needed.
- **Dependencies.** M07, M10, M13.
- **Connection.** The memory supplies the calibration data used to compute its own corrections. [Control](../science/control.md)

### M21. Why are counts enough to reconstruct the past phase?

- **Target.** Write the estimated phase as the sum of estimated angles weighted by signed counts per syndrome weight. Describe what updates when a new observation arrives.
- **Dependencies.** M13, M17, M20.
- **Connection.** Updating the estimate changes the inferred value of old increments without requiring a stored list of old outcomes. [Control](../science/control.md)

### M22. How can the controller remain stable while its angle estimate changes?

- **Target.** Center each signed count by its conditional mean. Separate the predictable phase term from the centered count errors and use their concentration on the appropriate small-angle scales.
- **Dependencies.** M14, M18, M20, M21.
- **Connection.** The uncertain magnitude contributes a bounded error region where the inferred sign can differ from the true phase sign. [Control](../science/control.md)

### M23. Which bound governs short storage?

- **Target.** Use the first and second absolute moments of the increments to bound squared accumulated angle before the rare largest syndromes are expected to recur.
- **Dependencies.** M09, M14, M19, M22.
- **Connection.** This short-time bound and the uniform bound fit together for the same controller. [Control](../science/control.md) · [Bounds](../science/bounds.md)

### M24. Why can no causal Pauli controller avoid every large increment?

- **Target.** Couple a late segment with zero largest-weight outcomes to a matching segment with one injected largest-weight outcome. Compare the phases modulo the final Pauli rotation.
- **Dependencies.** M09, M10, M14, M23.
- **Connection.** The controller picks the injection-round sign before it learns which of the paired trajectories occurred. [Bounds](../science/bounds.md)

### M25. How should the two storage laws be compared?

- **Target.** Identify the duration when feedback first reaches its small-angle ceiling and the later duration at which the open-loop score becomes order one. State the common physical operations and the distinct access to earlier syndromes.
- **Dependencies.** M16, M19, M23, M24.
- **Connection.** The gap reflects how the record is used at the round boundaries. [Science guide](../science/README.md) · [Bounds](../science/bounds.md)

### M26. What happens when a record is erased after correction?

- **Target.** Average the conditional logical phases for a flagged missing record and find the resulting magnitude and phase of the coherence factor.
- **Dependencies.** M06, M11, M14.
- **Connection.** Coherence magnitude lost at that step cannot be recovered by later sign choices. [Imperfect records and fluctuating signs](../science/noisy-records.md)

### M27. How do missing records change the optimal error law?

- **Target.** Combine the observed-phase feedback bound with the cumulative loss of unobserved coherence. Check the cases of perfect receipt and fixed positive loss.
- **Dependencies.** M19, M23, M24, M26.
- **Connection.** A missing record delivered to the controller after ideal correction is a different fault from a bad syndrome used by the physical decoder. [Imperfect records and fluctuating signs](../science/noisy-records.md)

### M28. Why do fresh independent hidden signs defeat feedback?

- **Target.** Condition on the full syndrome record, average over the unseen signs, and show that the controller’s choices disappear from the resulting cosine factors.
- **Dependencies.** M10, M11, M16, M26.
- **Connection.** A global sign simply reflects the phase trajectory. Independent hidden signs erase the direction needed for feedback at each step. [Imperfect records and fluctuating signs](../science/noisy-records.md)

### M29. How does finite sign correlation interpolate between those cases?

- **Target.** Partition the memory history at the boundaries where the hidden sign is refreshed. Analyze the accumulated phase as independent signed block displacements and explain why the duration of each block matters in the converse.
- **Dependencies.** M19, M24, M28.
- **Connection.** The relevant comparison is between the sign refresh time and the time needed for feedback to reach its small-angle ceiling. [Imperfect records and fluctuating signs](../science/noisy-records.md)

### M30. What changes when only two checks are measured?

- **Target.** Enumerate the five-qubit patterns under partial parity monitoring. Compare returning one gauge bit with discarding its value, and determine when a gauge measurement can certify the hidden sign.
- **Dependencies.** M07, M10, M16, M24–M29.
- **Connection.** Factor the two hidden-sign branch maps by their cross Gram, and explain why a gauge bit can identify the sign while the full record supplies no sign program. [Partial-check feedback](../science/partial-check-feedback.md) · [Watrous bridge](WATROUS_BRIDGE.md)


**Apply the final milestone.** Compare a delayed report that eventually arrives with a missing report that never does. [Check the argument](../science/report-delay.md).
