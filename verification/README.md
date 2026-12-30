# Reproduce the finite checks

Run from the repository root with Python 3.10 or newer. The full-record verifier uses only the standard library. Install `mpmath` for the partial-check verifier with `python -m pip install mpmath`.

```sh
python verification/check.py
python verification/check.py --extended
python verification/check_partial_feedback.py
```

The first command gives a quick, seeded run. The second uses two smaller angles and more rounds for the three-site simulation. Both commands run the same finite checks before simulating. The third runs the deterministic [five-qubit partial-readout checks](check_partial_feedback.py) for the joint result.

- Build the two logical Kraus columns from the physical tensor product, adjacent parity checks, and minimum-weight recovery. Check all syndrome branches at distances 3, 5, and 7 with signed angles and several physical Pauli frames, including at zero angle.
- Enumerate short open-loop paths and compare the fourth characteristic moment and the best terminal Pauli score with the predicted formula and bound. Solve the finite causal decision tree with dynamic programming and enumerate the trajectories of the unknown-magnitude policy.
- Sum over every hidden syndrome consistent with a short erased record. Check the conditional complex coherence, the coherence-magnitude loss averaged over every trial, and the terminal Pauli lower bound.
- Enumerate all hidden Markov sign paths and, separately, all refresh partitions for a short controlled record. Compare their conditional coherences at zero, intermediate, and full refresh rates. Also check the single fixed-sign and independently redrawn endpoints directly.
- Simulate the three-site feedback policy from raw syndrome weights and report mean infidelity and its Monte Carlo standard error at a short and a long horizon. The balanced open-loop comparison is analytic and does not use terminal Pauli correction. The separate path enumeration checks the stronger open-loop baseline with terminal Pauli correction.

The finite sums use floating-point arithmetic with absolute tolerances. The simulations illustrate the theory. The bounds for arbitrary horizons follow from the proofs in [science guide](../science/README.md).


Run [the how late can reports arrive? check](../verification/check_report_delay.py) with `python3 -B verification/check_report_delay.py` from the root. The example tests the formulas in [the derivation](../science/report-delay.md).
