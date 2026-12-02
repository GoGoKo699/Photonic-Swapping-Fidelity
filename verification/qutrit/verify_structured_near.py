"""Check achieved one-sided-filter policies below the mismatch ceiling."""

import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from scipy.sparse import lil_matrix

from verify_matched_frontier import count_matrices, w_analyzer
from verify_structured_ceiling import rational_analyzer


def w_analytic(gap, mu):
    fidelity_ceiling = (1 + 2 * mu) / 3
    r = 1 / (6 * mu) + 1 / (2 * fidelity_ceiling)
    m = np.array([0, 1., -1.]) / np.sqrt(2)
    projector = np.outer(m, m)
    diagonal = np.diag(np.diag(projector))
    h = np.eye(3) - ((diagonal - np.eye(3) / 3) / mu + (projector - diagonal) / fidelity_ceiling) / r
    norm_square = np.sum(h**2)
    a = 1 - gap * r * norm_square
    b = -6 * gap * r
    c = -3 * gap * r
    u = (-b + np.sqrt(b*b-4*a*c))/(2*a)
    return 0.01 * (1 + 2*u + u*u*norm_square/3), u


def endpoint_policy(matrix, mu, interpolation):
    values, basis = np.linalg.eigh(matrix @ matrix.conj().T)
    values = np.maximum(0, values)
    if values[0] < 1e-15:
        return []
    s = np.sqrt(values[0])
    fidelity_ceiling = (1 + 2 * mu) / 3
    project = np.outer(basis[:, 0], basis[:, 0].conj())
    diagonal = np.diag(np.diag(project))
    diagonal_piece = diagonal - np.eye(3)/3
    offdiag_piece = project-diagonal
    r = np.sum(np.abs(diagonal_piece)**2)/mu + np.sum(np.abs(offdiag_piece)**2)/fidelity_ceiling
    h = np.eye(3)-(diagonal_piece/mu + offdiag_piece/fidelity_ceiling)/r
    inverse_sqrt = (basis * (1/np.sqrt(values))) @ basis.conj().T
    options = [(0.,0.)]
    for u in interpolation:
        tangent = s * (np.eye(3)+u*h)
        tangent /= max(1., np.linalg.norm(inverse_sqrt @ tangent, 2))
        # Also try equal clipping from the exact optimum up to the unfiltered matrix.
        clipping_mass = values[0] + u * (values[-1]-values[0])
        x = (basis * np.sqrt(np.minimum(values, clipping_mass))) @ basis.conj().T
        for output in (tangent, x):
            p = np.sum(np.abs(output)**2)
            diag = np.diag(output)
            offdiag = output - np.diag(diag)
            loss = mu * np.sum(abs(diag-diag.mean())**2) + fidelity_ceiling*np.sum(abs(offdiag)**2)
            options.append((p, loss))
    return np.array(options)


def primitive_frontier(unitary, mu, gaps):
    groups=[]
    interpolation = np.r_[0, np.geomspace(1e-5, 0.1, 220), np.linspace(.1,1,60)]
    for _, matrix in count_matrices(unitary, np.array([.8,.1,.1])):
        policies = endpoint_policy(matrix, mu, interpolation)
        if len(policies):
            groups.append(policies)
    values=np.concatenate(groups)
    p, loss = values.T
    constraints = lil_matrix((len(groups)+1,len(p)), dtype=float)
    start=0
    for i, group in enumerate(groups):
        constraints[i,start:start+len(group)]=1
        start+=len(group)
    for gap in gaps:
        if gap == 0:
            exact = sum(group[1, 0] for group in groups)
            print(f"gap 0: P={exact:.12f}")
            continue
        constraints[-1,:] = 1e5 * (loss-(gap - 1e-9)*p)
        optimum=linprog(-p,A_ub=constraints.tocsr(),b_ub=np.r_[np.ones(len(groups)),0.],bounds=(0,1),
                        options={"primal_feasibility_tolerance":1e-9})
        assert optimum.success
        acceptance = p @ optimum.x
        realised_gap = loss @ optimum.x / acceptance
        assert realised_gap <= gap
        print(f"gap {gap:.8g}: P={acceptance:.12f}, realised gap={realised_gap:.12f}")


if __name__ == "__main__":
    mu=.8
    gaps=[0,1e-5,1e-4,1e-3,1e-2]
    print("W")
    primitive_frontier(w_analyzer(), mu, gaps)
    for gap in gaps:
        print("analytic W",gap,*w_analytic(gap, mu))
    witnesses=json.loads(Path(__file__).with_name("structured_analyzers.json").read_text())
    for witness in witnesses:
        print(witness["output_group_sizes"])
        analyzer=np.array(rational_analyzer(witness), dtype=float)[:, :7]
        primitive_frontier(analyzer, mu, gaps)
