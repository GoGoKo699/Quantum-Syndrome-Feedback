"""Enumerate five-site errors and check the repeated-recovery formulas.

Run with Python 3 and mpmath. Use --patterns to print every error word.
"""

import argparse
from collections import Counter, defaultdict
from itertools import product

import mpmath as mp


CHECKS = {
    "adjacent": ((0, 1), (1, 2)),
    "disjoint": ((0, 1), (2, 3)),
    "full": ((0, 1), (1, 2), (2, 3), (3, 4)),
}
PATTERNS = list(product((0, 1), repeat=5))


def syndrome(word, checks):
    return "".join(str(word[i] ^ word[j]) for i, j in checks)


def weight_counts(checks):
    counts = defaultdict(Counter)
    for word in PATTERNS:
        counts[syndrome(word, checks)][sum(word)] += 1
    return dict(sorted(counts.items()))


def sector_vectors(checks, angle):
    c, s = mp.cos(angle), mp.sin(angle)

    def amplitude(weight):
        return c ** (5 - weight) * (-mp.j * s) ** weight

    vectors = defaultdict(lambda: ([], []))
    for word in PATTERNS:
        weight = sum(word)
        if weight % 2 == 0:
            even, odd = vectors[syndrome(word, checks)]
            even.append(amplitude(weight).real)
            odd.append(amplitude(5 - weight).imag)
    return dict(sorted(vectors.items()))


def moments_and_deficit(checks, angle, tilt=False):
    mean, second, deficit = mp.mpf(0), mp.mpf(0), mp.mpf(0)
    for sector, (even, odd) in sector_vectors(checks, angle).items():
        A, B, C = mp.fdot(even, even), mp.fdot(odd, odd), mp.fdot(even, odd)
        p = A + B
        if tilt and sector == "10":
            norm = mp.sqrt(B - 2 * angle * C + angle**2 * A)
            a = (C - angle * A) / norm
            b = (B - angle * C) / norm
            mass = a * a + b * b
            branches = [(mass, -mp.atan(a / b)), (p - mass, mp.atan(angle))]
        else:
            D = mp.sqrt(p * p - 4 * C * C)
            increment = mp.asin(2 * C / p) / 2
            masses = [(p + p * (A - B) / D) / 2, (p - p * (A - B) / D) / 2]
            branches = list(zip(masses, (increment, -increment)))
        mean += mp.fsum(mass * phase for mass, phase in branches)
        second += mp.fsum(mass * phase**2 for mass, phase in branches)
        multiplier = mp.fsum(mass * mp.exp(2 * mp.j * phase) for mass, phase in branches)
        deficit += p - abs(multiplier)
    return mean, second, deficit


def near(value, target, tolerance=mp.mpf("0.00001")):
    assert abs(value - target) < tolerance, (value, target)


def test_recurrence(angle):
    checks = CHECKS["disjoint"]
    rows = []
    for sector, (even, odd) in sector_vectors(checks, angle).items():
        A, B, C = mp.fdot(even, even), mp.fdot(odd, odd), mp.fdot(even, odd)
        p = A + B
        a, b = 2 * C / p, (A - B) / p
        near(b, (-1) ** sector.count("1") * mp.cos(2 * angle), mp.mpf("1e-55"))
        rows.append((p, a, b, even, odd))
    L = mp.fsum(p * a**2 for p, a, *_ in rows)
    c, s = mp.cos(angle), mp.sin(angle)
    near(L, 16 * c**6 * s**6 / (c**4 + s**4) ** 2, mp.mpf("1e-55"))

    for phase in [mp.mpf("0"), angle**3, angle, mp.mpf("0.35"), -mp.mpf("0.73")]:
        lhs = mp.mpf(0)
        for p, a, b, u, v in rows:
            cs, sn = mp.cos(phase), mp.sin(phase)
            up = mp.matrix([cs * g - sn * h for g, h in zip(u, v)])
            vp = mp.matrix([sn * g + cs * h for g, h in zip(u, v)])
            eig, basis = mp.eigsy(up * up.T - vp * vp.T)
            predicted = (a * mp.cos(2 * phase) + b * mp.sin(2 * phase)) ** 2
            for i in range(len(eig)):
                alpha = mp.fdot(basis[:, i], up)
                beta = mp.fdot(basis[:, i], vp)
                mass = alpha**2 + beta**2
                if mass > mp.mpf("1e-50") * p:
                    near((2 * alpha * beta / mass) ** 2, predicted, mp.mpf("1e-45"))
                    lhs += mass * predicted
        rhs = L + (mp.cos(2 * angle) ** 2 - L) * mp.sin(2 * phase) ** 2
        near(lhs, rhs, mp.mpf("1e-45"))

    # Check sign-program Gram factorization on both logical X eigenspaces.
    for p, a, b, _, _ in rows:
        z = b + mp.j * a
        phi = mp.arg(z) / 2
        if phi > mp.pi / 4:
            phi -= mp.pi / 2
        elif phi < -mp.pi / 4:
            phi += mp.pi / 2
        overlap = (1 if b > 0 else -1) * abs(z)
        for lam in (-1, 1):
            near(abs(mp.re(z) + lam * mp.j * mp.im(z) - overlap * mp.exp(2j * lam * phi)),
                 0, mp.mpf("1e-55"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--patterns", action="store_true")
    args = parser.parse_args()
    if args.patterns:
        print("word,weight,adjacent,disjoint,full")
        for word in PATTERNS:
            print("".join(map(str, word)), sum(word),
                  *(syndrome(word, checks) for checks in CHECKS.values()), sep=",")
    counts = {name: weight_counts(checks) for name, checks in CHECKS.items()}
    profiles = {
        "adjacent": [[1, 2, 1, 1, 2, 1]] + [[0, 1, 3, 3, 1, 0]] * 3,
        "disjoint": [[1, 1, 2, 2, 1, 1], [0, 2, 2, 2, 2, 0],
                     [0, 2, 2, 2, 2, 0], [0, 0, 4, 4, 0, 0]],
    }
    for name, expected in profiles.items():
        assert [[by_weight[w] for w in range(6)] for by_weight in counts[name].values()] == expected
    assert Counter(min(by_weight) for by_weight in counts["full"].values()) == {0: 1, 1: 5, 2: 10}

    mp.mp.dps = 100
    angle = mp.mpf("0.00001")
    mean, second, deficit = moments_and_deficit(CHECKS["adjacent"], angle)
    near(mean / angle**5, 8)
    near(second / angle**8, 48)
    near(deficit / angle**10, 1152)
    mean, second, deficit = moments_and_deficit(CHECKS["disjoint"], angle)
    near(mean / angle**7, -mp.mpf(32) / 3)
    near(second / angle**6, 4)
    near(deficit / angle**10, 128)
    mean, second, deficit = moments_and_deficit(CHECKS["disjoint"], angle, tilt=True)
    near(mean / angle**5, 4)
    near(second / angle**6, 6)
    near(deficit / angle**6, 4)
    mean, second, deficit = moments_and_deficit(CHECKS["full"], angle)
    near(mean / angle**5, -6)
    near(second / angle**6, 10)
    near(deficit, 0, mp.mpf("1e-90"))
    for angle in [mp.mpf("0.017"), mp.mpf("0.071"), mp.mpf("0.13")]:
        test_recurrence(angle)
    print("Passed pattern counts, decoder moments, hidden contraction, adaptive recurrence, and sign-program Gram tests.")


if __name__ == "__main__":
    main()
