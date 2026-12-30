# How late can reports arrive?

With known angle magnitude u, a delay of order u^(1−d) still permits the long-time u² error floor. Longer delays expose the memory to a terminal interval of uncorrected fluctuations.

Keep the [odd repetition block](model.md) with fixed d ≥ 3 and small static rotation of known magnitude u > 0 but unknown sign. All syndromes are measured and baseline recovery is immediate. When selecting sign sₜ₊₁ only reports through max{0,t−L} are available, with integer L ≥ 0. No side channel carries the missing weights. Even allowing all reports for a terminal Pauli, the optimal expected entanglement infidelity at a deterministic horizon T has order

    min{1, T u^(d+1), u² + L u^(d+1)}.

The constants depend only on d. This controller uses the supplied magnitude. The [immediate adaptive policy](control.md) handles an unknown magnitude in its own model.

## Predict the missing increments

In the positive-angle convention write Aⱼ for the iid increment, with mean μ comparable to u^d, variance comparable to u^(d+1), and magnitude at most u. Maintain Yₜ equal to the signed sum of reported increments plus μ times the signed count of the outstanding ones. Set Y₀ = 0 and choose the next sign opposite Yₜ, taking plus at zero. Then

    Yₜ₊₁ − Yₜ = μ sₜ₊₁ + sⱼ(Aⱼ−μ),     j = t+1−L,

omitting the second term for j ≤ 0. The sign multiplier is already known before Aⱼ is revealed, also when L = 0. Conditional on the available history the innovation has mean zero since older choices cannot depend on Aⱼ. This uses hidden-sign symmetry and the independence of syndrome weights from all choices. A queue of at most L signs suffices in addition to the accumulated estimate.

For a small constant λ let V(y) = cosh(λy/u). Taylor expansion at y = Yₜ gives a first-order contribution −(λμ/u) |sinh(λy/u)|. The expected remainder is at most C λ² u^(d−1) V(y) since the step is bounded by 3u and its conditional second moment is O(u^(d+1)). Use |sinh z| ≥ cosh z − 1. Choosing λ small gives

    E[V(Yₜ₊₁) | history] ≤ (1−c u^(d−1)) V(Yₜ) + C′ u^(d−1).

Iteration bounds E Yₜ² by O(u²). All outstanding signs at T are measurable using the reported prefix and independent random seed. Their centered unseen increments thus contribute at most L Var A in mean square. Reflection of the total angle for the other physical sign leaves the loss unchanged. Using sin²x ≤ x² and, when preferable, the independent fair signs of the [open-loop bound](bounds.md) proves the upper estimate.

## Why later corrections cannot suffice

The [immediate feedback converse](bounds.md) gives the minimum of u² and T u^(d+1) up to constants. On the last m = min(L,T) rounds condition on the entire earlier record and seed. All signs in that interval are fixed. The conditional modulus of the fourth angular characteristic function is |E exp(4iA)|^m, unaffected by the earlier phase. The terminal Pauli bound therefore costs at least order min{1,m u^(d+1)}. The larger of these two bounds controls at least half the asserted order. This includes zero delay and a horizon entirely inside the delay window.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_report_delay.py)

Run `python3 -B verification/check_report_delay.py` from the root.
