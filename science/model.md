# The repetition memory and its syndrome record

[Project home](../README.md) · [Feedback construction](control.md) · [Optimality bounds](bounds.md)

Fix an odd repetition length $`d=2m+1\geq 3`$. The code has basis $`|0^d\rangle,|1^d\rangle`$ and stabilizers $`Z_jZ_{j+1}`$ for $`1\le j\lt d`$. Each round applies $`\exp(i\theta X)`$ to every physical qubit, measures all stabilizers ideally, and corrects with the lighter compatible bit-flip word. The signed angle $`\theta`$ is constant during storage. Write $`u=|\theta|`$ and take $`0\le u\le u_0(d)`$ for a fixed sufficiently small bound.

A controller may apply physical Pauli pulses between rounds and access the syndrome that has just been corrected. It chooses the frame of the next round before that round's syndrome becomes available. Each noise block is indivisible. The final operation may be a tracked Pauli chosen with the full record. All prepared trials contribute to logical entanglement infidelity, including trials with a nontrivial syndrome. The physical comparison uses the same noise blocks, stabilizer extraction, recovery, and final correction interface for feedback and open loop.

## The conditional logical rotation

For each syndrome the bit-flip words are complementary. Let $`e`$ be the lighter word, let $`w=|e|\le m`$, and write $`c=\cos\theta`$ and $`s=\sin\theta`$. After applying the recovery $`X_e`$ their two contributions on the code are

```math
 K_e=i^w c^{d-w}s^w I_L+i^{d-w}c^ws^{d-w}X_L.
```

Their ratio, where defined, is $`i(-1)^{m-w}\tan^{d-2w}\theta`$. Therefore $`K_e^\dagger K_e`$ is scalar, so the syndrome probability is independent of the encoded input, including an input entangled with a reference. Its conditional logical action, up to a global phase, is $`\exp(i a_w(\theta)X_L)`$. Summing over the lighter words of weight $`w`$ gives

```math
\begin{aligned}
a_w(v)&=(-1)^{m-w}\arctan\bigl(\tan^{d-2w}v\bigr),\\
p_w(v)&=\binom{d}{w}\bigl[\cos^{2(d-w)}v\sin^{2w}v
+\cos^{2w}v\sin^{2(d-w)}v\bigr].
\end{aligned}
```

For a physical Pauli frame with $`X_j`$ conjugation signs $`\epsilon_j`$, the amplitude of a bit-flip word acquires the corresponding product of signs. The ratio of the signs for complementary words is $`\prod_{j=1}^d\epsilon_j`$, independent of $`e`$. The frame's known syndrome offset and recovery are tracked. In this frame, all Pauli control reduces to choosing a sign $`s_j\in\{-1,+1\}`$ for the logical increment in round $`j`$, up to the tracked terminal Pauli. For example, toggling $`Z_1`$ changes that single sign. One physical $`Z_1`$ pulse suffices each time this frame changes, with an optional boundary pulse to undo it. Updating a classical label alone has no effect on the laboratory noise.

The observed weights $`W_j`$ are independent with law $`p_w(u)`$, regardless of the controller. With positive angle the accumulated phase is $`X_T=\sum_{j=1}^T s_ja_{W_j}(u)`$. With negative angle every branch phase is its reflection. The syndrome record has the same law for both signs, so a policy driven by that record makes the same choices. For both signs, the conditional entanglement infidelity is $`\sin^2X_T`$ in the tracked frame. The best terminal Pauli gives

```math
 r(X_T)=\min\{\sin^2X_T,\cos^2X_T\}.
```

Indeed, $`I_L`$ and $`X_L`$ give these two values. The other logical Paulis have trace zero when composed with the $`X_L`$ rotation and thus give unit infidelity.

## Small-angle moments

For $`A=a_W(u)`$, all constants below depend only on fixed $`d`$. The bound $`|A|\le u`$ follows from the angle formula, with equality at $`w=m`$. Each contribution $`p_w(u)|a_w(u)|`$ is $`O_d(u^d)`$. Expanding the signed contributions and summing gives

```math
\begin{aligned}
\mu=\mathbb E A
&=u^d\sum_{w=0}^m(-1)^{m-w}\binom{d}{w}+O_d(u^{d+2})\\
&=\binom{d-1}{m}u^d+O_d(u^{d+2}),\\
\mathbb E|A|&=O_d(u^d),\qquad
\mathbb E A^2\asymp_d u^{d+1},\qquad
\mathrm{Var}(A)\asymp_d u^{d+1}.
\end{aligned}
```

The second moment is led by $`w=m`$, which has probability $`\binom{d}{m}u^{d-1}+O_d(u^{d+1})`$ and angle $`u`$. All smaller weights have $`|a_w(u)|=O_d(u^3)`$, and their total contribution to the second moment is $`O_d(u^{d+3})`$. The positive drift $`\mu`$ is essential to the feedback controller.

The conditional rotation formula agrees with Iverson and Preskill, Sec. 3, after converting their physical rotation angle to $`2\theta`$. [Coherence in logical quantum channels](https://arxiv.org/abs/1912.04319)
