# Full symmetric monodromy and expanding readouts of the offset clock

Use the [cyclic-offset sphere covers](cyclic-offset-and-reversible-birth-clocks-in-sphere-covers.md) on \(3h\) sheets with old sites \(v\), paired new sites \(a_v,b_v\), clock \(C\), guard \(P\), and colour involutions \(X_j\). The full branch monodromy is \(S_{3h}\) **exactly when the cyclic colour word is aperiodic**. In the block-permutation construction, a fraction tending to one of the single-return inputs has this property. For unrestricted offsets there are also factorially many inputs for which the two observed permutations give an expander, even after fixing every meridian cycle type.

## A single three-cycle from translated colour classes

Identify the sheets with three banks of \(h\) positions indexed by \(\mathbb Z/h\). The product of all \(X_j\) exchanges the old and \(a\) banks at every position. The guard exchanges the \(a\) and \(b\) banks. These give every global permutation of the banks. Conjugate \(C\) by them to obtain the three independent rotations, one on each bank. Their product translates all positions together.

For every cyclic translate \(S\) of a colour class and every transposition of the three banks, the group therefore contains that bank swap restricted to \(S\). Take two distinct bank swaps on one such set. Their commutator acts by a three-cycle at exactly its positions. Commuting this element with a bank swap supported on a further translate \(T\) leaves a three-cycle precisely on \(S\cap T\). On each common position, conjugation by the swap inverts the three-cycle, so the commutator is nontrivial. Positions outside the intersection are fixed.

For a fixed \(v\), intersect all the translated classes testing \(s(u+t)=s(v+t)\) as \(t\) runs around the cycle. Their intersection is the coset of the cyclic period subgroup containing \(v\). For an aperiodic word it is a singleton. We have consequently constructed a single three-cycle on \(v,a_v,b_v\). Conjugating by the independent bank rotations gives every three-cycle with one point from each bank, with both orientations available.

These cycles generate \(A_{3h}\). Start with one point from each bank and add points one at a time. A new point belongs to a cross-bank triple with two previously included points. The alternating group on the included set is transitive on unordered pairs, also for three points. Conjugates and inverses thus give all three-cycles using the new point and two old ones, proving the induction. For even \(h\), \(C\) is odd; for odd \(h\), \(P\) is odd. The full group is \(S_{3h}\). If the word has a proper period \(d\mid h\), the \(3d\) sets obtained by taking residues modulo \(d\) separately in each bank form a nontrivial block system. This proves both directions without a classification theorem for permutation groups. The verifier's `--group-check` option independently computes group orders by orbit-stabilizer recursion for small degrees. [Word and group-order checks](verify_cyclic_offset_cover_records.py)

## Counting in the full symmetric sector

Write \(h=bk\), with \(b,k\ge2\). For the \((k!)^b/k\) block bijections giving a single return, the cyclic colouring \(s(v)=f(v)-v\bmod h\) determines all block maps. If it has period \(d<h\) dividing \(h\), its first \(d\le h/2\) entries suffice. A prefix of length \(d\) can take at most \((k!)^{\lceil d/k\rceil}\) values, by exposing whole block permutations up to its end. The proportion of periodic words among single-return inputs is consequently at most

\[
                 kh\,(k!)^{-\lfloor b/2\rfloor}.
\]

This tends to zero for fixed \(k\ge2\) and growing \(b\), or for growing \(k\) and arbitrary \(b\ge2\). Inside the aperiodic single-return inputs, freeze the numbers of occurrences of every offset and forget the direction, parity and root of the observed knot as in the cyclic-offset proof. Some single peripheral profile still realizes at least

\[
 (1-o(1))\frac{(k!)^{h/k}}
 {4hk\binom{h+2k-1}{2k-1}}
\]

different knot-and-arc records. All the transitive actions over the fixed unlink that these distinguish have image \(S_{3h}\). In particular they are primitive. When \(k=o(h)\), the logarithm of the profile denominator is \(o(h)\), by the elementary binomial estimate.

## Factorially many expanding graphs on the lifted knot

Here take \(q=h\) and allow all offsets. Choose \(f\) uniformly among the \(h\)-cycles on the original sites, putting \(s(v)=f(v)-v\bmod h\). In the unoriented multigraph consisting of the fixed cycle \(C\) and the random cycle \(f\), the edge expansion is bounded below by an absolute constant with probability tending to one. The following counting proof gives the fraction directly.

For a subset of \(u\) positions, \(1\le u\le h/2\), a run is a maximal consecutive part in a cyclic order. The number with exactly \(r\) runs in a given order is

\[
 N_r=\frac{h}{r}\binom{u-1}{r-1}\binom{h-u-1}{r-1}.
\]

Choose a starting site, compose the two cardinalities into positive run lengths and divide by the number of possible starting runs. Put \(\epsilon=1/100\) and sum \(N_r\) over \(r\le\epsilon u\) to obtain \(N_{\le}\). The expected number of \(u\)-sets lying in this range in both cycles is \(N_{\le}^2/\binom hu\), since the random cyclic order treats each \(u\)-set alike. The sum is empty for \(u<100\). Otherwise, with \(x=h/u\ge2\), use

\[
 N_r\le\binom ur\binom{h-u}{r},
 \qquad N_{\le}\le u(e^2x/\epsilon^2)^{\epsilon u},
 \qquad \binom hu\ge x^u .
\]

The first inequality follows from the exact formula and \(hr/(u(h-u))\le2\epsilon\). For the second, \((e^2hu/r^2)^r\) increases for \(r\le\epsilon u\). The resulting expectation is at most \(u^2[(e^2/\epsilon^2)^{2\epsilon}x^{-(1-2\epsilon)}]^u\). The bracket is less than \(0.65\) at \(x=2\); it tends to zero with \(h\) for fixed \(u\). Summing by domination gives \(o(1)\). Except on this event every such set has more than \(\epsilon u\) runs in at least one order and more than \(2\epsilon u\) edges leaving it in the union.

On the actual \(3h\)-sheet fibre, use just the undirected edges of the full-return permutation \(W\) and the active transpositions of the guard \(P\). This graph is carried by the lifted knot and the interval arcs. The cyclic packets are \((v,a_v,b_{f^{-1}(v)})\). Contract the two edges internal to each packet. Transitions between packets on the knot give \(C\), and the guard arcs give \(f\). Suppose the contracted graph has boundary at least \(\eta |J|\) for sets of at most half the old sites. For a set \(U\) of at most half the new sites, let \(J\) be its full packets, \(m\) its mixed packets and \(e\) its edge boundary. Every mixed packet contributes an internal boundary edge, so \(m\le e\). At most \(4m\) edges from full to mixed packets are lost from the contracted boundary count. Thus \(\eta|J|\le e+4m\), and \(|U|\le3|J|+2m\le(15/\eta+2)e\). This gives uniform positive expansion of the two-permutation readout itself. Including loops or counting an involution edge twice in the Schreier convention preserves this lower bound.

At most \(h\,h^{h/2}\) offset words have a proper period, which is \(o((h-1)!)\). Hence a fraction \(1-o(1)\) of all \((h-1)!\) full-cycle inputs simultaneously give this expansion and full symmetric branch monodromy. Freezing all meridian cycle types loses at most \(4^h\), and the unlabelled knot and chords have at most \(4h\) readings. At least \((1-o(1))(h-1)!/(4h\,4^h)\) distinct expanding records survive in a single profile. Each occurs upstairs in an actual sphere cover. The full symmetric assertion concerns the original meridians. The two observed permutations preserve the three-bank block system in this permutation sector.

These expander counts use \(q=h\). For slowly growing \(q\), the block construction and its symmetric monodromy still give the thin entropy in the first two sections. The readout mesh bound remains \(O(h\log(q+1))\); the new fractions affect the numerator of the lower-bound estimate.
