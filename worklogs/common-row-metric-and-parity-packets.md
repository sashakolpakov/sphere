# Registering opposite rows by two simultaneous walks

Let a bipartite four-colour crystallization have $2s$ native vertices and $k$ opposite 23 rows. Contract the row disks in the 023 and 123 planar charts. The resulting connected planar multigraphs $M_0,M_1$ have the same true row set $V$, but their rooted map codes initially give it two separate namings. Each native colour-$i$ edge is one edge of $M_i$. Each true slot of a row contributes one half-edge in each chart. Use the [marked proper-dipole normalization](bounded-row-crystallization-normalization.md) when a uniform degree bound is required. It gives $s'\le2s$ and maximum row degree four.

On the true common row set define

```
d(r,t) = dist_M0(r,t) + dist_M1(r,t),
L = minimum spanning tree length of (V,d).
```

**Walk code.** For rows of degree at most four, the number of unlabelled inputs with $2s$ native vertices and $L\le l$ is at most

```
exp(O(s+l)).
```

Give both rooted planar charts. Their map data and native slot and colour decorations cost $O(s)$ bits. Mark one true root row separately in each map. Double the edges of a true minimum metric spanning tree and use any closed tour with each tree edge traversed twice. For each successive tree traversal from $r$ to $t$, supply two independent shortest native edge walks, one in each map. Use a direction alphabet of four entries at each vertex, ordered by the known rooted chart. Mark the end of each walk. The total number of directions in both alphabets is $2L$. There are $2(k-1)$ pairs of successive stops. The decoder matches the two rows reached at each stop and checks repeated registrations for consistency. A tour of a spanning tree visits every row. Once their names are matched, the dihedral alignment of all native slots costs at most the product of twice the row degrees, hence $\exp(O(s))$. The two charts then specify all four matchings. No tree shape, independent terminal names, jump-pairing table, or chronological list of root addresses is required. For one row the tour is empty.

This code is available for any such pair of planar charts. For the sphere problem the pertinent unknown is the joint row distance in its actual two charts, possibly after other exponentially recoverable changes.

## Two-terminal packets from binary homology

For a binary homology sphere, let $D$ be the native row-by-column incidence matrix modulo two. Each 01 return column records its parity of visits to the 23 rows. The native Heegaard cofactor has rank $k-1$, and all row and column sums vanish. For distinct $r,t$ there are exactly two complementary subsets $U$ of 01 columns with $D1_U=e_r+e_t$. This follows because the image is the whole even-sum subspace and the column kernel is the span of the all-ones vector.

Let $w(U)$ be the sum of the half-lengths of the chosen 01 returns. In $M_i$, retain each colour-$i$ edge contributed by a return in $U$. There are exactly $w(U)$ such edges and their odd-degree vertices are exactly $r,t$, since a slot contributes one colour-$i$ half-edge in each chart. The odd vertices lie in the same connected component by the handshaking lemma. Therefore

```
d(r,t) <= 2 min(w(U), w(complement U)).
```

The same inequality applies to an arbitrary relator packet with these two odd terminals. It makes the code applicable without transmitting any of the subsets. If $P$ is the minimum, over trees on the true rows, of the sum of the smaller packet weights of their edges, then $L\le2P$. Both $P$ and $L$ are defined on complete inputs. The decoder uses the transmitted short walks and never assumes that it knows the row identification in advance.

The native signed disk system supplies other possible two-terminal packets in a simply connected sphere. For this estimate binary homology already suffices. It provides no linear bound on $P$ or $L$. In particular, existence of a dual van Kampen proof for every row difference does not bound total walked length, and bounded degree of an individual native row does not bound its repetitions in a collection of proofs.

## Independent audit

The root agent checked the code and the parity estimate directly. Bounded degree supplies a constant port alphabet; two end-of-walk symbols per tree traversal cost only O(k) bits. Repeated visits transmit no new row name, and each row is reached because the underlying tour spans V. Alignment at a row remains a finite dihedral choice. The complete two charts with these alignments recover the original coloured graph, so neither a separately labelled tree nor its vertex permutation is hidden in the code. In the parity argument, loops contribute two to a row degree and cause no exception. The two odd vertices must belong to the same component, and a path in that component uses at most its total selected edges. The subsets U are used only to prove an upper bound on distance; the decoder does not receive or compute them. No linear estimate for the metric MST is established by this audit.
