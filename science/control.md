# Feedback without a supplied angle or stopping time

[Project home](../README.md) · [Memory model](model.md) · [Optimality bounds](bounds.md)

The controller uses the ordinary syndrome measurements from the stored block. Its only supplied numerical parameter is the fixed bound $`u_0(d)`$.

## Controller

After $`t`$ rounds let $`B_t`$ count the nonzero weights and let $`C_w(t)=\sum_{j\le t}s_j\mathbf 1_{W_j=w}`$ be the signed weight counts. For $`t\ge1`$, take $`\widehat u_t=q^{-1}(\min\{B_t/t,q(u_0)\})`$, where

```math
q(v)=1-\cos^{2d}v-\sin^{2d}v.
```

The function is increasing on the chosen interval, with $`q(v)\asymp_d v^2`$ and $`q'(v)\asymp_d v`$ for positive $`v`$. Compute $`\widehat X_t=\sum_{w=0}^m C_w(t)a_w(\widehat u_t)`$. Choose $`s_{t+1}=-1`$ when $`\widehat X_t>0`$ and $`s_{t+1}=+1`$ otherwise. Start with $`s_1=+1`$. The same rule applies at every horizon and for either sign of the physical angle.

There are $`m+1`$ signed counters, an elapsed-round counter, a nonzero-weight counter, and a frame bit. They require $`O(d\log(T+1))`$ bits through round $`T`$. The method uses at most one additional physical Pauli pulse per round boundary and an optional terminal pulse, with no extra syndrome rounds or calibration probes. The theorem concerns a fixed tensor-product physical noise block, an ideal extraction and recovery interface, and expected logical error at each deterministic horizon.

## Tracking error

Take $`u>0`$, and write $`S_t=\sum_{j\le t}s_j`$. The signed count innovations

```math
 R_w(t)=C_w(t)-p_w(u)S_t
       =\sum_{j\le t}s_j(\mathbf1_{W_j=w}-p_w(u))
```

are martingales with increments bounded by one and predictable quadratic variation at most $`tp_w(u)`$. Let $`G_t=\{|\widehat u_t/u-1|\le\eta_d\}`$ for a sufficiently small fixed $`\eta_d>0`$. On $`G_t`$, define
$`\alpha_t=\sum_w p_w(u)a_w(\widehat u_t)/\mu`$, with $`\mu=\mathbb EA`$ from the model. The bound $`|a'_w(v)|\le C_d u^{d-2w-1}`$ on this relative interval gives

```math
\begin{aligned}
|\alpha_t-1|&\le C_d |\widehat u_t-u|/u,\\
\widehat X_t-\alpha_t X_t
  &=\sum_w\bigl[a_w(\widehat u_t)-\alpha_t a_w(u)\bigr]R_w(t),\\
|\widehat X_t-\alpha_t X_t|
  &\le C_d \frac{|\widehat u_t-u|}{u}\sum_w u^{d-2w}|R_w(t)|.
\end{aligned}
```

For the first bound, weight the derivative by $`p_w(u)=O_d(u^{2w})`$ and use $`\mu\asymp_d u^d`$. Choose $`\eta_d`$ small enough that $`\alpha_t`$ stays bounded away from zero. In the identity the predictable terms proportional to $`S_t`$ cancel.

The count $`B_t`$ is binomial with rate $`q(u)`$. Chernoff's bound gives $`\Pr(G_t^c)\le C_d e^{-c_dt u^2}`$. For $`x\ge1`$, Bernstein's bound and the inverse derivative give, on $`G_t`$ and except with probability $`C_d e^{-x}`$,

```math
\frac{|\widehat u_t-u|}{u}
\le C_d\min\left(1,\sqrt{\frac{x}{tu^2}}\right).
```

The martingale Bernstein bound applied separately to each $`R_w`$ gives, except with probability $`C_d e^{-x}`$,

```math
 \frac1u\sum_w u^{d-2w}|R_w(t)|
 \le C_d\bigl(\sqrt{tu^{d-1}x}+x\bigr).
```

The variance term uses $`u^{2(d-2w-1)}p_w(u)=O_d(u^{2d-2w-2})=O_d(u^{d-1})`$. The jump coefficients $`u^{d-2w-1}`$ are at most one. The product of the last two bounds is $`O_d(x)`$ because $`u^{d-1}\le u^2`$. Thus $`D_t=|\widehat X_t-\alpha_tX_t|/\alpha_t`$ on $`G_t`$, and $`D_t=0`$ elsewhere, has an exponential tail uniformly in $`t`$ on scale $`u`$. A wrong sign on $`G_t`$ requires $`|X_t|\le D_t`$.

## Uniform error bound

Set $`L(x)=e^{k|x|/u}`$ for a sufficiently small fixed $`k>0`$. If $`|X_t|\ge u`$ and the sign opposes $`X_t`$, then $`|X_{t+1}|=|X_t|-A`$. Taylor's formula yields

```math
\mathbb E e^{-k A/u}
\le 1-k\mu/u+\tfrac12 k^2 e^k\mathbb E A^2/u^2
\le 1-\delta,\qquad
\delta=\tfrac12 k\mu/u\asymp_d u^{d-1}.
```

For any sign, $`||X_{t+1}|-|X_t||\le |A|`$. The positive difference from the contracting baseline $`(1-\delta)L(X_t)`$ in conditional expectation is at most $`C_d\delta L(X_t)`$, by $`\mathbb E|A|=O_d(u^d)`$. For $`|X_t|\lt u`$, this contributes $`O_d(\delta)`$. A wrong sign on $`G_t`$ also contributes $`O_d(\delta)`$ in expectation, by the uniform exponential tail of $`D_t/u`$.

For the inaccurate estimate event, $`|X_t|\le\sum_{j\le t}|a_{W_j}(u)|`$ and independence give $`\mathbb E L(X_t)^2\le \exp(C_d ktu^{d-1})`$. Cauchy–Schwarz and $`\Pr(G_t^c)\le C_de^{-c_dt u^2}`$ give $`\mathbb E[L(X_t);G_t^c]=O_d(1)`$ by taking $`k`$ small enough. Combining the good and inaccurate events therefore yields

```math
 \mathbb E L(X_{t+1})\le (1-\delta)\mathbb E L(X_t)+C_d\delta.
```

Starting from $`X_0=0`$, this proves $`\sup_t\mathbb E L(X_t)=O_d(1)`$ and hence $`\mathbb E\sin^2X_T\le C_du^2`$ uniformly in $`T`$. At short horizons, any policy satisfies

```math
\mathbb E\sin^2 X_T\le
\mathbb E\left(\sum_{j\le T}|a_{W_j}(u)|\right)^2
\le C_d(Tu^{d+1}+T^2u^{2d}).
```

For $`Tu^{d-1}\le1`$ this is $`O_d(Tu^{d+1})`$. The controller therefore attains $`O_d(\min\{Tu^{d+1},u^2\})`$ without switching algorithms as the horizon changes. At $`u=0`$ all angles vanish and the tracked memory is exact.

Finite precision suffices. Approximating each $`a_w(\widehat u_t)`$ to absolute error at most $`t^{-2}`$ gives phase error at most $`t^{-1}`$. Whenever $`tu^{d-1}\ge1`$ this is at most $`u`$, so it only enlarges the random radius in the drift argument. At earlier times the general short-time bound applies and $`L(X_t)`$ has bounded expectation directly from the sum of absolute increments. Fixed $`d`$ permits the scalar inverse and angle evaluations at the required accuracy with $`O(\log(t+1))`$ bits of precision. For the inverse near zero, an additive $`O_d(t^{-4})`$ error in $`q`$ suffices for an $`O_d(t^{-2})`$ bound on its inverse.
