# A renewal law for a sparse preferred-child register

Suppose distinct keys in a visit stream have numerical distance at least two. A strict change of a run extremum then always belongs to a nonempty numerical bookend: the facing extremum is strictly farther than one from the starting key of the relevant scan. The recursive insertions use old key values, so the separation persists. Use the full strict-record rule on ranks, including hits whose individual chunk is empty. This prices the ordinary physical compiler on the separated keys. For a finite register needing every key to occur, precede the data by a fixed naming pass; the [finite join bound](counting-register-words-by-a-finite-weighted-automaton.md) absorbs that pass and its effect at each fixed size.

## One symbol per sibling subtree

Fix a target key $c$. In its spatial tree collapse each off-path sibling subtree to one symbol and keep $c$ as a singleton. Repeated adjacent equal symbols may be compressed to one. On reaching a spine node, split off its sibling symbol, apply the strict-record rule to the chronological word, then continue with the emitted stream on the side of $c$. The total charges for switches arriving at $c$ and prefix/suffix hits attaining $c$ are exactly their values in the full separated-key calculation. For a balanced tree of height $h$ on the active keys this requires at most $h+1$ symbols. Unused dummy positions can supply the numerical separation; levels with only one active child have no switches or records.

To prove this, consider a nondecreasing map $q$ of keys to ordered bands respecting the node split. If a forward maximum hit at $e$ inserts the old record $d$ after $z$, then $z<d<e$. This insertion is visible after applying $q$ and compressing adjacent equals precisely if $q(z)<q(d)<q(e)$. Since maxima commute with nondecreasing maps, a visible insertion occurs at exactly the same class change in the coarsened run, and every insertion visible there comes from one such original change. Invisible insertions only repeat an adjacent class. Reverse time and/or the numerical order to get all four scans. The bracketed runs are preserved by the split-respecting map and compression. If $c$ is a singleton class, a strict record attaining $c$ survives as a strict record in the class sequence. At most one occurrence inside a repeated $c$ block can be charged in any specified scan. The same singleton argument works for switches at $c$. This proves the claim at each successive level. On a dense key set an unpadded projection can change the physical empty-bookend decision; this proof uses numerical separation in the original stream and strict-only evaluation after projection.

## The projected source by independent substitutions

At a node of depth $i$ let the next branch choice flip its preferred bit with probability $p_i$, independently each time it is visited. Assume $0<p_i<1$. Begin in the stationary fair-bit law, or in the bi-infinite stationary process. The process localized to a spine has the following exact substitution rule. Inside a child subtree take the sequence of sibling categories and the target, compressed to its **successive distinct runs**. Attach independent geometric repeat counts supported on $1,2,\ldots$ to the occurrences. For category $j$ the geometric parameter is
$$
                 q_j=1-\prod_{\ell\text{ on the emitted path to }j}(1-p_\ell).
$$
Only the visited bits inside this subtree are included. Category $j$ denotes the decision to depart the target path at its specified ancestor, or reach the target leaf. The formula applies to the embedded jump chain, entered at a change of category. It does not give the length-biased size of the run containing a uniformly sampled time.

Indeed repeating a category requires every visited bit to remain unchanged. Precisely the same bits are visited, and the state of the **spine** is identical on each repeat. The random flips inside an off-spine subtree do not enter subsequent category probabilities. Conditional on leaving the spine state, its exit distribution is independent of the number of preceding self-loops. Iterate the Markov property. Conditional on the sequence of spine jump states, the holding lengths are independent geometric variables with parameters given above. These parameters depend only on the emitted categories, so the same independence holds conditional on the category jump chain alone.

Pass from this child to its parent, writing $P$ for the new sibling. Between two consecutive raw visits to the chosen child the parent makes a nonempty excursion to $P$ with probability $p_i$. The excursion decisions at these child gaps are independent of one another and of the emitted child sequence. This uses the fresh transition coin at each child visit and almost sure return from $P$. An excursion contributes one $P$ after equal-letter compression, regardless of its duration.

Consequently one can pass directly from the *compressed* child sequence to the compressed parent sequence. Independently replace each child occurrence $j$ by
$$
                    j(Pj)^{M_j},\qquad
             \mathbb E M_j=\frac{p_i(1-q_j)}{q_j},
$$
where $M_j$ is geometric on $0,1,\ldots$. Independently insert $P$ with probability $p_i$ in each gap between consecutive replacements. In a child run of raw length $L$, each of its $L-1$ internal gaps gets an independent Bernoulli trial, so the internal count has probability generating function
$$
           \sum_{l\ge1}q_j(1-q_j)^{l-1}(1-p_i+p_i z)^{l-1}
                 =\frac{q_j}{q_j+p_i(1-q_j)(1-z)}.
$$
Gap insertions across two different child categories use separate trials. These formulas describe complete child runs, with the origin taken at a child entry. The bottom two-category jump chain simply alternates. For equal $p$ and categories $d$ decisions below the parent, the mean number of internal interruptions is $p(1-p)^d/(1-(1-p)^d)\le 1/d$. This is a source law for the input to the compiler. It does not assume independence of the virtual visits emitted by the compiler.

The low-dimensional description can also be used with a finite-state machine. The raw band source needs only the $h$ original preferred bits on the path. Each node's two register scans need polynomially many states in $h$, because every summary stores a bounded tuple of band symbols. The one-way path composition can therefore use at most $\exp(O(h\log(h+1)))$ states, including the source. A transition may send several output letters cascading to deeper nodes; the finite product of scan states is sufficient at original-letter boundaries. This bound permits exact rational means at every fixed $h$; it does not establish the asymptotic budget needed for a superexponential sphere count.

The [verifier](verify_sparse_register_spine_renewal.py) compares local charges with 4,458 full separated-key calculations. It checks the substitution generating function against 4,614 exact rational first-exit calculations, including depth-dependent flip rates.
