"""Finite Fock-space checks for the two ancillary-photon constructions."""

from cmath import exp
from itertools import combinations, product
from math import atan2, comb, cos, e, isclose, pi, sin, sqrt


LOGICAL_INPUTS = tuple(product(range(2), repeat=2))
PHI_PLUS = (1 / sqrt(2), 0, 0, 1 / sqrt(2))
PSI_PLUS = (0, 1 / sqrt(2), 1 / sqrt(2), 0)


def fock_evolution(rows, input_occupation, output_cap=None):
    """Apply the creation operators, retaining normalized Fock amplitudes."""
    amplitudes = {(0,) * len(rows): 1.0}
    for input_mode, count in enumerate(input_occupation):
        for next_input_count in range(1, count + 1):
            updated = {}
            for occupation, amplitude in amplitudes.items():
                for output_mode, row in enumerate(rows):
                    transfer = row[input_mode]
                    if transfer == 0:
                        continue
                    next_count = occupation[output_mode] + 1
                    if output_cap is not None and next_count > output_cap[output_mode]:
                        continue
                    output = list(occupation)
                    output[output_mode] = next_count
                    output = tuple(output)
                    factor = sqrt(next_count / next_input_count)
                    updated[output] = updated.get(output, 0j) + amplitude * transfer * factor
            amplitudes = updated
    return amplitudes


def accepted_amplitude(rows, occupation, pattern):
    return fock_evolution(rows, occupation, pattern).get(pattern, 0j)


def norm_squared(vector):
    return sum(abs(value) ** 2 for value in vector)


def inner_product(left, right):
    return sum(a.conjugate() * b for a, b in zip(left, right, strict=True))


def require_close(actual, expected):
    if abs(actual - expected) > 1e-11 * max(abs(actual), abs(expected), 1e-15):
        raise AssertionError(f"{actual!r} != {expected!r}")


def require_amplitude(actual, expected):
    if abs(actual - expected) > 2e-15:
        raise AssertionError(f"{actual!r} != {expected!r}")


def probability_and_fidelity(clean, tagged, overlap, target):
    probability = overlap * norm_squared(clean) + (1 - overlap) * sum(
        norm_squared(vector) for vector in tagged
    )
    target_probability = overlap * abs(inner_product(target, clean)) ** 2
    target_probability += (1 - overlap) * sum(
        abs(inner_product(target, vector)) ** 2 for vector in tagged
    )
    return probability, target_probability / probability


def fidelity_bound(photon_count, overlap):
    weighted_count = overlap * photon_count
    return (weighted_count + 1 - overlap) / (weighted_count + 2 * (1 - overlap))


def verify_even(k):
    x = 1 / (2 * k)
    z = 1 - 2 * x
    rows = (
        (sqrt(x), sqrt(x), sqrt(z)),
        (1 / sqrt(2), -1 / sqrt(2), 0),
        (sqrt(z / 2), sqrt(z / 2), -sqrt(2 * x)),
    )
    for has_a, has_b in LOGICAL_INPUTS:
        distribution = fock_evolution(rows, (has_a, has_b, k - 1))
        require_close(norm_squared(distribution.values()), 1)

    clean = []
    tagged = ([], [])
    for a, b in LOGICAL_INPUTS:
        branch_clean = 0.5
        branch_tagged = [0.5, 0.5]
        for rail in range(2):
            branch_clean *= accepted_amplitude(
                rows, (int(a == rail), int(b == rail), k - 1), (k, 0, 0)
            )
            for tag_rail in range(2):
                branch_tagged[tag_rail] *= accepted_amplitude(
                    rows, (0, int(b == rail), k - 1), (k - int(tag_rail == rail), 0, 0)
                )
                if tag_rail == rail:
                    tag_input = (int(a == rail), 0, 0)
                    tag_amplitude = accepted_amplitude(rows, tag_input, (1, 0, 0))
                    branch_tagged[tag_rail] *= tag_amplitude
        clean.append(branch_clean)
        for rail in range(2):
            tagged[rail].append(branch_tagged[rail])
        require_amplitude(branch_clean, sqrt(k) * sum(branch_tagged))

    for overlap in (0, 0.1, 0.5, 0.7, 1):
        probability, fidelity = probability_and_fidelity(clean, tagged, overlap, PSI_PLUS)
        expected_probability = (1 - 1 / k) ** (2 * k - 2) * (overlap + (1 - overlap) / k) / 8
        require_close(probability, expected_probability)
        require_close(fidelity, fidelity_bound(2 * k, overlap))
        if probability < overlap / (8 * e**2):
            raise AssertionError("Herald probability fell below the uniform lower bound")


def verify_small_odd(photon_count):
    labels = range(photon_count)
    modes = [(1 / sqrt(2), exp(2j * pi * j / photon_count) / sqrt(2)) for j in labels]
    delta = 1 / (2 * sqrt(photon_count))
    gamma = 0.5
    row_sums = tuple(sum(mode[rail] for mode in modes) for rail in range(2))
    rows = []
    for j, mode in enumerate(modes):
        a_row = tuple(delta * value.conjugate() for value in mode)
        b_row = tuple(delta * (row_sums[rail] / (photon_count - 1) - mode[rail]) for rail in range(2))
        ancilla_row = tuple(gamma * int(j == i) for i in labels)
        rows.append(a_row + b_row + ancilla_row)

    clean = []
    tagged = [[] for _ in labels]
    source_weight = 1 / (2 * sqrt(comb(photon_count, 2)))
    accepted = (1,) * photon_count
    for a, b in LOGICAL_INPUTS:
        a_input = tuple(int(a == i) for i in range(2))
        b_input = tuple(int(b == i) for i in range(2))
        clean_amplitude = 0j
        tagged_amplitudes = [0j] * photon_count
        for missing in combinations(labels, 2):
            ancilla_input = tuple(int(i not in missing) for i in labels)
            clean_input = a_input + b_input + ancilla_input
            clean_amplitude += source_weight * accepted_amplitude(rows, clean_input, accepted)

            common_input = (0, 0) + b_input + ancilla_input
            private_input = a_input + (0,) * (photon_count + 2)
            for tag_mode in labels:
                private_pattern = tuple(int(i == tag_mode) for i in labels)
                common_pattern = tuple(1 - count for count in private_pattern)
                common_amplitude = accepted_amplitude(rows, common_input, common_pattern)
                private_amplitude = accepted_amplitude(rows, private_input, private_pattern)
                tagged_amplitudes[tag_mode] += source_weight * common_amplitude * private_amplitude

        clean.append(clean_amplitude)
        require_amplitude(clean_amplitude, sum(tagged_amplitudes))
        for i, amplitude in enumerate(tagged_amplitudes):
            tagged[i].append(amplitude)
            expected = delta**2 * gamma ** (photon_count - 2) * source_weight
            expected *= modes[i][a].conjugate() * modes[i][b]
            require_amplitude(amplitude, expected)

    for overlap in (0, 0.1, 0.5, 0.7, 1):
        probability, fidelity = probability_and_fidelity(clean, tagged, overlap, PHI_PLUS)
        norm_scale = delta**2 * gamma ** (photon_count - 2) * source_weight
        expected = photon_count * norm_scale**2 * (overlap * photon_count / 2 + 1 - overlap)
        require_close(probability, expected)
        require_close(fidelity, fidelity_bound(photon_count, overlap))


def verify_three_port_odd(photon_count):
    labels = range(3)
    counts = tuple((photon_count + 2 - i) // 3 for i in labels)
    n0, n1, n2 = counts
    cosine = (n2**2 - n0**2 - n1**2) / (2 * n0 * n1)
    sine = sqrt(1 - cosine**2)
    twice_angles = (0, atan2(sine, cosine), atan2(-n1 * sine, -n0 - n1 * cosine))
    directions = [(cos(angle / 2), sin(angle / 2)) for angle in twice_angles]
    alpha = sqrt(1 / (3 * photon_count))
    gamma = sqrt(1 - 2 / photon_count)
    normalization = sum(count / (count - 1) for count in counts)
    rows = []
    for i, direction in enumerate(directions):
        signal_row = tuple(alpha * value for value in direction)
        rows.append(signal_row + signal_row + tuple(gamma * int(i == j) for j in labels))

    clean = []
    tagged = [[] for _ in labels]
    for a, b in LOGICAL_INPUTS:
        a_input = tuple(int(a == i) for i in range(2))
        b_input = tuple(int(b == i) for i in range(2))
        clean_amplitude = 0j
        tagged_amplitudes = [0j] * 3
        for deficit in labels:
            ancilla_input = tuple(count - 2 * int(i == deficit) for i, count in enumerate(counts))
            source_weight = sqrt(counts[deficit] / (counts[deficit] - 1) / normalization) / 2
            clean_amplitude += source_weight * accepted_amplitude(
                rows, a_input + b_input + ancilla_input, counts
            )

            common_input = (0, 0) + b_input + ancilla_input
            private_input = a_input + (0,) * 5
            for tag_mode in labels:
                private_pattern = tuple(int(i == tag_mode) for i in labels)
                common_pattern = tuple(count - int(i == tag_mode) for i, count in enumerate(counts))
                common_amplitude = accepted_amplitude(rows, common_input, common_pattern)
                private_amplitude = accepted_amplitude(rows, private_input, private_pattern)
                tagged_amplitudes[tag_mode] += source_weight * common_amplitude * private_amplitude

        clean.append(clean_amplitude)
        relabeled = sum(sqrt(counts[i]) * amplitude for i, amplitude in enumerate(tagged_amplitudes))
        require_amplitude(clean_amplitude, relabeled)
        for i, amplitude in enumerate(tagged_amplitudes):
            tagged[i].append(amplitude)

    common_probability = norm_squared(clean)
    require_close(common_probability, (1 - 2 / photon_count) ** (photon_count - 2) / (72 * normalization))
    if common_probability < 1 / (432 * e**2):
        raise AssertionError("Odd-N common-mode probability fell below the uniform bound")
    for overlap in (0, 0.1, 0.5, 0.7, 1):
        _, fidelity = probability_and_fidelity(clean, tagged, overlap, PHI_PLUS)
        require_close(fidelity, fidelity_bound(photon_count, overlap))


def main():
    for k in range(1, 7):
        verify_even(k)
    for photon_count in (3, 5):
        verify_small_odd(photon_count)
    for photon_count in (7, 9, 11, 15):
        verify_three_port_odd(photon_count)

    probability = (3 / 4) ** 6 * (5 / 8) / 8
    efficiency = 0.9
    expected_full_detection_probability = probability * efficiency**8
    if not isclose(probability, 0.013904571533203125):
        raise AssertionError("Unexpected eight-photon example")
    print("Checked normalized interferometers and even-N heralds for N=2, 4, 6, 8, 10, 12.")
    print("Checked odd-N heralds and tagged-sector amplitudes for N=3, 5, 7, 9, 11, 15.")
    print(f"Eight-photon example at overlap 0.5: fidelity 0.9, acceptance {probability:.10f}.")
    print(f"Predicted acceptance at uniform detector efficiency 0.9: {expected_full_detection_probability:.10f}.")


if __name__ == "__main__":
    main()
