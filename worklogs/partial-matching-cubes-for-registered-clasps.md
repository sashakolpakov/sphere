# Partial matching cubes remove the need to calibrate cross-linking

Suppose a marked output supplies a red list and a green list, each indexed from 1 to \(m\). A reading is the binary matrix of their linking numbers modulo two. For each source permutation \(\pi\) suppose there are \(k\) green choices at distinct true pairs \((i,\pi(i))\). Toggling one choice changes just that entry, and all combinations of choices give readings. The other entries can depend arbitrarily on \(\pi\). Then the number of distinct readings for the full permutation stock is at least

\[
                \sum_{j=0}^k {k\choose j}(m)_j,
        \qquad (m)_j=\frac{m!}{(m-j)!}.
\]

This bound is sharp at the level of matrices. It applies when both closures at a green station are available as marked paths in a single triangulation, as well as when different choices give different triangulations. In either case the number of permitted readings of each unmarked sphere must be charged.

## Proof with arbitrary starting matrices

View matrices as subsets of the \(m^2\) coordinates. In any one coordinate, replace a singleton upper member of each two-element fibre by the lower member, keeping empty, lower-only and full fibres as they are. This operation preserves size and is monotone under inclusion of families. A cube occupying a particular set of free coordinates stays a cube on the same free coordinates under this operation. A shift in a fixed coordinate just sets its baseline bit to zero. Applying all coordinate shifts once therefore places an entire cube based at zero on the same support in the compressed family, for every originally present translated coordinate cube. This is also the strong-shattering side of the sandwich theorem. [Moran and Rashtchian, *Shattered Sets and the Hilbert Function*](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2016.70).

Choose one \(k\)-support for each permutation. Each of its \(j\)-subsets is a partial matching now present in the compressed family. Count pairs consisting of a permutation and such a subset. Each fixed partial matching extends to at most \((m-j)!\) of the source permutations. This supplies at least \(\binom{k}{j}(m)_j\) different members of weight \(j\) and proves the sum. Equality holds by using the first \(k\) red rows for every permutation and the zero baseline. In that case the union consists exactly of the partial injections on subsets of those rows. On a smaller stock of size \(P\), the same proof gives at least \((P/m!)\sum_j\binom{k}{j}(m)_j\).

## Earlier-row changes can also be absorbed

It suffices for the alternate green cycle to change an odd linking at its true red partner and to preserve all linkings with **later** red rows. Its changes on earlier rows can be arbitrary, fixed for that column of that input. Indeed use the same coordinate shifts in each green column, from first red row to last. For a two-point fibre of alternative column vectors whose last disagreement is at red position \(i\), the two vectors agree outside a row exactly when that row is their only remaining difference. Until reaching \(i\), the two vectors therefore shift their current bits to zero independently. At \(i\) both bits survive, and all later bits are cleared. The resulting column is the coordinate interval \(\{0,e_i\}\). For clarity, on any earlier row there is still a disagreement at \(i\), so the two vectors occupy different fibres for that shift. Since the alternatives in distinct green columns vary independently, shifts within a column act on the corresponding Cartesian factor. Fixed columns reduce to zero. Monotonicity lets this argument be applied separately to every input inside the union of readings. The same count follows. Reversing a common order handles changes restricted to later rows instead.

A geometric sufficient condition is a difference between the two green routes whose spanning two-chain meets the current red cycle oddly and all future red cycles evenly, with the two routes entering the same green station. Intersections with previous red cycles do not need counting. The base red and green cycles may already be linked in any pattern. The [detached clasp](a-unit-clasp-survives-the-sparse-rear-reset.md) has a stronger single-event certificate. Its difference bounds one small disk crossed by the private red arc. Keeping that disk and its incidence is sufficient for the local parity difference even when the common portion of the two routes is subsequently deformed. The permitted readings must still specify complete closed cycles.

## Changes can affect multiple earlier columns

Fix **one common total order** on all readout coordinates. Each input need only admit the following backwards construction of some of its readings. Process coordinates from last to first. At a true-pair coordinate in its chosen support, every retained suffix can be extended with either bit. Elsewhere choose any one feasible extension for each retained suffix. Choices already made are retained. The resulting family can have nonlinear changes across many earlier coordinates, including other donor columns. It satisfies the same sharp count.

To prove this, apply coordinate shifts from first to last, the reverse of the construction order. In the constructed family, for every retained assignment on coordinates later than the first, the fibre in the first coordinate has size two if that position was a selected true pair, and size one otherwise. Shifting replaces each such fibre by the same initial interval of that size. The result is the product of that interval with the retained suffix family. Continue on the suffix. At the end the zero-based full cube on the selected support is present. The shifts of the full union contain each individually shifted subfamily by monotonicity. The partial-matching double count above applies without changing any coefficient.

For instance, order coordinates first by red time, then by green station. A binary choice at donor \(i\) can alter any entries in rows earlier than \(i\), even when the alterations depend on choices at later donors. It suffices that, for each retained later suffix, its two continuations agree on the remaining higher-priority entries and give opposite parities at \((i,\pi(i))\), with the same extension property recursively for earlier donors. Producing the choices in this backwards order is a condition on the set of final readings. A construction can execute its geometric moves in chronological order.

## Scale for unlabelled sphere triangulations

If \(\log P \ge \log(m!)-O(m)\), every construction uses at most \(C m\) tetrahedra, and each unmarked output has at most \(\exp(O(m))\) permitted readings, the logarithm of the sphere count up to that size is at least

\[
                   k\log m-O(m).
\]

Indeed \(\log(m)_k\ge k\log m-k\) by comparing the sum of logarithms with the integral from \(m-k\) to \(m\). Passing to one exact size costs at most \(\log(Cm+1)\). In particular \(k\sim m\log^*m/\log m\) gives \((1-o(1))m\log^*m\). Counting does not require successful clasps on the same red rows for different inputs. The sharp example also shows the scale \(k\gg m/\log m\) is necessary to force superexponential growth by this hypothesis alone at a size proportional to \(m\): the sum is at most \((1+m)^k\).

More generally suppose the tetrahedron budget is \(N_m\), there are at most \(\exp(O(N_m+m))\) readings per output, and \(\log P\ge\log(m!)-O(m)\). The logarithm of the cumulative count is at least \(k\log m-O(N_m+m)\). With all \(m\) selectable pairs it suffices to have \(N_m=o(m\log m)\). A budget of \(O(m\log m/\log^*m)\) already gives a logarithmic count per tetrahedron of order at least \(\log^*m\) along an unbounded size subsequence.

The [native constructions](repeated-rear-clasps-and-the-collapsed-port-gate.md) realize three independent changes in all six orders and four in a nonmonotone four-handle schedule. In the fully restored charts the marked green circles share a single vertex, and deleting that vertex identifies each selected green path from its own station. Producing enough selectable differences at the required total cost as the number of handles grows remains the geometric assumption.
