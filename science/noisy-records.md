# Erased records and hidden sign changes

[Project home](../README.md) · [Memory model](model.md) · [Feedback construction](control.md) · [Optimality bounds](bounds.md)

Fix odd repetition length $`d=2m+1\ge 3`$, small angle magnitude $`u=|\theta|`$, and ideal syndrome extraction and minimum-weight Pauli recovery. Write $`W_t`$ for the independent syndrome weights, $`A_t=a_{W_t}(u)`$ for their logical angles, and $`s_t\in\{-1,1\}`$ for the controller's predictable sign. The [fixed-angle model](model.md#small-angle-moments) gives

```math
|A_t|\le u,\qquad \mu=\mathbb E A_t\asymp_d u^d>0,\qquad
\mathbb E|A_t|=O_d(u^d),\qquad \mathrm{Var}(A_t)\asymp_d u^{d+1}.
```

The following two results concern separate observation models. In both, the error is all-trial logical entanglement infidelity and the final Pauli may depend on the controller's observations. At $`u=0`$, both models have zero error.

## Flagged erasure of controller records

The physical recovery uses the full syndrome. Independently each round, a flag replaces the controller's copy of that syndrome with probability $`\zeta`$. The controller receives the flag after choosing that round's sign. The missing data are unavailable to the terminal Pauli decision. Write $`r=1-\zeta`$ for the receipt probability. For a fixed physical angle of magnitude $`u`$, the optimal error at round $`T`$ is

```math
\Theta_d\!\left(\min\!\left(1,
\zeta T u^{d+1}+\min(Tu^{d+1},u^2)\right)\right).
```

**(1)**

For known magnitude, the constants are uniform in $`\zeta\in[0,1]`$. A single anytime controller with unknown magnitude attains the same order uniformly for $`r\ge r_*>0`$, with constants depending on $`d,r_*`$. The controller need only have a fixed sufficiently small upper bound on $`u`$. It does not need the actual receipt rate or the physical sign of $`\theta`$.

### The conditional channel and lower bounds

Let $`z_2=\mathbb E e^{2iA_t}`$ and $`a_{\rm e}(u)=\tfrac12\arg z_2`$, using the branch near zero. For a terminal delivered record, let $`M`$ be its erasure count. Conditional on the record and the policy seed, the missing weights remain independent with their original law. All observed signs are then fixed. In the logical $`X_L`$ eigenbasis the conditional coherence multiplier is

```math
|z_2|^M e^{2i\Phi_T},\qquad
\Phi_T=\sum_{t\le T}s_tb_t(u),\qquad
b_t(u)=\begin{cases}a_{W_t}(u)&\text{if received},\\a_{\rm e}(u)&\text{if erased}.\end{cases}
```

**(2)**

For negative physical angle, the multiplier is conjugated. The branch risk with the identity terminal Pauli is $`(1-|z_2|^M)/2+|z_2|^M\sin^2\Phi_T`$. A terminal $`X_L`$ replaces the sine square with a cosine square, while either other nonidentity Pauli has no overlap with the span of $`I,X_L`$. Hence every policy incurs at least

```math
\frac12 \mathbb E[1-|z_2|^M]=\frac12[1-(1-\zeta+\zeta|z_2|)^T]
=\Theta_d(\min\{1,\zeta Tu^{d+1}\}).
```

For two independent angles, $`1-|z_2|^2=\mathbb E[1-\cos(2(A-A'))]\asymp\mathrm{Var}(A)`$, so $`1-|z_2|\asymp_d u^{d+1}`$. A full-record controller can simulate the flags and run any erased-record policy, so the [fixed-angle adaptive converse](bounds.md#causal-feedback) supplies the separate lower bound $`\Omega_d(\min\{Tu^{d+1},u^2\})`$. The maximum of the two lower bounds is within a constant of (1).

### Attaining the bound without calibrating the angle

The erased angle satisfies

```math
a_{\rm e}(v)=\mu(v)+O_d(v^{d+2}),\qquad
|a_{\rm e}'(v)|=O_d(v^{d-1}).
```

**(3)**

Indeed, the imaginary part of $`z_2`$ is $`2\mu+O(\mathbb E|A|^3)`$, and the real part is $`1+O(\mathbb E A^2)`$. The increment laws are analytic near zero, and the leading cubic correction has order $`v^{d+2}`$. Thus the effective increments $`b_t(u)`$ have absolute value at most $`u`$ for small $`u`$, positive mean of order $`u^d`$, absolute first moment $`O_d(u^d)`$, and second moment $`O_d(u^{d+1})`$. These bounds hold uniformly in $`r`$.

For known $`u`$, maintain $`\Phi_t`$ and choose the opposite sign for the next effective increment. The [exponential drift estimate](control.md#uniform-error-bound) gives $`\sup_t\mathbb E\Phi_t^2=O_d(u^2)`$ with these moment bounds. For $`Tu^{d-1}\le1`$, the second moment of the sum of the absolute effective increments is $`O_d(Tu^{d+1})`$, giving the short-time branch.

For unknown $`u`$, estimate it from the fraction of nonzero weights among the received records, using the same clipped inverse of $`q(v)=1-\cos^{2d}v-\sin^{2d}v`$. Use zero if there are no received records. Keep signed counts for each received weight and for the erasure category, evaluate $`\widehat\Phi_t=\sum_{j\le t}s_jb_j(\widehat u_t)`$, and oppose its sign. The count of receipts is binomial with mean $`rt`$. Conditioning on the receipt positions leaves independent weights at those positions. For $`r\ge r_*`$, this gives the relative-error and exponential-tail bounds from full-record calibration with constants depending on $`r_*`$.

To see that the phase estimate also transfers, index the categories by $`i\in\{0,\ldots,m,{\rm e}\}`$, let $`P_i`$ be their probabilities, and write $`R_i(t)=\sum_{j\le t}s_j(\mathbf1_{\{i_j=i\}}-P_i)`$. For $`\widehat u_t/u`$ in a sufficiently small fixed neighborhood of one, set

```math
\alpha=\frac{\sum_i P_i b_i(\widehat u_t)}{\sum_i P_i b_i(u)}.
```

This ratio is bounded above and below by positive constants by the mean estimates and (3). Subtracting $`\alpha\Phi_t`$ from $`\widehat\Phi_t`$ cancels the predictable mean terms. Its absolute value is bounded by

```math
C_d\frac{|\widehat u_t-u|}{u}
\left(\sum_{w=0}^m u^{d-2w}|R_w(t)|+u^d|R_{\rm e}(t)|\right).
```

**(4)**

The received-category probabilities satisfy $`P_w\le p_w(u)`$, and $`P_{\rm e}\le1`$. Bernstein concentration for the signed martingale counts bounds the weighted sum in (4), divided by $`u`$, by $`C_d(\sqrt{tu^{d-1}x}+x)`$ except with probability $`C_de^{-x}`$ for $`x\ge1`$. On the relative-accuracy event the relative-error factor is at most $`C_{d,r_*}\min(1,\sqrt{x/(tu^2)})`$ at the same tail scale. Their product is $`O_{d,r_*}(x)`$, since $`d\ge3`$. Therefore on relatively accurate steps a sign error can occur only inside a radius with exponential tails on scale $`u`$. The inaccurate steps have probability $`O_{d,r_*}(e^{-ctu^2})`$. The same drift argument applies to the effective phase, with its exponential-growth estimate depending only on $`\mathbb E|b_t(u)|=O_d(u^d)`$. This proves $`\sup_t\mathbb E\Phi_t^2=O_{d,r_*}(u^2)`$. The short-time second moment bound still applies. Adding the coherence loss in (2) proves (1).

## Hidden signs with independent refreshes

Now deliver every syndrome and let the physical angle in round $`t`$ be $`B_tu`$. The first sign is fair. At each boundary the sign is copied with probability $`1-\eta`$ and independently refreshed to a fair sign with probability $`\eta`$. The sign and refresh flags are hidden, and the syndrome law is independent of both. Equivalently, this is a stationary symmetric two-state Markov chain with per-boundary flip probability $`\eta/2`$. For $`\eta\in[0,1]`$, the optimal error is

```math
\Theta_d\!\left(\min\{1,\ Tu^{d+1},\ u^2(1+\eta T)\}\right).
```

**(5)**

The constants are uniform in $`\eta`$. The same controller attains the upper bound without learning $`u`$, $`\eta`$, or the horizon. The result counts the effect of hidden changes in the physical sign, with ideal correction and complete delivery of the syndrome.

### Control without tracking the hidden sign

Maintain the virtual fixed-positive phase $`X_t=\sum_{j\le t}s_jA_j`$ through the unknown-angle controller. Condition on the hidden refresh partition of the rounds into consecutive blocks. The block signs are independent and fair, and the actual physical phase is $`Y_T=\sum_b B_b(X_{v_b}-X_{u_b-1})`$ for block endpoints $`[u_b,v_b]`$. The virtual phase is independent of the partition and signs because the syndrome distribution is independent of them. Averaging first over the block signs, then over the delivered record, gives

```math
\mathbb E[Y_T^2\mid\text{partition}]
=\sum_b \mathbb E (X_{v_b}-X_{u_b-1})^2
\le C_d u^2\,\#\{\text{blocks}\}.
```

The expected block count is $`1+\eta(T-1)`$, giving the bound $`O_d(u^2(1+\eta T))`$. To obtain the bound proportional to $`T`$, condition on the partition and use $`(X_{v_b}-X_{u_b-1})^2\le(\sum_{t=u_b}^{v_b}|A_t|)^2`$ on blocks of length $`L_b\le u^{-(d-1)}`$. The second moment of that sum is $`O_d(L_bu^{d+1})`$. On longer blocks the uniform endpoint bound $`O_d(u^2)`$ is at most $`O_d(L_bu^{d+1})`$. Summing over blocks yields the third bound with the same controller. Finally $`\sin^2Y_T\le\min(1,Y_T^2)`$.

### A lower bound per refresh block

Fix a partition and a policy seed. For a given syndrome record, the conditional coherence multiplier is $`\prod_b\cos(2D_b)`$, where $`D_b=\sum_{t=u_b}^{v_b}s_tA_t`$. Giving the partition to the terminal decision can only reduce the error. Even with that information the conditional risk is at least $`(1-\prod_b|\cos(2D_b)|)/2`$.

Let $`h=\lfloor c_d u^{-(d-1)}\rfloor`$, where $`c_d>0`$ is small and the allowed angle bound ensures $`h\ge1`$. For any block of length $`L`$, condition on its preceding history. In the last $`\ell=\min(L,h)`$ rounds, couple a tail with no highest-weight syndromes to a tail with exactly one highest-weight syndrome at a uniformly selected position. Then average over the possibly conditioned earlier part of the block. The actual probabilities of the two tail classes are bounded below by a positive constant and by $`c_d'\ell u^{d-1}`$, respectively. This follows from the independent weight draws and $`p_m(u)\asymp_d u^{d-1}`$.

The two coupled tails share lighter draws and signs before the selected position. The injection changes the angle by $`\pm u`$ there, up to the replaced lighter angle. Changing the later signs alters the difference by at most twice the sum of absolute lighter angles. Its expectation, including the replaced angle, is $`O_d(\ell u^d)\le O_d(c_d u)`$. Therefore with probability at least one half the final phases differ by a magnitude between $`u/2`$ and $`3u/2`$, also their separation modulo $`\pi/2`$ for small $`u`$. The function $`1-|\cos(2x)|`$ is bounded below by a constant times squared distance to $`(\pi/2)\mathbb Z`$. The sum of the two losses on those coupled tails is at least a constant times $`u^2`$. Consequently, uniformly over the preceding history and across policies,

```math
\mathbb E[|\cos(2D_b)|\mid\text{prior history, partition}]
\le 1-c u^{d+1}\min(L,h).
```

**(6)**

Because the factors are nonnegative, backward conditioning over blocks bounds their product by $`\exp[-c u^{d+1}\sum_b\min(L_b,h)]`$ after averaging the syndrome record.

The block analysis also covers any random partition independent of the syndrome draws and policy seed, with independent fair signs conditional on that partition. The optimal error is

```math
\Theta_d\!\left(\mathbb E\min\!\left(1,\ \sum_b\min(L_bu^{d+1},u^2)\right)\right).
```

**(7)**

The converse follows from (6) and $`1-e^{-x}\asymp\min(1,x)`$. For the upper bound, the virtual controller's conditional second moment is at most $`C_d\sum_b\min(L_bu^{d+1},u^2)`$. Its infidelity is at most one for each partition. The policy needs no law for the partition.

### From block length to the lifetime crossover

Every partition has $`\sum_b\min(L_b,h)\ge\min(T,h)`$, giving the fixed-sign contribution $`\Omega_d(\min(Tu^{d+1},u^2))`$. For the additional contribution, take disjoint full windows of $`3h`$ rounds. In each, use the boundaries after relative rounds $`h+1`$ through $`2h`$ as candidates for a refresh. The occupancy indicators are independent with probability $`p=1-(1-\eta)^h\asymp\min(1,\eta h)`$. For each occupied window, take the last $`h`$ rounds before one candidate refresh. These intervals end at block boundaries and stay strictly separated within the window buffers. A block cannot intersect two selected intervals, and its truncated length is at least its contribution to a selected interval. Thus $`\sum_b\min(L_b,h)\ge hN`$, where $`N`$ is the number of occupied windows. Formula (6) implies

```math
\mathbb E\!\left[\prod_b |\cos(2D_b)|\right]
\le [1-p(1-e^{-c u^{d+1}h})]^{\lfloor T/(3h)\rfloor}.
```

When $`T\ge3h`$, this gives $`\Omega_d(\min\{1,T\min(u^{d+1},\eta u^2)\})`$. Combine this with the fixed-sign contribution to obtain (5). For $`T\lt 3h`$, the fixed-sign contribution already proves (5).

### Independent fair signs

At $`\eta=1`$ each block is a singleton. For any policy, the conditional multiplier is exactly $`\prod_{t\le T}\cos(2A_t)`$, independent of the chosen signs. For small $`u`$ it is positive, so the identity terminal Pauli is optimal after every record. The unconditional risk is exactly $`[1-(\mathbb E\cos(2A))^T]/2=\Theta_d(\min\{1,Tu^{d+1}\})`$. At the other endpoint, $`\eta=0`$, the sign is unknown and fixed and (5) recovers the fixed-angle result. The scale separating the two long-time behaviors is $`\eta\asymp_d u^{d-1}`$, the order of the highest-weight syndrome arrival probability.

The fixed and independently resampled endpoints also appear in [Morales-Hashemi, Smith and Cao](../references/RELATED_WORK.md#temporal-sign-information). Their minimax criterion takes the worse of the two models. The bound above describes the best pointwise memory error for each refresh law and is attained by one policy across this whole family.
