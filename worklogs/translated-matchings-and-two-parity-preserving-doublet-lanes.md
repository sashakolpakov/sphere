# A translated matching, its lost registration, and a two-lane entropy bound

Use numerical names \(e_i,o_i\), \(i\in\mathbb Z/m\), with \(m\) odd.
Write \(J(e_i)=o_i\), \(J(o_i)=e_i\); write \(s\) for successor on
the interleaved names and \(c\) for successor on the indices. Let
\(f\) fix zero and pair all other indices, and let \(\pi\) pair
\(e_i\) with \(o_{fi}\). The sought translated matching is
\(q=s^{-1}\pi s\), using rightmost-first composition throughout.
The question is to retain the \((m-2)!!\) choices of \(f\) in a
trivial point-stabilizer quotient. [Two installed cyclic families
and the target](two-permutation-cycle-families-in-one-mother-action.md)

The doublet comparison criterion supplies two slots for each of these
names. Use straight pairs on the free doublets. Their reversals
interchange the two slots and the hidden matching acts by \(\pi\)
on both lanes. Take a free-dart rotation preserving those lanes
with rotations \(R_0,R_1\) on the names. The first two comparisons
give one height per name with \(x_{\pi j}=x_j^{-1}\), and the
remaining words are the cycles of \(R_0\pi\) and \(R_1\pi\).
A plane source with vertex rotation \(R_0\sqcup R_1\) and edge
reversal the lane exchange is implementable by visible guards in
linear size. [First-return criterion](four-positive-comparisons-on-paired-doublets.md)
· [Visible-guard transfer](realizing-any-directed-plane-edge-map-with-visible-guards.md)

## Exact translated rows on one lane

Take \(R_0=(e_0\,o_0)\), fixing the other names, and \(R_1=q\pi\).
Then \(R_1\pi=q\), and \(R_0\pi\) fixes both root names. The
alternating circuit of \(\pi,q\) runs over every name, so the
inverse-pair words and either root singleton kill the whole
presentation. On the even names \(R_1=fcf\); on the odd names
\(R_1=c^{-1}\). The source incidence graph has these two star
vertices on lane one, one bivalent vertex and otherwise leaves on
lane zero. The bivalent vertex joins the stars. This is a tree in
every rotation, establishing applicability of the guard transfer.

The source and pairing have only one rooted isomorphism type under
the relabelling \(e_i\mapsto e_{fi}\) and the identity on the odd
names. More generally, **any** lane preserving the names on which
the two-step comparison is exactly \(q\) must have \(R_1=q\pi\).
Given this visible rotation, \(\pi\) exchanges its two cycles and
conjugates it to its inverse. One image on the first cycle determines
the whole matching. Thus there are at most \(m\) choices of \(\pi\)
for a specified \(R_1\), even with an arbitrary other lane and any
visible-guard chart. The numerical circle, noncrossing page and
choice of visible positions and noncrossing visible matching have
exponential inventory before specifying the straight matching.

## A more permissive way to impose the height identifications

Take \(R_0=J\). On lane one let \(R_1\) act by arbitrary permutations
\(\alpha\) on the even names and \(\beta\) on the odd. Assume the
source map is connected. It is the bipartite rotation map of
\(\alpha,\beta\), subdivided once at every edge by a lane-zero
vertex. Thus its planarity is that of \((\alpha,\beta)\), with both
rotations written in the vertex convention and face cycles counted
by \(\alpha\beta\). Set \(\sigma=f\beta f\). The lane-one track is
the other bipartite map \((\alpha,\sigma)\), by renaming its odd
darts via \(f\); it is planar componentwise in every successful
action by the doublet criterion.

The \(J\pi\) words give exactly the free heights \(Y_i\) with
\(x_{e_i}=x_{o_i}=Y_i\), \(Y_{fi}=Y_i^{-1}\) and \(Y_0=1\).
The full remaining words are
\[
             \prod_{i\in C}^{\alpha\sigma}
                       Y_iY_{\sigma i}^{-1},
             \qquad C\in\operatorname{Cyc}(\alpha\sigma).
\]
Indeed two successive letters starting at \(e_i\) are
\(x_{e_i}x_{o_{\beta f i}}\); their next even return is
\(e_{\alpha\sigma i}\).

For a trivial presentation, both
\(\langle\beta,f\beta f\rangle\) and
\(\langle\alpha,f\alpha f\rangle\) must be transitive. For the
first pair, impose constant values on each of its orbits. Every
two-letter term cancels. For the second pair, the same imposition
makes \(Y_{\sigma i}=Y_{\alpha\sigma i}\), so each cyclic product
telescopes. In either quotient, \(f\) permutes the orbits and sends
their values to inverses. It fixes the orbit of zero, whose value is
one. Any other orbit of orbits contributes either an infinite cyclic
factor or a group of order two. This proves both requirements. Once
\(\beta,\sigma\) are known, the involution \(f\) is therefore unique:
it swaps the two generators and fixes zero, which propagates along
every word. The same argument applies to \(\alpha,f\alpha f\).

Let \(a=c(\alpha)\), \(b=c(\beta)\), and let \(o\) count the
components of \((\alpha,\sigma)\). For each specified rooted
connected plane source \((\alpha,\beta)\) the inventory of accepted
registrations at these parameters is at most
\[
                     C^m\big(\min(a,b)-o\big)!.
\]
For example a candidate \(D=f\alpha f\) together with the *specified*
\(\beta\) gives a planar map with \(o\) components, by conjugating
the other track map with \(f\). In each component mark the least
named \(\beta\)-cycle and root its plane map at the least sheet on
that cycle. Record which cycles are roots and the sequence of rooted
plane maps in their root-name order. This has exponential inventory
in the total number of edges, by rooted plane-map coding and
compositions of the total size. There are at most \((b-o)!\) ways
to assign the other named \(\beta\)-cycles to their canonically
ordered vertices. Cyclic matching phases cost at most the product of
all cycle lengths, at most \(2^m\). This recovers the named \(D\)
and hence \(f\). Counting \(\sigma\) with the specified \(\alpha\)
gives the bound with \((a-o)!\). Rooted plane sources themselves
have exponential inventory. For the named doublet upper bound one
may first transmit the numerical noncrossing comparison and visible
data, giving the actual source names at exponential cost in the total
number of doublets.

The face-word matrix on the \(Y_i\) has rational rank at most
\(m+o-a-b\). Indeed the two terms are the alternating oriented
edge contributions to each face of \((\alpha,\sigma)\). Each
component contributes one dependence, its oriented face sum, while
the planar map has \(m+2o-a-b\) faces. Identifying the \(f\)-heights
cannot increase the matrix rank. The \((m-1)/2\) original free
heights must all die. Hence
\[
             a+b\le (m+1)/2+o,\qquad
             \min(a,b)-o\le (m-1)/4 .
\]
In particular, throughout this sector there are at most
\(C^m\lfloor(m-1)/4\rfloor!\) accepted registrations over a named
source. The bound is exponential if \(\min(a,b)-o=O(m/\log m)\).
It allows both source and target to vary.

If \(\alpha\) is an involution, \(a=(m+|\operatorname{Fix}\alpha|)/2\)
and \(|\operatorname{Fix}\alpha|\ge1\), so the rank inequality
forces \(b=o\) and exactly one fixed point of \(\alpha\). In this
case \(\alpha\) preserves each \(\sigma\)-cycle. In each such
component the face equations, by planarity, are exactly equality
of \(Y_i\) within each \(\alpha\)-cycle: the potentials on the
other shore have just one possible vertex. The group vanishes
precisely when the alternating path in the two involutions
\(\alpha,f\) reaches all sites from zero. A remaining alternating
cycle gives \(\mathbb Z\) or \(C_2\). Thus this case has exponential
inventory for arbitrary \(\beta\), including many equal-length
cycles. When \(\alpha\) is full the same exponential estimate
already follows from \(a=o=1\).
