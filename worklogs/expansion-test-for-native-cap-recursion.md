# Expansion tests a proposed balanced cap recursion

In the [native cap extraction](marked-native-caps-for-opposite-row-components.md), every old flag survives in one child. An old beta edge is unchanged. An old alpha edge also stays inside one child unless it crosses a cut circle. Consequently, for ANY union U of the sets of old flags belonging to selected children,

    |boundary_G(U)| <= T,

where G is the original four-colour flag graph and T counts the alpha intersections with the cut circles. This uses actual edge occurrences; loops, repeated intersections of one edge and later cap chords cause no difficulty. Removing the old alpha edges met by the cut circles separates all the child flag sets, although added cap chords may reconnect pieces within an individual child.

If G has edge expansion epsilon, then

    T >= epsilon min(|U|, |V(G) minus U|).

In particular fix 0<eta<=1/2. If no child contains more than (1-eta)|V(G)| old flags, one can take a union with between eta|V(G)|/2 and (1-eta/2)|V(G)| flags: either a single child already lies in that range, or accumulate smaller children until the lower threshold is first reached. Thus

    T >= (epsilon eta/2) |V(G)|.

For normalized rows of length at most four, T<=8p. A balanced cut of an expanding input therefore requires p to be linear in its old size. This is an obstruction to a balanced, sparse, size-preserving recursion ON THOSE INPUT CHARTS, not an obstruction to an exponential count. Expanding charts may themselves have cheap direct descriptions, or a recoverable change of presentation may destroy their expansion.

The repository's [simultaneous expansion construction](simultaneous-expanding-schreier-completions.md) already transfers arbitrary sphere inputs to expanding coloured sphere tables at linear cost. It is not assumed here that its outputs retain expansion after every further contraction or two-family length normalization. Any use of expansion to rule out a proposed recursion on that narrower class must check that additional step. Conversely, a proposed uniform separator argument cannot simply use sphere topology to infer small cuts of general flag graphs.

This test suggests the correct dichotomy for the upper search: find a shrinking cut with a summably small inverse cost, OR directly encode the large remaining core. A bound on its residual link genus alone has not supplied the latter code.

## Adaptive peeling need not split the root in one balanced step

Root independently checked this adaptive argument. Flag loss and edge changes can be charged at their first occurrence, at O(p_v) per processed step, including sparse protective replacements. Freezing every off-path child makes a genuine partition once no group has more than half the original identities. Every crossing edge of the original graph was edited on the followed path or touches a lost identity, so bounded degree supplies the required O(sum p_v) bound. Summing original expansion over all partition parts then forces a linear total charge, without needing expansion of any later child. The sparse-tariff consequence uses each processed chart's surviving original identities to bound its size below by N/2. This is a statement about this certificate's accounting, not a lower bound on all possible descriptions of those charts.

For the [normalized sphere-core extraction](sphere-core-after-peeling-native-row-balls.md), a single step keeps a distinct descendant of every old flag except O(p), and all old edges outside O(p) exceptions survive between their descendants in one output chart. Before contraction this follows directly from the partition by old component and core: the β edges are retained within the appropriate piece; uncut α edges between old crossings remain unless an interface or a new finger subdivides them. There are O(T+p)=O(p) of these incidences. A finger touches only its source and target edges, regardless of the length of the arc in the empty face. The [child-derived repair](child-derived-planar-patches-for-a-sparse-cap-inverse.md) obeys the same bound. The O(p) sparse 1-dipole and 2-dipole operations or protective-vertex replacements affect O(p) flag/edge occurrences. Calling every old flag touched by such a change exceptional gives the stated property at the normalized output.

Start with an N-flag graph of fixed expansion ε. Follow the unique child containing more than N/2 surviving original flag identities, while such a child exists. Freeze its siblings; do not process those branches for this argument. If the path terminates by reducing its surviving original flags to at most N/2 in every piece, form a partition of the original flags into the frozen and final pieces, plus one singleton per lost old flag. Every part has size at most N/2. An original edge whose endpoints land in different parts must have become exceptional during a step on this one path, or touch a lost original flag. Degree is four. Hence the number of crossing original edges is O(sum_path p_v). On the other hand, summing the expansion inequality over all parts and dividing by two gives at least εN/2 such crossings. Therefore

    sum_path p_v = Ω_ε(N).

Every processed node on this path had more than N/2 original flags and hence size at least N/2. This rules out an adaptive proof based on universally bounding the gross charge sum p_v log(node size) by O(N), even with arbitrarily unbalanced peeling, unless one directly encodes an unshrunk terminal. The [protected contraction](protected-contraction-to-expanding-bounded-crystallizations.md) shows that the expanding normalized input sector can carry all the unknown sphere entropy. The sharper sparse tariff p_v log(2+size_v/p_v) can still be linear when a bounded number of macroscopic splits suffice. More quantitatively, if all p_v≤N/f(N) on this path, then the sum of the sparse tariffs is Ω_ε(N log(2+f(N))). This is a lower bound on the sum of a particular certificate's proposed charges; individual highly structured input certificates may admit shorter encodings.
