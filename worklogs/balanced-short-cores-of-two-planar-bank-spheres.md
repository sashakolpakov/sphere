# Balanced short cores of two-bank sphere presentations

In the native two-connected-planar-bank class with k>=2 common A-disks, A fixed-point-free, and B^{-1}C an involution, every sphere output has a balanced thickenable trivial presentation on k-1 generators selected from its original bigon/square relators. Each selected relator has length at most four and each generator has at most four occurrences across the selected system. This is a geometric selection statement: a normally generating family in an arbitrary free group need not contain a normally generating subfamily of size equal to its rank.

## Selecting actual disks

The two planar banks punctured at the common disks form the boundary of the usual genus k-1 handlebody H: take two vertex balls joined by k one-handles. The mixed circuits are disjoint actual attaching curves on ∂H in the regular-embedding/Heegaard construction. They read the alternating bigon and square words in the two-vertex graph J. Choose one edge of J as its spanning tree and omit that edge from the words. Their lengths can only decrease.

For a sphere output the full mixed exponent matrix surjects onto H_1(H;Z). Choose k-1 columns independent over Q, and take the corresponding disjoint attaching curves. Their homology classes in H_1(∂H;Q) are independent as well. Compressing the connected surface ∂H along this set is connected: a disconnected compression would give a nonzero homology relation by the oriented boundary of one component. Its genus is zero, since the number of curves equals the genus of H.

Attach only these two-handles. This is an actual connected submanifold Y of the original S^3 with one boundary sphere. By PL Schoenflies Y is a ball. Consequently the selected k-1 relators already normally generate F_(k-1), and their square exponent matrix is unimodular. In fact every rationally independent maximal selection has this property. This also follows from the partial-attachment argument in [the geometric Heegaard note](../triangular-heegaard-geometric-cost.md#partial-attachments-in-a-sphere-diagram).

The union of the two-vertex spine of H and the selected two-handle cores is embedded as a presentation polyhedron in Y. Contracting the chosen graph-tree edge is an ambient contraction of a tame arc and leaves an embedded one-vertex presentation polyhedron. Boundary intervals of its disk cells on that edge collapse; the other boundary sides spell precisely the normalized words. This is thickenability in Lackenby's sense, not only existence of a planar abstract Whitehead graph. A mixed circuit uses at most four J-edge occurrences. Every common edge occurs four times in total before selecting the subfamily, so the occurrence bound follows too.

## Relation to the recent Andrews--Curtis theorem

Lackenby's Theorem 1.3 applies directly: every such selected balanced presentation is Andrews--Curtis trivial without stabilization. Theorem 1.2 gives a double-exponential stable bound in the square of the presentation length, here length at most 4(k-1). Neither assertion bounds the registration entropy of the native two planar banks. In particular the theorem does not say that a short presentation is reducible by a linear number of bounded geometric operations, or that the inverse moves have a linear-bit description. [Lackenby, Theorems 1.2--1.3 and Section 6](https://arxiv.org/pdf/2606.06122)

Choosing the balanced subset itself costs only O(k) bits: there are at most 2k mixed return cycles. What has not been established is a cheap inverse from the selected balanced words alone to the omitted curves and the full registered table. No count is transferred through that omission here.

## The initial bigon pass

The [shortened-square reconstruction](shortened-square-relators-in-planar-map-registrations.md) passes the independent audit. Cyclically reducing one square to a nonempty bigon gives a direct common endpoint path on one bank and a path of length two on the other; literal bigons are direct on both. Distinct mixed circuits use disjoint physical bank edges. Bounded-degree local continuation marks therefore recover the common endpoint graph in both charts at exp(O(k)) cost. If that graph has u components, component permutations and bounded-degree component isomorphisms give exp(O(k))u! possible registrations, including the 2^k sheet-end choices.

This is the same component-registration mechanism as the earlier [common forest](a-macroscopic-genus-or-registration-drop-for-bounded-returns.md), now read directly from initially shortened relators. It does not justify iterative exposure after identifications of distinct intermediate disks: those newly equal disk names need not lie at one physical bank vertex, so the two short paths no longer supply the same local continuation record.

Thus the exact known model is a bounded-length, bounded-occurrence, thickenable Andrews--Curtis-trivial class with its full two-bank registration retained. The initial corner exposures give the displayed component bound. No constructive factorial sphere family, or stronger geometric inference from the recent Andrews--Curtis theorem, is proved by this pass.
