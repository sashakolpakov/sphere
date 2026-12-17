# Free quotients and the circular order of repeated packets in positive comparisons

Consider the two-bank positive comparison in which the visible permutation \(g\) is a full alternating cycle. Number its successive pairs \(L_i,R_i\) so that \(g(L_i)=R_i,\ g(R_i)=L_{\delta i}\) for the full numerical cycle \(\delta\). The hidden \(f\) crosses banks and has square \(P\) on the left and \(Q\) on the right. Write \(T\) for its left-to-right transport. Then \(Q=TPT^{-1}\), the return transport from right to left is \(PT^{-1}\), and we put \(V=P^{-1}\delta\). In the physical planar construction the block orders are noncrossing. The following necessary group conditions are algebraic.

For each cycle \(B\) of \(P\) use one height generator \(x_B\). If \(W_P(U)\) denotes the positive product of the heights of the consecutive sites in each cycle of the permutation \(U\), the [terminal-clock presentation](a-shared-terminal-clock-for-packet-comparisons.md) reads
\[
                  \langle x_B\mid W_P(T),\ W_P(VT)\rangle .
\]
In fact \(g^{-1}f\) on the left is \(T\). On the right it is \(\delta^{-1}PT^{-1}\); transporting to the left gives \(T^{-1}\delta^{-1}P\). Every letter there is inverse to its left height, so invert each whole word to obtain \(VT\). In particular the group reads the *partition* of \(P\) and the permutations \(V,T\). The order inside each \(P\)-block still enters the full registered action through \(g,P\).

## A free quotient for each subset of heights

Choose any set of erased \(P\)-blocks. Build an equivalence on sites by the following operations.

- Identify \(i\) with \(Vi\) for every \(i\).
- For each surviving \(B\), identify all sites in \(B\) and, separately, all sites in \(T(B)\).
- For each erased \(B\), identify \(i\) with \(Ti\) for each \(i\in B\).

Form a directed graph on the resulting classes, with one edge \([B]\to[T(B)]\) for each surviving block. If it has \(v\) vertices and \(c\) components, the presentation surjects onto \(F_{v-c}\). Choose an independent letter \(z\) for every vertex except one root per component, whose value is 1. Send a surviving height to \(z_{[B]}^{-1}z_{[T(B)]}\), and an erased height to 1. Around a \(T\)-cycle the terms telescope. They telescope around a \(VT\)-cycle because \(V\) preserves the vertex. Paths from the roots generate all \(v-c\) letters. This works equally with any coarser equivalence satisfying the same identifications.

In particular a sphere requires every edge of this graph to be a loop, for *every* erased set. There is a second necessary condition obtained by setting all heights of multiplicity greater than one to 1. Delete their sites from each of the two word systems. Form a bipartite graph on the nonempty words, one edge per singleton height joining its two words. Its abelianized relation matrix is the signed vertex-edge incidence matrix after reversing signs on one shore. Positive cycle rank precludes a sphere. When it is a forest, successive leaf rows kill every singleton generator in this quotient.

## A bound on free reordering of periodic packets

Take \(m\) equal packets with internally marked roles. Suppose \(V\) preserves each packet, and all \(P\)-blocks and their \(T\)-images lie within individual packets except for one exceptional pair \(B,T(B)\). Each exceptional block uses \(d\) sites in each packet. Both exceptional cyclic lists follow a common circular order of the packets, visiting the \(d\) sites of each packet consecutively in a specified internal order. This includes the case of a common packet boundary chosen on a long height. Suppose the graph on packets formed by all transitions \(i\mapsto Ti\) is connected.

Fix the internal data and \(T\), before recording the numerical circular order of packets. On a sphere there are at most \(O(dm^2)\) consistent numerical orders, allowing a marked first packet. Indeed erase the exceptional height and identify packets connected by its individual \(T\)-arrows. The potential quotient above implies that every local \(T\)-transition stays in one of the resulting classes. Connectedness of all transitions forces the exceptional arrows alone to connect the packets.

The exceptional transport preserves cyclic order, so has a phase modulo \(dm\). With the packet successor denoted by \(\Delta\), write this phase as \(hd+j\) with \(0\le j<d\). If \(j=0\), the transitions between packets of any fixed exceptional slot give the single permutation \(\Delta^h\). Its undirected graph is connected, so it is a full cycle. Its centralizer consists of its \(m\) powers and contains every admissible \(\Delta\). If \(j>0\), two distinct named slot roles give the permutations \(\Delta^h\) and \(\Delta^{h+1}\). Their quotient recovers \(\Delta\) exactly. Over the \(m\) phases with \(j=0\) the first transition permutation is always the same, so the union there admits at most \(m\) unrooted orders. The other phases give at most \(dm\) more. Specifying an initial packet costs at most \(m\).

Thus forgetting a numerical circle inside an otherwise fixed connected repeated-packet record cannot by itself retain an arbitrary factorial of circular orders in this scheme. The bound permits arbitrarily many internal sites per packet. It leaves open the number of different internal registrations passing the two positive word systems.
