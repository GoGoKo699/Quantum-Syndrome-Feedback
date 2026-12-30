# Science guide

A syndrome measurement resolves a discrete error sector even when the noise in that sector remains coherent. In an odd repetition code with aligned coherent bit rotations, every corrected sector carries a unitary about the same logical axis. The stochastic part is the syndrome sequence. This is what makes classical phase tracking possible while the logical qubit, including its correlations to a reference, is preserved.

## Proof map

1. [Physical model and exact instrument](model.md) derives the complementary-error Kraus operators, the state-independent syndrome law, and the reduction of every allowed Pauli frame to a sign.
2. [Feedback algorithm and proof](control.md) constructs the estimator from nontrivial syndrome counts. Signed count innovations control the error in its phase estimate. Exponential drift then bounds the true phase uniformly in time.
3. [Matching bounds](bounds.md) shows that an open-loop schedule loses contrast at the single-round variance rate, even if it can use the full record for a final Pauli. A coupling with one rare syndrome proves the feedback lower bound.
4. [Imperfect records and sign refresh](noisy-records.md) explains two ways to restore accumulation. Erased records conceal some individual phase increments. Hidden sign refresh makes different stretches of the physical phase add with independent signs.

5. [Partial-check feedback](partial-check-feedback.md) compares the adjacent and disjoint two-check layouts with the full five-qubit record. It computes the lost coherence and drift, gives a one-bit rotated receiver, and uses sign discrimination in the residual gauge to obtain an all-horizon optimum with joint recovery.

## Which resources matter

Both controller classes use the same repetition block, indivisible exposure, ideal checks, minimal-weight corrections and physical boundary Paulis. For the feedback construction, a change of orientation requires one physical $`Z`$ pulse on a chosen data qubit, with the final frame accounted for. The decision depends on the classical syndrome histories. The controller retains signed counts by weight and the total number of nontrivial syndromes. This uses $`O(d\log(T+1))`$ classical bits through round $`T`$. The target is the identity channel on an arbitrary encoded qubit. No outcome is discarded.

All exponents hold at fixed odd repetition length with sufficiently small rotation magnitude. The model permits fixed noise of either sign and does not require a calibrated magnitude. It isolates ideal error correction and boundary control. The flagged-erasure extension isolates a classical observation fault after ideal correction. The sign-refresh extension changes the noise itself, leaving the record intact. Ordinary syndrome-bit errors that also cause incorrect physical recovery require a different analysis.

## Source and computation

The [related-work account](../references/RELATED_WORK.md) identifies the prior one-round instrument, open-loop noise methods, and the contribution of causal boundary control. The [finite checks](../verification/README.md) compare the exact reduction with small physical codes and exercise the performance formulas. The [Watrous bridge](../learning/WATROUS_BRIDGE.md) covers channels, instruments, and discrimination. The [Preskill worked example](../learning/PRESKILL_BRIDGE.md) develops the repetition-code interface.


**[How late can reports arrive?](../science/report-delay.md)** — With known angle magnitude u, a delay of order u^(1−d) still permits the long-time u² error floor. Longer delays expose the memory to a terminal interval of uncorrected fluctuations.
