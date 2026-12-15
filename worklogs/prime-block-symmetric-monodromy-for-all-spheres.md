# Prime symmetric blocks for every sphere triangulation

Let $\Gamma=A_4*_{C_3}S_3$ be the oriented tetrahedral mother group. Double one tetrahedron across its whole boundary, matching identical vertex colours on the two copies. Its 24 oriented flags form a regular quotient of Γ with group $S_4$. Indeed every permutation of the four colours gives an orientation-preserving automorphism, exchanging the two tetrahedra precisely at odd permutations. These 24 automorphisms act freely and transitively on the flags. Write $K$ for the resulting normal index-24 subgroup of Γ. It is free of rank three, the fundamental group of the dual graph with two vertices and four edges. [Mother group and flag convention](mother-group-permutation-coordinates.md)

**Theorem.** For every $n\ge1$, let $p$ be the least prime greater than $12n+6$. Every unoriented generalized triangulation of $S^3$ with $n$ tetrahedra has a recoverable encoding as a triangulation of $S^3$ with $2p<48n+24$ tetrahedra. The induced native Γ-action on $24p$ flags has 24 blocks of prime size $p$, with the fixed regular quotient above. The group induced by $K$ on each block is $S_p$ in its natural action. The four colours of the constructed triangulation are intrinsically distinguishable. In particular, if $B(p)$ counts the Γ-conjugacy classes satisfying these sphere, block and inner monodromy conditions, then

\[
 S_n\le B(p),\qquad B(p)\le 2 S_{2p}.
\]

Here $S_n$ counts unoriented uncoloured types, while Γ represents oriented types. These inequalities make superexponential growth along a subsequence equivalent in the two problems. They also let one search over epimorphisms $K\twoheadrightarrow S_p$ before inducing to Γ. A superexponential lower bound would follow from a superexponential count of the inequivalent epimorphisms passing the sphere test. [Prime interval used for the size bound](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf)

## From chambers to primes

Flag-subdivide the given triangulation once. A chamber remembers its old tetrahedron and the full local flag it contains, even when vertices or edges of old tetrahedra are identified in the gluing. Give its vertices their ranks $0,1,2,3$. Each dual edge has the colour of the omitted vertex of the corresponding face. Orientation gives the connected dual graph two shores with $m=12n$ chambers apiece. The chambers project to the doubled tetrahedron, respecting colours and shores. On a single block the action of $K$ is the monodromy of the four-edge dual graph. With matchings $f_c$ from black to white for $0\le c\le3$, its closed two-edge paths act on black chambers by $f_j^{-1}f_i$, and these paths generate the action. Connectedness makes it transitive.

Choose $i=0,j=2$. In each old tetrahedron the corresponding two flag moves are disjoint adjacent transpositions of the four entries in a vertex order. Their product is fixed-point-free of order two. Thus every $(i,j)$-circuit has length four, and its return on the black shore has one transposition per circuit, $6n$ altogether. Also the old coloured graph has no pair joined by three edges. Each of the three moves of ranks $0,1,2$ leads to a different local chamber. The remaining move can duplicate at most one of them.

On an edge of colour $c$, an elementary melon insertion introduces two opposite chambers joined by the three colours other than $c$. The old ends attach by colour $c$ to the two new chambers. This is the proper 3-dipole insertion. The new tetrahedra are joined along a three-face disk and the two remaining faces are attached at the opened face, preserving the represented manifold. The criterion for a proper 3-dipole also follows directly here, since its two new chambers lie in distinct components of the remaining one-colour matching. [Dipole moves and PL manifold invariance, §2](https://link.springer.com/article/10.1007/s13163-022-00438-x)

Choose one old edge of each of colours $0,1,3$. On these three edges put chains of elementary melons. In colour order $0,1,2,3$ the numbers of pairs are

\[
                        1,\quad 2,\quad 0,\quad p-m-3.
\]

To extend a chain, insert on its connecting edge of the same colour, leaving the three parallel edges of every existing pair intact. All three chains may start on edges incident with one old chamber. All four integers above are distinct. Each insertion increases the size of each shore by one, giving $p$ chambers per shore. In the $(0,2)$-graph an insertion on colour 0 prolongs the affected alternating circuit by two edges. An insertion on colour 1 or 3 adds a disjoint two-edge circuit. Consequently the return $w=f_2^{-1}f_0$ has exactly the cycle type

\[
                      3^1\,2^{6n-1}\,1^{p-m-1}.
\]

Its sign is odd, and $w^2$ is one 3-cycle. Since the group on a block is transitive of prime degree, it is primitive. For completeness, the supports of the conjugates of that 3-cycle form a hypergraph on the block. Its connected components form an invariant partition and one has at least three vertices, so it is connected. The 3-cycles on a connected collection of triples generate the alternating group on their union. To see this, start with one triple and adjoin each new triple intersecting the accumulated vertex set $X$. If the triple has one new vertex, conjugating by $A_X$ and taking inverses supplies all triples consisting of it and two old vertices. If it has two new vertices $b,c$, conjugate $(a\,b\,c)$ to $(x\,b\,c)$ with $x\ne a$ in $X$. Multiplying the first cycle by the inverse of the second gives a triple on $a,b,x$, first adjoining $b$, then $c$. Thus the block image contains $A_p$. The odd return gives the whole $S_p$.

## Reading the original triangulation

An uncoloured output has a proper vertex four-colouring. Choosing the four colours on one tetrahedron determines them everywhere, by connectedness across faces. Every pair of dual vertices joined by at least three edges is one of the inserted pairs. No old pair had this property, no edges have been added between old chambers, and every new chamber has its three internal edges and just one external edge. The number of pairs missing each colour distinguishes the ranks $0,1,2,3$ in the order specified above, for every $n$. In fact missing-colour counts $0,1,2,\ge4$ name the ranks $2,0,1,3$.

Contract each chain by following its missing colour through the inserted pairs to the next surviving chamber. This restores the rank-coloured flag subdivision exactly. Its components on colours $0,1,2$ are the individual old tetrahedra with their 24 local flags. Their colour-3 adjacencies give the original face gluings on those flags, recovering even a generalized input. This gives an inverse on uncoloured outputs, independently of which three old edges were selected. Every old type therefore supplies a different native conjugacy class; choosing either orientation suffices. Conversely such a native class gives one oriented sphere triangulation with $2p$ tetrahedra. At most two orientations lie over any unoriented type. [Flag conjugacy and the normal-generation test](mother-group-permutation-coordinates.md#the-exact-sphere-subset)

The normal subgroup $K$ fixes the 24 blocks as sets, and the images on the other blocks are obtained by conjugating its action on the first block. The whole action on flags is transitive and factors through an imprimitive subgroup of $S_p\wr S_4$, with $S_4$ acting regularly on the 24 coordinates. For the converse search, a point stabilizer $H\le K$ of the natural $S_p$-action gives the induced flag action on \(\Gamma/H\). The finite factors of Γ act freely because they already act freely on \(\Gamma/K\). For $u=b^{-1}t$ in the native presentation, take the normal closure in $H$ of the words $gu^\ell g^{-1}$, with \(\ell\) the first return at \(Hg\). The resulting represented space is a sphere exactly when that normal closure equals $H$. The criterion needs no choice of triangulated handlebody.

The [finite check](verify_prime_block_symmetric_monodromy.py) constructs the positive and negative chambers of the boundary of the 4-simplex, inserts the chains on three edges sharing a chamber, checks every return cycle and recovers every original coloured adjacency.
