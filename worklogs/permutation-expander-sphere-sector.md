# Permuting one bank of exposed tetrahedron faces

Let \(S_N\) count uncoloured sphere triangulations of size \(N\), and put \(n=N+1\). There are fixed families of face pairings parametrized by \(\mathfrak S_n\) such that, if \(M_N\) is the maximum number of sphere-producing permutations in one family, then
\[
                          C^{-N}M_N\le S_N\le C^N M_N .
\]
The sphere predicate in these coordinates is normal generation of a fixed free group by an explicit list of cyclic words. A direct constructive target is a set of sphere permutations rich in single transpositions in the very same framed ball. If \(d_i(\pi)\) counts the partners available at position \(i\) within that set, an average \(\sum_i\log(1+d_i)=\omega(n)\) suffices. [Fixed-bank switch entropy](permutation-sphere-switch-entropy.md)

## A rooted tree with two banks

Open a connected oriented table along every face pairing outside a dual spanning tree. The result is a stacked ball of \(N\) tetrahedra with \(2n\) boundary triangles. Root and frame one tetrahedron. Tree traversal, with children ordered by face slot, gives canonical addresses to every tetrahedron and exposed face. There are at most \(C^N\) rooted trees with these bounded port assignments and affine internal face maps. There are at most \(2^{2n}\) ways to split the exposed faces into two banks of size \(n\); list each bank by its canonical addresses. Frame each triangle compatibly with its boundary orientation. The frames and one fixed orientation-reversing reference triangle map determine all pairings
\[
                   L_i\longleftrightarrow R_{\pi(i)}
                   \qquad (\pi\in\mathfrak S_n).
\]
Every completed oriented table occurs by choosing one side of each cut pair for the left bank and adjusting the opposite frames to give its face twists. Both finite factors of \(\Gamma=A_4*_{C_3}S_3\) act freely on the resulting flags, and transitivity follows from the tree.

For a fixed framed ball and banks, a completed uncoloured table has at most \(C^N\) preimages. Choose its orientation, a root tetrahedron and frame, the subset of its \(2N\) dual edges forming the tree, and the bank and finite frame marks. Reopening gives the addressed ball and the right partner of every left face. This proves the lower inequality. Summing over the exponentially many choices of ball, banks and frames proves the upper inequality.

The left translation \(\pi\mapsto g\pi\) moves the right partners and preserves the framed tree. This is a free transitive action on the marked parameter set. On forgetting the marks, the quotient has the fibre bound just proved; an individual translation need not define a map on unmarked classes. All endpoints have exactly \(N\) tetrahedra.

## Exact relators and a test for a move

Contract the dual tree. The outgoing crossings at \(L_i\) give a common free basis \(x_1,\ldots,x_n\) for the flag stabilizer \(H_\pi\cong F_n\) of each completion. On the \(6n\) individual sides of the exposed triangles form two matchings. The first, \(\alpha\), pairs the two incident triangle sides at each edge of the stacked ball's boundary sphere. Every edge of a stacked ball lies in its boundary, by induction on its terminal tetrahedron. The second, \(\beta_\pi\), consists of the three pairs of sides prescribed at each paired face. A component of \(\alpha\cup\beta_\pi\) is one complete edge return. Traverse it in either direction, writing \(x_i\) when crossing a \(\beta_\pi\)-edge from \(L_i\) to its right partner and \(x_i^{-1}\) on a reverse crossing. A step of \(\alpha\) goes around the edge inside the opened ball using only tree crossings. Thus the resulting cyclic words \(W_\pi\) have total raw length \(3n\) and give exactly
\[
                        Q_\pi=F_n/\langle\!\langle W_\pi\rangle\!\rangle .
\]
In the native notation \(Q_\pi=H_\pi/D_\pi\), where \(D_\pi\) is the normal closure in \(H_\pi\) of its based first returns of \(p=b^{-1}t\). This quotient is the fundamental group of the vertex-truncated manifold. If it vanishes, Poincaré–Lefschetz duality over \(\mathbb F_2\) makes the first homology of its boundary zero. The vertex links are spheres; capping gives a simply connected closed orientable 3-manifold, hence \(S^3\). Conversely a sphere completion has trivial \(Q_\pi\). [Native action and truncation proof](../sphere-subgroup-upper-bound.md)

For a move changing partners on \(b\) left slots, delete the corresponding \(3b\) matching edges of \(\beta_\pi\). The remaining cycles give common relators, and the \(3b\) paths between the exposed endpoints carry fixed words. A path may consist of one \(\alpha\)-edge. Reconnection joins the same path ends in triples according to the actual affine face maps. Reading the reclosed circuits gives all remaining relators, at most \(3b\) of them. For example, if the old state is spherical and the new normal closure contains the images of all old relators under one automorphism of \(F_n\), the new state is spherical. Containment certificates are products of conjugates of the new relators. Stallings folding can verify membership in the ordinary groups generated by supplied conjugates. Failure for one such finite list leaves normal-closure membership open.

## A quantitative return criterion

One certified transposition comes from an embedded disk of two triangular faces. Suppose that two exposed matched pairs complete to triangles \(uvm,uvt\) with four distinct true vertices, meeting exactly in their common edge. Switch the face partners along the two sides of that disk, preserving \(u,v\) pointwise. At \(uv\) this splits its old return into two returns, each crossing precisely one of the two new face bridges. The old dual graph with the two crossings cut and the untouched edge relations attached has trivial fundamental group in a sphere: it is the spine of the complement of a regular neighbourhood of the disk and of separate vertex balls. Hence the two new one-bridge returns kill both new generators. The full group remains trivial, while the opposite vertices \(m,t\) merge. Reversing at the resulting two-face bigon restores the old chart. In a fixed bank this contributes to \(d_i\) only when the new face pairs still cross the two banks and both prescribed affine maps give the required hinge identification. A bank adapted to one switch does not certify these conditions for later switches.

Let \(P\) be the lazy random walk of a symmetric generating set acting by left translation on \(G=\mathfrak S_n\), or on \(G=\mathfrak A_n\) within one parity coset. Use a family for which the operator norm on mean-zero functions is at most \(\lambda<1\) uniformly in \(n\). Bounded-size generators with this property exist. [Kassabov, *Symmetric Groups and Expander Graphs*](https://arxiv.org/abs/math/0505624)

Let \(U\) be any nonempty subset whose completions satisfy \(D_\pi=H_\pi\). Use uniform probability on \(G\), set \(\mu=|U|/|G|\), and start uniformly in \(U\). The probability of an endpoint in \(U\) after \(k\) steps satisfies
\[
 q_k=\langle 1_U,P^k1_U\rangle/\mu
       \le \mu+(1-\mu)\lambda^k .
\]
Indeed \(1_U-\mu\) has squared norm \(\mu(1-\mu)\). Intermediate states may be arbitrary face pairings. Hence any certified bound \(q_k\ge\lambda^k+\eta_N\) yields
\[
 S_N\ \ge\ C^{-N}|G|\,\eta_N/(1-\lambda^k).
\]
For example, it suffices to obtain this retention with \(\eta_N\ge\exp[-a n\log n]\) for a fixed \(a<1\) on an unbounded sequence of sizes. More generally it suffices that \(\log(|G|\eta_N/(1-\lambda^k))/N\) be unbounded above. The estimate that remains to be proved concerns returns to the full normal-generation event. The spectral gap bounds the error term in the displayed inequality.

## Ambient automorphisms give at most six classes

Simultaneous conjugation of the flag permutations renames the flags. Even precomposition by all automorphisms of \(\Gamma\) moves a subgroup conjugacy class to at most six classes. In the Bass–Serre tree the two maximal finite subgroup types are \(A=A_4\) and \(S=S_3\), the full vertex stabilizers. For their common \(C=C_3\), its fixed subtree consists of the vertex of type \(S\) and its two edges to vertices of type \(A\): \(C\) is normal in \(S\) and self-normalizing in \(A\). Thus an automorphism sends the vertex groups to vertices of their respective types incident to one edge. After an inner automorphism it preserves \(A,S,C\).

Compatible restrictions form \(N_{\mathrm{Aut}(A)}(C)\times_{\mathrm{Aut}(C)}\mathrm{Aut}(S)\), and each pair extends over the amalgam. The two factors both have order six: \(\mathrm{Aut}(A_4)=S_4\) and its normalizer of \(C\) permutes the three letters in the support, while \(\mathrm{Aut}(S_3)=S_3\). Both maps onto \(\mathrm{Aut}(C)=C_2\) are surjective. Of the 18 compatible pairs the inner ones form the diagonal order-three group, since the simultaneous stabilizer of the endpoints of the standard tree edge is \(C\). The quotient is \(C_3\rtimes C_2\cong S_3\): common inversion reverses the residual order-three factor.
