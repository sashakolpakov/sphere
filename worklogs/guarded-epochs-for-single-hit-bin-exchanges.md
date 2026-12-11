# One hit per inserted arc on a factorial-scale stock with few remaining cuffs

Use the [one-bank sphere chart](one-retained-bank-for-two-hamiltonian-cuff-orders.md). Fix \(k\) ordered bins and \(e\) chronological epochs. Begin each epoch by scheduling one guard visit to every bin, in descending bin order. Follow the guards by any word in the bins. Number all visits consecutively from \(1\) to \(n\), guards included. For each visit \(s\) give its hub the spatial rank \(h_s=s\). Give its payload a rank \(z_s>n\) by sorting all payloads by bin, then by epoch, then chronologically within that epoch. The input permutation of \(1,\ldots,2n\) is

\[
             h_1,z_1,h_2,z_2,\ldots,h_n,z_n.
\]

Its odd and even locations and its known rank ranges recover the input words when the multiplicities of the bins in each epoch are prescribed. The general one-bank result realizes this order on registered spheres. The following accounting concerns an ordered change of actual arc systems in their middle product.

## A star after a zero-crossing initial cut

The green arc from \(h_s\) to \(h_{s+1}\) is disjoint from every red edge. The times of its two ranks are \(2s-1,2s+1\), an ascending pair. In the [one-bank variation formula](one-retained-bank-for-two-hamiltonian-cuff-orders.md#the-price-of-the-variations) the only possible rows are \(2s,2s+1\). At row \(2s\) the lower endpoint \(h_s\) is excluded and \(h_{s+1}\) is unvisited. At \(2s+1\) the lower endpoint is \(h_{s+1}\), so neither rank is in the variation set. The red edge from cuff zero to the first hub also has empty word.

Open the product on these \(n\) arcs connecting the hubs and cuff zero. They are a tree and are disjoint from the opposite selected arcs. On the resulting planar surface there is a single bank cuff and \(n\) payload cuffs. Keep as red tree the incoming spokes \(R_s\) from \(h_s\) to \(z_s\). On the green side the within-group edges are present: they are the spatial arcs between consecutive visits to the same (bin,epoch) group. Complete them by the spatial bridges between groups and one attachment to the bank, discarding a redundant end. This initial change has linear cost by the [mixed product construction](mixed-forests-inside-the-meridian-product.md).

## Exact intersection matrix on the within-group edges

Let \(s<t\) be consecutive visits to one group in bin \(j\), and write \(E_{s,t}\) for the green edge between them. Then \(z_s=i,\ z_t=i+1\). For every visit \(v\)

\[
       |E_{s,t}\cap R_v|
       =[v=t]+[s<v<t]\,[\operatorname{bin}(v)>j].
\]

In the incoming row \(2v\) the rank interval for the variation set is \((h_v,z_v]\). For \(s<v\le t\) only the lower of \(i,i+1\) has previously appeared. Its boundary letter \(x_i\) thus occurs precisely when \(z_v\ge i\). At \(v=t\) it does occur. At an intermediate visit this test selects just the higher bins, since no other visit of bin \(j\) occurs there. Before the interval both ranks are absent. After it they have both appeared and are either both included in \((h_v,z_v]\) or both excluded. These statements include the guard-to-first-payload edge.

Process bins in descending order. For one group, start at its guard and successively insert \(E_{s,t}\) and remove the incoming spoke \(R_t\), keeping the guard's spoke. At every completed step the graph is a disjoint spanning tree. In fact the displayed intersection formula leaves exactly **one current crossing** when \(E_{s,t}\) enters, with \(R_t\) itself. Higher bins in its own epoch have retained only their guards' spokes, all earlier than \(s\). Guards in other epochs are outside \((s,t]\), as are all other visits in those epochs. Previously inserted green edges are disjoint from the new green. Replacing \(R_t\) attaches its leaf to the preceding member of its group, retaining the spanning tree. Different epochs of one bin have disjoint chronological intervals.

At the end the tree consists of all internal group paths and the \(ek\) guard spokes. The green tree contains the very same paths. Cutting along these common paths would leave just the bank and one cuff per group; the residual rank is \(ek\). The chosen remaining red and green pairs meet at most once. Thus on that reduced surface the [product interpolation](layered-interpolation-of-two-meridian-cut-systems.md) term is \(O(ek\log(2+ek))\), in addition to its perimeter. Charging the intermediate disk changes to reach this last tree remains necessary. The number of current crossings in a sequence of exchanges by itself does not bound the size of their three-dimensional realization.

If each epoch's free word uses each bin exactly \(L\) times, its cardinality per epoch is \((kL)!/(L!)^k\). This has logarithm at least \(kL(\log k-1)\), and \(n=ek(L+1)\). Already \(e=1\), \(L=\lceil\log\log(k+3)\rceil\) gives log cardinality \(\Theta(n\log n)\) and residual rank \(k=o(n)\). Each group path has just \(L\) edges. The unresolved geometric cost is the accumulation across different bins of the disk changes made while removing their non-guard spokes.

The [checker](verify_epoch_bin_cuff_exchanges.py) compares the formula and each live intersection with the physical-path lists of the [audited one-bank constructor](alternating_high_cuff_paths.py). It tests 1,803 one- and two-epoch schedules, including repeated bins, free words that omit bins, and independently ordered epochs.

## Round walls give two stars with a common centre and zero current crossings

There is a variant with one descending guard round, \(L\) free rounds each visiting all \(k\) bins in an independent permutation, and a final ascending sentinel round. Keep one epoch in the preceding construction, appending the sentinel when sorting the spatial visits of each bin. There are \((k!)^L\) schedules and \(n=k(L+2)\) visits. In each interior round an ordered sequence of exchanges connects two stars on its **same** \(k+1\) cuffs, without even the incoming endpoint hit.

First cut the product at the temporal boundaries between rounds, before opening any hub edge. Give real cuffs their chronological indices \(1,\ldots,2n\) in the full permutation of hubs and payloads, and assign the original outer cuff zero the value \(2n+1\). Give an intersection in red row \(q\) the value \(q-1\). For a green edge between spatial neighbours with times \(a,b\), all of these intersection values lie in \([\min(a,b),\max(a,b)]\). Indeed at or before the first event neither neighbour was previously present. More than one step after the last event neither temporal endpoint can be one of the neighbours, and the two visited ranks are included together or omitted together. The intervening crossings occur in their actual temporal order along the green edge. The final spatial rank occurs at the final temporal event and its green arc to cuff zero has no crossings. On each red edge the values are monotone as well, including the empty first red edge from cuff zero to time one.

Cap the cuffs temporarily. Extend the values on faces by coning from their minimum boundary value as in the [rank separator proof](linear-overlay-edits-for-rare-switch-rank-windows.md). Both sides of each nontrivial half-integer time cutoff are connected. The chronological red path connects all early real cuffs and likewise all late real cuffs, and the last green edge joins the latest cuff to the high outer cuff. Every overlay crossing connects along its red edge to a cuff on the appropriate side. The coned triangles introduce no separated extremal regions. Thus each round boundary is a single simple regular level circle, and they are disjoint. Choose the level just after the final payload in each round.

At each wall the green hits are one consecutive-hub edge, \(k\) within-bin edges between the two rounds, the \(k-1\) spatial junctions between successive bins, and the edge from the last hub to the first payload rank. The red hits are the corresponding local temporal step and the long empty first edge from the high outer cuff. This gives \(2k+1\) green and two red hits per wall, for \(O(n)\) total wall cost. The restrictions have connected fragment graphs on each side: the real chronological red path traverses each round, and each bin visits each round once along its consecutive spatial path. The extra exterior ends are reached by the paths just listed.

Inside each free round open the red-disjoint green chain of the local hubs. Include both fragments of the hub path joining its first and last hubs to the preceding and following wall cuffs, respectively. This is a tree, so the two wall cuffs and all hubs become one bank \(B\). Each of the \(k\) payloads remains a separate cuff. Retain the red incoming spokes \(R_v\). The outgoing part of its bin's green path gives every payload \(s\) a green spoke \(G_s\) to the later wall, hence to \(B\). Its incoming part gives an alternative spoke to the earlier wall. Both sets individually span the cuffs.

Restrict the preceding intersection formula to visits in this round:

\[
 \begin{aligned}
 |R_v\cap G_s|&=[v>s]\,[\operatorname{bin}(v)>\operatorname{bin}(s)],\\
 |R_v\cap G_s^{\rm in}|&=[v=s]+[v<s]\,[\operatorname{bin}(v)>\operatorname{bin}(s)] .
 \end{aligned}
\]

The time assigned to a hit on \(R_v\) lies inside the round even for its first or last payload. In descending bin order insert \(G_s\) and remove \(R_s\). Every already changed spoke is green and disjoint from \(G_s\). Every still red spoke belongs to an equal or lower bin and is disjoint from \(G_s\) by the first identity. Thus even the arc being removed has **zero** intersections with the one replacing it. Both are proper arcs from the same bank to the same leaf cuff. Every intermediate system is a star cutting the round surface to a single disk. The fixed guard and sentinel pieces can each be interpolated by the general \(O(k\log(2+k))\) bound. For growing \(L\) that endpoint term is smaller than \(\log((k!)^L)\) by a factor of order \(L\).

The 576 pairs of independent four-bin permutations in the checker also test all round-wall values, the hit totals, both spoke choices, and every zero-crossing exchange. The product cost for transporting the cut-open disk between these stars remains unbounded by the number of exchanges alone. Its rim contains the cyclic bank slots, including the different slots of \(R_s\) and \(G_s\); the two spokes can enclose other leaves.
