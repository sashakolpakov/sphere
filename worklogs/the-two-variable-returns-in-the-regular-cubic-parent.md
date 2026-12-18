# The two variable returns in the regular 288-sheet action

Let \(G=C_3*C_3\), let \(w=[P,Q]\), and let \(T=\langle\!\langle w^2\rangle\!\rangle_G\). The action on \(G/T\) has 288 sheets. Label its 144 two-cycles of \(w\) once. In a coset action above this quotient, the first return at each label is a permutation of the relative fibre. The periods upstairs are twice its relative periods.

The following fixed assignment of labels accommodates the flag action of every oriented triangulation with \(N\) tetrahedra, on a relative fibre of \(n=12N\) sheets. If \(e_j\) is the number of original edges of degree \(j\), each of the two variable permutations has exactly \(2e_j\) cycles of length \(j\).

| Relative periods at the label | Number of labels |
| --- | ---: |
| All 1 | 128 |
| All 2 | 10 |
| All 3 | 4 |
| Original edge degrees, with each edge counted twice | 2 |

Use the [rank-three quotient of the regular parent](a-rank-three-quotient-inside-the-regular-288-cubic-parent.md), relabelling its four old colours. In the cube with three bit flips and a fourth exchange reading an old colour, choose that colour to be \(2\beta\) at \(\epsilon=0\) and \(1+2\alpha\) at \(\epsilon=1\). The four constant-colour dimers give doubled pairs 02 and 13 in the contracted cube graph, and single pairs 01, 03, 12, 23. The 128 trivial labels give the same kernel. Each of the eight remaining cube edges supplies two readings of a two-colour word, equivalent up to conjugacy and inversion. The flag exchanges of nonadjacent ranks commute and give circuits of length four. Thus 02, 03 and 13 supply ten labels of relative period two. The pairs 01 and 12 enact adjacent exchanges in an ordered tetrahedron and give four labels of relative period three. A 23 circuit fixes an original edge and one of its two end germs. Its half-length is the edge degree, including for loop edges. The [direct checker](verify_regular_cubic_flag_periods.py) identifies the old colour pair at each parent cycle using four two-sheet actions and then tests the full partitions on flag actions.

## A single peripheral word and an exact ramification budget

Write \(s_0,\ldots,s_3\) for the old rank exchanges, and \(x_i=s_0s_i\), with \(x_0=1\). The six comparisons read \(x_i^{-1}x_j=s_i s_j\). After imposing the five prescribed orders from the table, the even subgroup of the reflection presentation is
\[
 M=A_4*_{C_3}S_3,\qquad t=s_2s_3=x_2^{-1}x_3 .
\]
On \(s_0,s_1,s_2\) the reflection presentation is \(S_4\). On \(s_0,s_1,s_3\) it is \(S_3\times C_2\), with intersection \(S_3=\langle s_0,s_1\rangle\). There is no relation on \(s_2 s_3\). The intersection contains an odd generator, so passing to the even subgroups gives the displayed amalgam. Rewriting in \(x_i\) gives the five powers of the comparisons above. For any torsion-free stabilizer the given periods are exact. The remaining test is normal generation of the stabilizer by the first returns of \(t\).

For a torsion-free index-\(n\) subgroup \(J\le M\), let \(c_J(t)\) count the cycles of \(t\) on \(M/J\). Put
\[
 r_J=1+n/12,\qquad b_J=c_J(t)/2,\qquad e_J=b_J-r_J.
\]
The free rank of \(J\) is \(r_J\), from the amalgam graph with \(n/3\) edges and \(n/12+n/6\) vertices. The element \(h=s_0s_2\) reverses \(t\). Both \(h\) and \(ht=s_0s_3\) are nonidentity involutions, so no reflection of \(\langle t,h\rangle\) lies in a conjugate of \(J\). If \(h\) preserved a \(t\)-cycle, some reflection would fix a sheet. Thus the cycles form \(b_J\) pairs, and their first-return words are conjugate inverses in \(J\) after basing. Choose one representative per pair. For a lift \(H\le J\) of degree \(d\), denote their permutations on \(J/H\) by \(p_i\). Counting the cycles above each pair gives the identity
\[
 \sum_{i=1}^{b_J}\bigl(d-c(p_i)\bigr)=d-1+d e_J-e_H .
\]
Here \(c(p_i)\) includes fixed points. The identity holds before the normal generation test.

## Regular and nonregular steps inside a one-vertex action

Let \(B=\langle s_1s_2,s_1s_3\rangle=C_3*C_2\). The indicated cyclic subgroups lie in the two vertex factors of \(M\) and each meets the amalgamating subgroup trivially, so their alternating words are reduced. In the canonical flags, \(B\) is transitive on the even flags at each vertex. Thus one-vertex inputs give a transitive \(B\)-action. This condition is a transitivity test on two permutations. [One-vertex counting comparison](../sphere-reduction.md)

Suppose \(H\) passes and \(B\) is transitive on \(M/H\). For **every torsion-free intermediate subgroup** \(H\le J\le M\), one has \(e_J=0\) and \(J\) passes. Let \(N_J\) be the \(J\)-normal closure of its \(t\)-returns. A based return at \(H\) is a conjugate in \(J\) of a power of a based return at \(J\). Thus \(H\le N_J\) and \(J/N_J\) is finite. Abelianization of the free group \(J\) gives \(b_J\ge r_J\).

For the reverse inequality consider the transitive pair \(a=s_1s_2\), \(b=s_1s_3\) on \(M/J\). The three permutations \(a,a^{-1}b,b^{-1}\) multiply to the identity. Their total transposition length is at least \(2(n-1)\). Indeed, factor each into the minimum number of transpositions. Their transposition edges form a connected graph. The first edge joining distinct components of the prefix graph merges two cycles of the running product. At least \(n-1\) merges occur, and there are as many splits as merges. The uniform periods of \(a,b\) are three and two. Since \(a^{-1}b=t\), this gives \(c_J(t)\le 2+n/6\), hence equality.

Equality also shows that the first \(t\)-returns normally generate \(B\cap J\). Form the connected bipartite graph with the \(a\)- and \(b\)-orbits as vertices and the \(n\) sheets as edges. Take the cycles of \(a^{-1}\) and \(b\) as vertex rotations, giving the \(t\)-circuits as oriented face walks. Each edge occurs once on each side. The graph rank is \(1+n/6=c_J(t)-1\). Contract a spanning tree. The graph on face names joined across the remaining edges is connected. Indeed, the edge boundary of every nonempty proper subset of faces is a binary cycle. It is nonzero by connectivity of the full graph on faces, which follows by moving between successive sectors at a vertex and along graph edges. Such a boundary cannot lie in the original tree. There are exactly \(c_J(t)-1\) remaining edges, so the graph on face names is now a tree. Peeling a leaf face kills its sole remaining edge generator. This proves normal generation in the orbit graph, whose free group is \(B\cap J\). In particular \(B\cap J\le N_J\). Transitivity upstairs gives \(M=BH\), and intersecting with \(J\) gives \(J=(B\cap J)H=N_J\).

For any step of relative degree \(d\) between two such intermediate groups the budget is therefore exactly \(d-1\). If the step is regular and \(d>1\), a nonidentity image of order \(k\) contributes \(d-d/k\ge d/2\). Exactly one return acts nontrivially, and its order must be \(d\). The deck group is cyclic. The \(r_J\) return words form an integral basis after abelianization, since they normally generate \(J\) and their number is its free rank. Once the one active return is chosen, the kernel of the map to \(C_d\) is uniquely determined. There are at most \(r_J\) regular children at this degree. Some of the candidate kernels may fail the full test.

Conversely, if only one return acts nontrivially then the budget makes it a full cycle. All parent returns have uniform cycle lengths on the relative fibre. This forces regularity for a passing child. Indeed, the conjugates in \(J\) of the corresponding return powers all lie in the child stabilizer by uniformity. Their normal closure in \(J\) contains every based first return of the child, so it equals the child stabilizer by success. Thus every nonregular step in such a chain has at least two active parent returns, including one with nonuniform periods.

In particular, above any fixed torsion-free parent of index \(n_0\), the number of towers of regular steps of total degree \(D\) with a passing, \(B\)-transitive terminal action is at most
\[
 \exp\!\left(\frac{(\log D)^2}{2\log 2}+O_{n_0}(\log D)\right).
\]
For a length-\(s\) factorization let \(D_i\) be the cumulative degrees before the successive steps. Then \(\prod_i D_i\le D^s2^{-s(s+1)/2}\), and the number of choices at step \(i\) is at most \((1+n_0/12)D_i\). There are at most \(D^2\) ordered factorizations, by induction using \(\sum_{j\ge2} j^{-2}<1\). These estimates give the bound. At a nonregular step the same budget constrains the cycle defects while allowing different actions of the parent generators.
