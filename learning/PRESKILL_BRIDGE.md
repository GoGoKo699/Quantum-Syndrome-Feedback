# From Preskill’s error-correction notes to syndrome feedback

For repetition-code background, start with John Preskill, *Quantum Computation*, Chapter 7, “Quantum Error Correction,” in the [author-hosted Caltech lecture notes](https://www.preskill.caltech.edu/ph229/notes/chap7.pdf). The [course page](https://www.preskill.caltech.edu/ph229/) gives the chapter's place in the sequence. Use the following sections alongside the [milestones](MILESTONES.md).

| Read in Chapter 7 | Use it here |
| --- | --- |
| [§7.1, equation (7.2)](https://www.preskill.caltech.edu/ph229/notes/chap7.pdf#page=3) | Follow the adjacent Z checks in one three-qubit block of Shor’s construction. Use those same checks on a repetition block. |
| [§7.2, equations (7.10)–(7.11)](https://www.preskill.caltech.edu/ph229/notes/chap7.pdf#page=6) | Read the Pauli expansion as a sum of amplitudes. Ask which terms can still interfere after a syndrome is recorded. |
| [§7.9.1, general formulation](https://www.preskill.caltech.edu/ph229/notes/chap7.pdf#page=34) and [§7.9.2, equation (7.135)](https://www.preskill.caltech.edu/ph229/notes/chap7.pdf#page=40) | Describe measured parity bits through stabilizer commutation. Find two different error words with the same commutation pattern. |

## Translate the notation

Preskill’s $`n`$ counts the physical sites. Here $`d`$ is the odd repetition length, used also as the distance against bit flips. A single physical Z acts as logical Z, so the full Pauli distance of this repetition code is one. Preskill’s Pauli strings are restricted to bit-flip words in the drift expansion here. The encoded logical X is the product of X over all sites. Our correction is the lighter of the two bit-flip words in a syndrome sector, and $`w`$ denotes its weight.

The syndrome measurement projects onto an eigenspace of the measured checks. Two complementary words have the same syndrome because their parities agree. Their product is logical X. After Pauli correction, the first word contributes an identity amplitude and the second contributes a logical X amplitude. The measurement and correction therefore leave a coherent logical rotation on each branch.

## Work one complete three-qubit round

Take a positive angle $`u`$ with physical drift $`\exp(iuX)`$ per site. Write $`c=\cos u`$ and $`s=\sin u`$. The nontrivial syndrome of $`X_1`$ also accepts $`X_2X_3`$. The coherent amplitudes of those words are $`isc^2`$ and $`-s^2c`$. Correct with $`X_1`$ to identify the remaining action on the logical qubit.

```math
K_{X_1}=isc^2 I-s^2cX_L=isc\,(cI+isX_L).
```

Thus this specific outcome has probability $`s^2c^2`$, independently of the stored state. Its normalized action is a logical rotation by $`u`$ up to a global phase. The same angle applies to the other two nontrivial outcomes, and their probabilities sum to $`3s^2c^2`$.

For the trivial syndrome the pair consists of no flips and all three flips. The corrected amplitudes are $`c^3`$ and $`-is^3`$, giving

```math
K_0=c^3 I-is^3X_L,\qquad{}
a_0(u)=-\arctan(\tan^3u).
```

At small $`u`$, the trivial outcome gives an angle of order $`-u^3`$. A nontrivial outcome gives a positive angle $`u`$ with total probability of order $`3u^2`$. The mean angle is therefore of order $`2u^3`$, with a second moment of order $`3u^4`$. [Exact model and moment orders](../science/model.md)

## From diagnosis to control

Use the positive sign in round one. Upon seeing a nontrivial syndrome, the controller assigns a positive accumulated phase. It then reverses the sign of the next drift in the tracked frame by applying a boundary logical Z. With the same nontrivial syndrome again, the two rotations cancel. A second-round trivial syndrome instead produces a small increment pointing outward. The rule works by inward drift on average over the available next outcomes. [Feedback proof](../science/control.md)

To see the comparison without simulating a long run, let $`A`$ denote the one-round conditional angle and $`z=\mathbb{E}\exp(2iA)`$. A predetermined schedule of one positive and one negative round has coherence factor $`|z|^2`$ by independence. Its Bell-state infidelity is $`(1-|z|^2)/2`$. The loss in modulus remains even though the schedule cancels the average signed angular increment. [Open-loop converse](../science/bounds.md)

Before continuing, try three variations.

1. Determine what changes when $`u`$ has a single unknown sign for the whole run. Compare the corrected branches by conjugating the angles.
2. Compute the coherence factor when one syndrome record is unavailable to the controller after the decoder has applied its correction. Identify which part of the factor a later sign choice can affect.
3. Replace the three-qubit block by five qubits. Derive the three conditional angles and identify which contributes most to the second moment at small angle.

Use the [model](../science/model.md), [imperfect records analysis](../science/noisy-records.md) and [milestones](MILESTONES.md) to check the resulting reasoning.
