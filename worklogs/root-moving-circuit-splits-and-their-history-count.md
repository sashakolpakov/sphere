# How many choices can a moving dipole or packet root retain?

Start from a four-coloured bipartite table on \(m\) black chambers, with
a distinguished flag. Permit either of the following insertions.

* A proper two-dipole opens two differently coloured edges of a common
  bicoloured circuit. The moving flag specifies the first edge and colour
  pair up to boundedly many choices. The other edge can be anywhere on
  that circuit.
* A [two-triple packet](pointed-two-triple-insertions-and-colour-switches.md)
  uses two gaps of the same nonreference colour \(c\). The flag specifies
  the first gap up to boundedly many choices. For this operation both
  the input and the output must be spheres. Use the same reference
  colour throughout and allow the active colour to change at each insertion.

After a move choose the next distinguished flag in at most \(b\) ways.
It may follow any of the fresh hubs onto any of its incident circuits.
More generally, the \(b\) alternatives may be specified by the complete
current state. For \(t\ge1\) the number of permitted **histories** from
any fixed seed satisfies
\[
                          H_t\le [K(1+m/t)]^t .
\]
Here \(K\) depends only on the bounds on the flag and role choices.
In particular the logarithmic gain from \(t=o(m)\) such insertions
is \(o(m)\), and moving to fresh long circuits does not give unbounded
exponential rate from a fixed seed. The estimate counts histories
before any identification of isomorphic endpoints.

## A weight for each rooted state

Fix \(0<\lambda\le1\) and write \(f(s)=1+\lambda s\). Measure circuit
lengths and component sizes in black chambers. Give each bicoloured
circuit \(B\) a factor \(f(|B|)^{-2}\). Give each component \(H\) of
each three-colour residue **containing the reference colour** a factor
\(f(|H|)^2\). Let \(W\) be their product. In each such residue the
circuits of its two nonreference colours partition the black chambers,
and \(f(a+b)\le f(a)f(b)\). Each positive factor is thus bounded by
the product of \(f(|B|)^2\) over that component's two-colour circuits.
The three residues use distinct colour pairs. On a table with \(n\)
black chambers this gives
\[
                     e^{-12\lambda n}\le W\le1 .
\]
Indeed the circuit lengths sum to \(6n\) over the six colour pairs,
and \(\log f(s)\le\lambda s\).

For a circuit of length \(L\) with a specified starting position, the
partner positions have distinct cyclic distances \(j\). The estimate
used below is
\[
 \sum_{j=0}^{L-1}\frac{f(L)^2}{f(j)^2f(L-j)^2}
 \ \le\ 4\sum_{j=0}^{\infty}\frac1{(1+\lambda j)^2}
 \ \le\ 4(1+\lambda^{-1}).
\]
The first bound follows from \(f(L)\le f(j)+f(L-j)\) and squaring.
It still applies if either denominator is increased by lengthening
the corresponding daughter circuit.

## What changes in a proper two-dipole

Take the cut colours \(c,d\). Insert a new black and a new white
chamber joined in the other two colours. Reconnect the cut edges to
these chambers preserving the bipartition. Along the old \(c,d\)
circuit there are \(L\) possible \(d\)-edges for the specified
\(c\)-edge. The new circuit sizes run through \(j+1,L-j\) for
\(0\le j<L\) by following the two segments of the old circuit.
The other two colours gain a singleton circuit. Each mixed pair
subdivides one old circuit, increasing its length by one.

Each three-colour residue adds a black chamber to one existing
component. If it contains just one cut colour, the old cut edge is
replaced by a connected path through the two new chambers. If it
contains both cut colours, the two cut edges lay on their common old
circuit. Removing them leaves the containing three-colour component
connected. Indeed any cut using only these two colours would have
balanced shores by the third, uncut matching. A nonempty cut with
at most one edge of each of the two named colours cannot have signed
count zero in each colour. The new chambers attach to that same
component. Thus the product of positive weight ratios is bounded by
\((1+\lambda)^6\), and the negative ratios apart from the split are
at most one. The displayed distance sum bounds the total relative
weight of all partners by \(O(1/\lambda)\).

## What changes in a sphere-preserving two-triple packet

Normalize the reference matching to \(I\). Write \(d,e\) for the two
nonreference colours other than the active \(c\). For either
\(k=d,e\), group the weight of the \(c,k\) circuits with that of the
\(I,c,k\) components. The packet subdivides two \(c\)-arrows and gives
both \(d,e\) the same transposition on its two fresh columns.

If the two chosen sources belong to the same \(P_k^{-1}P_c\) cycle,
the containing \(I,c,k\) component grows from \(h\) to \(h+2\).
The cycle of length \(L\) splits into lengths \(j+1,L-j+1\), where
\(1\le j<L\) is the directed distance between the two sources. In
fact each source now goes through a fresh column to the old successor
of the other source. The positive ratio \(f(h+2)^2/f(h)^2\) is at
most nine. The negative ratio is at most one and has total at most
\(4(1+\lambda^{-1})\) as the partner varies.

If the chosen sources lie in different \(c,k\) cycles, the two cycles
merge. **Their old \(I,c,k\) components must also have been distinct.**
In that residue the old \(I,c\) circuits are subdivided, the \(I,k\)
circuits gain a fresh transposition cycle, and the number of \(c,k\)
circuits decreases by one. The size in black chambers increases by two.
Hence the total Euler characteristic of its link surfaces decreases by
two. All links are spheres at both ends of the move, so the number of
components decreases by one. The only possible merger joins the two
components containing the cuts. Equivalently the new transposition of
\(k\) connects the two subdivided \(I,c\) circuits.

Let the old cycle lengths be \(L_1,L_2\) and the component sizes be
\(h_1,h_2\), respectively. The new sizes are \(L_1+L_2+2\) and
\(h_1+h_2+2\). The exact combined ratio is
\[
   \frac{F(L_1,L_2)^2}{F(h_1,h_2)^2}\le1,\qquad
        F(a,b)=\frac{f(a)f(b)}{f(a+b+2)} .
\]
The inequality uses \(h_i\ge L_i\) and monotonicity of \(F\) in both
arguments. This accounts for the possibly large increase in the weight
of the merged bicoloured circuit.

The \(I,d,e\) residue gains a separate component on two black sites
with two singleton \(d,e\) circuits, contributing
\(f(2)^2/f(1)^4\le1\). All reference bicoloured circuits are merely
lengthened or acquire a separate transposition.

At least one of the \(c,d\) and \(c,e\) cycles must split. Otherwise
the preceding link calculation puts the selected sites in distinct
\(I,c,d\) components, hence in distinct \(I,c\) circuits. The exact
packet cancellation then makes the output equivalent to the old table
with just the two \(c\)-targets exchanged. In that switched sphere the
two selected facets belong to the same circuit with **each** of the three
other colours, since all three pairs were distinct before the switch.
The facets therefore have the same three side edges. Their union is an
embedded two-sphere because the three vertex ranks are distinct and each open
facet occurs once. It separates the sphere. On erasing the two dual
\(c\)-edges every other matching lies inside the two shores. Each
shore has equal black and white populations, so one removed \(c\)-edge
points in each direction. Exchanging the targets again pairs chambers
internally on each shore, contradicting connectivity of the old table.
[Packet cancellation and matching formula](pointed-two-triple-insertions-and-colour-switches.md#exact-topology-of-the-modification)

For each of the at most two choices of a split pair, sum over the
partner's distance in that circuit. The other pair has combined ratio
at most nine if it splits and at most one if it merges. Thus the sum
of \(W(\mathrm{child})/W(\mathrm{parent})\) over *all* successful
partners of the root is \(O(1/\lambda)\). The argument requires no
assumption on which pair supplies the split at the next move.

## Iteration and the scope of the count

Including the boundedly many flag and role choices, let \(K_0/\lambda\)
bound the sum of relative weights of children for either move. Induction
gives a total terminal weight at most \((K_0/\lambda)^t\) over histories.
Each terminal table has at most \(m+2t\) black chambers. Consequently
\[
         H_t\le e^{12\lambda(m+2t)}(K_0/\lambda)^t .
\]
Taking \(\lambda=t/(m+2t)\) proves the assertion. The same argument
applies to two-dipoles alone without restricting the input manifold.
The three-colour link and connectivity arguments enter for two-triple
packets. A batch whose intermediate packet tables may have positive-genus
links, or a rule changing the reference of successive packets, has
different chart terms and is outside this estimate.

### Two serial packets returning to the original manifold

The same estimate admits the following additional operation even with
variable references. On the same two old \(c\)-arrows insert two packets
in series, with straight \(c\)-strands between the successive packets.
Use distinct physical reference colours \(k,l\) in that order, and let
\(h\) be the fourth colour. Require that the old arrows lie on one
\(c,k\) circuit and on one \(c,l\) circuit. The first gap and the role
choices are still pointed.

Traversing the two strands with colours \(c,j\), a packet interchanges
the strands precisely when \(j\) differs from that packet's reference.
Thus \(c,k\) and \(c,l\) each switch their old successors once, whereas
\(c,h\) switches them twice. The first two circuits split into
\(j+2,L-j+2\) in their respective cyclic distances. The \(c,h\)
circuits inherit their old partition with the corresponding longer
paths. In the full table the chosen ends of the \(k\)-packet lie in
distinct \(c,k\) daughter circuits, so its two proper dipole
cancellations cross the external strands. The \(l\)-packet now sits on
the two crossed old arcs, in distinct \(c,l\) circuits. Its cancellations
uncross the strands. The resulting table is exactly the input.

All three-colour components meeting the new chambers are also explicit.
In each of \(c,k,l\), \(c,k,h\), and \(c,l,h\), at least one of the two
blocks has distinct internal permutations for the two non-\(c\) colours.
That block joins both strands. If the other block has equal permutations
there, each of its two internal pairs is connected to the first block
by a \(c\)-strand. All four ports belong to one connected inserted
piece. The old \(c\)-edges were already in one component of that residue
by the shared \(c,k\) or \(c,l\) circuit, so that component simply
gains four black chambers. The \(k,l,h\) residue gains two separate
components of size two. Positive chart ratios are therefore bounded
even if the physical \(k,l\) change at every double operation. All
bicoloured ratios apart from the two splits are at most one, and one
of the splits supplies the same \(O(1/\lambda)\) partner sum. Such
double operations can be mixed with the two preceding moves using
their same weight. The terminal size is now at most \(m+4t\).

The native verifier tests the circuit lengths and the induced partitions
of old sites in the three-colour residues on single-contour sphere seeds
through four triples. It recognizes 3,134 two-dipole outputs and 940
corrected two-packet round trips as spheres. Among single-packet outputs
it independently checks the necessary split and component-merger
conditions for 316 sphere occurrences. [Matching and native checks](verify_root_moving_circuit_splits.py)
