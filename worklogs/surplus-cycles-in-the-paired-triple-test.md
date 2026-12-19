# Pinning surplus cycles in the paired-triple test

In the [paired-triple model](one-product-equation-for-each-paired-triple.md), write \(G_\triangle\) for the group with one generator per \(Q\)-cycle and one product equation per positive triple. Write \(G_{\rm first}\) for the original signed-word group with one generator for each paired triple, with the successive signed generator names around each alternating word as relator. Keep the connected plane anchor \((W,J')\) and the registration \(J\), but allow \(c(Q)\ne g\). Products follow right path order.

Set \(R=W^{-1}J'\) and \(T=JW\). If the \(k\) components of \((T,R)\) are all planar, then
\[
                  k-1=c(Q)-g,\qquad
                  G_\triangle\cong G_{\rm first}*F_{k-1}.
\]
One can kill the free factor by attaching \(k-1\) explicit pairs of triples. The resulting diagram has exactly as many \(Q\)-cycles as product equations and its triangle group is \(G_{\rm first}\).

## Component potentials

The Euler sum of the \((T,R)\) rotations is
\[
      c(T)+c(R)+c(TR)-6g=3g+(g+2)+2c(Q)-6g.
\]
Here \(TR=JJ'\) has two oppositely directed circuits for each alternating word. Equating this sum to \(2k\) gives the first formula.

Take values in any group. A triangle assignment has \(s_{iJ}=s_{iJ'}=s_i^{-1}\) and cyclic product one at each \(W\)-triple. Integrating on the connected plane pair \((J',R^{-1})\), with one prescribed base dart assigned potential 1, gives unique \(R\)-constant potentials \(q\) with
\[
                  s_i=q_i^{-1}q_{iW}=q_i^{-1}q_{iJ'}.
\]
The [spanning-tree integration rule](one-product-equation-for-each-paired-triple.md#two-pairs-on-the-same-darts) applies since \(J'R^{-1}=W\). Put \(x_i=q_i q_{iT}^{-1}\). The identity \(WJW=J\) makes \(s_{iJ}=s_i^{-1}\) equivalent to \(x_{iW}=x_i\). The \(x\)'s invert across \(T\), hence across \(J\), and their products telescope along \(TR\). They define an assignment to \(G_{\rm first}\).

Conversely take any such word assignment \(x\). In **each** planar \((T,R)\)-component integrate the labels \(x_i\) by the same rule for the potential \(q^{-1}\), normalizing its value to 1 on one chosen root of that component. Denote the resulting \(q\)-values by \(q_i^0\). They satisfy \(x_i=q_i^0(q_{iT}^0)^{-1}\). Every solution of this transport equation constant on \(R\) has the form
\[
                   q_i=q_i^0 h_{C(i)}
\]
for unique constants \(h_C\) on the components. Fix \(h_C=1\) on the component containing the original base dart, choosing that dart for its root. The remaining \(k-1\) values are arbitrary. The displayed formula for \(s_i\) restores a triangle assignment with these gauges and exactly the given \(x\). The constructions are inverse and natural in the target group. In particular, evaluating them on the presented groups and the free gauge generators gives the claimed free-product isomorphism.

Make a graph on the components \(C\) by allowing edges \(C(i)\to C(iJ')\). This graph is connected since \(J',R\) generate the connected anchor. An entire alternating word supplies just one unordered component pair. For its successor \(iJJ'\), the first component is unchanged since \(JJ'=TR\), and \(iJJ'J'=iJ\) is in the component of \(iJ'\) by the inverse \(TR\) walk. Choose \(k-1\) distinct \(Q\)-variables over the edges of any spanning tree of this graph. Setting \(s_i=1\) at the chosen edge is exactly
\[
              h_{C(iJ')}=(q_{iJ'}^0)^{-1} q_i^0 h_{C(i)} .
\]
Inverting the transport if necessary, these equations uniquely determine all gauges from the based one. They impose no condition on the original word assignment. Thus after these pins the triangle group is isomorphic to \(G_{\rm first}\). The chosen generators may be translated by words in the first factor in the displayed free-product coordinates.

The same component graph shows that the plane hypothesis is necessary for a balanced completion by pins alone. For arbitrary component genera, assign independent free letters \(h_C\) to the components, with the based one set to 1, and take \(q_i=h_{C(i)}\). Then \(x_i=1\), and the triangle assignment gives the oriented edge differences \(h_{C(i)}^{-1}h_{C(iJ')}\). These generate \(F_{k-1}\) along a spanning tree. If the chosen pin edges do not connect all components, identify their two values \(h_C\) and retain a nontrivial free quotient. Thus at least \(k-1\) pins are necessary. The unrestricted Euler sum gives \(c(Q)-g=k-1-\sum_C \mathrm{genus}(C)\), while balance allows exactly \(c(Q)-g\) pins. Consequently a balanced, normally generating completion by this gadget exists precisely when all original components are plane and \(G_{\rm first}=1\). The pin edges of any such completion form a spanning tree.

In fact \(G_{\rm first}=1\) alone forces the required Euler equality. More generally let \(b\) be the dimension of its binary character space. The two exponent matrices are transposes modulo two, so the dimension for \(G_\triangle\) is \(c(Q)-g+b\). The free quotient above forces
\[
         k-1\le c(Q)-g+b,\qquad
         \sum_C\mathrm{genus}(C)\le b.
\]
Thus a trivial first group always admits this completion, even without prescribing \(c(Q)\) in advance.

## A fixed pair realizing one pin

Use six new darts with \(W=(0\ 1\ 2)(3\ 4\ 5)\) and \(a\)-darts \(0,1,5\). Choose the unique reversing registration \(J=(0\ 4)(1\ 3)(2\ 5)\) and the turn matching
\[
                         J'=(2\ 0)(3\ 5)(4\ 1).
\]
The anchor consists of two looped vertices joined by one edge, with a plane rotation. Its \(Q\) on the \(a\)-darts is \((0\ 1\ 5)\). Its single equation is \(z^2=z\).

Take an old turn edge \((b,a)\) in the cycle to be pinned. In the disjoint union replace the two turn edges \((b,a),(2,0)\) by \((b,0),(2,a)\). Leave all registrations and rotations as specified. The two old \(Q\)-cycles splice into one, because the two exchanged destinations are on different cycles; every other old cycle is unchanged. Thus all three new occurrences have the old selected variable as their name. On these names the only new relation is its pin. The number of \(Q\)-cycles stays constant while the number of positive triples increases by one.

The anchor remains connected: cutting the new loop edge leaves its component connected, and both sides of the old cut reconnect through that component even when the old edge is a bridge. It remains planar. In the face permutation \(WJ'\) the two sides of the gadget loop belong to different faces. Splicing the two edges uses each of those two faces in a merge with an old face, reducing the total face count of the disjoint union by two. Equivalently, cut each old edge at an interior point and join its small two-ended boundary to the other one, reversing their boundary orders. The joined rotation has Euler characteristic two and preserves the marked incidences at all old triples.

Use one copy of this fixed pair at each chosen tree edge. The old turns for different selected variables are distinct. After each splice the other selected variables are still available. A based input is recovered by excising the indicated copies and restoring their two former turn edges. If the pin positions vary with the registration for one fixed original anchor, the set of selected old turn edges has at most \(2^{3g}\) choices. For each fixed subset, the enlarged anchor and the added triple registrations are prescribed, and distinct original registrations remain distinct. In particular a superexponential stock with \(G_{\rm first}=1\) and these planar component rotations would survive the pinning, since \(c(Q)\le 3g\).

The [verifier](verify_surplus_cycles_in_the_paired_triple_test.py) checks both kinds of turn edge, the spanning-tree choice, component Euler counts and noncommutative assignments before and after successive pins.
