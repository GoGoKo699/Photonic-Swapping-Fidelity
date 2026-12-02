# Verification

From the repository root, run:

```bash
python3 -m pip install numpy
python3 verification/run_all.py
```

| Check | Evidence |
| --- | --- |
| [Two-photon count effects](check_two_photon.py) | Completeness and the branch negativity bound for 1,488 fixed-seed configurations in dimensions two through five. The five acceptance points test the upper envelope and saturation by the balanced analyzer. The tests use matched uniform and nonuniform Schmidt spectra, positive and negative exchange, and extra vacuum modes. |
| [Ancillary photon counts](../tools/verify_ancillary.py) | Checks the normalized count weights and fidelity formulas for the attaining ancillary circuits. |

The verification treats one ideal two-link preparation as one attempt. It uses NumPy for complex matrix arithmetic and eigenvalues in the two-photon test. Numerical cases test normalizations and finite examples. The [two-photon proof](../science/two-photon-frontier.md) and [ancillary proof](../science/ancillary-photons.md) establish the general bounds.
