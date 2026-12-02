# Optical and operational model

## Sources and accessible modes

Two pure links connect remote registers $`R_A,R_B`$ to photons at a central station. There is exactly one photon from each link. In known Schmidt rail bases the two links are

```math
\sum_{a=1}^d \sqrt{\lambda_a} |a\rangle_{R_A}|a\rangle_{A},
\qquad
\sum_{b=1}^d \sqrt{\nu_b} |b\rangle_{R_B}|b\rangle_{B}.
```

The photonic rail blocks $`A`$ and $`B`$ are disjoint input mode sets. The spectra are probability vectors and may contain zero entries. The matched-spectrum result assumes $`\lambda=\nu`$ after a known relabeling of the rails. It allows nonuniform spectra.

Each photon carries an additional hidden mode. Its Hilbert space is the same for both photons. Source labels identify the slots in their joint hidden input state $`\sigma`$, which is independent of the logical rails and remote registers. The exchange parameter is

```math
\mu=\mathrm{Tr}(S\sigma),
```

where $`S`$ exchanges the hidden states in the two slots. For independently prepared pure hidden states $`u,v`$, this is $`|\langle u|v\rangle|^2`$. Independent mixed hidden states give $`\mathrm{Tr}(\sigma_A\sigma_B)`$. A correlated hidden state may give negative $`\mu`$. The formulas use $`|\mu|`$ for signed exchange with known sign. Calibration of that sign and of the input rail bases is part of the access model.

## Central station

The station uses arbitrary passive interferometers on the accessible modes, vacuum input modes, and ideal destructive detectors that resolve the photon count in each measured accessible mode. The same single-particle unitary acts on every hidden mode. Detectors sum over hidden modes. A later interferometer may depend on earlier observed counts and may couple surviving modes to fresh vacuum modes. Classical randomness and fractional acceptance are allowed. Temporal or spectral mode selection, hidden-mode-resolved counts, nonvacuum optical ancillas, and nondestructive intermediate number measurements change the vacuum-only model.

A complete record includes all count outcomes. Early rejection or early acceptance can be represented by counting the remaining photons and grouping records. When those additional counts are ignored, the resulting state is the sum of the fine-grained states. The remote stations receive the herald and can correct locally using the record and calibrated parameters. The frontier upper bounds also permit finite-round endpoint local operations and classical communication, with all failed branches charged and the final registers of dimension $`d`$ when evaluating the singlet fraction.

## What is optimized

For record $`y`$, write $`K_y`$ for the unnormalized remote output after any endpoint correction and $`p_y=\mathrm{Tr} K_y`$. The probability of accepting the supplied pair of links is $`A=\sum_{y\text{ accepted}}p_y`$. The homogeneous negativity and singlet-fraction witness use

```math
\mathcal N(K)=\frac{\Vert K^{T_B}\Vert _1-\mathrm{Tr}K}{2},
\qquad |\Phi_d\rangle=\frac1{\sqrt d}\sum_{a=1}^d|a,a\rangle.
```

We optimize $`\sum_y\mathcal N(K_y)`$ and $`\sum_y \langle \Phi_d|K_y|\Phi_d\rangle`$ separately over accepted records. Dividing by $`A>0`$ gives the average conditional figures of merit. At $`A=0`$, the weighted quantities are zero and the conditional quantities are undefined. The matched-spectrum construction can also attain both figures after correcting and erasing the record.

The supplied-ancilla model is a separate extension. Its sole potentially mismatched photon has hidden state $`\sqrt\mu u+\sqrt{1-\mu} w`$ with $`w\perp u`$ and $`0\leq\mu\leq 1`$. The other link photon and all supplied ancillary photons occupy hidden mode $`u`$. The supplied ancillas occupy a sector with a fixed total photon number, are independent of the two links, and occupy input modes disjoint from both logical rail blocks. This replaces the general two-photon exchange model with a specific many-photon preparation. The quoted photon cost counts all supplied photons and attempts. Fock state preparation, synchronization, and detector inefficiency are separate physical costs.
