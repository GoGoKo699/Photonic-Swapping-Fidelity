import itertools
import numpy as np

rng = np.random.default_rng(20261202)
tolerance = 2e-12

def effects(unitary, lam, nu, mu):
    d = len(lam)
    a = unitary[:, :d].conj() * np.sqrt(lam)
    b = unitary[:, d:2*d].conj() * np.sqrt(nu)
    for i, j in itertools.combinations_with_replacement(range(len(a)), 2):
        r = np.kron(a[i], b[j])
        s = np.kron(a[j], b[i])
        factor = 1 + (i == j)
        k = (
            np.outer(r, r.conj()) + np.outer(s, s.conj())
            + mu * (np.outer(r, s.conj()) + np.outer(s, r.conj()))
        ) / factor
        yield k

def negativity(effect, d):
    partial_transpose = effect.reshape(d, d, d, d).transpose(0, 3, 2, 1)
    eigenvalues = np.linalg.eigvalsh(partial_transpose.reshape(d*d, d*d))
    return -np.minimum(eigenvalues, 0).sum()

def max_negativity(effects, acceptance):
    remaining = acceptance
    total = 0.0
    for p, neg in sorted(effects, key=lambda v: v[1]/v[0], reverse=True):
        accepted = min(p, remaining)
        total += accepted * neg / p
        remaining -= accepted
    return total

configs = 0
for d in (2, 3, 4, 5):
    splitter = np.kron(np.array([[1, 1], [1, -1]]) / np.sqrt(2), np.eye(d))
    for spectrum in (np.ones(d)/d, rng.dirichlet(np.ones(d))):
        threshold = 1 - np.dot(spectrum, spectrum)
        for mu in (-1.0, -0.37, 0.0, 0.4, 0.87, 1.0):
            for sample in range(31):
                if sample == 30:
                    unitary = splitter
                else:
                    m = 2*d + sample%4
                    unitary, _ = np.linalg.qr(
                        rng.normal(size=(m, m)) + 1j*rng.normal(size=(m, m))
                    )
                matrices = list(effects(unitary, spectrum, spectrum, mu))
                assert np.allclose(sum(matrices), np.diag(np.kron(spectrum, spectrum)))
                outcomes = [(np.trace(e).real, negativity(e, d)) for e in matrices]
                assert all(n <= abs(mu)*p/2 + tolerance for p, n in outcomes)
                positive = [(p, n) for p, n in outcomes if p > tolerance]
                for acceptance in (0.01, threshold/2, threshold, (threshold+1)/2, 1):
                    maximum = abs(mu)/2 * min(acceptance, threshold)
                    value = max_negativity(positive, acceptance)
                    assert value <= maximum + tolerance
                    if sample == 30:
                        assert abs(value - maximum) < tolerance
                configs += 1
print(f"{configs} configurations, 5 acceptance rates each. Branch and total negativity bounds verified. Matched beam splitters saturate.")
