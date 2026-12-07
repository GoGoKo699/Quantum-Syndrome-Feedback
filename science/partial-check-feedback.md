# Five-qubit syndrome feedback with a fixed hidden sign

Each round encodes the same logical qubit as `|00000⟩, |11111⟩`, applies `exp(−ihuX)` at every site, reads the prescribed parity checks, recovers one logical qubit, and re-encodes. The magnitude u is small and known. The fair sign h remains fixed for the entire trial. All branches count toward Bell entanglement infidelity. Only the logical qubit and classical records cross rounds. The protocols below use no independent probe or protected quantum register. Each revealed gauge outcome costs one bit. The full-record comparator has four ordinary check bits and no gauge bit.

Let T be the number of rounds. Constants in all bounds are independent of T and sufficiently small positive u.

| Recovery interface | Adjacent checks | Disjoint checks | Full record |
|---|---:|---:|---:|
| Canonical gauge result hidden, optimized causal Pauli frames | Θ(min{1, Tu¹⁰ + min{Tu⁸,u⁶}}) | Θ(min{Tu⁶,1}) | Θ(min{Tu⁶,u²}) |
| Canonical gauge bit revealed, optimized causal Pauli frames | Θ(min{Tu⁸,u⁶}) | Θ(min{Tu⁶,1}) | Θ(min{Tu⁶,u²}) |
| Fixed proposed tilt in disjoint sector 10, bit revealed | — | Θ(min{Tu⁶,u²}) | — |
| Adaptive gauge-only measurement and Pauli frames, bit revealed | Θ(min{Tu⁸,u⁶}) | Θ(min{Tu⁶,u⁴}) | Θ(min{Tu⁶,u²}) |
| Joint logical–gauge recovery and a final calibrated logical rotation, bit revealed | min{Tu⁸,u⁶} times exp[−Θ(Tu²)] | min{Tu⁶,u⁴} times exp[−Θ(Tu²)] | Θ(min{Tu⁶,u²}) |

The exponential statements bound the optimum between constant multiples with possibly different positive constants in the exponent. At u=0 the recovery can be exact. The two broader recovery interfaces distinguish an unknown sign from a prohibition on inferring it from the stored block.

The algebra follows the even-complement decoder in [Quantum-Syndrome-Covering-Radius](https://github.com/GoGoKo699/Quantum-Syndrome-Covering-Radius/blob/9b3dc719087ca89076e356434366f36706ec54a7/science/recovery.md) and the physical sign-frame interface in [Quantum-Syndrome-Feedback](https://github.com/GoGoKo699/Quantum-Syndrome-Feedback/blob/cebdf8ee815f500896f62ac10ba0c0a8ab48a80c/science/model.md). The feedback repository uses the opposite rotation sign, so signed drifts reverse under its convention. Iverson and Preskill's [Coherence in logical quantum channels](https://arxiv.org/abs/1912.04319), Sec. 3, gives the full-syndrome coherent-rotation decomposition. Watrous's [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, §§2.2–2.3 and 3.1–3.2, supplies instruments, binary discrimination, and fidelity for both recovery interfaces.

## Error patterns and sector data

For a word e of weight w, its amplitude is c^(5−w)(−ihs)^w with c=cos u, s=sin u. Bits are ordered from site 1 to site 5. The adjacent record is (e₁⊕e₂,e₂⊕e₃), the disjoint record is (e₁⊕e₂,e₃⊕e₄), and the full record lists all adjacent parities.

| Error | Weight | Adjacent | Disjoint | Full |
|---|---:|---|---|---|
| 00000 | 0 | 00 | 00 | 0000 |
| 00001 | 1 | 00 | 00 | 0001 |
| 00010 | 1 | 00 | 01 | 0011 |
| 00011 | 2 | 00 | 01 | 0010 |
| 00100 | 1 | 01 | 01 | 0110 |
| 00101 | 2 | 01 | 01 | 0111 |
| 00110 | 2 | 01 | 00 | 0101 |
| 00111 | 3 | 01 | 00 | 0100 |
| 01000 | 1 | 11 | 10 | 1100 |
| 01001 | 2 | 11 | 10 | 1101 |
| 01010 | 2 | 11 | 11 | 1111 |
| 01011 | 3 | 11 | 11 | 1110 |
| 01100 | 2 | 10 | 11 | 1010 |
| 01101 | 3 | 10 | 11 | 1011 |
| 01110 | 3 | 10 | 10 | 1001 |
| 01111 | 4 | 10 | 10 | 1000 |
| 10000 | 1 | 10 | 10 | 1000 |
| 10001 | 2 | 10 | 10 | 1001 |
| 10010 | 2 | 10 | 11 | 1011 |
| 10011 | 3 | 10 | 11 | 1010 |
| 10100 | 2 | 11 | 11 | 1110 |
| 10101 | 3 | 11 | 11 | 1111 |
| 10110 | 3 | 11 | 10 | 1101 |
| 10111 | 4 | 11 | 10 | 1100 |
| 11000 | 2 | 01 | 00 | 0100 |
| 11001 | 3 | 01 | 00 | 0101 |
| 11010 | 3 | 01 | 01 | 0111 |
| 11011 | 4 | 01 | 01 | 0110 |
| 11100 | 3 | 00 | 01 | 0010 |
| 11101 | 4 | 00 | 01 | 0011 |
| 11110 | 4 | 00 | 00 | 0001 |
| 11111 | 5 | 00 | 00 | 0000 |

Label the gauge by the even member of each complementary pair in sector y. Its logical Kraus-valued vector is U+i h V X, where U=u_y and V=v_y are the real even amplitude and the imaginary part of the odd amplitude. Put A=||U||², B=||V||², C=U·V, and p=A+B. For both two-check layouts C=−4c⁵s⁵ in every sector. The following entries are A and B divided by c¹⁰, with t=tan u.

| Layout | Sector | A/c¹⁰ | B/c¹⁰ |
|---|---|---|---|
| Adjacent | 00 | 1+t⁴+2t⁸ | 2t²+t⁶+t¹⁰ |
| Adjacent | 01, 10, 11 | 3t⁴+t⁸ | t²+3t⁶ |
| Disjoint | 00 | (1+t⁴)² | t²(1+t⁴)² |
| Disjoint | 01, 10 | 2t⁴+2t⁸ | 2t²+2t⁶ |
| Disjoint | 11 | 4t⁴ | 4t⁶ |

The disjoint sector mass is p_y=q_(y₁)q_(y₂), with q₀=c⁴+s⁴ and q₁=2c²s². It obeys b_y=(A−B)/p_y=(−1)^(y₁+y₂) cos(2u). The full decoder pairs each word with its complement, giving 1, 5, and 10 sectors of minimum weights 0, 1, and 2.

## Canonical recovery and the tilted bit

Write a_y=2C/p_y, b_y=(A−B)/p_y. The canonical decoder measures the spectral sign of UUᵀ−VVᵀ and applies X on the negative outcome. Its two logical rotations at positive sign are ±(arcsin a_y)/2. Their masses are p_y[1±b_y/√(1−a_y²)]/2. With the bit hidden, the normalized conditional multiplier in the logical X eigenbasis is

```math
z_{h,y}=\sqrt{1-a_y^2}+\frac{i h a_y b_y}{\sqrt{1-a_y^2}},
\qquad
1-|z_{h,y}|^2
=\frac{a_y^2(1-a_y^2-b_y^2)}{1-a_y^2}.
```

The average modulus deficit is 1152u¹⁰+O(u¹²) for adjacent checks and 128u¹⁰+O(u¹²) for disjoint checks. In the disjoint layout sector 11 contributes zero deficit and has phase −u. The exact sign-frame-independent contraction after T rounds, averaged over the ordinary record, is (Σ_y p_y|z_{+,y}|)^T. Conditioned on that record, the magnitude loss is multiplicative, while its surviving phases can be steered.

With the canonical bit revealed, the adjacent mean phase and second moment are 8u⁵+O(u⁷) and 48u⁸+O(u¹⁰). For disjoint checks, Σ_y C b_y=0 exactly, so the u⁵ drift cancels even with the bit. Its mean is −(32/3)u⁷+O(u⁹) and its second moment is 4u⁶+O(u⁸). The u⁷ term follows by expanding arcsin(a)/√(1−a²)=a+(2/3)a³+O(a⁵), where only sector 11 contributes at order u⁷. For the full minimum-weight record the corresponding quantities are −6u⁵+O(u⁷) and 10u⁶+O(u⁸).

In disjoint sector 10, choose the first real measurement direction m=(V−uU)/||V−uU||. The second direction n is its orthogonal partner in span{U,V}. The zero-probability complement may be included in either outcome. On m apply X and on n apply identity. With N=||V−uU||, the first component pair is ((C−uA)/N,(B−uC)/N). On n the odd component is exactly u times the even component. Hence

| Outcome in sector 10 | Probability, unconditional | Phase at h=+1 |
|---|---:|---:|
| m, then X | 2u²+O(u⁴) | 3u³+O(u⁵) |
| n, then identity | 2u⁴+O(u⁶) | arctan u |

The sector now contributes +8u⁵+O(u⁷) to the overall mean, up from +4u⁵+O(u⁷). The new mean is 4u⁵+O(u⁷), the second moment 6u⁶+O(u⁸), the absolute first moment O(u⁵), and every jump is O(u). Hiding the tilted bit would yield an average coherence deficit 4u⁶+O(u⁸) from this sector alone.

### Fixed-instrument feedback bounds

Let S be the accumulated positive-sign phase and α the next phase with the canonical or tilted sign convention. A real gauge result has a probability independent of h and of the logical input. A physical Pauli frame supplies a predictable sign for α. A single Z_j frame conjugates the physical noise and incurs a known diagonal gauge phase, which the gauge basis compensates. The final optimal sign-blind qubit correction for a fair reflected phase pair has risk r(S)=min(sin²S,cos²S). This follows by maximizing Bell overlap for the Pauli mixture on {I,X}.

When |α|≤M, Eα²=O(M|Eα|), and E|α|=O(|Eα|), choose the sign opposing S in the drift direction. For |S|≥M, the conditional exponential Lyapunov multiplier for exp(k|S|/M) is at most 1−c|Eα|/M at a sufficiently small fixed k. For |S|<M the expected change is O(|Eα|/M), by the absolute first moment. This gives a uniform O(M²) squared phase bound. The short-time upper bound follows from E(Σ|α|)²≤T Eα²+T(T−1)(E|α|)². Here M is O(u³) for adjacent and O(u) for tilted disjoint and full.

For the corresponding lower bounds, couple a terminal window with zero versus one large jump. For adjacent use one nonzero ordinary sector, with probability Θ(u²) and magnitude Θ(u³). For disjoint use one sector 11, with probability Θ(u⁴) and magnitude u. For full use one minimum-weight-two event, with probability Θ(u⁴) and magnitude u. Choose a window of length min(T,⌊b/u²⌋) or min(T,⌊b/u⁴⌋), respectively, at a small fixed b. Share prehistory, position and other draws, so the frame at the replacement agrees. All other absolute angles over the window have expectation small compared with the jump magnitude, because their per-round mean is O(u⁵). The circular phase distance of the two terminal branches is at least a constant times the jump magnitude with probability bounded below. The sum of their optimal terminal risks is bounded below by its square. Weight by the one-jump probability. For hidden adjacent bits, the same argument works under the product law with masses proportional to p_y|z_y|. The effective hidden-bit phases have the same jump and drift orders under this reweighted law. If the product normalization is small, the contraction lower bound already has constant order.

For canonical disjoint recovery with the bit revealed, the fourth harmonic has exact zero drift. Conditioned on y, E sin(4α)=2a_y b_y and E cos(4α)=1−2a_y². Thus E exp(4iα)=1−2L is real, where L=Σ p_y a_y²=Θ(u⁶). Every predictable frame obeys E exp(4iS_T)=(1−2L)^T. The terminal risk is at least (1−cos(4S_T))/8, and independent fair frame signs give the matching upper bound. Hiding the gauge bit restricts the same decoder, while the fair frames attain the same order.

## Adaptive gauge-only optimization

Let S be the accumulated phase after the tracked Pauli correction, and x=sin(2S). Before choosing the gauge basis, absorb the known candidate positive-sign phase into the current vectors:

```math
U'=\cos S\,U-\sin S\,V,\qquad
V'=\sin S\,U+\cos S\,V .
```

The phase is a classical calculation, so the actual qubit always passes through the noise. A predictable sign frame may equivalently change the sign of V. For any real rank-one refinement with components α_m=⟨m,U'⟩, β_m=⟨m,V'⟩ and output mass p_m, Cauchy–Schwarz gives

```math
\sum_m p_m x_m^2
=\sum_m\frac{(2\alpha_m\beta_m)^2}{p_m}
\ \ge\ \frac{(2U'\cdot V')^2}{p_y}.
```

A binary spectral measurement of U'U'ᵀ−V'V'ᵀ attains equality. The two nonzero signal directions obey α₁α₂=β₁β₂, so 2α_mβ_m/p_m is common to both, up to the tracked correction. Apply X on the negative spectral outcome. Arbitrary real effects can be refined for the lower bound. Complex gauge-only effects do not improve the Bell score with the Pauli interface. For an effect E, the logical coherence multiplier depends only on Re E. The logical X populations remain in their respective sectors up to known Pauli permutations, and their total Bell diagonal contribution is fixed. Replacing each effect by its real part in the same feedback tree therefore preserves the score. These real effects can be refined to the rank-one case.

In the disjoint layout the cross term cancels on summing y, since Σ_y p_y a_y b_y=2C Σ_y b_y=0 and b_y²=cos²(2u). Consequently the minimum one-step squared sine, attained for each history, obeys

```math
\begin{aligned}
\mathbb E[x_{t+1}^2\mid x_t]
&=L+(\cos^2(2u)-L)x_t^2,\\
L&=\sum_y p_y a_y^2=\frac{16c^6s^6}{(c^4+s^4)^2}.
\end{aligned}
```

The right-hand side lower bounds every other policy. Its linear coefficient is positive for small u. Starting at x₀=0, the minimum expected squared sine is L[1−(cos²(2u)−L)^T]/[sin²(2u)+L]. Since x²/4≤r(S)≤x²/2, this proves Θ(min{Tu⁶,u⁴}) for the optimized gauge-only interface, including a matching lower bound.

For adjacent checks the same calculation gives L=Θ(u⁸), D=Σ p_y b_y²=1−Θ(u²), and K=Σ p_y a_y b_y=O(u⁵). The cross term in the one-step conditional expectation has magnitude at most 2|K||x|. A sign frame can make it nonpositive for achievability. For the converse bound it by L/2+2K² x²/L. The result is Θ(min{Tu⁸,u⁶}). For the full comparator there is no gauge to measure. The fixed-instrument coupling above gives its matching law with Pauli frames.

## Optimized recovery with a quantum gauge and one extra classical bit

Fix the prescribed two-check instrument in each round. Between rounds the protocol retains one logical qubit and classical data. It may perform arbitrary sign-independent operations on the logical and current gauge registers and classical feedback, and must re-encode the output qubit for the next prescribed noise block. All auxiliary quantum registers are measured or discarded within their round. The upper bound uses one additional gauge bit and Pauli frame pulses. It uses a data-dependent logical rotation at the end. The lower bound even grants additional classical outcomes and arbitrary sign-independent logical operations at the boundaries. For disjoint checks, there are positive constants such that, for all sufficiently small $`u>0`$ and integer $`T\ge1`$, the optimum all-trial Bell infidelity obeys

```math
 c\min(Tu^6,u^4)e^{-C Tu^2}\ \le\ R_T\ \le\ C'\min(Tu^6,u^4)e^{-c' Tu^2}.
```

Here "sign-independent" means the operations are prescribed as a function of the input magnitude and observed data. The protocol receives no external information about the hidden sign $`h`$. A usable sign flag may come from gauging the prescribed noisy block.

### Factoring the prescribed syndrome instrument

Within a sector, normalize the logical-to-logical-and-gauge isometry $`W_{h,y}`$ by the square root of its probability $`p_y`$. From the real gauge vectors, $`W_{-,y}^\dagger W_{+,y}=[(A_y-B_y)I+2iC_y X]/p_y`$, where $`A_y=\|u_y\|^2`$, $`B_y=\|v_y\|^2`$, and $`C_y=\langle u_y,v_y\rangle`$. Its two singular values are both $`\tau_y=\sqrt{(A_y-B_y)^2+4C_y^2}/p_y`$. Define $`\beta_y`$ by writing this cross Gram as a scalar phase times $`\tau_y e^{2 i \beta_y X}`$, choosing $`\beta_y`$ of smallest absolute value. Absorb the scalar phase in a hidden-sign-dependent global phase of the sector isometry, which leaves the physical channel unchanged. Choose pure gauge states $`g_{h,y}`$ with real overlap $`\tau_y`$. For example, take $`g_{h,y}=\cos\eta_y|0\rangle+ih\sin\eta_y|1\rangle`$ with $`\cos(2\eta_y)=\tau_y`$. The pair $`W_{h,y}`$ and the pair of maps

```math
 |\phi\rangle\longmapsto e^{ih \beta_y X}|\phi\rangle\otimes |g_{h,y}\rangle
```

have the same full Gram matrix on their two logical input spaces. The linear map matching them is therefore an isometry on their span and may be implemented by a sign-independent joint recovery. Conversely, the representation can be used as an exact input to any recovery.

For disjoint checks the pattern enumeration gives $`\beta_{11}=\pm u`$, $`\tau_{11}=1`$, $`p_{11}=\Theta(u^4)`$, $`\beta_{00}=O(u^5)`$, and $`\beta_{10},\beta_{01}=O(u^3)`$. Also $`p_{00}=1-O(u^2)`$, $`p_{10},p_{01}=O(u^2)`$, $`\tau_y\ge1-Cu^2`$ in every sector, and $`1-\tau_{00}^2=\Theta(u^2)`$. In particular $`\mathbb E[\beta_y^2]=\Theta(u^6)`$ and $`\mathbb E[|\beta_y|\mid y\ne11]=O(u^5)`$. The ordinary sectors are independent with law $`p_y`$, even after conditioning on the hidden sign and prior records. A physical Pauli frame that conjugates the common noise into its opposite is tracked by changing $`h`$ to $`s_jh`$, where $`s_j\in\{-1,1\}`$ is the known frame sign. The swaps $`g_{h,y}\leftrightarrow g_{-h,y}`$ can be implemented by a common gauge $`Z`$, so adaptive frames may be treated as common controls on a fixed sign program in each sector.

### Upper bound

Choose independent fair frame signs. In sector $`00`$, alternate which laboratory sign is tested from one round to the next. Use the one-bit gauge projective measurement that clicks on the ray orthogonal to the state for the opposite laboratory sign. The choice of ray uses the known frame. Under the tested sign, the click probability in sector $`00`$ is $`1-\tau_{00}^2=\Theta(u^2)`$, and under the opposite sign it is zero. Other sectors can return a fixed zero bit. Thus the first click reveals the laboratory sign exactly. After a click, use the sign at the end to undo the tracked logical angle $`h\sum_j s_j \beta_{y_j}`$. This uses no probe outside the noisy block. The gauge state is a product with the residual logical output, so the bit does not directly measure the encoded input.

On no-click trials return the tracked logical state. Conditional on the ordinary sectors and $`h`$, the click law is independent of the fair frame signs, so the cross terms between different rounds vanish in the expected square of the accumulated angle. For each $`j`$, ignore the no-click requirement at round $`j`$ and use the independent tests in other eligible rounds. This bounds $`\mathbb E[\mathbf 1_{\text{no click}} \beta_{y_j}^2\mid h]`$ by $`C u^6 e^{-cTu^2}`$, uniformly in $`j`$ and $`h`$. The total infidelity is at most $`CTu^6e^{-cTu^2}`$. For $`Tu^2\ge1`$, absorb the factor $`Tu^2`$ into a smaller exponential rate.

### Lower bound

Use the normalized Frobenius norm $`\|M\|_2^2=\operatorname{tr}(M^\dagger M)/2`$ for maps with a logical input, and let $`P_\perp M=M-I\operatorname{tr}(M)/2`$ on square logical operators. For a trace-preserving logical qubit operation the Bell infidelity is the sum of $`\|P_\perp M\|_2^2`$ over its logical Kraus operators. Fix a sequence of ordinary sectors. Refine the earlier quantum instruments into Kraus outcomes and share their indices as additional classical information for the converse. Use a fixed Stinespring basis for this refinement, independent of $`h`$. Write $`A_{h,k}`$ for the single Kraus operator on the logical qubit through a particular prefix history $`k`$, $`p_{h,k}=\|A_{h,k}\|_2^2`$, and $`D_{h,k}=|\det A_{h,k}|`$. The sum of $`p_{h,k}`$ is one for each $`h`$.

Two facts quantify how much sign information the earlier classical record can carry. First, after a prefix branch $`A`$, any trace-preserving repair has Bell fidelity contribution at most $`(p+|\det A|)/2`$, where $`p=\|A\|_2^2`$. In fact the partial transpose norm of the unnormalized pure Choi state is $`p+|\det A|`$, and is nonincreasing under a local trace-preserving channel. The Bell overlap is bounded by one half this norm since the partial transpose of the Bell projector has operator norm $`1/2`$. For an eventual conditional infidelity $`\epsilon_h`$, this gives $`1-\sum_k D_{h,k}\le2\epsilon_h`$. Polar decomposition gives unitaries $`V_{h,k}`$ with $`\sum_k\|A_{h,k}-\sqrt{p_{h,k}}V_{h,k}\|_2^2\le 1-\sum_kD_{h,k}`$. This last inequality follows from
$`2p-\sqrt p(\sigma_1+\sigma_2)\le p-\sigma_1\sigma_2`$ for the two singular values of each branch.

Second, consider a one-round refined instrument at a fixed classical history. Its local Kraus operators $`M_{h,l}`$ obey $`\sum_l M_{-,l}^\dagger M_{+,l}=\tau_y U_-^\dagger U_+`$ up to a scalar phase, since the instrument takes the residual rotation $`U_h`$ and sign program with overlap of modulus $`\tau_y`$. Known common logical controls can be included, or refined into earlier Kraus outcomes. Taking the normalized trace norm yields
```math
 \sum_l\sqrt{d_{-,l}d_{+,l}}\ge \tau_y-\sqrt{\Delta_-}-\sqrt{\Delta_+},\qquad
 d_{h,l}=|\det M_{h,l}|,\quad\Delta_h=1-\sum_l d_{h,l}.
```
Indeed the trace norm first gives the bound $`\tau_y`$ for the same sum with $`d_{h,l}`$ replaced by $`\|M_{h,l}\|_2^2`$. Replacing each square-root vector by the determinant vector costs at most $`\sqrt{\Delta_h}`$ in Euclidean norm. Determinants multiply along each refined history. Thus $`b_t=\sum_k\sqrt{D_{-,k}D_{+,k}}`$ at prefix length $`t`$ satisfies $`b_t\ge \tau_{y_t} b_{t-1}-\sqrt{L_{t,-}}-\sqrt{L_{t,+}}`$, where $`L_{t,h}=\sum_{k\text{ at }t-1}D_{h,k}\Delta_{h,k}`$ is the one-step loss of total determinant mass. Cauchy–Schwarz gives this recursion by summing the local bounds with weights $`\sqrt{D_{-,k}D_{+,k}}`$. On any fixed continuation with sign-conditional final risk $`\epsilon_h`$, total determinant mass lost in the prefix is at most $`2\epsilon_h`$. Consequently the classical overlap $`S=\sum_k\sqrt{p_{-,k}p_{+,k}}`$ at a common prefix of length at most $`T`$ satisfies
```math
 S\ge b_t\ge e^{-C Tu^2}-C\sqrt T(\sqrt{\epsilon_+}+\sqrt{\epsilon_-}).
```

Take $`H=\min(T,\lfloor b u^{-2}\rfloor)`$, with $`b`$ fixed and small. Couple the event $`E_0`$ of no sector $`11`$ in the last $`H`$ rounds to $`E_1`$ of exactly one. Use the same earlier ordinary sectors, draw the $`H`$ quiet sectors iid conditional on $`y\ne11`$, choose a uniform position $`J`$ in the window, and replace only that sector by $`11`$ on $`E_1`$. The preceding classical history has the same instrument on both continuations. With probability at least $`1/2`$ the sum of the quiet angles in the entire window is at most $`\delta u`$, for a chosen small fixed $`\delta`$. This follows from the $`O(Hu^5)`$ bound and Markov's inequality. Fix such a coupled pair of sequences and denote its four sign-conditional Bell infidelities by $`\epsilon_{e,h}`$, for $`e=0,1`$.

Let $`A_{h,k}`$ be the common-prefix Kraus maps immediately before round $`J`$. After $`J`$, represent the remaining recovery, including all its classical outcomes and discarded registers, by post isometries $`B_{e,h,k}`$. Include the program at $`J`$ in the post isometry, and leave out only the rotation $`U_{1,h}=e^{\pm ih u X}`$ on the $`E_1`$ trajectory. Set $`U_{0,h}=I`$ and include the quiet rotation at $`J`$ in $`B_{0,h,k}`$. In the post isometries, replacing all quiet rotations by the identity costs at most their absolute sum in operator norm by telescoping, even with classical feedback. With this replacement the only dependence on $`h`$ comes from the tensor product of post programs, so the cross Gram is a scalar $`Q_e I`$, with $`|Q_e|\ge(1-Cu^2)^H\ge c>0`$. This proves the exact post cross-Gram estimate
$`\|(B_{e,-,k})^\dagger B_{e,+,k}-Q_e I\|_\infty\le 2\delta u`$. It is an estimate on the cross Gram. The true conditional output remains the output of the actual protocol.

For each $`e`$, decompose the full branch isometry $`B_{e,h,k}U_{e,h}A_{h,k}`$ as its part proportional to the logical identity and its traceless part, using the logical Kraus representation in the environment basis. The squared normalized Frobenius norms of the latter sum, over $`k`$, to $`\epsilon_{e,h}`$. The cross Gram between the scalar parts has zero traceless part. Cauchy–Schwarz bounds the sum, over $`k`$, of the norms of the remaining cross terms by $`C(\sqrt{\epsilon_{e,-}}+\sqrt{\epsilon_{e,+}})`$. Each post-overlap error sandwiches between the two prefix maps and has normalized Frobenius norm at most $`C\delta u\sqrt{p_{-,k}p_{+,k}}`$. After dividing by $`Q_e`$, this yields
```math
 \sum_k \|P_\perp[A_{-,k}^\dagger U_{e,-}^\dagger U_{e,+} A_{+,k}]\|_2\le C(\sqrt{\epsilon_{e,-}}+\sqrt{\epsilon_{e,+}}+\delta u S).
```

Set $`G_0(k)=P_\perp(A_{-,k}^\dagger A_{+,k})`$ and $`G_X(k)=P_\perp(A_{-,k}^\dagger X A_{+,k})`$. Apply the polar approximations using the risks on $`E_0`$. For each prefix index the matrices $`V_-^\dagger V_+`$ and $`V_-^\dagger XV_+`$ are orthonormal in the normalized Frobenius inner product, so the sum of their traceless norms is at least one. Summing the weighted polar approximations, with total error bounded by Cauchy–Schwarz, gives
```math
 \sum_k(\|G_0(k)\|_2+\|G_X(k)\|_2)\ge S-C(\sqrt{\epsilon_{0,+}}+\sqrt{\epsilon_{0,-}}).
```
The two matrices on the left of the earlier cross-Gram bound are $`G_0(k)`$ and $`\cos(2u)G_0(k)\pm i\sin(2u)G_X(k)`$. Therefore their norms sum, over both continuations and all $`k`$, to at least a constant times $`u\sum_k(\|G_0(k)\|_2+\|G_X(k)\|_2)`$. Taking $`\delta`$ small enough shows $`uS\le C\sum_{e,h}\sqrt{\epsilon_{e,h}}`$. Combining with the prefix overlap bound using the $`E_0`$ risks gives
```math
 \sum_{e,h}\epsilon_{e,h}\ge \frac{c e^{-C Tu^2}}{T+u^{-2}}.
```
Finally $`\Pr(E_0)`$ is bounded away from zero and $`\Pr(E_1)=\Theta(Hu^4)`$. Weight the coupled conditional risks by the smaller event probability and the fair sign prior. Absorbing the factor $`1+Tu^2`$ in the denominator into the exponential proves the claimed lower bound.

For the full syndrome baseline each branch has a trivial gauge. Each local Kraus operator equals a shared recovery Kraus operator times a sign-dependent unitary. Its determinant magnitude agrees under both signs, and the magnitudes multiply along a refined history. The lower proof then uses $`S\ge1-2\epsilon_{0,h}`$ directly. Use the last $`H=\min(T,\lfloor b u^{-4}\rfloor)`$ rounds and take the rare event to be a weight-two syndrome, whose angle has magnitude $`u`$ and whose probability is $`\Theta(u^4)`$. The quiet-angle expectation is $`O(u^5)`$ per round. This yields the full-record converse $`\Omega(\min(Tu^6,u^2))`$ even for the enlarged boundary control class.

### Adjacent checks

The same proof gives
```math
 c\min(Tu^8,u^6)e^{-C Tu^2}\le R_T^{\mathrm{adj}}
 \le C'\min(Tu^8,u^6)e^{-c'Tu^2}.
```
Indeed, each nonzero ordinary syndrome has one weight-one physical pattern and has probability $`\Theta(u^2)`$. Each has $`|\beta_y|=\Theta(u^3)`$ because $`|C_y|\asymp u^5`$ and $`|A_y-B_y|\asymp u^2`$. The quiet sector $`00`$ has $`|\beta_{00}|=O(u^5)`$, $`1-\tau_{00}^2=\Theta(u^2)`$ because there are two unqueried single-site error patterns, and each sector has $`\tau_y\ge1-Cu^2`$. The same one-bit tests use sector $`00`$ and the upper bound uses $`\mathbb E[\beta_y^2]=\Theta(u^8)`$. In the converse use any nonzero ordinary sector as the rare event class and draw the replacement from its conditional distribution. With $`H=\min(T,\lfloor b u^{-2}\rfloor)`$, the quiet-angle sum is now deterministically $`O(Hu^5)\le\delta u^3`$, and the probability of the exactly-one event is $`\Theta(Hu^2)`$. The cross-Gram argument replaces $`u`$ by the rare phase scale $`u^3`$, giving the conditional lower bound $`c e^{-C Tu^2}/(T+u^{-6})`$. Weighting by the coupled event probabilities and absorbing $`1+Tu^6`$ into the exponential finishes the claim.

### Exponential rate

The exponential base can also be shared by the two bounds. Set $`Q=\mathbb E_y[\tau_y^2]`$. In disjoint checks $`Q=\cos^2(2u)+L=1-4u^2+O(u^4)`$. In adjacent checks $`Q=1-8u^2+O(u^4)`$, from the quiet sector, where $`1-\tau_{00}^2=8u^2+O(u^4)`$.

For an upper bound use the one-bit Helstrom projectors each round with the current sign posterior $`\eta`$. In their spectral basis the off-diagonal products of the two prior-weighted gauge vectors agree. Their likelihood ratios are reciprocal, and their pairwise overlaps add with a common phase. Hence the updated posterior satisfies $`\eta'(1-\eta')=\eta(1-\eta)\tau_y^2`$ in both outcomes. The final maximum-posterior sign has conditional error at most $`\tfrac12\prod_j\tau_{y_j}^2`$. On an incorrect sign decision the residual phase doubles. Independent fair Pauli frames make the cross terms vanish, giving
```math
 R_T\le 2T\,\mathbb E_y[\beta_y^2\tau_y^2]\,Q^{T-1}.
```

For the corresponding lower bound retain the product $`P=\prod_{j<J}\tau_{y_j}`$ in the prefix argument. If $`S_w=\sum_{j<J}\prod_{j<k<J}\tau_{y_k}^2`$, the prefix overlap is at least $`P-C\sqrt{S_w\sum_h\epsilon_{0,h}}`$ by the weighted Cauchy–Schwarz inequality. Under the product measure for the pre-window sectors tilted by $`\tau_y^2/Q`$, the mean pre-window contribution to $`S_w`$ is at most $`1/(1-\mathbb E_{\rm tilted}[\tau_y^2])=O(u^{-2})`$, since sector $`00`$ has probability bounded below and loses $`\Theta(u^2)`$ per round. The suffix portion of the prefix adds at most $`H=O(u^{-2})`$. Markov's inequality therefore keeps at least half of the tilted mass with $`S_w=O(u^{-2})`$, independently of the good quiet-angle event. For a rare phase scale $`\ell`$ equal to $`u`$ for disjoint and $`u^3`$ for adjacent, combining with the suffix inequality gives $`\sum_{e,h}\epsilon_{e,h}\ge c\ell^2 P^2`$ on these pairs because $`\ell^2 S_w`$ is bounded. Averaging restores the factor $`Q^{T-H}`$ from the pre-window and a factor bounded below from the at most $`H`$ remaining overlap terms. This gives a lower bound of $`c\min(Tu^6,u^4)Q^T`$ for disjoint, and $`c\min(Tu^8,u^6)Q^T`$ for adjacent. The base is exact at fixed small $`u`$ in the $`T`$-th-root limit.

## Reproduce the finite checks

Run the accompanying Python verifier with mpmath installed. The optional `--patterns` flag prints the complete 32-word table. The verifier checks the sector counts, the canonical and tilted moments, the hidden-bit deficits, the adaptive real recurrence, and the joint decoder cross Grams. The all-horizon lower bounds are analytical.
