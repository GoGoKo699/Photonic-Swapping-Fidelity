# Photonic swapping in 30 milestones

The first 12 milestones connect optical modes, measurement records and
entanglement scores into one operational model. The remaining 18 start with
the amplitudes for a single click, establish the two-photon frontier, and
trace how adding matched photons changes the achievable fidelity.

The [educational bridge](ANCHOR_BRIDGE.md) gives targeted readings in Kok et
al. and Watrous, notation and worked examples. The scientific pages provide
formal statements and proofs. In the [one-auxiliary qutrit problem](../science/qutrit-one-auxiliary.md), apply the record accounting from M07–M12, the count-tree bound from M13–M21 and the hidden-sector relation from M22–M30. Use the qutrit ceiling as a check that the chosen local filters preserve the same accepted mass in both hidden sectors.

| Milestones | Understand |
|---|---|
| [M01](#m01-logical-rails)–[M06](#m06-number-resolving-counts) | The physical state and the optical measurement |
| [M07](#m07-two-links-and-one-measurement)–[M12](#m12-the-operational-question) | The remote branch, the scoring rules and the model |
| [M13](#m13-two-assignments-to-one-record)–[M21](#m21-the-complete-two-photon-frontier) | The universal bound and the balanced analyzer |
| [M22](#m22-one-private-label)–[M30](#m30-the-complete-resource-account) | The photon-number ceiling, its attaining circuit and the cost of loss |

## Background and preliminaries

### M01 Logical rails

**Question.** How can a single photon carry one logical value among several?

**Target.** Represent qubit values by occupying one of two orthogonal visible modes, and extend this encoding to $`d`$ modes for a qudit.

**Dependencies.** None.

**Connection.** Independently addressable rails let the station act on the logical degree of freedom without access to an internal wave packet.

**Sources.** [Anchor I.C](ANCHOR_BRIDGE.md#targeted-reading) and [optical model](../science/model.md).

### M02 Normalized number states

**Question.** Why does adding a photon to an occupied mode give an occupation-dependent amplitude?

**Target.** Read $`|n\rangle=(a^\dagger)^n|0\rangle/\sqrt{n!}`$ and derive the ladder coefficient $`\sqrt{n+1}`$.

**Dependencies.** M01.

**Connection.** Repeated creation in the same mode changes the probability of a recorded count.

**Sources.** [Anchor I.A, Eq. (1)](ANCHOR_BRIDGE.md#targeted-reading) and [ancillary construction](../science/ancillary-photons.md).

### M03 Passive mode mixing

**Question.** What does a passive interferometer do to photon creation operators?

**Target.** Interpret a unitary matrix entry as a one-photon amplitude and extend the transformation to products of creation operators at fixed total photon number.

**Dependencies.** M01–M02.

**Connection.** The same one-particle map determines interference among many-photon assignments.

**Sources.** [Anchor I.A–B](ANCHOR_BRIDGE.md#targeted-reading) and [optical model](../science/model.md).

### M04 Hidden wave packets

**Question.** How can two photons have the same logical encoding and still interfere imperfectly?

**Target.** Describe visible rails and hidden labels separately. Compute the squared overlap of independent pure labels and interpret the exchange expectation for mixed labels.

**Dependencies.** M01, M03.

**Connection.** When the network acts identically on hidden states, distinguishability enters by tracing the unrecorded label.

**Sources.** [Conventions and assignments](ANCHOR_BRIDGE.md#conventions-that-affect-the-result) and [optical model](../science/model.md).

### M05 Passive feed-forward

**Question.** Which adaptive operations still count as passive?

**Target.** Read a finite measurement tree whose vertices mix surviving modes and destructively count a subset, with later choices depending on earlier counts.

**Dependencies.** M03–M04.

**Connection.** Destructively measured modes can be retained as formal output ports when computing a fixed leaf's amplitude.

**Sources.** [Anchor I.B](ANCHOR_BRIDGE.md#targeted-reading) and [optical model](../science/model.md).

### M06 Number-resolving counts

**Question.** What can a complete detector record distinguish?

**Target.** Specify an integer occupation in each visible port and distinguish exact photon-number resolution from a detector reporting only empty or occupied.

**Dependencies.** M02, M04–M05.

**Connection.** Both logical assignments can produce the same visible occupation pattern while leaving different hidden-label states.

**Sources.** [Anchor IV.A](ANCHOR_BRIDGE.md#targeted-reading) and [optical model](../science/model.md).

### M07 Two links and one measurement

**Question.** How can counting two photons create a conditional state between two systems that remain at their home stations?

**Target.** Write each link in its Schmidt basis, measure only its flying half, and identify the remaining Schmidt-weighted state for a given count.

**Dependencies.** M01, M03, M06.

**Connection.** For two maximally entangled links, the transpose of a central measurement effect, scaled by $`d^{-2}`$, gives the remote state before normalization.

**Sources.** [Anchor II.F–G](ANCHOR_BRIDGE.md#targeted-reading) and [optical model](../science/model.md).

### M08 Corrections and fidelity

**Question.** What can the end stations do with the public record?

**Target.** Use local basis relabeling and phase correction to align an outcome-specific state with a common maximally entangled target. Read fidelity against a pure target as its expectation in the accepted state.

**Dependencies.** M07.

**Connection.** Scoring each corrected branch retains the information needed to compare analyzers across click patterns.

**Sources.** [Anchor II.F](ANCHOR_BRIDGE.md#targeted-reading) and [optical model](../science/model.md).

### M09 Acceptance and weighted score

**Question.** Which denominator changes when we reject more click patterns?

**Target.** Distinguish a branch probability $`p`$, total acceptance $`A`$, accepted conditional fidelity $`F`$, and weighted fidelity $`AF`$.

**Dependencies.** M06–M08.

**Connection.** Branch contributions to $`AF`$ add linearly, even when different patterns have different conditional fidelities.

**Sources.** [Conventions and worked example](ANCHOR_BRIDGE.md#conventions-that-affect-the-result) and [optical model](../science/model.md).

### M10 Partial transpose and negativity

**Question.** How can a matrix certify that a click branch is entangled?

**Target.** Transpose the indices of one local subsystem. Compute negativity from the negative eigenvalues and retain the branch probability in its homogeneous form.

**Dependencies.** M07–M09.

**Connection.** A pure rank-two contribution has negativity equal to the product of its Schmidt amplitudes, a quantity accessible from the two optical assignments.

**Sources.** [Branch-to-rate bridge](ANCHOR_BRIDGE.md#from-a-single-branch-to-a-rate) and [two-photon frontier](../science/two-photon-frontier.md).

### M11 Wedges and areas

**Question.** When does a pair of local vectors provide two independent Schmidt directions?

**Target.** Interpret the squared wedge norm as a Gram determinant, equivalently the squared area of the two vectors.

**Dependencies.** M07, M10.

**Connection.** Multiplying the two local wedge norms recovers the product of the nonzero singular values of the two-term remote amplitude.

**Sources.** [Branch-to-rate bridge](ANCHOR_BRIDGE.md#from-a-single-branch-to-a-rate) and [two-photon frontier](../science/two-photon-frontier.md).

### M12 The operational question

**Question.** What can be improved at the central station when the logical links and hidden labels are fixed?

**Target.** State the two-photon optimization at fixed acceptance and the supplied-photon optimization of conditional fidelity. Specify the restrictions on internal labels, detectors and extra photons for each.

**Dependencies.** M01–M11.

**Connection.** This joins the physical counts with the remote score and identifies which resources must be changed to move beyond the two-photon ceiling.

**Sources.** [Optical model](../science/model.md), [two-photon frontier](../science/two-photon-frontier.md), and [single-mismatch enhancement](../science/ancillary-photons.md).

## Narrative and innovation

### M13 Two assignments to one record

**Question.** What does a record with two different output ports imply about the source of each photon?

**Target.** Write its two compatible assignments as remote product vectors $`r,s`$ and place their hidden-label states in the same order as the counted ports.

**Dependencies.** M04, M06–M07, M12.

**Connection.** This is the local description used for every separated click pair, even when the global detector tree is adaptive.

**Sources.** [Two assignments](ANCHOR_BRIDGE.md#one-click-pattern-two-assignments) and [two-photon frontier](../science/two-photon-frontier.md).

### M14 What survives tracing out labels

**Question.** Which terms in the remote state retain information about the two-way interference?

**Target.** Recover the diagonal product terms and the cross terms multiplied by the exchange expectation. Recognize the product structure of events with both photons in one port.

**Dependencies.** M04, M13.

**Connection.** The sign of an exchange expectation can be corrected when known. Its magnitude limits the useful off-diagonal weight.

**Sources.** [Two assignments](ANCHOR_BRIDGE.md#one-click-pattern-two-assignments) and [two-photon frontier](../science/two-photon-frontier.md).

### M15 The branchwise cap

**Question.** Can an individually rare record yield greater normalized negativity?

**Target.** Decompose the branch into one coherent rank-two contribution and a separable remainder. Use the trace and wedge bounds to show that normalized negativity is at most $`|\mu|/2`$.

**Dependencies.** M10–M11, M14.

**Connection.** Thinning or choosing rare records leaves this bound in force for every retained branch.

**Sources.** [Branch-to-rate bridge](ANCHOR_BRIDGE.md#from-a-single-branch-to-a-rate) and [two-photon frontier](../science/two-photon-frontier.md).

### M16 A finite supply of wedge amplitudes

**Question.** Can all attempts be assigned the same best-branch entanglement?

**Target.** Sum squared wedge norms over all output port pairs using the one-particle isometry, and combine the two source sums by Cauchy–Schwarz.

**Dependencies.** M03, M11, M15.

**Connection.** The total available negativity depends on the input Schmidt weights and imposes a bound independent of the chosen acceptance.

**Sources.** [Two-photon frontier](../science/two-photon-frontier.md).

### M17 Counting through an adaptive tree

**Question.** Why does the wedge sum stay bounded when later optics depend on early detector outcomes?

**Target.** Interpret each wedge coordinate as a two-fermion detection amplitude on a hypothetical same-source input. Use probability normalization over the complete adaptive tree.

**Dependencies.** M05, M11, M16.

**Connection.** Leaf-dependent rows cannot be combined as one global unitary. The fictitious measurement tree supplies the normalization.

**Sources.** [Anchor I.B](ANCHOR_BRIDGE.md#targeted-reading) and [two-photon frontier](../science/two-photon-frontier.md).

### M18 The fidelity witness

**Question.** How does an upper bound on negativity constrain the Bell score?

**Target.** Partially transpose the maximally entangled target projector into $`\mathrm{SWAP}/d`$ and apply trace-norm duality to obtain $`pF\le(p+2\mathcal N)/d`$.

**Dependencies.** M08–M10, M15–M17.

**Connection.** The bound lets the branchwise and summed negativity limits constrain the entire fidelity curve.

**Sources.** [Branch-to-rate bridge](ANCHOR_BRIDGE.md#from-a-single-branch-to-a-rate) and [two-photon frontier](../science/two-photon-frontier.md).

### M19 Distinct rails under a balanced splitter

**Question.** When does an optical circuit saturate the single-branch limit?

**Target.** Mix corresponding visible rails on balanced splitters. For matched Schmidt spectra, show why the two assignments in a distinct-rail record are orthogonal and have equal magnitude.

**Dependencies.** M03, M13–M15, M18.

**Connection.** The two endpoint amplitudes become the aligned rank-two basis directions used to attain the witness bound.

**Sources.** [Anchor I.A](ANCHOR_BRIDGE.md#targeted-reading), [worked example](ANCHOR_BRIDGE.md#worked-example-with-two-photons), and [two-photon frontier](../science/two-photon-frontier.md).

### M20 Matching acceptance to the target

**Question.** How do you realize an arbitrary positive acceptance?

**Target.** Find the distinct-rail mass $`B_\lambda=1-\sum_i\lambda_i^2`$ for equal Schmidt probabilities $`\lambda_i`$ at the two sources. Thin those records for $`A\le B_\lambda`$. For $`A>B_\lambda`$, include the requested mass of product records.

**Dependencies.** M09, M16, M18–M19.

**Connection.** The product records add the separable baseline $`1/d`$ to the conditional average while the total entangled contribution stays fixed.

**Sources.** [Worked example](ANCHOR_BRIDGE.md#worked-example-with-two-photons) and [two-photon frontier](../science/two-photon-frontier.md).

### M21 The complete two-photon frontier

**Question.** What performance remains possible for any two-photon optical analyzer in this model?

**Target.** Combine the attainable construction with the converse to obtain $`AF=[A+|\mu|\min(A,B_\lambda)]/d`$ for matched spectra. Read its corner and distinguish the dimension-$`d`$ fidelity target from the rank-two entangled branch.

**Dependencies.** M15–M20.

**Connection.** A plateau at small $`A`$ identifies an access limit which forces a resource change to lift peak fidelity.

**Sources.** [Two-photon frontier](../science/two-photon-frontier.md).

### M22 One private label

**Question.** Which mismatch model supports a sharp auxiliary-photon law?

**Target.** Split the susceptible photon into components of hidden states $`u`$ and $`w`$ with squared weights $`\mu`$ and $`1-\mu`$. Identify the requirement that all other photons, including auxiliaries, use $`u`$.

**Dependencies.** M04, M07, M21.

**Connection.** Passive blind optics conserve the number of $`w`$-photons, so the two sectors combine as a mixture after hidden labels are discarded.

**Sources.** [Ancillary model](../science/ancillary-photons.md).

### M23 Relabeling at an occupied output

**Question.** How can tagged fine-grained records constrain the matching one?

**Target.** Relabel $`w`$ to $`u`$ in each compatible detection port. Derive the weight $`\sqrt{n_i}`$ for port $`i`$ with total recorded occupation $`n_i`$.

**Dependencies.** M02–M03, M06, M22.

**Connection.** Relabeling commutes with hidden-blind linear optics, so output relabeling represents a coherent sum for the matched input.

**Sources.** [Four-photon bridge](ANCHOR_BRIDGE.md#four-photons-and-the-role-of-bosonic-stimulation) and [ancillary converse](../science/ancillary-photons.md).

### M24 Product structure in the tagged sector

**Question.** Why can the tagged fine-grained branches have weak Bell overlap even with entangled auxiliaries?

**Target.** Assign the unique detectable $`w`$ photon to its source. Its remote state factors from the state associated with the detected $`u`$ photons and the other endpoint.

**Dependencies.** M07–M08, M22–M23.

**Connection.** Each tagged product vector has squared overlap at most $`1/d`$ times its norm squared against a rank-$`d`$ maximally entangled target.

**Sources.** [Ancillary converse](../science/ancillary-photons.md).

### M25 The photon-number ceiling

**Question.** What limits the confidence of a successful herald when the number of supplied photons is fixed?

**Target.** Apply Cauchy–Schwarz to the relabeled amplitudes using $`\sum_i n_i=N`$, then use the product overlap bound to constrain the normalized total score.

**Dependencies.** M09, M23–M24.

**Connection.** The ceiling is based on the total incident photon number and applies even if an allowed analyzer accepts a very small fraction.

**Sources.** [Ancillary converse](../science/ancillary-photons.md).

### M26 One rail with a seeded Fock mode

**Question.** How can a passive circuit favor the desired hidden state without reading it?

**Target.** Analyze one output of the three-port circuit seeded by a $`(k-1)`$-photon Fock state. Show why the accepted matched amplitude gains $`\sqrt{k}`$ compared with the tagged case.

**Dependencies.** M02–M03, M22–M23.

**Connection.** The different ladder factors produce a difference in acceptance probabilities. This is how the circuit changes the conditional weight of the tag.

**Sources.** [Anchor I.A–B](ANCHOR_BRIDGE.md#targeted-reading) and [ancillary construction](../science/ancillary-photons.md).

### M27 Attaining the ceiling

**Question.** How does the circuit use this preference and still create a Bell state?

**Target.** For even $`N=2k`$, accept $`k`$ photons in each of two monitored rail outputs. Check that only opposite logical inputs contribute and that their matched amplitudes are equal. For odd $`N`$, identify the two empty positions in the ancillary superposition that the signals must occupy.

**Dependencies.** M13–M14, M25–M26.

**Connection.** The even optical pattern and the odd ancillary superposition both align the matched sum with the Bell target while equalizing the tagged target amplitudes.

**Sources.** [Four-photon worked example](ANCHOR_BRIDGE.md#four-photons-and-the-role-of-bosonic-stimulation) and [ancillary constructions](../science/ancillary-photons.md).

### M28 Cost per heralded swap

**Question.** Does approaching high fidelity require a rapidly vanishing chance of a herald?

**Target.** Combine the ceiling and attainable probabilities when $`\mu`$ is fixed in $`(0,1)`$. Relate $`N`$ photons per attempt to $`N/p`$ photons per herald, where $`p`$ is the acceptance probability.

**Dependencies.** M09, M25, M27.

**Connection.** The order $`1/\epsilon`$ at target infidelity $`\epsilon`$ follows from the bound and from the positive limiting acceptance of the ideal circuit.

**Sources.** [Ancillary resource law](../science/ancillary-photons.md).

### M29 Detection efficiency and scope

**Question.** What becomes of the ideal result when a detector misses some of the supplied photons?

**Target.** For independent uniform efficiency $`\eta`$ and no dark counts, determine how requiring all $`N`$ counts changes acceptance. Identify why the calculation depends on the all-count rule and fixed supplied photon number.

**Dependencies.** M06, M22, M27–M28.

**Connection.** The ideal fidelity statement and the lossy herald-rate statement measure different effects. Imperfect auxiliary preparation introduces a different model again.

**Sources.** [Anchor IV.A](ANCHOR_BRIDGE.md#targeted-reading) and [ancillary scope](../science/ancillary-photons.md).

### M30 The complete resource account

**Question.** Which part of the swapping problem can better click selection solve, and which part requires physically different resources?

**Target.** Explain the exact two-photon curve, the single-mismatch photon ceiling and the Fock construction with their assumptions. Separate a per-attempt success probability from detector loss and auxiliary preparation costs.

**Dependencies.** M12, M21, M25, M27–M29.

**Connection.** Use the two results together to predict what changes when a design accepts more patterns, improves single-photon overlap or supplies clean photons.

**Sources.** [Optical model](../science/model.md), [frontier](../science/two-photon-frontier.md), [ancillary law](../science/ancillary-photons.md), and [related work](../references/RELATED_WORK.md).
