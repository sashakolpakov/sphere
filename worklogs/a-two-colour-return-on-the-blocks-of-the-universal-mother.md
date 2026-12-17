# A surface quotient from any one of the six returns

Use the universal free mother \(F=F_3\). Write the three named permutations of a transitive \(n\)-sheet table as \(x_0,x_1,x_2\) and put \(x_3=1\). Let \(Q\) be the point stabilizer in \(F\) modulo the normal closure there of all based first returns of the six words \(w_{ij}=x_i x_j^{-1}\). The four matching model permits any reference colour, by renaming the white shore. Set \(b=\dim H_1(Q;\mathbb F_2)\). The [linear fixed-manifold reduction](fixed-closed-manifold-groups-in-the-six-return-count.md) applies to this very table.

**Theorem.** Choose any one of the six words \(w\). In the finite permutation image \(G\), form \(D=\langle\!\langle w\rangle\!\rangle_G\). The action on the \(D\)-orbits gives a connected orientable surface \(\Sigma_w\), read from three matchings, and
\[
                          Q\twoheadrightarrow\pi_1(\Sigma_w).
\]
In particular the block table is a planar map whenever \(Q\) is trivial or perfect. For general fixed \(Q\) its genus is at most \(b/2\).

Fix \(s_0\ge 6\). Among all transitive \(n\)-sheet tables with \(b\le B\), the ones for which at least one such \(D\) has no section \(A_s\) for \(s>s_0\) number at most
\[
                        C_{s_0}^{\,n}(1+B)^{O(B)}
\]
up to simultaneous conjugation. A section means the quotient of a subgroup. The group \(G\) itself is unrestricted. This includes a return lying in the solvable radical, with arbitrary derived length and block sizes. The same bound, with an absolute exponential constant, holds when the action induced by \(D\) on one of its own orbits is regular, with arbitrary finite regular group.

## The epimorphism from the actual return group

Let \(H\le F\) fix the chosen sheet and \(K\le F\) stabilize its \(D\)-orbit. Denote the respective return normal subgroups by \(R_H,R_K\). Every first return at \(H\) projects to a power of a first return at \(K\), with its basing path, so \(R_H\le R_K\). On the block set \(w\) is the identity. In particular \(R_K\) contains **all** \(F\)-conjugates of \(w\). Each such conjugate is the based length-one return at some block, up to conjugation inside \(K\). The image of their normal closure in \(G\) is \(D\), which is transitive on the distinguished block. Thus \(K=H R_K\), proving that \(H/R_H\to K/R_K\) is onto. This surjectivity uses the canonical \(D\)-orbits.

Two matchings agree on the blocks. Choose one of them as reference colour. In the six-return presentation, the generator for the duplicate has its length-one loop killed on each sheet. Removing it leaves just the two other permutations \(u,v\) and the first returns of \(u,v,uv^{-1}\), with duplicates immaterial. These are the three face families of the transitive three-colour map. Filling them gives the connected closed orientable surface \(\Sigma_w\). For \(a\) blocks its Euler characteristic is
\[
                   c(u)+c(v)+c(uv^{-1})-a.
\]
This proves both the epimorphism and the genus bound. The number of such bottom tables is at most \(C^a(1+B)^{O(B)}\) by the tree and cotree encoding of surface maps. The local colour and shore data add only exponentially many readings.

## Counting the refinements

Work first in the finite image and write \(P\) for the point stabilizer and \(K_G=DP\) for the stabilizer of its \(D\)-orbit. For every \(P\le U\le K_G\),
\[
                              U=(U\cap D)P .
\]
Indeed if \(u=d p\in U\), then \(p\in P\subset U\) gives \(d\in D\cap U\). At any maximal relative step \(P\le V<U\le K_G\), the normal subgroup \(U\cap D\) therefore acts transitively on \(U/V\). If this primitive action of degree \(s\ge7\) contains the natural \(A_s\), its transitive normal subgroup contains \(A_s\). In that case \(D\) necessarily has \(A_s\) as a section.

Here is the uniform estimate for all the other steps. A parent subgroup of index \(a\) in \(F_3\) is free of rank \(2a+1\). For each primitive image \(L\le S_s\) up to conjugacy there are at most \(s\,|L|^{2a+1}\) based extensions, by choosing the generator images and the base sheet. The primitive image types number \(s^{O(\log s)}\). If \(L\) omits the natural \(A_s\), its order is at most \(4^s\). These two estimates give \(e^{O(as)}\) extensions. Bounded values of \(s\) have the same estimate with a constant depending on their bound. [Pyber–Shalev on primitive image types](https://www.sciencedirect.com/science/article/pii/S0021869396968180) · [Maróti on primitive group orders](https://www.renyi.hu/~maroti/primitive.pdf)

Take a saturated chain above the bottom surface table. The successive absolute indices at least double, so their sum is at most \(2n\). Their possible integer sequences cost at most \(2^n\). Basing the surface table costs at most its number of sheets. This proves the bound, including the union over the six choices. More quantitatively, allow natural \(A_s,S_s\) steps of unbounded degree. If some such chain has
\[
      \sum_{\substack{\text{natural steps}\\s\ge7}}
           (\text{absolute index after the step})\,\log s\ \le L ,
\]
the same proof gives \(C^n(1+B)^{O(B)}e^{O(L)}\), using \(|S_s|\le s^s\) at those steps. An unbounded relative degree can therefore cost only linearly when it occurs sufficiently far below the last stage.

There is a separate bound for a regular action on the fibre. Suppose the image of \(D\) on each of its \(a\) orbits is regular of order \(k=n/a\). Normality makes the regular groups isomorphic by transport. Fix an abstract representative \(J\) and identify each block with its regular \(J\)-set, allowing arbitrary origins and isomorphisms. The three generator arrows over each block now belong to the normalizer of the regular representation, of size \(k|\operatorname{Aut}(J)|\). Indeed an intertwiner is determined by the image of the identity and its induced group automorphism. Since \(J\) has at most \(\log_2 k\) generators, this size is at most \(k^{1+\log_2 k}\). The number of isomorphism types of order \(k\) is \(\exp(O((\log(2k))^3))\). Thus choosing \(J\) once and recording all \(3a\) arrows costs \(e^{O(n)}\), even when \(J\) itself has arbitrarily large alternating sections. Summing over the divisors \(k\) changes only the exponential constant. [Finite-group enumeration bound](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n2-p04-p.pdf#page=42)

## Full alternating image with a recoverable third permutation

A different extension works even on primitive \(S_n\) tables. Take the class coming from closed orientable manifolds. For any \(G\)-invariant partition, including the partition into singletons, use \(a\) block sheets and name the induced triple \(u,v,x\). Forget \(x\) temporarily. The pair \(u,v\) is a list of planar three-colour maps. Indeed the actual three-colour maps upstairs are vertex-link spheres. Each connected component upstairs maps by an equal-fibre permutation projection to its image component downstairs. In an \(e\)-sheet projection the three downstairs cycle counts multiplied by \(e\) majorize the three upstairs counts, so positive Euler characteristic descends. Thus the unlabelled pair has inventory \(C^a\), allowing disconnected restrictions. Order the components and use rooted traversals to give one representative on named sheets at the same exponential cost.

Let \(L=\langle u,v\rangle\). Suppose \(x\) normalizes \(L\), and conjugation by \(x\) sends \(u,v\) to two elements expressible as words in \(u,v\) of total length at most \(\ell\). Over the fixed pair there are at most
\[
                              C^{a+\ell}
\]
simultaneous-conjugacy classes of these triples. This bound charges the words describing the induced automorphism. The permutation \(x\) itself may act on every sheet.

For given words choose one solution \(x_0\) if any exists. With \(C_0=C_{S_a}(u,v)\), all solutions form a coset of \(C_0\). Because the specified images generate \(L\), \(x_0\) normalizes \(C_0\) and the coset is invariant under conjugation by \(C_0\). Burnside's lemma bounds its orbit count by the number of conjugacy classes of \(C_0\). In fact, conjugating \(c\in C_0\) by \(x_0\) defines an automorphism of \(C_0\). The number of points of the coset fixed by \(c\) is either zero or \(|C_{C_0}(c)|\), according as that automorphism moves or preserves its conjugacy class.

Group the components of the pair by isomorphism type. For a type of size \(s_i\), multiplicity \(m_i\), and colour automorphism group \(A_i\), the corresponding centralizer factor is \(A_i\wr S_{m_i}\), with \(|A_i|\le s_i\) since the image of one sheet determines a component automorphism. A conjugacy class of the wreath product is determined by cycle lengths of its component permutation decorated with conjugacy classes of the products around the cycles. This follows by transporting all but one group label per cycle to the identity. Even an ordered list of the decorated lengths costs at most \(2^{m_i}|A_i|^{m_i}\). Multiplying over types gives \(e^{O(a)}\) because \(\sum m_i s_i=a\). The two words have \(e^{O(\ell)}\) possibilities. This proves the claimed estimate without paying for factorial permutations among indistinguishable components.

One can further change the resulting \(x\) on up to \(t\) block sheets. Given a representative of the exact triple, a bitmap of the changed sources and a permutation of their old target values suffice. This adds at most \(2^a t!\) readings and includes cases where the final \(x\) no longer normalizes \(L\). With the refinement count above, any inputs admitting such a block record with \(\ell+\log(t!)+L_{\rm steps}=O(n)\) have exponential inventory. Here \(L_{\rm steps}\) denotes the displayed weighted sum for natural primitive refinements. In particular single-sheet blocks give an exponential sector for natural \(S_n\) itself. Taking both words to be the original generators covers elements of their centralizer before the \(t\) changes.

## What a general proof still has to count

In the [recoverable prime encoding](prime-block-symmetric-monodromy-for-all-spheres.md), each of the six differences is nonidentity. On the original flag table each pair has a genuine alternating circuit of length at least four. Inside a tetrahedron the three lower-rank moves are distinct, and across a self-paired original tetrahedron the facet changes when the rank-three move is made. The insertions only lengthen old circuits or add fixed points. The resulting image is \(S_p\), so every one of the six normal closures contains \(A_p\). Each has one orbit and acts nonregularly there. In this encoding the surface quotient is a sphere on one black sheet and the unique primitive step costs \(p\log p\) in the displayed estimate. This happens for inputs of every fixed closed orientable type, including spheres. Thus fixedness forces a genus bound on every canonical quotient, but gives no bound of the required order on the refinement cost in this encoding. Counting those primitive extensions with the actual six-return group constraint, or constructing a different recoverable encoding with linear total refinement cost, would give the general exponential conclusion.

The [finite verifier](verify_block_quotients_of_three_layer_tables.py) compares the genus bound with direct binary first-return matrices on 240 affine block tables, including cases where the bottom surface forces binary rank eight. It also checks the twisted conjugacy count against direct enumeration of 1,431 normalizer cosets, including 12 where an automorphism moves a conjugacy class. The [two-generator result](block-quotients-of-the-three-layer-braid.md) proves an exponential count for the entire quotient closure of the planar three-layer family.
