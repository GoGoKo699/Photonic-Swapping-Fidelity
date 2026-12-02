"""Certify the matched and mismatched ceiling rates of grouped analyzers."""

from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np

from verify_matched_frontier import spectral_masses
from verify_nine_exact import multiply, positive_definite, solve, transpose


def rational_analyzer(witness):
    sizes = witness["output_group_sizes"]
    denominator = witness["parameter_denominator"]
    angles = iter(witness["local_half_angle_numerators"])
    mode_count = sum(sizes)
    residual_modes = mode_count - 3
    rotation = [[Fraction(0)] * residual_modes for _ in range(residual_modes)]
    for (i, j), numerator in zip(
        combinations(range(residual_modes), 2), witness["cayley_upper_numerators"], strict=True
    ):
        rotation[i][j] = Fraction(numerator, denominator)
        rotation[j][i] = -rotation[i][j]
    identity = [[Fraction(i == j) for j in range(residual_modes)] for i in range(residual_modes)]
    minus = [[identity[i][j] - rotation[i][j] for j in range(residual_modes)] for i in range(residual_modes)]
    plus = [[identity[i][j] + rotation[i][j] for j in range(residual_modes)] for i in range(residual_modes)]
    cayley = solve(minus, plus)
    columns_a = [[Fraction(0)] * 3 for _ in range(mode_count)]
    columns_rest = [[Fraction(0)] * residual_modes for _ in range(mode_count)]
    row, col = 0, 0
    for index, size in enumerate(sizes):
        group = [[Fraction(i == j) for j in range(size)] for i in range(size)]
        for j in range(size - 1):
            t = Fraction(next(angles), denominator)
            cosine = (1 - t * t) / (1 + t * t)
            sine = 2 * t / (1 + t * t)
            for k in range(size):
                y, z = group[j][k], group[j + 1][k]
                group[j][k] = cosine * y - sine * z
                group[j + 1][k] = sine * y + cosine * z
        for offset, group_row in enumerate(group):
            columns_a[row + offset][index] = group_row[0]
            columns_rest[row + offset][col : col + size - 1] = group_row[1:]
        row += size
        col += size - 1
    if next(angles, None) is not None:
        raise ValueError("Extra local rotation parameters")
    columns_rest = multiply(columns_rest, cayley)
    return [a + rest for a, rest in zip(columns_a, columns_rest, strict=True)]


def raw_count_matrix(matrix, rows):
    return [
        [
            matrix[rows[index]][index] * (
                matrix[rows[j]][6] * matrix[rows[k]][i + 3]
                + matrix[rows[k]][6] * matrix[rows[j]][i + 3]
            )
            for i in range(3)
        ]
        for index, (j, k) in enumerate([(1, 2), (0, 2), (0, 1)])
    ]


def verify(witness):
    unitary = rational_analyzer(witness)
    mode_count = len(unitary)
    identity = [[int(i == j) for j in range(mode_count)] for i in range(mode_count)]
    if multiply(transpose(unitary), unitary) != identity:
        raise ArithmeticError("The grouped analyzer fails rational orthogonality")
    stops = np.cumsum([0, *witness["output_group_sizes"]])
    groups = [range(a, b) for a, b in zip(stops[:-1], stops[1:])]
    for i, group in enumerate(groups):
        if any(unitary[row][j] != 0 for row in group for j in range(3) if i != j):
            raise ArithmeticError("An A input rail leaks to a different output group")
    weights = [Fraction(4, 5), Fraction(1, 10), Fraction(1, 10)]
    denominator = witness["yield_certificate_denominator"]
    numerators = witness["minimum_squared_singular_value_numerators"]
    for rows, numerator in zip(product(*groups), numerators, strict=True):
        if numerator == 0:
            continue
        lower = Fraction(numerator, denominator)
        raw = raw_count_matrix(unitary, rows)
        weighted = [[item * weight for item, weight in zip(row, weights, strict=True)] for row in raw]
        gram = multiply(weighted, transpose(raw))
        congruence = [[gram[i][j] - (lower / weights[i] if i == j else 0) for j in range(3)] for i in range(3)]
        if numerator < 0 or not positive_definite(congruence):
            raise ArithmeticError(f"Failed to verify the singular-value lower bound on {rows}")
    bound = 3 * Fraction(sum(numerators), denominator)
    expected_bound = Fraction(witness["yield_lower_bound_numerator"], denominator)
    if bound != expected_bound:
        raise ArithmeticError("The exact branch contributions do not sum to the claimed bound")

    analyzer = np.array(unitary, dtype=float)[:, :7]
    records, masses = spectral_masses(analyzer, np.array(weights, dtype=float))
    np.testing.assert_allclose(masses.sum(), 1.0, rtol=0, atol=2e-12)
    productive = set(product(*groups))
    if any(values[2] for record, values in zip(records, masses) if record not in productive):
        raise ArithmeticError("A record outside the labeled three-group support has full Schmidt rank")
    numerical_yield = 3 * masses[:, 2].sum()
    if not float(bound) <= numerical_yield <= float(bound) + 6 * len(productive) / denominator:
        raise ArithmeticError("The full enumeration does not agree with the rational branch sums")
    print(f"{mode_count} modes: verified rational lower bound {bound} = {float(bound):.12f}")
    print(f"{mode_count} modes: full PNR enumeration {numerical_yield:.12f}")


if __name__ == "__main__":
    for item in json.loads(Path(__file__).with_name("structured_analyzers.json").read_text()):
        verify(item)
