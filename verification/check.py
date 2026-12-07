"""Finite checks for syndrome-based control of coherent repetition-code noise."""

import argparse
import cmath
from functools import lru_cache
from itertools import product
import math
import random
from statistics import fmean, stdev


def close(actual, expected, tolerance=4e-13):
    if abs(actual - expected) > tolerance:
        raise AssertionError((actual, expected))


def law(distance, angle):
    midpoint = distance // 2
    sine, cosine = math.sin(angle), math.cos(angle)
    probabilities = tuple(
        math.comb(distance, weight)
        * (cosine ** (2 * (distance - weight)) * sine ** (2 * weight)
           + sine ** (2 * (distance - weight)) * cosine ** (2 * weight))
        for weight in range(midpoint + 1)
    )
    increments = tuple(
        (-1) ** (midpoint - weight)
        * math.atan(math.tan(angle) ** (distance - 2 * weight))
        for weight in range(midpoint + 1)
    )
    return probabilities, increments


def physical_syndrome(bits, distance):
    return (bits ^ (bits >> 1)) & ((1 << (distance - 1)) - 1)


def check_physical_branches():
    for distance in (3, 5, 7):
        ones = (1 << distance) - 1
        midpoint = distance // 2
        lighter_words = {
            physical_syndrome(word, distance): word
            for word in range(ones + 1) if word.bit_count() <= midpoint
        }
        if len(lighter_words) != 1 << (distance - 1):
            raise AssertionError("Syndromes must identify unique lighter words")
        for angle in (-0.23, -0.11, 0, 0.03, 0.23):
            probabilities, increments = law(distance, angle)
            cosine, sine = math.cos(angle), math.sin(angle)
            for frame in (0, 1, (1 << (distance - 1)) + 1, ones, ones ^ 1):
                matrices = {syndrome: [[0j, 0j], [0j, 0j]] for syndrome in lighter_words}
                for column, original_word in enumerate((0, ones)):
                    for word in range(ones + 1):
                        amplitude = 1 + 0j
                        for site in range(distance):
                            flip = (word ^ original_word) & (1 << site)
                            signed_sine = -sine if frame & (1 << site) else sine
                            amplitude *= 1j * signed_sine if flip else cosine
                        syndrome = physical_syndrome(word, distance)
                        decoded = word ^ lighter_words[syndrome]
                        if decoded not in (0, ones):
                            raise AssertionError("Recovery left the repetition codespace")
                        matrices[syndrome][int(decoded == ones)][column] += amplitude
                for syndrome, ((k00, k01), (k10, k11)) in matrices.items():
                    weight = lighter_words[syndrome].bit_count()
                    sign = (-1) ** frame.bit_count()
                    branch_probability = probabilities[weight] / math.comb(distance, weight)
                    close(abs(k00) ** 2 + abs(k10) ** 2, branch_probability)
                    close(abs(k01) ** 2 + abs(k11) ** 2, branch_probability)
                    close(k00.conjugate() * k01 + k10.conjugate() * k11, 0)
                    close(k00, k11)
                    close(k01, k10)
                    close(k01, 1j * math.tan(sign * increments[weight]) * k00)
                close(sum(probabilities), 1)
    print("Physical Kraus branches: d=3, 5, 7, signed angles and Pauli frames pass")


def path_probability(weights, probabilities):
    return math.prod(probabilities[weight] for weight in weights)


def terminal_risk(phase):
    return min(math.sin(phase) ** 2, math.cos(phase) ** 2)


def characteristic(probabilities, increments, frequency):
    return sum(p * cmath.exp(1j * frequency * a) for p, a in zip(probabilities, increments))


def check_open_loop():
    terminal_changed = False
    for distance in (3, 5, 7):
        probabilities, increments = law(distance, 0.23)
        z4 = characteristic(probabilities, increments, 4)
        schedules = ((1,) * 5, (1, -1, 1, -1, 1), (1, -1, -1, 1, -1))
        for signs in schedules:
            characteristic_sum = 0j
            best_pauli_score = 0.0
            no_terminal_correction = 0.0
            for weights in product(range(len(probabilities)), repeat=len(signs)):
                probability = path_probability(weights, probabilities)
                phase = sum(sign * increments[weight] for sign, weight in zip(signs, weights))
                characteristic_sum += probability * cmath.exp(4j * phase)
                best_pauli_score += probability * terminal_risk(phase)
                no_terminal_correction += probability * math.sin(phase) ** 2
            plus_count = signs.count(1)
            minus_count = len(signs) - plus_count
            close(characteristic_sum, z4 ** plus_count * z4.conjugate() ** minus_count)
            lower_bound = (1 - abs(z4) ** len(signs)) / 8
            if best_pauli_score < lower_bound - 1e-13:
                raise AssertionError((best_pauli_score, lower_bound))
            terminal_changed |= best_pauli_score < no_terminal_correction - 1e-12
    if not terminal_changed:
        raise AssertionError("At least one checked schedule should use a final correction")
    print("Open loop: exact path sums and terminal-Pauli bound pass")


def sign_for_phase(phase):
    return -1 if phase > 0 else 1


def estimate_magnitude(distance, frequency, cap):
    if not frequency:
        return 0.0
    if distance == 3:
        # For three sites, q(v) = 3 sin²(v) cos²(v).
        clipped = min(frequency, 0.75 * math.sin(2 * cap) ** 2)
        return 0.5 * math.asin(math.sqrt(4 * clipped / 3))
    left, right = 0.0, cap
    for _ in range(42):
        midpoint = (left + right) / 2
        nonzero = 1 - math.cos(midpoint) ** (2 * distance) - math.sin(midpoint) ** (2 * distance)
        if nonzero < frequency:
            left = midpoint
        else:
            right = midpoint
    return (left + right) / 2


def feedback_sign(distance, counts, nonzero, rounds, cap):
    if not rounds:
        return 1
    magnitude = estimate_magnitude(distance, nonzero / rounds, cap)
    _, estimated_increments = law(distance, magnitude)
    phase = sum(count * a for count, a in zip(counts, estimated_increments))
    return sign_for_phase(phase)


def check_finite_feedback():
    for distance in (3, 5, 7):
        for magnitude in (0.03, 0.23):
            probabilities, increments = law(distance, magnitude)
            branch_count = len(probabilities)

            @lru_cache(maxsize=None)
            def optimal(rounds, counts):
                if not rounds:
                    return terminal_risk(sum(n * a for n, a in zip(counts, increments)))
                return min(
                    sum(probability * optimal(
                        rounds - 1, tuple(n + sign * (j == weight) for j, n in enumerate(counts))
                    ) for weight, probability in enumerate(probabilities))
                    for sign in (-1, 1)
                )

            zero = (0,) * branch_count
            # Enumerate every two-round policy independently of the recursion.
            policy_scores = []
            for policy in product((-1, 1), repeat=1 + branch_count):
                score = sum(
                    probabilities[first] * probabilities[second]
                    * terminal_risk(policy[0] * increments[first] + policy[1 + first] * increments[second])
                    for first, second in product(range(branch_count), repeat=2)
                )
                policy_scores.append(score)
            close(optimal(2, zero), min(policy_scores))

            horizon = 5
            feedback_risk = 0.0
            for weights in product(range(branch_count), repeat=horizon):
                counts = [0] * branch_count
                seen_nonzero = 0
                phase = 0.0
                for rounds, weight in enumerate(weights):
                    sign = feedback_sign(distance, counts, seen_nonzero, rounds, 0.25)
                    phase += sign * increments[weight]
                    counts[weight] += sign
                    seen_nonzero += int(weight > 0)
                close(phase, sum(n * a for n, a in zip(counts, increments)))
                feedback_risk += path_probability(weights, probabilities) * terminal_risk(phase)
            if feedback_risk < optimal(horizon, zero) - 1e-13:
                raise AssertionError("A feasible controller beat the finite-horizon causal optimum")
    print("Feedback: exact finite trajectories and causal terminal-Pauli optimization pass")


def check_erasure():
    distance, angle, horizon = 5, 0.23, 4
    probabilities, increments = law(distance, angle)
    z2 = characteristic(probabilities, increments, 2)
    effective_angle = cmath.phase(z2) / 2
    for erasure_rate in (0.0, 0.31, 1.0):
        total_probability = 0.0
        conditional_magnitude = 0.0
        scores = 0.0
        for reports in product((*range(len(probabilities)), None), repeat=horizon):
            probability = 1.0
            phase = 0.0
            signs = []
            missing = 0
            for report in reports:
                sign = sign_for_phase(phase)
                signs.append(sign)
                if report is None:
                    missing += 1
                    probability *= erasure_rate
                    phase += sign * effective_angle
                else:
                    probability *= (1 - erasure_rate) * probabilities[report]
                    phase += sign * increments[report]
            if not probability:
                continue
            choices = [range(len(probabilities)) if report is None else (report,) for report in reports]
            direct = 0j
            for weights in product(*choices):
                posterior_weight = math.prod(
                    probabilities[weight] for weight, report in zip(weights, reports) if report is None
                )
                actual = sum(sign * increments[weight] for sign, weight in zip(signs, weights))
                direct += posterior_weight * cmath.exp(2j * actual)
            predicted = abs(z2) ** missing * cmath.exp(2j * phase)
            close(direct, predicted)
            total_probability += probability
            conditional_magnitude += probability * abs(predicted)
            scores += probability * (1 - abs(predicted.real)) / 2
        close(total_probability, 1)
        expected_magnitude = (1 - erasure_rate + erasure_rate * abs(z2)) ** horizon
        close(conditional_magnitude, expected_magnitude)
        if scores < (1 - expected_magnitude) / 2 - 1e-13:
            raise AssertionError("Terminal Pauli recovered lost coherence magnitude")
    print("Erasure: exact marginalized conditional coherence and risk bound pass")


def check_refreshed_signs():
    probabilities, increments = law(3, 0.23)
    horizon = 4
    refresh_rates = (0.0, 0.17, 0.6, 1.0)
    iid_score = 0.0
    for weights in product(range(len(probabilities)), repeat=horizon):
        counts = [0] * len(probabilities)
        nonzero = 0
        virtual_increments = []
        for rounds, weight in enumerate(weights):
            sign = feedback_sign(3, counts, nonzero, rounds, 0.25)
            virtual_increments.append(sign * increments[weight])
            counts[weight] += sign
            nonzero += int(weight > 0)
        for refresh_rate in refresh_rates:
            markov_coherence = 0j
            flip_rate = refresh_rate / 2
            for hidden_signs in product((-1, 1), repeat=horizon):
                probability = math.prod(
                    flip_rate if previous != current else 1 - flip_rate
                    for previous, current in zip(hidden_signs, hidden_signs[1:])
                ) / 2
                true_phase = sum(hidden * delta for hidden, delta in zip(hidden_signs, virtual_increments))
                markov_coherence += probability * cmath.exp(2j * true_phase)

            block_coherence = 0.0
            for boundaries in product((False, True), repeat=horizon - 1):
                probability = math.prod(refresh_rate if refresh else 1 - refresh_rate for refresh in boundaries)
                block_phases = [virtual_increments[0]]
                for refresh, delta in zip(boundaries, virtual_increments[1:]):
                    if refresh:
                        block_phases.append(delta)
                    else:
                        block_phases[-1] += delta
                block_coherence += probability * math.prod(math.cos(2 * phase) for phase in block_phases)
            close(markov_coherence, block_coherence)
            if refresh_rate == 0:
                close(markov_coherence, math.cos(2 * sum(virtual_increments)))
            if refresh_rate == 1:
                close(markov_coherence, math.prod(math.cos(2 * increments[weight]) for weight in weights))
                iid_score += path_probability(weights, probabilities) * (1 - abs(markov_coherence.real)) / 2

    close(iid_score, (1 - characteristic(probabilities, increments, 2).real ** horizon) / 2)
    print("Hidden sign refresh: exact Markov paths agree with refresh blocks and both endpoints")


def simulate_feedback(trials, horizon, magnitude, seed):
    """Specialize the same signed-counter update to the three-site code."""
    generator = random.Random(seed)
    probabilities, (a0, a1) = law(3, magnitude)
    top_probability = probabilities[1]
    cap = 0.25
    max_nonzero = 0.75 * math.sin(2 * cap) ** 2
    risks = []
    short_risks = []
    short_horizon = 20
    for _ in range(trials):
        c0, c1, top_seen, sign = 0, 0, 0, 1
        for rounds in range(1, horizon + 1):
            if generator.random() < top_probability:
                c1 += sign
                top_seen += 1
            else:
                c0 += sign
            if rounds == short_horizon:
                short_risks.append(math.sin(c0 * a0 + c1 * a1) ** 2)
            clipped = min(top_seen / rounds, max_nonzero)
            estimate = 0.5 * math.asin(math.sqrt(4 * clipped / 3))
            a0_estimate = -math.atan(math.tan(estimate) ** 3)
            sign = sign_for_phase(c0 * a0_estimate + c1 * estimate)
        risks.append(math.sin(c0 * a0 + c1 * a1) ** 2)
    for label, values, rounds in (("short", short_risks, short_horizon), ("long", risks, horizon)):
        mean = fmean(values)
        stderr = stdev(values) / math.sqrt(trials)
        open_loop = (1 - abs(characteristic(probabilities, (a0, a1), 2)) ** rounds) / 2
        print(f"d=3 u={magnitude:.2f} {label} T={rounds:5d}: feedback {mean:.5g} "
              f"(SE {stderr:.2g}), balanced open loop {open_loop:.5g}, {trials} trials")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="run longer seeded simulations")
    args = parser.parse_args()
    check_physical_branches()
    check_open_loop()
    check_finite_feedback()
    check_erasure()
    check_refreshed_signs()
    if args.extended:
        for magnitude in (0.10, 0.05):
            simulate_feedback(800, 20000, magnitude, 8201)
    else:
        simulate_feedback(320, 4096, 0.14, 8201)


if __name__ == "__main__":
    main()
