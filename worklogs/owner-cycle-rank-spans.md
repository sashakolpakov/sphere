# Minimum ranks of occupied threshold cycles

Assume each increasing empty rectangle is adjacent in time or in rank. The balanced cap words have this property. Partition all ranks into contiguous bands, each one increasing in query time. The superleaf bands and internal cap bands are one such partition. Keep an occupied arrow at threshold k if it transfers at least k direct b children.

Let a be the smallest rank on an undirected cycle at this threshold. Both of its incident cycle edges point to higher ranks, since every owner transfer goes forwards in time and upwards in rank. There are only two possible distinct outgoing arrows. They must be the immediate chronological successor p and the later rank successor a+1, with p>a+1.

The write of p clips the surviving part of the old owner of a to targets strictly below p. Indeed on every target above p the new frame of rank p has already popped the lower frame a. Lower targets follow their near path. An old owner never gains new target descendants. Thus at the later write q=a+1 every b child actually contributed by a carries only ranks

    a+1 < y < p.

At q the nonterminal children in this list inject into distinct first surviving older frames of ranks T strictly between q and their respective y. A historical frame has at most one live occurrence. A band can contribute at most one such T: all queries in the band proceed in increasing rank, and after T+1 has been queried T is absent forever from routes above it. At an upper band endpoint the same one-candidate bound still holds for that band. The native-gap terminal uses its endpoint contribution rather than a paid internal arrow. These facts follow from the [frame injection](live-descending-witnesses-for-owner-width.md) and [paid endpoint rule](upper-run-populations-and-owner-transfers.md#exact-census-of-the-directed-gate-weights). In particular

    k ≤ w(a,a+1) ≤ number of bands meeting the open rank interval (a+1,p).

The entire interval belongs to the rank span of the cycle. As a result, the graph induced by fewer than k successive rank bands is acyclic at threshold k, even when the original queries outside those bands are retained in computing all the actual weights.

There is a corresponding exact way to count the cycle increments. Insert the vertices in decreasing rank and retain the edges from each newly inserted a to previously inserted higher ranks. A vertex with no higher neighbour creates a component. A vertex with one higher neighbour attaches to its component. With two higher neighbours it contributes one to the cycle rank exactly when those neighbours were already connected; otherwise it joins their components. Thus the threshold cycle rank counts only the source minima with both heavy outgoing arrows and an existing higher-rank bypass. For each such minimum its immediate time jump spans at least k bands as above.

There is a further requirement inside each supplying band. A paid frame witness T predates a: on the old stack of the target y it precedes the oldest frame a removed at q. For every witness except a band endpoint, T+1 must still be unqueried at q, while T+1 occurs after T by the monotone band order. Hence at least one interrupted band gap in each such witness band satisfies

    time(T) < time(a) < time(a+1) < time(T+1),
    a+1 < T < p.

This is a containment of time intervals, with disjoint ordered rank positions among the witness bands. A band-end witness still has a live larger target below p but need not furnish the consecutive-rank containment. The quotient graph on coarse band intervals can have repeated contacts. Neither this restriction nor a large time jump alone prices the required higher-rank bypass.

### Spacing of outgoing recipients

The range argument also works for an arbitrary full-successor input. List one owner's occupied outgoing recipients p₁,p₂,… in chronological order. Their ranks strictly decrease: an earlier recipient of smaller rank would lie in the open increasing rectangle between the owner and the later recipient. Each write pᵢ clips the original owner's surviving targets below pᵢ. Hence for every j>i, the paid arrow to pⱼ has weight at most the number of increasing bands intersecting (pⱼ,pᵢ), by the same first-frame injection. In particular, even a source outside a block of fewer than k consecutive bands has at most one threshold-k outgoing recipient inside it. The induced graph on the block is a forest of trees directed toward unique sinks, since all edge times increase and each vertex has at most one such outgoing arrow.

### Incoming donors are spaced in chronological runs

Fix a recipient q and list its occupied incoming donors t₁,t₂,… in chronological order. Their ranks decrease with time, by the same empty-rectangle condition. For i<j, a paid upper episode supplying tⱼ must occur strictly after tᵢ and strictly before tⱼ. Indeed its collector is the largest lower query after that episode and before q. An episode preceding tᵢ would have the larger tᵢ present and could not select tⱼ. Neither donor lies inside an upper episode since both are lower than q. Each maximal increasing chronological run contributes at most one of the episodes between these donors: once its entries exceed q they stay above q to the end of that chronological run. The exact paid-population formula therefore bounds w(tⱼ,q) by the number of increasing chronological runs meeting the open time interval (time(tᵢ),time(tⱼ)).

It follows that any recipient, even outside a given block of fewer than k successive increasing runs, has at most one threshold-k incoming donor inside it. Hence the subgraph induced by such a time block is a forest directed from unique sources. Within the intersection of such a time block and a block of fewer than k increasing rank bands, each vertex has indegree and outdegree at most one. Its components are directed paths or isolated vertices. In particular every threshold cycle, even without the unit-coordinate restriction, must span at least k bands in rank and at least k runs in time. These simultaneous restrictions do not bound how many different such components communicate across the block boundaries.
