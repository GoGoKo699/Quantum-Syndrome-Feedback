# Quantum Syndrome Feedback

**Can a quantum memory use its syndrome record to keep a coherent error from accumulating?** A repetition memory can steer the accumulated logical phase by choosing the sign of the next round with a physical Pauli pulse. It estimates the unknown rotation magnitude from the syndromes it already measures.

Fix an odd repetition length $`d\geq3`$, a small physical rotation magnitude $`u`$, and $`T`$ storage rounds. The same unknown signed rotation acts at every site and round. After each indivisible noise round the apparatus measures the full syndrome and applies minimum-weight Pauli recovery. All trials contribute to the logical entanglement infidelity.

| Boundary Pauli control | Optimal infidelity |
| --- | --- |
| Causal feedback from earlier syndromes | $`\Theta_d(\min\{T u^{d+1},u^2\})`$ |
| Open-loop sign scheduling | $`\Theta_d(\min\{T u^{d+1},1\})`$ |

One feedback rule attains the first bound at every deterministic horizon, without a calibration probe or a supplied angle. The open-loop converse permits randomized schedules and a syndrome-dependent final Pauli. Both strategies use the same code, syndrome extraction, and boundary controls. The separation comes from when the controller uses the syndrome.

## How the controller works

Each ideal syndrome identifies a pair of complementary physical bit-flip patterns. After recovery, that branch leaves a logical rotation whose angle depends on the lighter pattern's weight. The controller estimates the physical magnitude from the frequency of nontrivial syndromes, reconstructs the signed sum of logical angles from weight counts, and chooses the next boundary Pauli to oppose that sum. A rare syndrome can move the phase by order $`u`$. Feedback stabilizes those fluctuations at order $`u^2`$ infidelity. With open-loop control the fluctuations continue to accumulate.

## When the gain survives

Two variations test what the feedback needs. With **flagged record loss**, the recovery still sees every syndrome, while each record sent to the controller is independently lost with probability $`\zeta`$. An extra diffusive term proportional to $`\zeta T u^{d+1}`$ enters the error law. With **hidden sign refresh**, the magnitude stays fixed and, independently at each boundary, the physical sign is redrawn fairly with probability $`\eta`$. The optimal error order is

```math
\Theta_d\!\left(\min\{1, T u^{d+1}, u^2(1+\eta T)\}\right).
```

A fixed hidden sign admits the feedback plateau. Independently drawn signs recover the open-loop error order. The crossover is at a mean refresh time of order $`u^{-(d-1)}`$. The same argument gives the optimal risk for arbitrary independent refresh partitions with fair block signs. The [proof and observation models](science/noisy-records.md) specify what the decoder and controller receive in each case.

## Read and reproduce

| Question | Start here |
| --- | --- |
| What happens in a single syndrome branch? | [Physical model and exact instrument](science/model.md) |
| How does the controller learn and stabilize the phase? | [Feedback algorithm and proof](science/control.md) |
| Why are the feedback and open-loop orders optimal? | [Matching bounds](science/bounds.md) |
| What happens when records are missing or the hidden sign refreshes? | [Imperfect records and sign refresh](science/noisy-records.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [science guide](science/README.md) connects the proof steps and states the resource assumptions. The [Preskill bridge](learning/PRESKILL_BRIDGE.md) starts from standard quantum error correction and builds to the feedback model. The [30 milestones](learning/MILESTONES.md) give a self-directed study route. For a task-specific route, see the [LLM guide](llms.txt).

Run the [finite checks](verification/README.md) with Python 3 from the repository root.

```sh
python3 verification/check.py
```

The small-angle constants depend on the fixed repetition length. The model charges every storage round and assumes ideal Pauli recovery and boundary pulses. The sign-refresh and record-erasure results have separate noise and observation assumptions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
