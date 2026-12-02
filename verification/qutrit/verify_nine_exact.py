"""Certify rational intervals for the matched Cayley analyzers' exact yields."""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

import numpy as np


def transpose(matrix):
    return list(map(list, zip(*matrix, strict=True)))


def multiply(left, right):
    columns = transpose(right)
    return [
        [sum(a * b for a, b in zip(row, column, strict=True)) for column in columns]
        for row in left
    ]


def solve(left, right):
    augmented = [a + b for a, b in zip(left, right, strict=True)]
    size = len(left)
    for index in range(size):
        pivot = next(row for row in range(index, size) if augmented[row][index])
        augmented[index], augmented[pivot] = augmented[pivot], augmented[index]
        diagonal = augmented[index][index]
        augmented[index] = [entry / diagonal for entry in augmented[index]]
        for row, values in enumerate(augmented):
            if row != index:
                factor = values[index]
                augmented[row] = [
                    value - factor * basis
                    for value, basis in zip(values, augmented[index], strict=True)
                ]
    return [row[size:] for row in augmented]


def determinant(matrix):
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def positive_definite(matrix):
    return (
        matrix[0][0] > 0
        and matrix[0][0] * matrix[1][1] - matrix[0][1] ** 2 > 0
        and determinant(matrix) > 0
    )


def cayley_unitary(parameters):
    size = len(parameters["input_mode_order"])
    skew = [[Fraction(0)] * size for _ in range(size)]
    pairs = combinations(range(size), 2)
    for (i, j), numerator in zip(pairs, parameters["cayley_upper_triangle_lexicographic"], strict=True):
        skew[i][j] = Fraction(numerator, parameters["cayley_denominator"])
        skew[j][i] = -skew[i][j]
    identity = [[Fraction(i == j) for j in range(size)] for i in range(size)]
    minus = [[identity[i][j] - skew[i][j] for j in range(size)] for i in range(size)]
    plus = [[identity[i][j] + skew[i][j] for j in range(size)] for i in range(size)]
    unitary = solve(minus, plus)
    if multiply(transpose(unitary), unitary) != identity:
        raise ArithmeticError("The Cayley matrix is not orthogonal")
    return unitary


def branch_interval(matrix, weights):
    weighted = [[weight * item for item in row] for weight, row in zip(weights, matrix, strict=True)]
    gram = multiply(transpose(matrix), weighted)

    def exceeds(value):
        shifted = [[gram[i][j] - (value / weights[i] if i == j else 0) for j in range(3)] for i in range(3)]
        return positive_definite(shifted)

    root_weights = np.sqrt(np.array(weights, dtype=float))
    approx = np.linalg.svd(root_weights[:, None] * np.array(matrix, dtype=float) * root_weights, compute_uv=False)[-1] ** 2
    scale = 10**14
    lower = max(0, int(approx * scale) - 1)
    upper = int(approx * scale) + 2
    if (lower > 0 and not exceeds(Fraction(lower, scale))) or exceeds(Fraction(upper, scale)):
        raise ArithmeticError("The estimated singular value failed the exact interval check")
    return Fraction(lower, scale), Fraction(upper, scale)


def exact_yield_interval(parameters):
    unitary = cayley_unitary(parameters)
    weights = tuple(Fraction(str(value)) for value in parameters["link_probabilities"])
    lower, upper = Fraction(0), Fraction(0)
    for modes in combinations(range(len(unitary)), 3):
        rows = [unitary[mode] for mode in modes]
        a = [row[:3] for row in rows]
        b = [row[3:6] for row in rows]
        c = [[rows[3 - i - j][6] if i != j else 0 for j in range(3)] for i in range(3)]
        small, large = branch_interval(multiply(multiply(transpose(a), c), b), weights)
        lower += 3 * small
        upper += 3 * large
    return lower, upper


if __name__ == "__main__":
    for name in ("nine_mode_analyzer.json", "twelve_mode_cayley.json"):
        data = json.loads(Path(__file__).with_name(name).read_text())
        lo, hi = exact_yield_interval(data)
        print(f"{name}: {float(lo):.14f} <= matched exact yield <= {float(hi):.14f}")
        print(f"Exact bounds: {lo} and {hi}")
