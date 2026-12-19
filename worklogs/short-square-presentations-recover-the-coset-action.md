# Four short relators per regular orbit recover the coset action

Use the [flag mother](mother-group-permutation-coordinates.md)
$$
                    \Gamma=A_4*_{C_3}S_3
$$
on $12N$ sites with regular finite-factor orbits. Write $A,B,C$ for the three flag permutations of orders $3,2,2$. Thus $A,B$ act regularly on each $A_4$ copy, while $C$ pairs $A$ triples reversing their orders. In the presentation of the linked note one may take $a=A$, $b=A^{-1}B$ and $t=A^{-1}C$, so $b^{-1}t=BC$. Work with transitive actions.

Write $T,F,E$ for the families of joint orbits of $AB,AC,BC$, respectively, where the two letters in an orbit name denote the **pair** of generators. On one-vertex inputs their sizes are $N,2N,N+1$. Within each $T$ the six $B$ pairs can be regarded as the edges of $K_4$ in two ways.

* The four **corner** labels are the cycles of $A^{-1}B$. The two sites of a $B$ pair give its two ends.
* The four **face** labels are the $A$ triples. The two sites now give the ends in the complementary $K_4$. In the flag coordinates $(v,w,x,y)$ the two readings of a pair are $\{v,w\}$ and $\{x,y\}$.

We will retain an unlabelled bipartite graph with $4N$ letters and $4N$ relators, of maximum degree four. On passing inputs, **the graph alone has at most $K^N$ preimages up to simultaneous conjugacy**, for an absolute $K$. The order of the words will still matter for deciding which graphs pass.

## A simultaneous tree and local forests

Let $G$ have vertex set $T\sqcup E$ and one edge per $B$ pair, joining its containing orbits. For every passing one-vertex input we can choose $2N$ pairs forming a spanning tree of $G$ and simultaneously a forest in every local corner $K_4$.

Work over $\mathbb F_2$. Put variables $s_t,s_e$ at the vertices of $G$. Give each $B$ pair the value $s_t+s_e$, and sum these values at each corner of each $T$. The resulting linear map is the transpose of the incidence of $G$ followed by the incidence of the disjoint corner graphs, using vertices as rows of incidence matrices. We claim its kernel consists of constants.

Indeed suppose all sums vanish. At each local corner the sum of the three incident $s_e$ is $s_t$. The sum of the three $s_e$ on an opposite face is therefore independent of the chosen face within $t$, by subtracting from the sum over the six local edges. Paired faces have the same three global edge labels with multiplicities. By transitivity this face sum is a global constant $z$.

Consequently $s_e+z$ sums to zero around every local triangle. On each $K_4$ it is the difference of four corner potentials, by integrating from one corner. Across paired faces the potentials differ by a common shift at the three corresponding corners. These shifts define an additive character of the flag stabilizer. Indeed one reads zero inside the $A_4$ copies and the shift on crossing between paired triples. The two finite-factor relations involving the crossing hold since a crossing and its inverse have the same binary shift, independent of the site within the triple.

On a first return of $BC$, the shifts telescope at the transported first corner. Thus the character vanishes by [normal generation by the returns](mother-group-permutation-coordinates.md#the-exact-sphere-subset). One can now change the additive origin in each copy by integrating the shifts from a root. All corner potentials agree across the identifications. There is one vertex, so they are globally constant. Hence every $s_e=z$, and the local sums give $s_t=z$ as well.

The product matrix has rank $2N$. Cauchy–Binet on a nonzero minor chooses $2N$ columns of the two incidence matrices independent in both. These give exactly the desired tree and local forests. The proof uses only vanishing binary characters of the filled stabilizer.

The unchosen pairs connect all four **face** labels in each $T$. Otherwise a cut in the face graph would be entirely chosen. A minimal such cut becomes a triangle or a four-cycle on corners, contradicting the forest. In particular each $A$ triple still meets an unchosen pair.

## The words

Pin the chosen pairs to one and give the remaining $4N$ pairs distinct generators $b$. For each $F$ choose one of its two $A$ triples. Write its three sites as $i_1,i_2,i_3$ and set
$$
              t_j=b_{i_j}b_{Ci_j}^{-1}.
$$
Choose the numbering so $t_1$ has at least one unpinned occurrence. Use the two relators
$$
                            t_1 t_2^{-1},\qquad t_1 t_3^{-1}.     \tag{1}
$$
Keep the literal strings after erasing pins, including any adjacent inverse letters. Each relator has length at most four. A letter appears at two sites before repeating the first term and thus at most four times in the entire presentation afterwards.

These are the exact stabilizer quotient relations. In the [three-partition presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md) take the chosen $B$ tree and extend it by one $A$ edge per $F$, a new leaf each time. Eliminate each $C$ letter from the two triangle relations containing it. This gives $a_i b_i=a_{Ci}b_{Ci}$, so that $b_i b_{Ci}^{-1}=a_i^{-1}a_{Ci}$. The right side on one face pair involves one pinned $A$ letter and one free $A$ letter. Eliminating that free letter gives exactly (1). No commutation of letters has been used.

## Inverse after erasing names

Take just the abstract bipartite occurrence multigraph of the generators and the literal relators, with a separate edge per occurrence. The following data cost $O(N)$ bits. The two rows at an $F$ share at least one generator, by the choice of $t_1$. Each row has at most twelve other rows with which it shares a generator. Specify the partner within this list, using any fixed naming of the given graph. Within each pair specify the ordered slots and the locations of the erased pins, with at most eight slots in total. This recovers the six sites of the two triples, their pairing by $C$, and their unpinned generator occurrences. Choose the cyclic order on the first triple in two ways, with reversed order transported to the second.

The two sites of each unpinned generator now give one $B$ pair. On the $A$ triples their connected components are precisely the sets of four in each $T$, by the local forest conclusion. Thus every missing $B$ pair belongs entirely to one known twelve-site set. Record its local completion at bounded cost per set. This recovers the whole simultaneous conjugacy class of $A,B,C$.

## A growth criterion on directed graphs

One may contract a perfect matching of the bipartite graph. Such a matching exists because the binary presentation matrix is invertible on a pass and its determinant has a nonzero term. Match each row to a letter appearing an odd number of times in it and mark one occurrence. Solve for that occurrence as a word in the remaining occurrences. This gives
$$
                    x_j=\theta(x_j)\qquad (1\le j\le 4N),
$$
with every right side of length at most three. Draw an arrow from $j$ to $k$ for each appearance of $x_k^{\pm1}$ on the right. Indegree lies between one and three. Outdegree lies between zero and three. The bipartite graph is recovered by splitting each vertex into a row and a letter, putting back the matching and reading each arrow from row to letter.

Let $D_N$ count unlabelled directed multigraphs obtainable by the following algebraic test.

1. Take transitive free-factor actions of $\Gamma$ with $N+1$ orbits in $E$. Choose a $B$ tree with the local forest condition.
2. Form (1), require its group trivial, and contract an odd-occurrence matching as above.

Then for the one-vertex count $g_N$,
$$
                      K^{-N}g_N\le D_N\le K^N g_N.              \tag{2}
$$
The first inequality follows by the inverse. In the other direction the group test gives a sphere by the mother criterion, and $|E|=N+1$ then gives one vertex by the orbit counts. Each input admits only exponentially many choices of tree, local orderings and matching, with at most two orientations. This proves the other inequality. The [one-vertex reduction](../sphere-reduction.md#starting-from-generalized-face-pairings) transfers both growth alternatives. Bounds on abstract directed graphs without the realization condition would only give upper bounds here.

[Independent binary rank, tree, ordered-word and inverse checks](verify_short_square_recovery.py)
