# A factorial family of mixed closing words on the punctured triple source

Let \(E\) have \(3r\) letters in rooted cyclic successor order \(\mu\), \(r\ge2\). Partition \(E\) into triples, and select an orientation \(P\) on every triple so that \(P\mu\) is a full cycle. One can fix a deterministic successful orientation for every partition by orienting each successive triple to keep a single cycle. Choose all but one incoming gap even in the [imprimitive construction](imprimitive-partner-orders-with-sparse-cubic-commutator.md#prescribing-every-gap-between-the-surviving-sites). Write \(0\) for the letter at which the odd gap ends, and puncture its triple \(B_*\). For \(i\ne0\) put \(b_i=a_i a_{\mu^{-1}i}^{-1}\), and put \(b_0=a_0\). These are a free basis. Recover each \(a_i=b_i a_{\mu^{-1}i}\) in order starting at the root.

For each surviving triple \(B\), designate its least letter as the start and read its old word as \(u_B v_B w_B\) in the \(b\) basis. Each of the three letters is private to this triple among the surviving old words. Write \(h_B=v_B\). Given any function \(\lambda\) from the surviving triples to themselves, adjoin two relators per surviving triple
\[
                   v_B w_B^{-1},\qquad
                   u_B h_{\lambda B} v_B h_{\lambda B}^{-1}.
\]
Add the three singleton \(b\)-letters of \(B_*\). This gives \(3r\) relators on \(3r\) free generators. Written without cancelling in the original \(a\)-basis, there are \(18r-13\) occurrences, including the one occurrence of \(b_0\). Eliminating the three singletons, \(w_B=v_B\) and \(u_B=v_B^{-2}\) yields the exact full presentation
\[
     \left\langle h_B\ \middle|\ h_{\lambda B} h_B h_{\lambda B}^{-1}=h_B^2
                    \text{ for every surviving }B\right\rangle .
\]

* For an involution \(\lambda\) this group is trivial. A fixed point gives \(h=h^2\). At a paired orbit write the two letters as \(a,b\). With \([a,b]=aba^{-1}b^{-1}\) one has \([a,b]=b\) and \([b,a]=a\). Thus \(a=b^{-1}\), the two commute and both equal one.
* For a rooted tree oriented to its root, with the root sent to itself, the group is trivial by induction outward from the root. In particular **every rooted directed Hamilton path** of the \(r-1\) surviving triples gives a balanced trivial tuple. Its maximum written letter multiplicity is bounded independently of \(r\), since every destination has at most two preimages.
* For arbitrary \(\lambda\), the group has trivial abelianization and no nontrivial finite quotient. In a finite image every generator order is odd, since an element and its square have the same order. If a generator survives, choose the least prime \(p\) dividing the order of any generator and select one with order divisible by \(p\). The multiplicative order of 2 modulo \(p\) is greater than one, divides \(p-1\), and divides the order of its conjugating generator. A prime factor would be smaller than \(p\), a contradiction. This is the finite-quotient argument used for Higman's group. If these words have a compatible literal disk diagram, the resulting 3-manifold group is residually finite and therefore trivial. For a balanced geometric tuple its unimodular exponent matrix ensures that compression of the boundary along the disjoint relator curves gives one sphere. Capping gives \(S^3\). [Residual finiteness of compact 3-manifold groups, (C.25)](https://www.mi.uni-koeln.de/~stfriedl/papers/3-manifold-groups-v3.pdf)

## Reading both choices

The number of rooted source pairs consisting of a triple partition and a rooted Hamilton path through the remaining triples is
\[
                   \frac{(3r)!}{6^r r!}\,(r-1)! .
\]
Its logarithm is \(3r\log r+O(r)\). The data are retained in the written cyclic tuples up to an exponential loss even after signed generator renaming, inversion and reordering of relators. Indeed mark token boundaries and orientations to recognize each two-letter \(b_i\), and mark the three relator roles and their starts and directions. The resulting \(b\)-tokens recover the directed predecessor path on the \(a\)-names and its root, giving their numerical order. The old words recover all surviving triples and their designated \(v_B\)'s. The three leftover indices are \(B_*\), whose orientation was fixed by the original partition. The conjugating token of each mixed word identifies the selected destination and hence the entire path. All marks are from a fixed finite palette per letter, so their number is \(\exp(O(r))\).

There is also a direct realization of **every** such pair inside an unmarked triangulated three-sphere at the graph-carrier scale. Take the connected 6-regular dual graph of the one-vertex polygon map, retaining its Euler transitions and the three visits at each vertex from the triple construction. Between its face vertices add the directed Hamilton path in a separate edge role. The root's fixed value is determined by the path, so it needs no extra loop. This multigraph has maximum degree eight. A sparse-book carrier therefore uses \(O(r\log(2+r))\) tetrahedra. Splitting the roles at a vertex with the bounded local templates recovers the original ribbon surface as well as the extra edges. The stellar finite-palette marking keeps a starting directed Euler half-edge, the triple orientations and path direction with at most 24 readings. In particular for some absolute \(C\),
\[
             \sum_{N\le C r\log(2+r)} S_N
                    \ \ge\ \frac{(3r)!(r-1)!}{24\,6^r r!}.
\]
[Sphere carrier, ribbon routing and bounded decoder](puncturing-the-vertex-and-retaining-every-cubic-partner-in-a-sphere.md)

This graph construction certifies that the sphere retains the mixed closing data. A literal Heegaard realization of those same words at their written intersection count is a stronger condition. No fraction of the inputs passing that stronger test is asserted here.
