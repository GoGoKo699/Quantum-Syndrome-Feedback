# Optimality of the memory error bounds

[Project home](../README.md) · [Memory model](model.md) · [Feedback construction](control.md)

Let $`u=|\theta|`$ be positive and sufficiently small at fixed odd $`d\ge3`$. An open-loop schedule may depend on arbitrary independent randomness but has no access to the syndrome until the end. It may still perform a syndrome-dependent terminal Pauli. A causal policy may use every prior syndrome to choose the next sign. For the lower bounds we may also reveal $`u`$ and the intended horizon to the controller.

## Open-loop schedules

For a single increment $`A`$ let $`z_4=\mathbb E e^{4iA}`$. Condition on the seed specifying any sign schedule. For $`s_j=+1`$ a factor of $`\mathbb E e^{4iX_T}`$ is $`z_4`$, and for $`s_j=-1`$ it is $`\overline{z_4}`$. The conditional modulus is therefore $`|z_4|^T`$ for every schedule, and the same number bounds the unconditional modulus. For independent $`A,A'`$, we have $`1-|z_4|^2=\mathbb E[1-\cos(4(A-A'))]`$. Since $`|A-A'|\le2u`$, this is comparable to $`\mathbb E(A-A')^2=2\mathrm{Var}(A)`$, so $`1-|z_4|\asymp_d u^{d+1}`$.

Even after the best terminal Pauli, the branch risk is

```math
r(X_T)=\min(\sin^2X_T,\cos^2X_T)
\ge \tfrac14\sin^2(2X_T)=\tfrac18(1-\cos(4X_T)).
```

The expected risk is thus at least $`(1-|z_4|^T)/8`$, which is $`\Omega_d(\min\{1,Tu^{d+1}\})`$. For the matching upper bound use independent fair signs. Then $`\mathbb E X_T^2=T\mathbb E A^2`$, and $`\sin^2 X_T\le\min(1,X_T^2)`$.

## Causal feedback

Fix $`T\ge1`$ and set $`h=\min\{T,\lfloor b_d u^{-(d-1)}\rfloor\}`$ with a small constant $`b_d>0`$. Reduce the fixed upper cutoff on $`u`$ if needed so the floor is at least one. A top-weight syndrome has weight $`m`$, probability $`p=p_m(u)\asymp_d u^{d-1}`$, and increment $`u`$. Over the last $`h`$ rounds consider the events $`E_0`$ of no top syndrome and $`E_1`$ of exactly one. Their probabilities are

```math
 P_0=(1-p)^h\asymp_d 1,\qquad
 P_1=hp(1-p)^{h-1}\asymp_d hu^{d-1}.
```

Construct a coupling of the two conditional experiments. Sample the same prehistory and policy seed in both, since the future weight event is independent of these. Draw all $`h`$ syndrome values under the law conditioned to have lighter weight, and draw an independent uniform position $`J\in\{1,\dots,h\}`$. Use the lighter draws for $`E_0`$. For $`E_1`$ replace only the draw at $`J`$ by an independent syndrome from the top-weight class. This construction shares the full syndrome identities, not only the weights, outside the replacement. It therefore applies even if the policy uses identities, ancillary classical random choices, or the entire prehistory.

At $`J`$ the controller has the same history and must use the same sign. Its unwrapped angular displacement between the coupled experiments has leading term $`\pm u`$. Thereafter the two continuations can take different signs. The total difference from the leading term is bounded by twice the sum of the absolute angles of all the lighter draws. That sum has expectation $`O_d(hu^d)\le C_db_du`$. Choose $`b_d`$ small enough that with probability at least $`1/2`$ the error term is at most $`u/2`$, by Markov's inequality. The terminal phases then differ in magnitude by a number between $`u/2`$ and $`3u/2`$. For small enough $`u`$ their distance on the circle of period $`\pi/2`$ is also at least $`u/2`$.

Let $`d_0(x)`$ denote the circular distance from $`x`$ to zero modulo $`\pi/2`$. Since $`r(x)=\sin^2 d_0(x)\ge(2d_0(x)/\pi)^2`$, the triangle inequality shows that the two risks sum to at least a constant times $`u^2`$ on this event. Taking the coupled expectation proves $`\mathbb E[r(X_T)\mid E_0]+\mathbb E[r(X_T)\mid E_1]=\Omega_d(u^2)`$. Multiplying by $`\min(P_0,P_1)`$ bounds the true all-trial risk from below:

```math
 \mathbb E r(X_T)\ge c_d u^2 h u^{d-1}
 \ge c'_d\min\{Tu^{d+1},u^2\}.
```

This lower bound matches the controller. It allows the best possible final Pauli on every trial, even if that Pauli is chosen using the true angle.
