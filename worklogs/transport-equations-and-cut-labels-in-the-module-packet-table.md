# Transport equations and cut labels in the module packet table

Let \(I=\mathbb Z/n\), let \(c(i)=i+1\), and let \(b:I\to B\) describe a partition into \(m\) nonempty modules. Given any \(\sigma\in S_I\), let \(\Gamma\) be the directed graph on the modules with a labelled edge \(i:b(i)\to b(\sigma i)\). Assume \(\Gamma\) is connected. The native packet equations give
\[
              F_{n-1} * \bigl(F_{n-m+1}\times\mathbb Z\bigr).
\]
After killing the common central generator and all the internal cotree generators, the remaining \(F_{n-1}\) has a basis indexed by all but one numerical site. In this basis the actual moving edge at site \(i\) reads a difference between the site values at \(\sigma i\) and \(i\). This gives a restriction on decoding an unpaired regular cut through the two-rim stock. [Wheel permutations](unequal-module-sizes-in-the-planar-permutation-sum.md)

## Presentation

Use cyclic subscripts modulo \(2n\) and put \(\pi(2i)=2i\), \(\pi(2i+1)=2\sigma(i)+1\). For each \(j=0,\ldots,2n-1\) and \(t=0,1\) include
\[
 (L_{j+t},U_j,V_{\pi(j)+t},D_{j,t}),\quad
 D_{j,t}=P_{j+t}\ (j\text{ even}),\qquad D_{j,t}=O_j\ (j\text{ odd}).
\]
The remaining rows are as follows.

- A chain of digons compares the even \(U\)'s.
- A digon compares \(P_{2i+1}\) and \(P_{2i+2}\) at every site \(i\).
- A square \((L_{2i+1},U_{2i},V_{2i+2},T_i)\) introduces the extra edge \(T_i\).
- Within each module two trees of digons compare the \(P_{2i+1}\)'s and the \(T_i\)'s respectively.

Take the two pole pairings on a square to be \(01,23\) and \(12,30\). With path words multiplied from left to right use positive orientations from the second pole to the first. Thus a square listed as \((L,U,V,D)\) gives \(D=L U^{-1}V\). A path traversing a positive edge in reverse uses the inverse of its whole word.

The first pole has the main \(L,U\) vertex and one auxiliary vertex per module. On its auxiliary side, \(V_{2i+1}\) and \(V_{2i+2}\) meet through \(O_{2\sigma^{-1}(i)+1}\). The neighbouring \(P\)- and \(T\)-ends stay within this site until the module digons are added. On the second pole the \(U,V\) circle gives a main vertex. At each \(i\) the remaining \(L_{2i+1},L_{2i+2}\) meet through \(O_{2i+1}\), with their \(P,T\) ends again joined by the indicated module comparisons. This gives one second-pole auxiliary vertex per module. These component statements depend on the two pole pairings. Using the table as a material manifold also requires simultaneous plane rotations.

Contract \(U_0\), one compared \(P\) edge per module, and one odd \(L\) per module. The even \(U\)'s and all \(P\)'s now read the identity. Put \(v_i=V_{2i+1}\), \(u_i=U_{2i+1}\), \(o_i=O_{2i+1}\), and let \(H_b\) be the common \(T\)-value at module \(b\). The even squares and extra square give
\[
 L_{2i+1}=v_i^{-1},\qquad V_{2i+2}=v_iH_{b(i)},\qquad
 L_{2i+2}=H_{b(i)}^{-1}v_i^{-1}.
\]
One \(v_i\) per module is trivial. The first odd square eliminates \(u_i\) by
\[
              u_i=v_{\sigma i}o_i^{-1}v_i^{-1}.
\]
The second gives the entire remaining constraint
\[
                     o_i H_{b(\sigma i)}o_i^{-1}=H_{b(i)}.
\]
Choose a root and spanning tree in \(\Gamma\). The tree relations eliminate \(m-1\) of the \(H_b\)'s by conjugation and the \(m-1\) tree \(o\)-letters remain free. For each cotree edge replace \(o_i\) by the word obtained by closing it along tree paths at the root. These substitutions are invertible because each cotree letter occurs once in its own replacement. Every remaining relation makes one cotree letter commute with the root \(H\). Together with the \(n-m\) free \(v\)'s, this proves the displayed free-product formula.

## The quotient after the internal filling relations

Impose that \(H\) and the closed cotree words are trivial. Then \(o_i=t_{b(i)}^{-1}t_{b(\sigma i)}\), where \(t_b\) is the tree path from the root to \(b\). The root path is empty and the other \(m-1\) tree paths form a free basis of the tree-letter group. Put \(w_i=v_i t_{b(i)}^{-1}\). At the chosen site of each module \(v_i=1\), so those \(w_i\)'s recover the \(t_b\)'s. The \(w_i\)'s, other than the one fixed identity at the root, give a free basis. In particular
\[
                           u_i=w_{\sigma i}w_i^{-1}.
\]

For a homomorphism to a free group write \(w_i\) also for its image. Give the first and second auxiliary vertices of a module independent gauge values \(a_b,b_b\). All raw voltages of interest then have the following form.

| Label | Voltage, second pole to first |
| --- | --- |
| \(U_{2i+1}\) | \(w_{\sigma i}w_i^{-1}\) |
| \(L_{2i+1},L_{2i+2}\) | \(b_{b(i)}^{-1}w_i^{-1}\) |
| \(V_{2i+1},V_{2i+2}\) | \(w_i a_{b(i)}\) |
| \(P_{2i+1},P_{2i+2},T_i\) | \(b_{b(i)}^{-1}a_{b(i)}\) |
| \(O_{2i+1}\) | \(b_{b(i)}^{-1}a_{b(\sigma i)}\) |

## What remains readable across an unpaired cut

Consider the numerical registration graph with one site vertex for each \(i\); a moving edge has its ends at \(\sigma i,i\). The other labels attach at their indicated site and auxiliary vertex. Temporarily record at each site the vertex \(w_i^{-1}\) of the Cayley tree, and at the first and second auxiliary vertices the respective tree vertices \(a_b,b_b\). Every entry of the voltage table is the inverse of its initial tree vertex times its terminal tree vertex.

Map a tube with a word label along that edge path in the rose. A regular preimage of a petal midpoint has a transverse disk at every traversal of the letter. In each relator polygon pair the opposite occurrences by bands compatible with some disk extension of the map. Each band joins two occurrences of the **same lifted edge** of the tree. To see this, start the polygon in the tree at the indicated initial vertex and lift its extension. A connected midpoint arc is constant in that lift. The assigned lifts agree on every common tube carrying a crossing. An even \(U\) is constant and has no crossing; in each square the virtual lift of that constant segment uses the numerical site belonging to this square. This avoids identifying unrelated numerical addresses merely because their stationary turns share one material root.

Consequently each connected preimage component sees one tree edge, and each of its two cooriented sides sees a single endpoint of that edge. Split all nonconstant tubes at their indicated midpoint disks. Along any remaining tube fragment, the endpoint labels in the registration graph refer to the same component of the tree cut at its edge midpoints, hence to the same tree vertex. Identifying all terminals on **one side of one actual connected** midpoint surface preserves this property.

This proves a restriction on the inverse using only these fragments, incidences at the private vertices and the two unpaired cut sides. Numerical sites that this inverse joins must have the same \(w_i\). If the cut homomorphism is onto a free group of rank \(r\), the \(w_i\)'s include the identity and at least \(r\) distinct nonidentity elements. At least \(r+1\) site classes are therefore necessary. In a two-rim arrangement with \(w_{O_j}=1\) and \(w_{B_j}=w_{H_j}=w_{C_j}=h_j\) for independent letters \(h_j\), the neutral rim can stay whole and the two spoke edges of each triple stay whole. The unpaired cuts alone still separate different triples into different tree-vertex classes. Extra geometric connections, other data retained by a filling, or cuts before imposing the internal filling relations require a separate analysis.
