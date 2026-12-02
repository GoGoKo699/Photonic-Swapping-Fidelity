"""Enumerate all matched count records and verify exact fixed-analyzer frontiers."""

import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


def fourier(size):
    coordinates = np.arange(size)
    return np.exp(2j * np.pi * coordinates[:, None] * coordinates[None, :] / size) / np.sqrt(size)


def w_analyzer():
    unitary = np.zeros((9, 9), dtype=complex)
    transform = fourier(3)
    for index in range(3):
        rails = [index, index + 3, index + 6]
        unitary[np.ix_(rails, rails)] = transform
    aux = np.r_[np.zeros(6), np.ones(3) / np.sqrt(3)]
    return np.column_stack([unitary[:, :6], unitary @ aux])


def ztl_analyzer():
    # Inputs have Fourier column indices 1,2,3 and 6,5,4. The ancilla is column 0.
    return fourier(7)[:, [1, 2, 3, 6, 5, 4, 0]]


def nine_analyzer(pilot):
    dimension = len(pilot["input_mode_order"])
    skew = np.zeros((dimension, dimension))
    coordinates = np.triu_indices(dimension, 1)
    skew[coordinates] = np.array(pilot["cayley_upper_triangle_lexicographic"]) / pilot["cayley_denominator"]
    skew -= skew.T
    identity = np.eye(dimension)
    return np.linalg.solve(identity - skew, identity + skew)[:, :7]


def count_matrices(unitary, weights):
    scale = np.sqrt(np.outer(weights, weights))
    for record in itertools.combinations_with_replacement(range(len(unitary)), 3):
        rows = unitary[list(record)]
        multiplicities = Counter(record)
        normalization = np.sqrt(math.prod(math.factorial(v) for v in multiplicities.values()))
        matrix = np.zeros((3, 3), dtype=complex)
        for i, j, k in itertools.permutations(range(3)):
            matrix += np.outer(rows[i, :3], rows[j, 3:6]) * rows[k, 6]
        yield record, matrix * scale / normalization


def spectral_masses(unitary, weights):
    records = list(count_matrices(unitary, weights))
    matrices = [matrix for _, matrix in records]
    singular = np.linalg.svd(matrices, compute_uv=False)
    singular[singular < 1e-14] = 0  # Remove numerical residue from exact rank-deficient records.
    return [record for record, _ in records], singular ** 2


def candidate_masses(lam, slope):
    # Maximize singlet-weight numerator minus slope times accepted mass on each record.
    if slope == 1:
        return np.repeat(lam[:, 2, None], 3, axis=1)
    out = np.zeros_like(lam)
    for record, values in enumerate(lam):
        rank = np.count_nonzero(values)
        if 3 * slope >= rank:
            continue
        for count in range(1, rank + 1):
            if 3 * slope <= count:
                level = values[count - 1]
            else:
                level = (np.sqrt(values[count:]).sum() / (3 * slope - count)) ** 2
            if level >= (values[count] if count < rank else 0.):
                out[record] = np.minimum(level, values)
                break
    return out


def from_slope(lam, slope):
    masses = candidate_masses(lam, slope)
    fidelity_mass = np.square(np.sqrt(masses).sum(axis=1)).sum() / 3
    return masses.sum(), fidelity_mass


def at_target(lam, fidelity):
    total = lam.sum()
    deterministic_fidelity = (np.sqrt(lam).sum(axis=1) ** 2).sum() / (3 * total)
    if fidelity <= deterministic_fidelity:
        return total
    best_rank = np.count_nonzero(lam, axis=1).max()
    ceiling = best_rank / 3
    if fidelity > ceiling:
        return 0.0
    if fidelity == ceiling:
        return best_rank * lam[:, best_rank - 1].sum()

    # Rank-deficient records create a kink whose acceptance interval must be filled.
    for slope in [1 / 3, 2 / 3]:
        masses = candidate_masses(lam, slope)
        left = masses.sum()
        left_y = np.square(np.sqrt(masses).sum(axis=1)).sum() / 3
        values = lam[np.count_nonzero(lam, axis=1) == round(3 * slope)]
        right = left + (3 * slope) * values[:, round(3 * slope) - 1].sum()
        if left > 0 and left_y / left >= fidelity >= (left_y + slope * (right - left)) / right:
            return left + (left_y - fidelity * left) / (fidelity - slope)

    def constraint(slope):
        acceptance, fidelity_mass = from_slope(lam, slope)
        return fidelity_mass - acceptance * fidelity

    slope = brentq(constraint, 0, 1, xtol=1e-15)
    return from_slope(lam, slope)[0]


if __name__ == "__main__":
    pilot = json.loads(Path(__file__).with_name("nine_mode_analyzer.json").read_text())
    analyzers = {"W": w_analyzer(), "Fourier": ztl_analyzer(), "nine": nine_analyzer(pilot)}
    weights = np.array([.8, .1, .1])
    targets = [1, .999, .99, .975, .95, .9, .875, .85, .8, .75, .7, .65, .6, .5]
    rank_two_fixture = np.array([[.3, .1, 0.0], [.6, 0.0, 0.0]])
    np.testing.assert_allclose(at_target(rank_two_fixture, 2 / 3), .2, rtol=0, atol=1e-12)
    if at_target(rank_two_fixture, .7) != 0:
        raise ArithmeticError("A rank-two-only analyzer cannot exceed fidelity 2/3")
    expected = {
        "W": (1 / 9, 0.010000000000000, 0.013725421889568, 0.039765880355589),
        "Fourier": (0.115777297216319, 0.012202772119772, 0.016748819556612, 0.041612577981526),
        "nine": (0.069562128946379, 0.029197902093294, 0.037966727137214, 0.076787481927023),
    }
    for name, unitary in analyzers.items():
        np.testing.assert_allclose(unitary.conj().T @ unitary, np.eye(7), atol=1e-12)
        records, lam = spectral_masses(unitary, weights)
        _, uniform = spectral_masses(unitary, np.ones(3) / 3)
        np.testing.assert_allclose([lam.sum(), uniform.sum()], 1.0, atol=1e-12)
        if any(values[2] != 0 for record, values in zip(records, lam) if len(set(record)) < 3):
            raise ArithmeticError("A collision must have Schmidt rank at most two")
        uniform_exact = at_target(uniform, 1.0)
        exact, at_99, at_90 = [at_target(lam, fidelity) for fidelity in [1.0, .99, .90]]
        np.testing.assert_allclose([uniform_exact, exact, at_99, at_90], expected[name], rtol=0, atol=2e-12)

        print(f"{name}: uniform exact={uniform_exact:.12f}, spike exact={exact:.12f}")
        print("Fidelity    Maximum acceptance")
        for target in targets:
            print(f"{target:0.5f}     {at_target(lam, target):0.12f}")
