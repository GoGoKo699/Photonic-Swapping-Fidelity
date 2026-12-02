# From passive optics to photonic entanglement swapping

Alice and Bob each keep a quantum system and send its entangled photonic
partner to a central station. The station mixes the two photons, counts them,
and reports the click pattern. A useful pattern tells Alice and Bob which
local corrections will align their newly shared state. The experiment asks
two questions about the same record: how often it heralds a pair, and how
close the accepted pair is to a Bell state.

For the optical ingredients, use **Pieter Kok, W. J. Munro, Kae Nemoto, T. C. Ralph,
Jonathan P. Dowling, and G. J. Milburn, _Linear optical quantum computing with
photonic qubits_, Reviews of Modern Physics 79, 135–174 (2007)**.
[Publisher record](https://doi.org/10.1103/RevModPhys.79.135).
The section and equation references below follow the authors' accessible
preprint, *Linear optical quantum computing*, arXiv:quant-ph/0512071v2,
revised 14 March 2006. [Version record and full text](https://arxiv.org/abs/quant-ph/0512071v2).

## Targeted reading

| Source section | Foundation | Where it enters the project |
|---|---|---|
| I.A, Eqs. (1)–(5) | Occupation states, bosonic ladder factors, and the lossless beam splitter | [M02–M04](MILESTONES.md) and the buildup to the Fock construction |
| I.B, Eqs. (10) and (12) | A unitary on visible modes, its optical decomposition, and count-dependent feed-forward | [M03–M05](MILESTONES.md) and adaptive networks in the two-photon proof |
| I.C | Logical values carried by one photon over two visible rails | [M01](MILESTONES.md) and its extension to $`d`$ rails |
| II.B and II.F–G | Ancillary photons, conditional optical operations, Bell outcomes and local teleportation corrections | [M07–M08 and M21–M27](MILESTONES.md), with the same measurement-to-correction logic used at a swap station |
| IV.A, Eq. (53) | Number-resolving detection, bucket detection, dark counts and binomial loss | [M06 and M29](MILESTONES.md), with explicit assumptions on what the herald record resolves |

The anchor teaches the optical ingredients. The comparisons between optimal
acceptance and fidelity, the fermionic normalization argument, and the
single-mismatch photon-number law come from the project. The
[related-work account](../references/RELATED_WORK.md) identifies the primary
sources for the ideal pairwise analyzer and earlier fusion schemes.

## Qutrit endpoint filters

The common reference with [Quantum Repeater Cut Law](https://github.com/GoGoKo699/Quantum-Repeater-Cut-Law) is John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018). [Author's copy](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

| Section | Apply it to the qutrit experiment |
| --- | --- |
| 2.3.1, Two equivalent definitions of measurements | Keep the count-dependent remote operator and its trace together before reporting a conditional fidelity. |
| 6.1.2, Separable maps and the LOCC paradigm | Refine endpoint filters into product Kraus operators and use the successful completeness inequality. |
| 6.2.1, Entanglement transformation | Compare sorted Schmidt tails, then derive the capped singular-value solution for a fixed matched count record. |

Work through the [qutrit calculation](../science/qutrit-one-auxiliary.md) at squared overlap $`\mu=0.8`$. At the ceiling $`13/15`$, the common sector is a maximally entangled qutrit and the tagged sector has overlap $`1/3`$. Both sectors pass the endpoint filter with the same probability. Multiplying by the probability of each relay record and summing gives the unconditional yield.

## Conventions that affect the result

| Symbol | Meaning in this project |
|---|---|
| $`a^\dagger_{i,f}`$ | Creates a photon in visible port or rail $`i`$ and internal state $`f`$. Different ports can carry the same internal state. |
| $`U_{ji}`$ | Amplitude for input port $`i`$ to emerge at output $`j`$. The project uses the forward direction $`a^\dagger_{i,f}\mapsto\sum_j U_{ji}b^\dagger_{j,f}`$. |
| $`\mu`$ | Hidden-label exchange expectation. For independent, pure input wave packets $`u,v`$, it is the squared overlap $`\lvert\langle u\mid v\rangle\rvert^2`$. |
| $`K`$ and $`p`$ | Subnormalized remote state for a complete count record, and its probability $`p=\mathrm{Tr}K`$. |
| $`A`$ and $`F`$ | Total herald probability per supplied attempt and mean corrected fidelity conditional on acceptance. Their product $`AF`$ is the fidelity weighted by acceptance. |
| $`B_\lambda`$ | Total distinct-rail probability $`1-\sum_i\lambda_i^2`$ when the two links have the same Schmidt probability vector $`\lambda`$. |
| $`N`$ | Total number of photons supplied to the central station, including its two logical photons. The anchor's $`N`$-port discussion instead counts optical modes. |

### One click pattern, two assignments

An optical count may be consistent with two photon assignments to the output
ports. Their remote amplitudes are product kets $`r`$ and $`s`$. If the internal
states of the count record are $`|u\rangle\otimes|v\rangle`$ and
$`|v\rangle\otimes|u\rangle`$ in the two assignments, taking the partial trace over
those internal states leaves the remote operator

```math
K=|r\rangle\langle r|+|s\rangle\langle s|
  +\mu(|r\rangle\langle s|+|s\rangle\langle r|).
```

The diagonal terms record the strengths of the two assignments. The overlap of
their internal states multiplies the cross term. For independent pure labels,
that overlap is $`\langle u|v\rangle\langle v|u\rangle=\mu`$. A detector can be
blind to the label even while the information about the assignment occupies
orthogonal internal states. The partial trace removes interference between
orthogonal assignments.

### From a single branch to a rate

The homogeneous negativity of a subnormalized branch operator is
$`\mathcal N(K)=(\Vert K^{T_B}\Vert _1-\mathrm{Tr}K)/2`$. On one pure rank-two
branch with coefficient matrix having singular values $`s_1,s_2`$, its value is
$`s_1s_2`$. The partial transpose has a pair of eigenvalues $`+s_1s_2`$ and
$`-s_1s_2`$, as seen by writing the state in its Schmidt basis.

For two product terms, $`s_1s_2`$ is the product of two local parallelogram
areas, written as two wedge norms in the proof. The wedge vanishes when the
two local vectors are parallel, which is precisely when those vectors cannot
span two local Schmidt directions. One bound uses each branch's own trace.
The other sums the available squared wedge amplitudes over a complete
measurement. An adaptive network can choose later optics using earlier counts.
The proof sums probabilities over the leaves of that same count tree using
hypothetical pairs of fermions. Their antisymmetric amplitudes are the wedge
coordinates. This is an accounting device in the proof.
[Two-photon frontier](../science/two-photon-frontier.md).

To convert this into a fidelity bound, write the partial transpose of the
rank-$`d`$ maximally entangled target projector as $`\mathrm{SWAP}/d`$.
The magnitude of every swap eigenvalue is one, so
$`pF\le(p+2\mathcal N(K))/d`$ on a branch. Local corrections align each branch with
a common target. Summing weighted scores and then dividing by the total
acceptance gives the conditional fidelity.

### Worked example with two photons

Use two ideal qubit links and $`\mu=3/5`$. Distinct logical rails account for
half the attempts. Correcting the known click-dependent sign in that class
gives Bell fidelity $`(1+\mu)/2=4/5`$. Equal-rail clicks are product events and
have corrected Bell fidelity $`1/2`$. To accept $`A=4/5`$ of all attempts, accept
every distinct-rail pattern and another $`3/10`$ of the total attempt mass from
equal rails. The weighted score and conditional score are

```math
AF=\frac12\cdot\frac45+\frac3{10}\cdot\frac12=\frac{11}{20},
\qquad F=\frac{11}{16}.
```

For smaller acceptance up to one half, thin the distinct-rail events
independently. The fraction of accepted trials falls, while their quality
stays at $`4/5`$. The frontier proof shows why selecting only a small set of
especially rare click patterns cannot yield a higher score with the same
access to the photons.

### Four photons and the role of bosonic stimulation

In the single-mismatch model, suppose $`\mu=1/2`$. Supply two perfectly matched
auxiliary photons, one in each auxiliary rail. On either rail the desired
output port has amplitude coefficients $`1/2,1/2,1/\sqrt 2`$ from its two
logical inputs and its auxiliary input. The counts are two photons in each of
these output ports and zero elsewhere. In the matched sector, the creation
operator for the incoming logical photon acts on the already occupied output
mode with a factor $`\sqrt 2`$. If that logical photon carries the private
orthogonal label, it occupies a different internal mode and this factor becomes
one. The accepted weight of the tagged sector is half the matched-sector
weight. Its two click assignments also lose their coherence. Including both
effects gives conditional Bell fidelity $`5/6`$ and overall herald probability
$`3/128`$ per supplied attempt.

For arbitrary even $`N=2k`$ the same design uses two $`(k-1)`$-photon Fock inputs.
At the chosen port the matched amplitude obtains a factor $`\sqrt{k}`$ in one
rail, while the tagged amplitude lacks it. For the upper bound, one can
instead begin with any allowed interferometer: relabel the tagged photon in
each possible occupied detector port and include the ladder factor
$`\sqrt{n_i}`$. Cauchy–Schwarz turns the sum over ports into a factor of
$`\sum_i n_i=N`$. The remote tagged-sector vectors are product vectors, which
limits their overlap with the Bell target. The two-rail construction aligns
its amplitudes so that both inequalities are saturated for even $`N`$.
[Ancillary-photon bound and construction](../science/ancillary-photons.md).

The same bound is attainable at odd $`N`$ with a different input. The ancillary
photons are placed in a coherent superposition of occupations with two empty
ports. The two signal photons fill the empty ports in the accepted record.
The possible locations of the tagged photon correspond to product vectors in
the remote state. They have equal overlap with the Bell target, and their
matched-sector sum lies along the target. For larger odd counts, a three-port construction encodes both signal vacancies in the same port of each ancillary component. A weighted qubit frame pairs each component with a product vector on the remote registers, and the matched sum lies along the Bell target. This keeps the ideal herald rate bounded below at fixed overlap across both parities.
[Odd photon numbers](../science/ancillary-photons.md#exact-fidelity-at-odd-photon-number).

The construction starts from prepared clean Fock states and ideal destructive
number detection. At common independent detector efficiency $`\eta`$ and
without dark counts, the requirement to record all $`N`$ photons multiplies its
herald probability by $`\eta^N`$. It leaves the conditional branch state
unchanged in that specific loss model. The source effort to prepare the two
Fock states is a separate physical cost.

## Try these variations

- For equal three-rail links with probabilities $`(1/2,1/3,1/6)`$, compute the
  total unequal-rail mass. At $`\mu=1/2`$, give the weighted fidelity at
  $`A=1/2`$ and at $`A=1`$ against a rank-three maximally entangled target. Track
  the distinction between the dimension of that target and the rank of an
  accepted unequal-rail Bell state.
- In the four-photon example, replace $`\mu=1/2`$ by $`\mu=4/5`$. First find the
  relative matched and tagged weights among the accepted trials. Then combine
  their fidelities $`1`$ and $`1/2`$. Compare the result with the brightest
  two-photon operating point that attains its fidelity ceiling.
- With independent efficiency $`\eta<1`$ and the all-count strategy, compare
  the no-loss factors for $`N=4`$ and $`N=12`$. Explain why the factor changes
  acceptance even though it cancels out of the conditional fidelity under
  those detector assumptions.

Continue with the [30-milestone map](MILESTONES.md) or the
[operational model](../science/model.md).
