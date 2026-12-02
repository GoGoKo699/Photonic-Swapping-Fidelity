# Verification

From the repository root, run:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

| Check | Evidence |
| --- | --- |
| [Two-photon count effects](check_two_photon.py) | Completeness and the branch negativity bound for 1,488 fixed-seed configurations in dimensions two through five. The five acceptance points test the upper envelope and saturation by the balanced analyzer. The tests use matched uniform and nonuniform Schmidt spectra, positive and negative exchange, and extra vacuum modes. |
| [Ancillary photon counts](../tools/verify_ancillary.py) | Checks the normalized count weights and fidelity formulas for the attaining ancillary circuits. |
| [Matched qutrit frontier](qutrit/verify_matched_frontier.py) | Enumerates complete photon counts and solves the Schmidt-cap optimization for W, Fourier-7 and the fixed nine-mode analyzer. |
| [Exact rational yields](qutrit/verify_nine_exact.py) and [grouped-analyzer ceiling certificates](qutrit/verify_structured_ceiling.py) | Verify orthogonality and per-record singular-value bounds for the fixed Cayley and grouped witnesses. |
| [Calibrated mismatch](qutrit/verify_mismatch.py) and [grouped filters](qutrit/verify_structured_near.py) | Compute the ceiling using primal and dual bounds and test explicit filters just below the ceiling. The mismatch check defaults to $`\mu=0.8`$ and accepts `--mu` to change it. |

The verification treats one ideal two-link preparation as one attempt and charges all relay rejects and local filter failures. Numerical cases test normalizations and finite examples. The [two-photon proof](../science/two-photon-frontier.md), [ancillary proof](../science/ancillary-photons.md) and [qutrit proof](../science/qutrit-one-auxiliary.md) establish the general bounds.
