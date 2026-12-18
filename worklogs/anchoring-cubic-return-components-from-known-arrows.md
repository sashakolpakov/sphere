# Anchoring cubic return components from known arrows

Consider the [two order-three permutations in the four-residue mother](triples-in-the-opposite-conjugation-equation.md). All permutations act on the right. The named data are a full cycle \(T\), its prefixes \(K,H\), and
\[
       P=QT,\qquad P^3=Q^3=1,\qquad KQ=QH^{-1}.
\]
With one site pinned and one row omitted, a pass requires the remaining rows
\[
 z_{iP} z_{iP^2}=z_{jQ}z_{jQ^2},\qquad j=iK^{-1},
\]
to kill all the letters. The following reconstruction uses a condition on the unknown arrows that is necessary even over \(\mathbb F_2\).

## A general stopping rule

Supply the fixed-point sets of \(P,Q\), some named \(Q\)-arrows, and the arrow at the pin if it was not already supplied. The fixed-point sets cost two bitmaps and the pin costs at most one image. Every known \(P\)-arrow is equivalent to a known \(Q\)-arrow at the same source. An arrow determines all arrows on its \(K\)-cycle by conjugation. Two consecutive arrows of either order-three permutation complete their triple. Iterate these rules.

For an actual passing completion, let \(D\) be the set of sources still unknown. It is a union of \(K\)-cycles. A triple of \(P\) or \(Q\) contains zero, two or three sources in \(D\). A fixed point belongs to the known set. On \(D\) make one component relation from the following choices:

* Join a site to its \(K\)-successor.
* For each triple with two unknown sources, join those sources.

Make a matrix over \(\mathbb F_2\) with one column per resulting component and one row for each triple whose three sources are unknown. Count incidences modulo two, including repeated visits to a component. **On a pass this matrix has full column rank.** Indeed assign a bit to each component and zero to every known source. This is constant on \(K\)-cycles. If the bit vector is in the kernel, every genuine triple has sum zero and every fixed point has value zero. Hence the two terms on each side of the native row sum to the value of its missing site. Those values are equal by \(K\)-invariance. The assignment solves every row and the pin. A nonzero vector contradicts passing.

In particular, when the known sources meet every genuine triple of both permutations, closure under the two rules already reconstructs the whole action. In general one further source image per component suffices. In a two-unknown triple, after one of those sources is learned, the two known arrows are consecutive in some order and determine the third. Thus closure propagates from the chosen sources even when the decoder initially has no names for the triples or components. A bitmap can specify the selected sources. The number of images required is at most the number of wholly unknown triples at the stall.

## An application with a factorial hidden matching

Take \(2r\) slots, of which \(r\) have type 0 and \(r\) have type 1, on a single oriented cycle \(\sigma\). Match the slots of type 0 to the slots of type 1 arbitrarily. A matched pair has six distinct sites \(a,b,c,d,E,G\). The names \(a,d,E\) belong to its type-0 slot and \(c,b,G\) to its type-1 slot. Call \(E,G\) the incoming sites of their respective slots. Let \(F,H'\) be the incoming sites of the successors of its type-0 and type-1 slots, respectively. At exactly one designated slot, take its outgoing site to be a fresh site \(t\) instead of the incoming site of its successor. Use the triples
\[
           P=(a\ b\ F)(c\ d\ H'),\qquad
           Q=(a\ c\ E)(b\ d\ G)
\]
at each pair of slots. Here the display lists disjoint cycles of each permutation over all pairs. The new \(t\) is fixed by \(Q\); the bypassed incoming site is fixed by \(P\).

The numerical clock \(T=Q^{-1}P\) is full. Before splitting the designated link there are two circuits. One reads \((E,d)\) at a type-0 slot or \((G)\) at a type-1 slot and goes to its successor. The other reads \((a)\) or \((c,b)\) respectively and goes to its predecessor. This follows from \(ET=d,\ dT=F,\ GT=H',\ cT=b\). At \(a\) the predecessor is reached through \(EP\), and at \(b\) through \(GP\). Splitting the link exchanges the continuations of the two circuits and inserts \(t\), giving one clock.

Up to simultaneous renaming, the slot types and their circular order have only exponentially many descriptions. The matching of the two types can contain \(r!\) choices before the native test. For **arbitrary** prefixes \(K,H\) the number of passing named actions in this family is at most \(C^r\), with an absolute constant \(C\).

To see this, choose the split slot as the starting point and record the ordered list of slot types. Naming the origin of the numerical \(T\) costs one more site. The two circuits just described locate all \(a,d,E\) and \(c,b,G\) in their respective slots even before the hidden matching is known. Record \(K,H\) as noncrossing permutations in that numerical circle, at exponential cost.

Every incoming site has a known arrow, \(EQ=a\) and \(GQ=b\), within its own slot. The arrow at \(t\) is known as well. If a single internal arrow is learned, the two slots of its pair are identified: their four possible arrows are \(aQ=c,\ cQ=E,\ bQ=d,\ dQ=G\). All four then become known. Alternate this step with propagation around \(K\)-cycles. One may initially supply the slot partner of the pin at a cost at most \(r\), if the pin is internal.

If any pairs remain unknown, assign 1 to their four internal letters and 0 elsewhere in \(\mathbb F_2\). The assignment is constant on \(K\)-cycles since any cycle meeting a known arrow was fully propagated. Every \(P\)- and \(Q\)-triple contains either zero or two internal letters with value 1. Both fixed points are external and the pin has value 0. This supplies a nonconstant solution of all native rows. Hence a pass reconstructs the entire hidden matching. The same argument is an instance of the general stopping rule: each triple contains an external dart with its arrow known initially.

[Checks of the two clock circuits, reconstruction, and the binary witness](verify_cubic_arrow_anchoring.py)
