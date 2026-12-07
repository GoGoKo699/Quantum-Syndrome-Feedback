# From quantum instruments to partial-check feedback

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. Use the [author-hosted book and errata](https://cs.uwaterloo.ca/~watrous/TQI/) with the [learning milestones](MILESTONES.md). The [Preskill worked example](PRESKILL_BRIDGE.md) introduces the physical repetition code and its full syndrome.

| Read in Watrous | Work through here |
| --- | --- |
| [§2.2, quantum channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) | Write each prescribed check sector as a trace-decreasing operation. Distinguish the logical output, the gauge, and the classical check flag. Use its Stinespring map to compute the cross Gram between the two hidden signs. |
| [§2.3, measurements](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) | Implement the one-bit spectral or tilted real measurement. Compare conditioning on the gauge bit with summing over it. |
| [§3.1, quantum state discrimination](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=1) | Given two pure gauge states, write a two-outcome test that clicks only for one sign. Alternate which sign is tested in successive zero-syndrome rounds. |
| [§3.2, the fidelity function](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=16) | Compute the overlap of the two sign programs and check its product law over independent rounds. Use a Bell input to keep the reference system in the logical recovery score. |

## Follow a five-qubit block

Enumerate the 32 physical bit-flip patterns and place complementary patterns in the same sector. For fixed syndrome, encode the two physical signs as two isometries with the same logical input. Write their cross Gram as a scalar overlap times a logical rotation, then match that Gram to a pair of product maps. In this representation measuring the gauge sign program does not measure the stored qubit. Each round charges the ordinary parity outcomes and at most one extra gauge measurement outcome. [Joint derivation](../science/partial-check-feedback.md)

For a two-state test, project onto the ray orthogonal to the wrong-sign gauge state. The click probability under the other sign is one minus the squared overlap. Return the logical qubit after either outcome. Use this to explain the dependence on storage time when the same hidden sign persists. Check the full-record control, where the gauge states have overlap of modulus one and the same test never clicks. [Verifier](../verification/check_partial_feedback.py)
