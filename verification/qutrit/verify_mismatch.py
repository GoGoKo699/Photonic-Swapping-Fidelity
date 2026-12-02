import argparse
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize, nnls


SPIKE = np.array([0.8, 0.1, 0.1])
UNIFORM = np.full(3, 1/3)


def fourier(size):
    index = np.arange(size)
    return np.exp(2j * np.pi * np.outer(index, index) / size) / np.sqrt(size)


def w_analyzer(ancillary_probability):
    tritter = np.kron(fourier(3), np.eye(3))
    ancillary = tritter[:, 6:9] @ np.sqrt(ancillary_probability)
    return np.column_stack((tritter[:, :6], ancillary))


def cayley_analyzer(filename, size):
    pilot = json.loads(Path(__file__).with_name(filename).read_text())
    skew = np.zeros((size, size))
    skew[np.triu_indices(size, 1)] = np.asarray(
        pilot["cayley_upper_triangle_lexicographic"]
    ) / pilot["cayley_denominator"]
    skew -= skew.T.copy()
    return np.linalg.solve(np.eye(size) - skew, np.eye(size) + skew)[:, :7]


def analyzers(include_cayley_12=False):
    f7 = fourier(7)[:, [1, 2, 3, 6, 5, 4, 0]]
    matrices = {
        "W": w_analyzer(UNIFORM),
        "Fourier 7": f7,
        "Cayley 9": cayley_analyzer("nine_mode_analyzer.json", 9),
        "Weighted W": w_analyzer(SPIKE),
    }
    if include_cayley_12:
        matrices["Cayley 12"] = cayley_analyzer("twelve_mode_cayley.json", 12)
    return matrices


def record_terms(unitary, modes, squared_schmidt=SPIKE):
    a = unitary[modes, :3] * np.sqrt(squared_schmidt)
    b = unitary[modes, 3:6] * np.sqrt(squared_schmidt)
    g = unitary[modes, 6]
    fock_factor = np.sqrt(np.prod([math.factorial(modes.count(i)) for i in set(modes)]))
    local_b = np.array([
        g[k] * b[j] + g[j] * b[k]
        for j, k in [(1, 2), (0, 2), (0, 1)]
    ]) / fock_factor
    # One term per occurrence. For duplicates the terms are identical.
    # Summed terms give the clean matrix, and summed outer products give
    # the tagged density after the private photon assignment is forgotten.
    return a.T, local_b.T


def spectra_and_jac(matrix, derivatives):
    values, vectors = np.linalg.eigh(matrix)
    jac = np.asarray([
        np.real(np.diag(vectors.conj().T @ operator @ vectors))
        for operator in derivatives
    ]).T
    return values, jac


def barrier_refine(cn, k, dvars, guess, dual_gap):
    """Solve the four-variable normalized SDP on a strictly feasible path."""
    zero = np.zeros((3, 3))
    derivatives_lo = np.array([*-dvars, zero])
    derivatives_hi = np.array([*dvars, -k])
    z_term = np.array([0., 0., 0., 1.])

    def evaluate(params, tau, need_derivatives):
        y = params[:3]
        z = params[3]
        matrices = [cn - np.diag(y), np.diag(y) - z*k]
        directions = [derivatives_lo, derivatives_hi]
        objective = -z
        grad = -z_term
        hessian = np.zeros((4, 4))
        inverse = []
        for matrix, direction in zip(matrices, directions):
            try:
                chol = np.linalg.cholesky(matrix)
            except np.linalg.LinAlgError:
                return np.inf, None, None, None
            objective -= 2*tau*np.log(chol.diagonal().real).sum()
            if need_derivatives:
                matrix_inverse = np.linalg.inv(matrix)
                inverse.append(matrix_inverse)
                trace_terms = matrix_inverse @ direction
                grad -= tau*np.trace(trace_terms, axis1=1, axis2=2).real
                hessian += tau*np.einsum("aij,bji->ab", trace_terms, trace_terms).real
        return objective, grad, hessian, inverse

    params = guess.copy()
    best_upper = np.inf
    for tau in np.geomspace(max(float(guess[3]), dual_gap), 1e-12, num=26):
        for _ in range(70):
            value, grad, hessian, inverse = evaluate(params, tau, True)
            if inverse is None:
                raise RuntimeError("Interior point path lost strict feasibility.")
            step = -np.linalg.solve(hessian, grad)
            gain = grad @ step
            if -gain < max(tau * 1e-12, 1e-24):
                break
            step_factor = 1
            while step_factor > 1e-12:
                candidate = params + step_factor * step
                if evaluate(candidate, tau, False)[0] <= value + 0.1*step_factor*gain:
                    params = candidate
                    break
                step_factor *= 0.5
            else:
                break
        _, _, _, inverse = evaluate(params, tau, True)
        y_dual, x_dual = [(m + m.conj().T) / 2 for m in inverse]
        best_upper = min(best_upper, dual_bound(y_dual, x_dual, cn, k))
    return params, best_upper


def dual_bound(y_dual, x_dual, cn, k):
    diagonal_difference = (y_dual - x_dual).diagonal().real
    x_dual += np.diag(np.maximum(diagonal_difference, 0))
    y_dual += np.diag(np.maximum(-diagonal_difference, 0))
    normalization = np.trace(x_dual @ k).real
    if normalization > 0:
        return np.trace(y_dual @ cn).real / normalization
    return np.inf


def ceiling_filter(p, q):
    # Set x_i = C_ii y_i. Normalize both LMIs and rescale t to
    # keep derivatives well-conditioned despite small raw count weights.
    c = p.conj().T @ p
    d = q.conj().T @ q
    scales = np.sqrt(c.diagonal().real)
    cn = c / np.outer(scales, scales)
    if np.linalg.norm(cn - np.eye(3)) < 1e-13:
        g = np.linalg.svd(p @ q.T, compute_uv=False)[-1]
        a = (p / scales).conj().T
        b = (g / scales)[:, None] * np.linalg.inv(q)
        norm_b = max(1, np.linalg.norm(b, 2))
        return a, b / norm_b, 3*(g / norm_b)**2, 3*g**2
    dn = np.diag(scales) @ d @ np.diag(scales)
    inverse = np.linalg.inv(dn)
    norm_inverse = np.linalg.norm(inverse, 2)
    k = inverse / norm_inverse
    dvars = np.array([np.diag(v) for v in np.eye(3)])
    zero = np.zeros((3, 3))
    def values_jac(params):
        y = params[:3]
        z = params[3]
        lo, jlo = spectra_and_jac(cn - np.diag(y), [*-dvars, zero])
        hi, jhi = spectra_and_jac(np.diag(y) - z * k, [*dvars, -k])
        return np.concatenate((lo, hi)), np.concatenate((jlo, jhi), axis=0)

    start = np.linalg.eigvalsh(cn)[0] / 2
    starting_point = np.array([start, start, start, start / 2])
    result = minimize(
        lambda v: -v[3],
        starting_point,
        jac=lambda v: np.array([0., 0., 0., -1.]),
        method="SLSQP",
        bounds=[(0, 1)] * 4,
        constraints=[{
            "type": "ineq",
            "fun": lambda v: values_jac(v)[0],
            "jac": lambda v: values_jac(v)[1],
        }],
        options={"ftol": 2e-13, "maxiter": 300},
    )
    if min(values_jac(result.x)[0]) < -1e-5 or result.x[3] <= 0:
        raise RuntimeError((result, values_jac(result.x)[0]))
    y = result.x[:3]
    z = result.x[3]
    _, basis_lo = np.linalg.eigh(cn - np.diag(y))
    _, basis_hi = np.linalg.eigh(np.diag(y) - z * k)
    if hasattr(result, "multipliers"):
        weights = np.maximum(result.multipliers, 0)
    else:
        # SciPy releases before 1.16 did not expose SLSQP multipliers.
        # Reconstruct nonnegative dual weights from the active directions.
        eigenvalues, jacobian = values_jac(result.x)
        active = eigenvalues < 1e-7
        weights = np.zeros(6)
        if np.any(active):
            weights[active] = nnls(jacobian[active].T, [0., 0., 0., -1.])[0]
    y_dual = (basis_lo * weights[:3]) @ basis_lo.conj().T
    x_dual = (basis_hi * weights[3:]) @ basis_hi.conj().T
    # Adding the positive diagonal differences leaves both dual
    # matrices positive semidefinite and matches their diagonals.
    upper = dual_bound(y_dual, x_dual, cn, k)
    if upper - z > 1e-8 and result.x[3] < 0.999999:
        try:
            params, refined_upper = barrier_refine(cn, k, dvars, starting_point, min(1, upper-z))
        except (np.linalg.LinAlgError, RuntimeError):
            # Near singularity, the earlier PSD construction still
            # gives an independent, if looser, numerical dual bound.
            pass
        else:
            upper = min(upper, refined_upper)
            # Prefer the strictly feasible point when objectives agree.
            if params[3] >= z - 1e-10:
                y = params[:3]
                z = params[3]
    x = y * scales ** 2
    t = z / norm_inverse
    a = np.sqrt(x)[:, None] * np.linalg.inv(p)
    b = np.sqrt(t / x)[:, None] * np.linalg.inv(q)
    # Recheck the two explicit physical filters and scale downward when
    # roundoff would otherwise produce a norm slightly above one.
    norm_a = max(1, np.linalg.norm(a, 2))
    norm_b = max(1, np.linalg.norm(b, 2))
    t /= (norm_a * norm_b) ** 2
    return a / norm_a, b / norm_b, 3 * t, 3*upper/norm_inverse


def near_filter_path(optimal, interpolation):
    left, values, right = np.linalg.svd(optimal)
    revised_values = np.sqrt((1 - interpolation) * values ** 2 + interpolation)
    return (left * revised_values) @ right


def protocol(p, q, mu, target_polar=False):
    clean = p @ q.T
    target = np.eye(3)
    if target_polar:
        left, _, right = np.linalg.svd(clean)
        target = left @ right
    tagged = np.einsum("ij,kj->jik", p, q)
    overlap_clean = np.vdot(target, clean) / np.sqrt(3)
    overlap_tagged = np.einsum("ij,kij->k", target.conj(), tagged) / np.sqrt(3)
    prob = mu * np.vdot(clean, clean).real + (1 - mu) * np.vdot(tagged, tagged).real
    weighted_fidelity = mu * abs(overlap_clean)**2 + (1 - mu) * np.vdot(overlap_tagged, overlap_tagged).real
    return prob, weighted_fidelity


def record_policies(p, q, mu, ceiling, grid):
    options = [(0.0, 0.0)]
    if ceiling is not None:
        a, b, _, _ = ceiling
        for alpha in grid:
            p_out = near_filter_path(a, alpha) @ p
            q_out = near_filter_path(b, alpha) @ q
            options.append(protocol(p_out, q_out, mu, target_polar=False))
            options.append(protocol(p_out, q_out, mu, target_polar=True))
    options.append(protocol(p, q, mu, target_polar=True))
    # Any count record can instead supply a product state at singlet
    # fraction 1/3 by deterministic local replacement.
    raw_probability, _ = protocol(p, q, mu)
    options.append((raw_probability, raw_probability / 3))
    return np.array(options)


def linear_acceptance(policy_groups, fidelity):
    all_policies = np.concatenate(policy_groups, axis=0)
    p = all_policies[:, 0]
    deficit = fidelity * p - all_policies[:, 1]
    # Elementwise constraints limit the randomized strategy for each
    # relay record to total probability one.
    constraints = [np.concatenate([np.ones(len(group)) if i == j else np.zeros(len(group))
                                   for i, group in enumerate(policy_groups)])
                   for j in range(len(policy_groups))]
    result = linprog(-p, A_ub=np.vstack([constraints, deficit * 2000]),
                     b_ub=np.array([1] * len(constraints) + [0.0]),
                     bounds=(0, 1), method="highs",
                     options={"primal_feasibility_tolerance": 1e-9,
                              "dual_feasibility_tolerance": 1e-9})
    if not result.success:
        raise RuntimeError(result.message)
    probabilities = np.maximum(result.x, 0)
    offset = 0
    for group in policy_groups:
        subset = slice(offset, offset + len(group))
        probabilities[subset] /= max(1., probabilities[subset].sum())
        offset += len(group)
    excess = float(deficit @ probabilities) + 1e-15
    success = float(p @ probabilities)
    if excess > 0:
        # Mix with the same relay's ceiling filters to repair any tiny
        # deficit from optimization or double precision.
        ceiling_points = np.array([group[1] for group in policy_groups if len(group) > 3])
        baseline_p, baseline_q = ceiling_points.sum(axis=0)
        slack = baseline_q - fidelity * baseline_p - 1e-15
        fraction = excess / (excess + slack)
        success = (1 - fraction) * success + fraction * baseline_p
    return success


def verify(mu, gaps, include_cayley_12=False):
    target_ceiling = (1 + 2*mu) / 3
    print(f"Squared hidden overlap = {mu:.6f}; ceiling = {target_ceiling:.12f}")
    for name, u in analyzers(include_cayley_12).items():
        eye = np.eye(7)
        assert np.linalg.norm(u.conj().T @ u - eye) < 1e-12
        matched = uniform = tagged = tagged_upper = 0
        policies = []
        grid = np.unique(np.concatenate([
            [0], np.geomspace(1e-5, .1, 35), np.linspace(.1, 1, 30)
        ]))
        for modes in itertools.combinations_with_replacement(range(len(u)), 3):
            p, q = record_terms(u, modes)
            clean = p @ q.T
            exact = 3 * np.linalg.svd(clean, compute_uv=False)[-1] ** 2
            matched += exact
            v, w = record_terms(u, modes, UNIFORM)
            uniform += 3 * np.linalg.svd(v @ w.T, compute_uv=False)[-1] ** 2
            ceiling = None
            if exact > 1e-12:
                ceiling = ceiling_filter(p, q)
                a, b, t, upper = ceiling
                pa, score = protocol(a @ p, b @ q, mu)
                assert abs(pa - t) < 1e-11 and abs(score - pa*target_ceiling) < 1e-11
                assert pa <= exact + 1e-11
                tagged += t
                tagged_upper += min(exact, upper)
            else:
                tagged_upper += exact
            policies.append(record_policies(p, q, mu, ceiling, grid))
        probability_check = sum(group[-1, 0] for group in policies)
        assert abs(probability_check - 1) < 1e-12
        print(f"{name}, matched spike {matched:.12f}, matched uniform {uniform:.12f}, "
              f"mismatched ceiling [{tagged:.12f}, {tagged_upper:.12f}] (numerical primal/dual)")
        for gap in gaps:
            print(f"  deficit {gap:.6g} acceptance {linear_acceptance(policies, target_ceiling-gap):.12f}")
        if name == "Weighted W":
            assert abs(matched - 0.024) < 1e-12 and abs(tagged - 0.024) < 1e-12
            h = np.sqrt(np.prod(SPIKE) / 27)
            for r in [1, 1.1, 1.3, 2.0]:
                m = h*(np.eye(3) + (r - 1) * np.ones((3, 3))/3)
                p, q = protocol(np.eye(3), m.T, mu)
                assert abs(27*p - 0.008*(2 + r*r)) < 1e-12
                assert abs(q/p - target_ceiling*(2+r)**2/(3*(2+r*r))) < 1e-12


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mu", type=float, default=0.8)
    parser.add_argument("--gaps", type=float, nargs="+", default=[1e-5, 1e-4, 1e-3, 1e-2])
    parser.add_argument("--include-cayley-12", action="store_true")
    args = parser.parse_args()
    if not 0 < args.mu < 1:
        parser.error("squared hidden overlap must be strictly between zero and one")
    if any(gap <= 0 for gap in args.gaps):
        parser.error("fidelity deficits must be positive")
    verify(args.mu, args.gaps, args.include_cayley_12)
