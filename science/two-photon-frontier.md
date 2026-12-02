# Exact vacuum-only swapping frontier

Use the access assumptions and figures of merit in [the model](model.md). Set $`B_\lambda=1-\sum_a\lambda_a^2`$ and $`B_\nu=1-\sum_b\nu_b^2`$. For every allowed protocol at acceptance $`A`$, the acceptance-weighted negativity $`N_{\mathrm{acc}}`$ and singlet fraction $`F_{\mathrm{acc}}`$ obey

```math
N_{\mathrm{acc}}\leq \frac{|\mu|}{2}\min\{A,\sqrt{B_\lambda B_\nu}\},
\qquad
F_{\mathrm{acc}}\leq\frac{A+|\mu|\min\{A,\sqrt{B_\lambda B_\nu}\}}{d}.
```

If the spectra match, a railwise balanced analyzer attains both bounds for all $`0\leq A\leq1`$. For unequal spectra these are upper bounds.

## 1. Two paths through a fixed interferometer

Let $`U_{i,a}`$ denote the amplitude from input rail $`a`$ to output mode $`i`$, using the forward single-particle convention. Define remote vectors by

```math
|a_i\rangle=\sum_{a=1}^d\sqrt{\lambda_a}U_{i,A_a}|a\rangle,
\qquad
|b_i\rangle=\sum_{b=1}^d\sqrt{\nu_b}U_{i,B_b}|b\rangle.
```

For a count in each of two distinct modes $`i,j`$, the two assignments give $`r=a_i\otimes b_j`$ and $`s=a_j\otimes b_i`$. The resolutions in hidden modes are identical for the direct terms and exchanged for the cross term. Tracing the hidden state gives

```math
K=|r\rangle\langle r|+|s\rangle\langle s|
 +\mu\bigl(|r\rangle\langle s|+|s\rangle\langle r|\bigr).
```

If both counts are in mode $`i`$, both paths have the same remote product vector. The operator is $`(1+\mu)|a_i\otimes b_i\rangle\langle a_i\otimes b_i|`$ with zero negativity. The factor accounts for the two bosonic paths and the normalization of the double-count outcome.

Define $`D_{ij}=\Vert a_i\wedge a_j\Vert  \Vert b_i\wedge b_j\Vert `$, where $`\Vert v\wedge w\Vert ^2=\Vert v\Vert ^2\Vert w\Vert ^2-|\langle v,w\rangle|^2`$. For $`\mu\ne 0`$, $`K`$ is the sum of $`1-|\mu|`$ times the two product projectors and $`|\mu|`$ times the unnormalized projector on $`r+\mathrm{sgn}(\mu)s`$. The product of the two possibly nonzero Schmidt coefficients of that ket is $`D_{ij}`$. This follows by writing its coefficient matrix in the two local spans and taking the absolute determinant, with a zero determinant when either span has rank below two. The negativity of that rank-at-most-two pure ket is the same product. Convexity and homogeneity then give $`\mathcal N(K)\leq |\mu|D_{ij}`$, including $`\mu=0`$.

To connect the bound to the count probability, write $`u=\Vert r\Vert `$, $`v=\Vert s\Vert `$, and let $`x,y\in[0,1]`$ be the absolute normalized overlaps of the two local vector pairs. Zero product vectors give $`D_{ij}=0`$ directly. Otherwise,

```math
\begin{aligned}
\mathrm{Tr}K&\ge u^2+v^2-2uvxy\\
&\ge 2uv(1-xy)\\
&\ge 2uv\sqrt{(1-x^2)(1-y^2)}=2D_{ij}.
\end{aligned}
```

The last inequality follows from $`(1-xy)^2-(1-x^2)(1-y^2)=(x-y)^2`$. Every complete record consequently has $`\mathcal N(K)\leq |\mu|\mathrm{Tr}K/2`$. A local filter Kraus pair acting on that record changes the four vectors by the corresponding local linear maps, so the same bound survives each fine-grained filter outcome.

## 2. The total exterior-product bound

For a static circuit the source columns of $`U`$ are orthonormal, including when it uses added vacuum modes. The minors of any two of those columns form a norm-one column of $`\wedge^2 U`$. Summing the squared components in the local wedge gives

```math
\sum_{i\lt j}\Vert a_i\wedge a_j\Vert ^2=\sum_{a\lt a'}\lambda_a\lambda_{a'}=B_\lambda/2,
\qquad
\sum_{i\lt j}\Vert b_i\wedge b_j\Vert ^2=B_\nu/2.
```

Cauchy–Schwarz gives $`\sum_{i\lt j} D_{ij}\leq\sqrt{B_\lambda B_\nu}/2`$.

The same total bound holds for destructive adaptive detection. For a fixed complete leaf, hold the observed choices fixed. At each stage move the measured output modes to a bank of modes which subsequent unitaries leave untouched. This embeds the leaf-specific circuit in a single passive unitary with vacuum inputs. Its output rows are indexed by the detection event, including its stage. The corresponding final joint count pattern has the probability and remote state of the adaptive leaf. In particular, each two-count leaf still has the row-pair formula above.

To sum wedge norms across *different* leaf circuits, run the same count-conditioned choices on an auxiliary mathematical experiment with two identical fermions and a fixed input rail pair $`A_a,A_{a'}`$, for $`a\lt a'`$. Every complete record is an exclusive outcome of this experiment. Its amplitude in the two click rows is the two-by-two minor of the leaf's forward unitary, by antisymmetry. A double count in one mode has zero probability. Use the same count-dependent choices on each branch. If a history has zero probability for the actual optical input, complete its unspecified choices with any allowed circuit so that the auxiliary tree is defined on every possible history. Summed probabilities across complete records are one. Multiplying by $`\lambda_a\lambda_{a'}`$ and summing over input pairs shows that the total squared $`A`$-wedge norm is again $`B_\lambda/2`$. Starting the two fermions in the $`B`$ input block gives the other identity. The fermions are used only for probability normalization in the proof.

Accepting with a probability in $`[0,1]`$ after each record can only reduce the total negativity. Endpoint local filters also cannot increase the sum. To see this, replace Bob's local filter Kraus operators by their complex conjugates after partial transpose and retain all output flags, including rejected ones. This gives a trace-preserving completely positive map on the partial transpose. Its trace norm on Hermitian operators is contractive, and the norms on the flagged blocks add. Together with the unchanged sum of traces, this proves monotonicity of the homogeneous negativity in expectation. Classical branches and repeated local rounds follow by iteration. Ignoring part of a record uses convexity. Combining the cumulative bound with the per-record probability bound proves the negativity converse at any $`A`$.

## 3. Singlet fraction

The partial transpose of $`|\Phi_d\rangle\langle\Phi_d|`$ is $`S_{R_A R_B}/d`$, where the swap has operator norm one. For any accepted output $`K`$ on two $`d`$-dimensional registers,

```math
\langle\Phi_d|K|\Phi_d\rangle
\leq \frac{\Vert K^{T_B}\Vert _1}{d}
=\frac{\mathrm{Tr}K+2\mathcal N(K)}{d}.
```

This applies to the corrected states. Summing gives the fidelity converse.

## 4. Attainment for matched Schmidt spectra

Match equal Schmidt weights by known rail relabeling and mix the two rails for each label on its own balanced beam splitter. The accessible output modes for rail label $`a`$ are proportional to $`A_a+B_a`$ and $`A_a-B_a`$. For detected distinct rail labels $`a,b`$, both assignments have the same amplitude magnitude $`\sqrt{\lambda_a\lambda_b}/2`$. The rail labels make their two remote product vectors orthogonal. Local corrections take those vectors to $`|1,1\rangle,|2,2\rangle`$ and make the exchange coherence positive. The normalized output is

```math
\rho_{\mathrm{pair}}=\frac{|1,1\rangle\langle1,1|+|2,2\rangle\langle2,2|
+|\mu|(|1,1\rangle\langle2,2|+|2,2\rangle\langle1,1|)}{2}.
```

It has negativity $`|\mu|/2`$ and overlap $`(1+|\mu|)/d`$ with $`\Phi_d`$. Summed over the four beam-splitter output sign patterns for each $`a\lt b`$, the probability is $`2\lambda_a\lambda_b`$, for total favorable mass $`B_\lambda`$. Equal detected rail labels have total probability $`\sum_a\lambda_a^2`$. All such nonzero records yield a product state which the stations can map locally to $`|1,1\rangle`$ with overlap $`1/d`$.

For $`A\leq B_\lambda`$, fractional acceptance attains $`A`$ using just the distinct-label records. For $`A>B_\lambda`$, keep all of them and accept the necessary fraction of product records. These rules include product sources by using just product records when $`B_\lambda=0`$. Let $`b=\min\{A,B_\lambda\}`$. Even if the record is erased after correction, the accepted state is $`[b\rho_{\mathrm{pair}}+(A-b)|1,1\rangle\langle1,1|]/A`$. The negative partial-transpose eigenvalue, when $`b|\mu|>0`$, is $`-b|\mu|/(2A)`$ in the $`|1,2\rangle,|2,1\rangle`$ block. Thus the endpoint state has exact conditional negativity $`|\mu|b/(2A)`$ and singlet fraction $`[1+|\mu|b/A]/d`$ for $`A>0`$.

For equal maximally entangled qubit links, $`B_\lambda=1/2`$. At any acceptance up to $`1/2`$, the optimal conditional Bell fidelity is $`(1+|\mu|)/2`$. At unit acceptance it is $`1/2+|\mu|/4`$. The balanced analyzer uses the known interferometer for rank-two Bell projection. See [Yamazaki and Azuma](https://doi.org/10.1103/PhysRevLett.134.200801) and [Calsamiglia](https://arxiv.org/abs/quant-ph/0108108).
