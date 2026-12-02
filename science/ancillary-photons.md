# Matched ancillary photons and Bell fidelity

Two ideal qubit Bell pairs supply one dual-rail photon each to a relay. The relay photon in port A has probability $`\mu`$ of occupying a common hidden mode $`u`$ and probability $`1-\mu`$ of occupying an orthogonal private mode $`w`$`. The other relay photon and every ancillary photon occupy `$`u`$`. The labels are independent of the logical rails, and the ancillary input is independent of the two Bell pairs. The relay starts with `$`N\ge 2`$ photons, including the two signal photons, in disjoint signal and ancillary input modes. It uses passive interferometry acting identically on the hidden modes and photon-number-resolving detectors that report total occupation per accessible mode. A coherent superposition of $`u`$ and $`w`$ for photon A gives the same relay effects, since the two hidden-number sectors stay orthogonal throughout the experiment.

For every positive-probability herald and a maximally entangled qubit target, the fidelity of the remote state after the herald and any outcome-dependent local correction satisfies

```math
F\le \frac{\mu N+1-\mu}{\mu N+2(1-\mu)}.
```

At every even $`N=2k`$`, two independent three-port interferometers and a pair of `$`(k-1)`$`-photon Fock states attain this bound with a success probability that tends to `$`\mu/(8e^2)`$`. Separate constructions attain the fidelity bound at odd `$`N`$.

## Converse from the two hidden-number sectors

Fix a full detector record with accessible occupations $`n_i`$`, so `$`\sum_i n_i=N`$`. Choose a pure ancillary input first. In the private-mode sector, the detector record admits one amplitude vector `$`r_i`$ on the two remote qubits for each output mode $`i`$ that could hold the $`w`$ photon. These vectors include the $`1/2`$ amplitude factor from the two Bell pairs. Each $`r_i`$ is a product vector. Fixing the private photon's assignment leaves a one-photon amplitude for port A and an independent counting amplitude for port B and the common-mode ancillary inputs. Tracing the orthogonal hidden records gives the unnormalized remote state

```math
R_w=\sum_{i:n_i>0}|r_i\rangle\langle r_i|.
```

The second-quantized relabeling operator

```math
T=\sum_i a_{i,u}^\dagger a_{i,w}
```

commutes with every hidden-mode-independent passive interferometer. At the input it maps the normalized private-mode state to the normalized common-mode state, because the port-A rails initially contain no common-mode photons. The term that relabels the private photon at output $`i`$ has amplitude $`\sqrt{n_i}`$. The operator preserves the reported occupation record, giving

```math
R_u=|s\rangle\langle s|,
\qquad s=\sum_{i:n_i>0}\sqrt{n_i} r_i.
```

For adaptive passive circuits, model each destructive count by measuring the occupation of a mode and setting that mode aside. Future interferometers act only on the remaining modes. Each complete count history fixes the sequence of interferometers. The occupation projectors for the history and the interferometers along it commute with the relabeling operator on all modes, including the counted modes that have been set aside. Given a complete assignment of the private photon in that history, all projectors and optical transformations factor by species. This gives the same relabeling relation and product-vector property. Classical rejection or randomized acceptance can be decomposed into the resulting fine records.

For a maximally entangled target $`B`$`, the product-vector overlap bound gives `$`|\langle B|r_i\rangle|^2\le \Vert r_i\Vert ^2/2`$. Therefore

```math
\langle B|R_w|B\rangle\le \frac{\mathrm{Tr}R_w}{2},
\qquad
\langle B|R_u|B\rangle
\le N\sum_i|\langle B|r_i\rangle|^2
\le \frac{N}{2}\mathrm{Tr}R_w.
```

Write $`b=\mathrm{Tr}R_w`$ and $`z=\langle B|R_u|B\rangle`$`. A positive-probability herald with `$`0\le\mu<1`$ has $`b>0`$`, since `$`R_w=0`$ forces every $`r_i=0`$ and hence $`R_u=0`$`. The unnormalized remote state is `$`R=\mu R_u+(1-\mu)R_w`$`. Since `$`\mathrm{Tr}R_u\ge z`$,

```math
\frac{\langle B|R|B\rangle}{\mathrm{Tr}R}
\le \frac{\mu z+(1-\mu)b/2}{\mu z+(1-\mu)b}
\le \frac{\mu N+1-\mu}{\mu N+2(1-\mu)}.
```

The last step uses monotonicity in $`z/b`$ and $`z/b\le N/2`$`. At `$`\mu=1`$ the bound is simply $`F\le1`$. Each fixed target and fine record obeys the inequality, so classically combining records or using mixed ancillary states preserves it. A product Kraus operator at the endpoints maps the relabeling relation to the same relation for new product vectors. Refining an outcome-dependent local protocol by its Kraus and communication branches therefore preserves the fidelity bound for each individual swap.

## Constant-rate Fock construction for even photon number

On each logical rail $`r\in\{0,1\}`$`, let `$`a_r,b_r`$ be the signal input modes and put $`k-1`$ ancillary photons in a third mode $`c_r`$. Build a lossless three-port interferometer with monitored output row

```math
e_r=\sqrt{x} a_r+\sqrt{x} b_r+\sqrt{1-2x} c_r,
\qquad x=\frac{1}{2k}.
```

This row has unit norm and can be completed with two orthonormal rows. The two rail interferometers operate independently. Accept if $`e_0,e_1`$ each contain $`k`$ photons. The total of $`2k`$ detected photons fixes the counts in the other outputs to zero. Conservation of photon number per rail selects the two logical configurations $`01`$ and $`10`$.

For either selected logical input with both signal photons in $`u`$`, each rail contributes a factor `$`\sqrt{kx}(1-2x)^{(k-1)/2}`$`. The factor `$`\sqrt{k}`$ comes from putting a signal photon into an output already containing $`k-1`$ photons in the same hidden mode. The two logical input amplitudes add coherently. When photon A is in $`w`$`, its rail loses the `$`\sqrt{k}`$ factor, and the two assignments of that photon become orthogonal hidden records. With $`t=k^2x^2(1-2x)^{2k-2}`$, the unnormalized remote states are

```math
R_u=\frac{t}{4} (|01\rangle+|10\rangle)(\langle01|+\langle10|),
\qquad
R_w=\frac{t}{4k} (|01\rangle\langle01|+|10\rangle\langle10|).
```

The factor $`1/4`$ is the probability weight of each logical input in the two-pair state. The accepted fidelity with $`|\Psi^+\rangle`$ and the unconditional acceptance probability are

```math
F=\frac{\mu k+(1-\mu)/2}{\mu k+1-\mu},
\qquad
p=\frac{(1-1/k)^{2k-2}}{8}\left(\mu+\frac{1-\mu}{k}\right).
```

For $`k=1`$ the power is interpreted as one, since the ancillary modes are vacant. At fixed $`0<\mu<1`$`, the infidelity is asymptotic to `$`(1-\mu)/(\mu N)`$`, and `$`p\to\mu/(8e^2)`$`. For example, `$`\mu=1/2`$ and $`N=8`$ give $`F=0.9`$ at an acceptance probability of 1.39046%. With two photons the fidelity bound at this overlap is $`0.75`$.

## Exact fidelity at odd photon number

For odd $`N\ge7`$`, choose three nearly equal occupation counts `$`n_0,n_1,n_2`$ that sum to $`N`$`. Each is at least two, and the longest count is shorter than the sum of the other two. A triangle with these side lengths provides unit vectors `$`v_i=(\cos 2\theta_i,\sin 2\theta_i)`$ with $`\sum_i n_i v_i=0`$`. The real unit vectors `$`t_i=(\cos\theta_i,\sin\theta_i)^{\mathsf T}`$ then satisfy $`\sum_i n_i t_i t_i^{\mathsf T}=NI/2`$.

Take three selected output rows. In row $`i`$`, the two signal ports each have covector `$`\alpha t_i^{\mathsf T}`$`, and the ancillary columns form the diagonal block `$`\gamma I_3`$`, where `$`\alpha^2=1/(3N)`$ and $`\gamma^2=1-2/N`$`. The Gram matrix of the two signal blocks is `$`2\alpha^2 TT^{\mathsf T}`$`, with `$`T`$ the matrix of rows $`t_i^{\mathsf T}`$`. Its norm is at most `$`2\alpha^2\Vert T\Vert _{\mathrm F}^2=2/N`$`. Thus the selected row block has Gram matrix at most `$`I_3`$ and extends to a unitary with vacuum inputs.

In the three ancillary source modes prepare

```math
|\mathrm{anc}\rangle=\frac{1}{\sqrt{Z}}
\sum_i \sqrt{\frac{n_i}{n_i-1}} |n-2e_i\rangle,
\qquad Z=\sum_i\frac{n_i}{n_i-1}.
```

Here $`e_i`$ is the unit occupation vector with one photon in slot $`i`$`. Accept if the counts in the three selected outputs equal `$`n`$`. The ancillary columns are diagonal on those outputs, so the term `$`|n-2e_i\rangle`$ can contribute only when both signal photons reach output $`i`$`. In the private sector the common signal photon acquires the factor `$`\sqrt{n_i-1}`$ there. Including the coefficient from the ancillary state and the Bell-pair factor gives

```math
r_i=g\sqrt{n_i} |t_i\rangle|t_i\rangle,
\qquad g=\frac{\alpha^2\gamma^{N-2}}{2\sqrt{Z}}.
```

The common-sector vector is $`g\sum_i n_i |t_i\rangle|t_i\rangle=(gN/\sqrt2)|\Phi^+\rangle`$. The fidelity upper bound is attained and the common-sector acceptance is

```math
p_u=\frac{(1-2/N)^{N-2}}{72Z}\ge \frac{1}{432e^2}.
```

The inequality uses $`Z\le 6`$ and $`(1-2/N)^{N-2}\ge e^{-2}`$`. Thus the total acceptance is at least `$`\mu/(432e^2)`$ along this odd sequence. The ancillary input is a coherent superposition of three source occupations.

For the remaining cases $`N=3,5`$`, use `$`N`$ measured outputs and accept one photon in each. Let $`u_j=(|0\rangle+e^{2\pi i j/N}|1\rangle)/\sqrt{2}`$ for $`0\le j<N`$`. These logical qubit vectors satisfy `$`\sum_j |u_j\rangle\langle u_j|=NI/2`$`. Use `$`N`$ ancillary source modes $`C_j`$, with the pure state

```math
|\mathrm{anc}\rangle=\binom{N}{2}^{-1/2}\sum_{i<j}|1_{\{0,\ldots,N-1\}\setminus\{i,j\}}\rangle_C .
```

Each basis vector has one photon in every ancillary input except the omitted pair. The single-photon amplitudes to selected output $`j`$ are

- Signal A gives $`a_j=\delta\langle u_j|`$.
- Signal B gives $`b_j=\delta\left((N-1)^{-1}\sum_\ell\langle\overline{u_\ell}|-\langle\overline{u_j}|\right)`$.
- Ancillary input $`C_i`$ gives $`\gamma \delta_{ij}`$.

Here $`\overline{u_j}`$ is complex conjugation in the computational basis, $`\gamma=1/2`$ and $`\delta=1/(2\sqrt{N})`$`. The unscaled row matrix for B is obtained by applying `$`(J-I)^{-1}`$ to the row matrix with rows $`\langle\overline{u_j}|`$`, where `$`J`$ is the all-ones matrix. Its norm is at most $`\sqrt{N/2}`$`, since `$`(J-I)^{-1}`$ has norm one. The unscaled row matrix for A also has norm $`\sqrt{N/2}`$`. The selected row block `$`M`$ therefore obeys $`MM^\dagger\le(\delta^2N+\gamma^2)I=I/2`$`. Appending vacuum input columns with block `$`(I-MM^\dagger)^{1/2}`$ gives orthonormal rows, which can be completed to a passive unitary.

When photon A is private and counted at $`i`$`, the accepted event forces B to one of the complementary holes `$`j\ne i`$`. The sum of these B amplitudes is `$`\sum_{j\ne i}b_j=\delta\langle\overline{u_i}|`$`. Applying the relay bras to the Bell pairs prepares the remote vector `$`r_i=h |\overline{u_i}\rangle|u_i\rangle`$`, where `$`h=\delta^2\gamma^{N-2}/(2\sqrt{\binom{N}{2}})`$ includes the two-pair amplitude. These vectors have equal norm and target overlap $`\langle\Phi^+|r_i\rangle=h/\sqrt{2}`$`. Their sum is `$`(Nh/\sqrt{2})|\Phi^+\rangle`$`, which saturates both inequalities in the fidelity bound. The herald probability is `$`Nh^2(\mu N/2+1-\mu)>0`$. This construction uses an ancillary state entangled across its input modes.

The [resource analysis](interpretation.md) derives the supplied-photon cost and the effect of detector losses. For efficiencies $`\eta_N=1-\lambda/N+o(1/N)`$`, the full-detection factor `$`\eta_N^N`$ tends to $`e^{-\lambda}`$.

## Relation to primary work

- Rota and coauthors derive the two-photon fidelity $`(1+V)/2`$ for ideal logical inputs with mode overlap $`V`$ in their polarization analyzer in Appendix B. They also study time-window selection experimentally. [Quantum key distribution with entanglement-swapped photons from a quantum emitter](https://arxiv.org/abs/2610.03351)
- Van den Hoven, Lamers and Renema compare finite fusion schemes under collective and single-photon distinguishability errors. Their altered Grice circuit with three Bell-pair ancillas improves average fidelity in the collective model. Their conclusion identifies simultaneous optimization of fidelity and success probability as an open direction. [Photonic fusion operations transform partial distinguishability](https://arxiv.org/abs/2609.01019)
- Bayerbach, D’Aurelio and Barz use a two-photon polarization NOON ancillary state to boost Bell-label acceptance in an entanglement-swapping experiment. The experiment reports a higher acceptance rate and a lower average swapped-state fidelity for its boosted scheme. [Boosted Entanglement Swapping](https://arxiv.org/abs/2611.05497)
- The occupation enhancement used by each rail follows standard bosonic bunching. Spagnolo and coauthors give the full-bunching probability ratio and analyze its modification with one partially distinguishable photon. [General rules for bosonic bunching in multimode interferometers](https://arxiv.org/abs/1305.3188)
