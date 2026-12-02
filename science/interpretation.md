# Photon cost and the detection requirement

The ancillary result concerns one imperfect logical photon, with squared overlap $`\mu`$ in the common hidden mode of the other incoming photons. It counts supplied photons at the analyzer, including both logical photons. It keeps the probability per attempt separate from the fidelity of the accepted remote state.

## Expected supplied-photon cost

Let $`q=1-\mu`$, and let $`p`$ be the acceptance probability. The part of the accepted state due to the orthogonal tag is separable, with Bell fidelity at most one half. Write its probability as $`qp_w`$ and the probability of the fully matched contribution as $`\mu p_u`$. An average accepted fidelity of at least $`1-\epsilon`$ implies

```math
qp_w\le 2\epsilon p,\qquad
(1-2\epsilon)p\le \mu p_u\le\mu .
```

The [photon-count converse](ancillary-photons.md) applies to each accepted detection pattern and hence to their average. For $`\mu>0`$ it also implies

```math
N\ge\frac{q(1-2\epsilon)}{\mu\epsilon}.
```

For fixed-size trials, these bounds and $`N\ge2`$ give a lower bound on expected cost $`N/p`$. For the two-rail Fock circuit use $`N=2k`$ and take $`k`$ equal to the larger of one and the ceiling of $`q(1/(2\epsilon)-1)/\mu`$. Its ideal herald probability is

```math
p=\frac{1}{8}\left(1-\frac1k\right)^{2k-2}\left(\mu+\frac{q}{k}\right)
\ge \frac{\mu}{8e^2}.
```

The exponent-zero factor for $`k=1`$ equals one. For $`k>1`$ the inequality follows from $`(1+1/(k-1))^{k-1}\le e`$. Counting failed trials, the best expected number of supplied photons thus has uniform order

```math
\Theta\!\left(\frac1\mu+\frac{1-\mu}{\mu^2\epsilon}\right),
\qquad 0<\mu\le 1,\quad 0<\epsilon\le\tfrac14 .
```

The derivation bounds the confidence of the accepted records and gives the optimal order of resource use. The optimum acceptance probability at the sharp photon-count ceiling is a separate question. Ancillary preparation, synchronization and memory costs depend on the platform.

## Uniform detector loss

Assume exactly $`N`$ input photons, independent uniform photon detection probability $`\eta`$, and no dark counts. For an event that records all $`N`$ photons, each surviving ideal branch acquires the same factor $`\eta^N`$. Its conditional state is unchanged, and its measured herald probability is $`p_\eta=\eta^N p`$. This holds with destructive, count-conditioned optical control on the accepted branch because on that branch no photons were missed.

With fixed-size attempts, the exact fidelity threshold on photon count is

```math
N_*=\max\!\left\{2,\left\lceil\frac{q(1-2\epsilon)}{\mu\epsilon}\right\rceil\right\}.
```

At every count, the [attaining constructions](ancillary-photons.md) have ideal herald probability at least $`c\mu`$ for an absolute constant $`c>0`$. Since $`p\le\mu/(1-2\epsilon)`$ and $`N\eta^{-N}`$ increases with $`N`$ for $`0<\eta\le1`$, the best expected supplied-photon cost with all-count acceptance is

```math
\Theta\!\left(\frac{N_*}{\mu\eta^{N_*}}\right),
\qquad 0<\epsilon\le\tfrac14,\quad 0<\mu,\eta\le1 .
```

At fixed $`0<\eta<1`$ and $`0<\mu<1`$ this is exponential in $`1/\epsilon`$. Accepting patterns with fewer than $`N`$ counts, detector dark counts, and imperfect Fock preparation change the model.

## Meaning for a relay

The balanced two-photon analyzer converts hidden-mode overlap into the coherence of a remote pair. Its output is subject to the same visibility ceiling even if only a subset of the best click patterns is kept. The Fock-state circuit instead changes the relative likelihood of the matched and tagged sectors. Bose enhancement favors the matched sector while two equiprobable rail assignments preserve coherence there. These are ideal component-level statements, with the cost measured per supplied pair of logical links and auxiliary state.
