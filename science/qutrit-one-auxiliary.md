# One auxiliary photon in qutrit swapping

Two supplied pure links have squared Schmidt weights $`\lambda=(0.8,0.1,0.1)`$. Each sends one photon to the relay in three logical rails. A third photon enters an independent ancillary input. The relay can use passive optics, vacuum input modes, and destructive photon-number-resolving counts. Its optics and detectors cannot resolve a photon's hidden mode. The endpoints act after the complete relay record. An attempt starts with the two links and the ancillary photon supplied. The acceptance probability $`p`$ includes all relay rejects and endpoint filter failures. The conditional fidelity $`F`$ is the overlap with $`|\Phi_3\rangle=\sum_i|ii\rangle/\sqrt3`$ after the announced endpoint corrections, averaged across all accepted records.

## Matched photons

An occupied input isometry has blocks $`[A\ B\ g]`$ for the two signals and the ancillary orbital. Let $`D=\operatorname{diag}(\sqrt\lambda)`$. For three one-count output slots $`S`$, define $`C_{ii}=0`$ and $`C_{ij}=g_k`$ for distinct $`i,j,k\in S`$. The unnormalized remote coefficient matrix is

```math
M_S=D A_S^{\mathsf T} C B_S D,\qquad
\det M_S=2\left(\prod_i\lambda_i\right)\det A_S\det B_S\prod_{i\in S}g_i.
```

The matrix follows by assigning each input photon to a different count slot and summing the six amplitudes. For repeated slots enumerate the same six assignments with repeated rows and divide by $`\sqrt{\prod_i n_i!}`$. Grouping by the output slot of the first signal expresses $`M`$ as one rank-one term per distinct occupied slot, so repeated-mode records have rank at most two. The probabilities are the squared Frobenius norms of these unnormalized matrices and sum to one over a complete count tree.

### Exact frontier for a fixed relay experiment

For one relay record let $`\ell_1\ge\ell_2\ge\ell_3`$ be the squared singular values of $`M`$. At accepted mass $`p_r\le\sum_i\ell_i`$, choose a cap $`t`$ such that $`x_i=\min(\ell_i,t)`$ and $`\sum_i x_i=p_r`$. The optimal fidelity numerator on that record is

```math
w_r(p_r)=\frac{1}{3}\left(\sum_i\sqrt{\min(\ell_i,t)}\right)^2.
```

A one-sided diagonal contraction in Schmidt coordinates makes this output and a local unitary aligns its Schmidt vectors with the target. To see optimality for endpoint LOCC, refine each accepted branch by its local Kraus outcomes, order its unnormalized Schmidt masses, and sum the ordered masses to a vector $`y`$. The Vidal tail inequalities bound every tail of $`y`$ by the corresponding tail of $`\ell`$. Concavity and homogeneity of $`(\sum_i\sqrt{y_i})^2/3`$ bound the pooled numerator by this expression evaluated at $`y`$. The cap vector is majorized by every feasible $`y`$. Indeed, every prefix extending to or beyond the last capped coordinate has the smallest possible sum by the corresponding tail constraint. A smaller prefix before that coordinate would force the unused entries of the capped block below the cap, contradicting the prefix bound for the entire block. The Schur-concavity of the numerator then gives the result. Zero singular values require no special filter.

The exact fixed-relay frontier is the solution of

```math
\max \sum_r p_r\quad\text{subject to}\quad
\sum_r w_r(p_r)\ge F\sum_r p_r,\qquad 0\le p_r\le\|M_r\|_F^2.
```

The functions $`w_r`$ are concave. To compute them by a common marginal weight, on an interval with $`k`$ clipped entries use $`w_r'(p_r)=(k+\sum_{i>k}\sqrt{\ell_i/t})/3`$. Rank-deficient outcomes enter with their own linear segments. At unit fidelity each record accepts $`3\ell_3`$. In particular, accepting every count record as an exact swap amounts to adding up these filter success probabilities, rather than adding up the count probabilities.

| Required $`F`$ | W | Fourier-7 | Fixed nine-mode |
| --- | ---: | ---: | ---: |
| 1 | 1.0000% | 1.2203% | 2.9198% |
| 0.999 | 1.0970% | 1.3386% | 3.1573% |
| 0.990 | 1.3725% | 1.6749% | 3.7967% |
| 0.975 | 1.7141% | 2.0851% | 4.4986% |
| 0.950 | 2.3065% | 2.6873% | 5.4672% |
| 0.900 | 3.9766% | 4.1613% | 7.6787% |

The W analyzer uses three independent tritters and supplies the ancillary photon in a uniform superposition across the three auxiliary rails. The Fourier-7 analyzer uses columns `(1,2,3)` and `(6,5,4)` of the normalized seven-mode DFT for the signals, and column `0` for the auxiliary. The nine-mode analyzer adds two vacuum inputs and is specified by a rational skew matrix through the Cayley transform. Complete enumeration reproduces the W and Fourier-7 uniform-link controls of 11.1111% and 11.5777% (see Üstün et al., §§IV.2–IV.3 and Appendix A-I). For the nine-mode spike-link yield, an exact rational check bounds the probability between `0.02919790209000` and `0.02919790209726`. A separate 12-mode witness with five vacuum inputs certifies at least `0.03428253652194`.

### Converse for all relay-only adaptive optics

For a coefficient matrix define $`G(M)=3|\det M|^{2/3}`$, its unnormalized pure-state G-concurrence. In a complete relay branch, freeze each measured mode and take the product of the later passive transformations, acting as identity on frozen slots. Counts commute past these later transformations. Consequently, even when a different passive isometry is used on every branch, the occupied slot formula above applies to each branch individually.

For a branch with three distinct occupied slots, run the very same count controller in three virtual experiments. With three fermions occupying the A inputs the probability is $`q_A=|\det A_S|^2`$. With three fermions occupying B it is $`q_B=|\det B_S|^2`$. With three bosons in the ancillary orbital it is $`q_g=6\prod_{i\in S}|g_i|^2`$. These are each probability distributions on the same complete history tree, including the zero counts. Their masses on the three-distinct-slot records are at most one. Hölder gives

```math
\sum_S G(M_S)\le B=3(2\prod_i\lambda_i)^{2/3}6^{-1/3}=0.10482965576835587.
```

For a fixed unitary with $`m`$ spatial modes, $`\sum_S q_g\le 6\binom m3/m^3`$ by the elementary symmetric mean inequality. This gives the tighter bounds 8.9014%, 9.2694%, and 9.5828% for seven, nine, and twelve fixed spatial modes. The mode-count correction uses one static isometry and is separate from the adaptive bound.

G-concurrence is bounded on average under the final endpoint filters. For a product Kraus operator $`K_l\otimes L_l`$, the determinant factor is at most $`\operatorname{Tr}(K_l^\dagger K_l)\operatorname{Tr}(L_l^\dagger L_l)/9`$ by AM–GM. Summing and using successful Kraus completeness gives a factor at most one. Also $`G(M)\ge 3z-2p_r`$, where $`p_r=\|M\|_F^2`$ and $`z`$ is the fidelity numerator with any maximally entangled target. To verify the latter inequality, bound $`z`$ by one third of the squared sum of singular values. If the smallest singular value is positive, scale it to one, set $`t=\sqrt{s_1s_2}\ge1`$ and $`x=s_1+s_2\ge2t`$. The difference after rearranging is $`x^2-4t^2+1-2x+3t^{4/3}`$. It increases in $`x`$ and is nonnegative at $`x=2t`$ by weighted AM–GM. The case of a zero singular value follows by continuity. Thus the matched acceptance at required $`F>2/3`$ is at most $`B/(3F-2)`$, further bounded by the [unrestricted-helper frontier](https://github.com/GoGoKo699/Quantum-Repeater-Cut-Law/blob/6d5ce30f3050ceecbdb2049162c45f27da6bae32/science/fidelity-frontier.md). Its exact-yield benchmark is 12%. The demonstrated optical lower and upper bounds at unit fidelity are approximately 3.4283% and 10.4830% over relay-only adaptive optics.

**Sharpness for the G-concurrence sum.** At a stage with $`n`$ photons still in the relay, tap every surviving mode into a fresh vacuum mode with equal reflectivity $`\xi`$ and count the taps. The total tap count is binomial $`(n,\xi)`$, independent of the input and of bosonic versus fermionic statistics. A zero count leaves the normalized state unchanged. Conditional on one tap click, the chosen port is distributed as the diagonal of the trace-one one-particle density matrix in the chosen basis. Select that basis to make the diagonals equal for all three virtual experiments at this history. Such a basis always exists. Combine the two traceless Hermitian differences into one complex matrix, select a unit vector of zero expectation by convexity of the numerical range, and iterate on the traceless compression. The controller computes these virtual states from the known optical design and the observed counts. Repeating taps up to $`L`$ times at each stage and rejecting multihits gives the same virtual probability on every successful three-single-click history. Each stage succeeds with probability

```math
h_n=\frac{n\xi(1-\xi)^{n-1}}{1-(1-\xi)^n}\bigl[1-(1-\xi)^{nL}\bigr].
```

The G-concurrence sum on these histories is $`Bh_3h_2h_1\to B`$ as $`\xi\to0`$ and $`\xi L\to\infty`$. This equality concerns the average entanglement moment. Exact heralded yield depends on the least singular value of each conditional output, so optimal exact acceptance remains open.

## One calibrated hidden-mode mismatch

Only signal A differs. Its hidden mode has squared overlap $`\mu`$ with the common mode of B and the auxiliary. The orthogonal private component is unobserved. In a complete relay record with occupations $`n_i`$, write $`r_i`$ for the endpoint product vector conditioned on the private photon occupying slot $`i`$. In the common sector the vector is $`s=\sum_i\sqrt{n_i}\,r_i`$. In the private sector the state is $`\sum_i |r_i\rangle\langle r_i|`$. The relation follows by relabeling the private photon as common after the counts, supplying the $`\sqrt{n_i}`$ bosonic occupation factor. Relabeling commutes with the optics and with each count projector along a fixed history. It also commutes with the endpoint product filters. Hidden assignments remain mathematical labels throughout.

After a fine successful endpoint branch put $`a=\|s\|^2`$, $`b=\sum_i\|r_i\|^2`$, $`z=|\langle\Phi_3|s\rangle|^2`$, and $`w=\sum_i|\langle\Phi_3|r_i\rangle|^2`$. The squared product overlap bound and the Cauchy–Schwarz inequality give $`z\le3w\le b`$. For $`p_r=\mu a+(1-\mu)b`$ and fidelity numerator $`w_r=\mu z+(1-\mu)w`$, the identity

```math
F_c p_r-w_r=\mu F_c(a-z)+\frac{2\mu(1-\mu)}{3}(b-z)+(1-\mu)(b/3-w),\qquad F_c=\frac{1+2\mu}{3}
```

proves the ceiling branch by branch and after averaging. For $`0<\mu<1`$, equality on a positive-probability branch requires $`a=b=z`$ and $`w=b/3`$. Rank three requires three distinct click slots. Equality in the product overlap and the alignment of the traces force the three corrected matrices to be $`h u_i u_i^\dagger`$ with a common $`h>0`$ and orthonormal $`u_i`$. Their common and private success probabilities are then both $`3h^2`$.

### Exact acceptance at the ceiling for a fixed analyzer

Write the original tagged product matrices as $`x_i y_i^{\mathsf T}`$. Let $`X=[x_1\ x_2\ x_3]`$, $`Y=[y_1\ y_2\ y_3]`$ and $`G_X=X^\dagger X`$, $`G_Y=Y^\dagger Y`$. For one full-rank record, solve the semidefinite program

```math
\max_{t\ge0,\,E\ \mathrm{diagonal}} t\quad\text{subject to}\quad tG_Y^{-1}\preceq E\preceq G_X.
```

The achievable record mass is $`3t`$. Indeed, take $`E=\operatorname{diag}(e_i)`$ and map the columns of $`X`$ to $`\sqrt{e_i}|i\rangle`$, and those of $`Y`$ to $`\sqrt{t/e_i}|i\rangle`$. The Gram constraints make both maps contractions. Conversely, for multiple accepted separable Kraus outcomes $`l`$ with ceiling weights $`3t_l`$, their effects in the input column bases are $`E_l\otimes t_l E_l^{-1}`$. Their sum is bounded above by $`G_X\otimes G_Y`$ by Kraus completeness. Set $`T=\sum_l t_l`$ and take the diagonal matrix $`E_{\rm geo}`$ whose entries are their geometric means with weights $`t_l/T`$. Entrywise weighted AM–GM gives $`E_{\rm geo}\otimes TE_{\rm geo}^{-1}\preceq \sum_l E_l\otimes t_l E_l^{-1}`$. The tensor-product operator norm inequality permits rescaling $`E_{\rm geo}`$ by a positive scalar to satisfy both separate Gram inequalities. One physical product filter therefore attains at least the total probability of any such accepted instrument. Sum the optimum over the full-rank records. If $`G_X`$ is diagonal, the optimum is the matched exact yield, since one may take $`E=G_X`$ and filter only the other endpoint in appropriate bases.

| Analyzer | Matched exact yield | Yield at $`F_c`$ for every $`0<\mu<1`$ |
| --- | ---: | ---: |
| W | 1.0000% | 1.0000% |
| Fourier-7 | 1.2203% | 0.6653% |
| Fixed nine-mode | 2.9198% | 0.8248% |

### An optimal rail-separated analyzer

Keep the three tritters in the W circuit and give the single auxiliary photon squared rail amplitudes $`\lambda=(0.8,0.1,0.1)`$. A full-rank count has one click per rail. Each contributing permutation puts the two signals and the auxiliary in different rails, so its source amplitude is $`\sqrt{\lambda_0\lambda_1\lambda_2}`$. The uniform-link W control scales by $`27\lambda_0\lambda_1\lambda_2`$, giving an exact yield $`3\lambda_0\lambda_1\lambda_2=0.024`$. The A factors for the tagged terms have disjoint supports, so the same one-sided filter attains $`F_c`$ at 2.4% acceptance. A separate twelve-mode analyzer with disjoint A-rail support and mixing on the B and auxiliary inputs certifies at least 2.8395% at $`F_c`$. Its rational witness and filter inequalities are checked by the verifier.

The 2.4% rate is optimal when each rail has its own independent passive analyzer and the auxiliary is a superposition across the three rail blocks. Let $`\xi_k`$ be the auxiliary probability in rail $`k`$. In a one-click-per-rail record, denote the three input amplitudes to its chosen output in each rail by $`A_i,B_i,g_i`$. The off-diagonal entry $`M_{ij}`$ has magnitude $`\sqrt{\lambda_i\lambda_j\xi_k}|A_i B_j g_k|`$ for the remaining rail $`k`$. The diagonal is zero. Strip row and column phases and use diagonal similarity to make the off-diagonal entries symmetric, with magnitudes $`\sqrt{|M_{ij}M_{ji}|}`$. The resulting matrix is a diagonal congruence of $`J-I`$, so it has two negative eigenvalues. Interlacing with the $`i,j`$ principal submatrix bounds the modulus of the less negative eigenvalue by $`\sqrt{|M_{ij}M_{ji}|}`$, and the least singular value of the original matrix is no greater than that eigenvalue modulus. Zero entries follow by continuity. Summing the resulting bound $`3|M_{ij}M_{ji}|`$ over the selected outputs, use $`\sum|A_i B_i|\le1`$ and $`\sum|g_k|^2=1`$. For every $`k`$ this gives $`p\le3\lambda_i\lambda_j\xi_k`$, hence $`p\le3\lambda_0\lambda_1\lambda_2\min_k(\xi_k/\lambda_k)\le0.024`$. Both the matched exact target and the mismatched ceiling require exact concentration in the common sector, so this bounds both yields.

### Acceptance close to the ceiling

At $`\mu=0.8`$, the conditional ceiling is $`13/15`$. The following are achievable acceptance probabilities from record-dependent filter contractions. Away from the ceiling, they are lower bounds on the optimum for each analyzer. They use a finite interpolation grid between the optimum ceiling effects and the identity, plus randomized acceptance with the aggregate fidelity constraint.

| Allowed deficit $`\epsilon=F_c-F`$ | W | Fourier-7 | Fixed nine-mode |
| --- | ---: | ---: | ---: |
| 0 | 1.0000% | 0.6653% | 0.8248% |
| $`10^{-5}`$ | 1.0097% | 0.6699% | 0.8326% |
| $`10^{-4}`$ | 1.0315% | 0.6803% | 0.8502% |
| $`10^{-3}`$ | 1.1059% | 0.7154% | 0.9104% |
| $`10^{-2}`$ | 1.4152% | 0.8524% | 1.1585% |

The weighted W circuit has a closed achievable curve. In corrected coordinates the common-sector matrix for each successful count is proportional to $`J-I`$. Keep the two smaller singular amplitudes at their original value and attenuate the largest to $`r`$ times that value, for $`1\le r\le2`$, with the common-sector correction making the resulting matrix positive. The tagged components remain supported on its individual rows. Across the 27 one-per-rail records this yields

```math
p(r)=0.008(2+r^2),\qquad F(r)=F_c\frac{(2+r)^2}{3(2+r^2)}.
```

The accepted mass on this curve rises from $`0.024`$ as $`0.024\sqrt{2/F_c}\sqrt\epsilon+O(\epsilon)`$. At $`\mu=0.8`$ the grouped twelve-mode construction achieves at least 2.8542%, 2.8847%, 2.9865%, and 3.3727% at the four positive deficits in the table. Its count-conditioned filters are explicitly checked as contractions.

There is a uniform near-ceiling stability bound. For a fixed analyzer or class of relays, let $`P_c`$ be its optimum ceiling acceptance. Set

```math
K=\max\{1/F_c,3/(2\mu)\},\qquad L^2=\frac{3}{\mu F_c}+\frac{(3+\sqrt3)^2}{2\mu(1-\mu)/3}.
```

If $`\sqrt{1-K\epsilon}>L\sqrt\epsilon`$, the optimum at deficit $`\epsilon`$ is bounded by $`P_c/(\sqrt{1-K\epsilon}-L\sqrt\epsilon)^2`$. To see this, expand any collision into three terms by duplicating a slot with the reciprocal square-root weight. This keeps $`b`$ unchanged and writes the common matrix as $`AB^{\mathsf T}`$ with three unit columns of $`A`$. Take a global phase so $`c=\operatorname{Tr}(AB^{\mathsf T})/3=\sqrt{z/3}`$. Then $`B^{\mathsf T}=cA^\dagger+H`$, with $`\|H\|_F^2=b-z`$. Writing $`U=a-z`$ and $`V=b-z`$ gives $`c\|AA^\dagger-I\|\le\sqrt U+\sqrt{3V}`$. The further contractions proportional to $`A^{-1},B^{-1}`$ produce a ceiling event of mass $`3[\sigma_{\min}(A)\sigma_{\min}(B)]^2`$. Its square root is at least $`[\sqrt z-\sqrt{3U}-(3+\sqrt3)\sqrt V]_+`$, including singular records for which the right side vanishes. Summing using reverse triangle and Cauchy–Schwarz inequalities, $`\sum_i z_i\ge (1-K\epsilon)\sum_i p_i`$, and the deficit identity gives the bound. At $`\mu=0.8`$ and $`\epsilon\le10^{-5}`$ it puts the fixed nine-mode and Fourier-7 acceptance below 0.907% and 0.732%, respectively, certifying the W comparison against both optimized baselines throughout that interval.

For any of these finite analyzers with a lossy full-rank ceiling filter, moving the two filter effects linearly toward the identity increases acceptance to first order. The fidelity deficit is quadratic. Each term in the deficit identity is nonnegative and smooth through the ceiling optimum for invertible filter effects, so its derivative vanishes there. It follows that the gain over $`P_c`$ is of order $`\sqrt\epsilon`$ for each of the three fixed analyzers. The stability bound also proves continuity at the ceiling for the global relay supremum. A separate global upper bound follows from $`G\ge3z-2a`$ in the common sector, giving $`P\le B/[1-(2+\mu)\epsilon/(\mu F_c)]`$ when its denominator is positive.

## Prior results and scope

- [Üstün et al., Physical Review Applied 24, 044024 (2025)](https://arxiv.org/html/2505.16816v2) supply the W and Fourier baselines and their unweighted input convention. The spike-link spectra and endpoint-filtered rate change the operating point.
- [Gour, Physical Review A 71, 012318 (2005)](https://doi.org/10.1103/PhysRevA.71.012318) establishes the entanglement monotone and prior network applications. The three virtual count experiments constrain the moment for this optical relay.
- [Calsamiglia, Physical Review A 65, 030301 (2002)](https://doi.org/10.1103/PhysRevA.65.030301) gives the Schmidt-number restriction in the two-particle linear-optical setting. The third photon here allows full-rank outcomes.
- The [two-photon frontier](two-photon-frontier.md) uses fermion-pair count distributions to control the two wedge factors. The determinant here adds the independent three-boson ancillary factor and a third Hölder factor.
- [Van den Hoven, Lamers and Renema, arXiv:2609.01019 (2026)](https://arxiv.org/abs/2609.01019) analyze transformation of distinguishability in specific fusion operations. Here the objective is acceptance after terminal endpoint filters on nonuniform qutrit links, with one private orthogonal component.
- [Vidal, Physical Review Letters 83, 1046 (1999)](https://arxiv.org/abs/quant-ph/9902033) gives the stochastic pure-state conversion input for the fixed matched frontier.

The [verification guide](../verification/README.md) documents the complete count enumeration, rational optical certificates and near-ceiling filters.

The global optimization over optical analyzers for exact acceptance, and the optimal coefficient of the mismatched near-ceiling gain, remain open. The matched adaptive result resolves the G-concurrence objective. The two fixed-analyzer optimizations resolve the full matched curve and the mismatched ceiling point. The near-ceiling data cover a single tagged signal and ideal photon counting. Loss, multiple mismatched photons and endpoint-to-relay feedforward need separate models.
