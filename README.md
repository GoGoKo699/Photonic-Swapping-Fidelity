# Photonic Swapping Fidelity

**Can a passive Bell analyzer undo mismatch between two photons by accepting fewer clicks?** With two input photons and detectors that cannot read the mismatched mode, the best conditional Bell fidelity is $`\tfrac{1+\mu}{2}`$, where $`\mu`$ is the squared overlap of their hidden modes. A balanced analyzer reaches that fidelity on half of all attempts. Restricting acceptance further leaves the same ceiling.

Supplying perfectly matched auxiliary photons changes the bound. If one logical photon has overlap $`\mu`$ with the common mode of all the other photons, the maximum conditional Bell fidelity for any total photon count $`N\ge 2`$ is

```math
F_{\max}(N,\mu)=\frac{\mu N+1-\mu}{\mu N+2(1-\mu)}.
```

For even $`N`$, two matched Fock states and one three-port interferometer per rail attain this bound. A separate construction covers odd counts. At fixed $`0<\mu<1`$, the probability of the chosen herald tends to $`\mu/(8e^2)`$. Counting failures, the ideal prepared-photon cost of reaching infidelity $`\epsilon`$ is of order $`1/\epsilon`$. For example, at $`\mu=0.8`$ the two-photon fidelity ceiling is $`0.9`$. Eight photons give $`F=0.9706`$ on the specified Fock-state herald, which occurs on about 1.89% of attempts.

## One auxiliary photon for two qutrit links

For two links with squared Schmidt weights `(0.8, 0.1, 0.1)`, the [one-auxiliary qutrit analysis](science/qutrit-one-auxiliary.md) gives the exact matched frontier for a fixed analyzer and an adaptive optical upper bound of 10.4830% at unit fidelity. A fixed twelve-mode witness certifies 3.4283% to the displayed precision. [Quantum-Repeater-Cut-Law](https://github.com/GoGoKo699/Quantum-Repeater-Cut-Law) supplies the unrestricted-helper frontier and its exact benchmark of 12%.

With one mismatched signal of squared hidden-mode overlap $`\mu`$, the qutrit fidelity ceiling is $`(1+2\mu)/3`$. A semidefinite program gives the exact acceptance at that ceiling for a fixed analyzer. A rail-separated tritter circuit attains 2.4% and a separate twelve-mode construction certifies at least 2.8395%, counting every endpoint filter failure.

## Read the science

| Question | Account |
| --- | --- |
| What does the analyzer see? | [Sources, hidden modes, and charged resources](science/model.md) |
| What is the best fidelity at a given acceptance? | [Exact two-photon frontier](science/two-photon-frontier.md) |
| How do matched auxiliary photons help? | [Photon-count bound and attaining circuit](science/ancillary-photons.md) |
| What does one auxiliary photon achieve for qutrit links? | [Fixed-analyzer frontiers and optical converse](science/qutrit-one-auxiliary.md) |
| What does detector loss do to the cost? | [Resource accounting and interpretation](science/interpretation.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [science index](science/README.md) connects the two proofs. The two-photon result also covers equal Schmidt spectra in higher dimensions. It gives the exact frontier for the acceptance-weighted singlet fraction and negativity.

## Study and verify

The [30 milestones](learning/MILESTONES.md) build from passive mode transformations and hidden labels to the converses and the Fock-state circuit. The [educational bridge](learning/ANCHOR_BRIDGE.md) connects the optical model to Kok and coauthors’ review and the qutrit endpoint filters to Watrous’s *The Theory of Quantum Information*, the common reference for the paired qutrit analysis. The [reading guide](llms.txt) gives theorem and reproduction routes.

See [verification](verification/README.md) for runnable checks of the two-photon frontier and ancillary construction. The proofs cover arbitrary allowed interferometers. The finite checks test specific instances and normalization.

## Scope

The center receives exactly the stipulated photons on each counted attempt. Its optics act on the logical rails while preserving the hidden mode, and its number detectors do not resolve that mode. The ancillary construction uses supplied, mode-matched Fock states and requires all center photons to be counted. Perfect detection gives the positive asymptotic herald rate. At detector efficiency $`\eta`$, its rate acquires a factor $`\eta^N`$.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
