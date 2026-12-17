# A bounded-defect braid in three nested clock banks

The following three-lobe register admits at most \(\exp(O(k))\) sphere assignments. Its two numerical clocks individually range over full cycles. Their compatibility leads to the braid relation with bounded errors. Even the many-sheeted central fibres of the braid group are covered by the estimate.

Use the [three-lobe full clock table](three-cyclic-lobes-and-their-opposite-full-clocks.md) on \(3k\) sites per lobe. Name the sites \(a_i,b_i,c_i\). Let \(U\) swap \(a_i,b_i\), and \(V\) swap \(b_i,c_i\), for each of the \(k\) addresses. Their common orbits are exactly the private triples. Reserve \(D,S\) for the two forward cycles on addresses, starting at \(d_0,s_0\), respectively. Form \(Q\) from the list of all \(a\)'s in forward \(D\) order, followed by the \(b\)'s in reverse order and the \(c\)'s in forward order. Form \(P\) by the same prescription with \(S\).

Write \(d_-=D^{-1}d_0\), \(s_-=S^{-1}s_0\). The third lobe has vertex rotations \(X=(PU)^{-1}\), \(Y=(VQ)^{-1}\). On the \(X\) side one large vertex reads the \(c\)'s in reverse \(S\) order with the extra \(a_{s_0}\) between \(c_{s_0}\) and \(c_{s_-}\). There are transpositions \((b_j,a_{Sj})\) for \(j\ne s_-\) and a singleton \(b_{s_-}\). On the \(Y\) side the large vertex reads the \(a\)'s in reverse \(D\) order with the extra \(c_{d_-}\) between \(a_{d_0}\) and \(a_{d_-}\). The other cycles are \((c_i,b_{Di})\) for \(i\ne d_-\) and the singleton \(b_{d_0}\). These lists follow by applying the two displayed products to each of the three banks.

The case \(s_-=d_0\) isolates an edge between two singletons and does not have the required connected third lobe. Otherwise set
\[
 i_0=D^{-1}s_-,\qquad j_0=S d_0,\qquad H=SD.
\]
Two branches end at singleton vertices. After pruning them the large vertices are joined by exactly \(k\) paths. For \(i\notin\{i_0,d_-\}\) the path consists of the three edges \(c_i,b_{Di},a_{Hi}\). Identify the extra slot \(a_{s_0}\) on the \(X\) side with the missing address \(i_0\), and the extra slot \(c_{d_-}\) on the \(Y\) side with the missing address \(j_0\). Under these names the two exceptional paths, each of one edge, still pair \(i\) with \(Hi\). Let \(S'\) move \(i_0\) just before \(s_0\) in the forward \(S\) order, and similarly let \(D'\) move \(j_0\) just before \(d_0\). Moving a name to its own position has no effect. Planarity of this dipole is exactly
\[
                   HS'=D'H.
\]
Indeed for the permutation-surface convention the two rotations on the through paths have to agree under their correspondence. With \(J=DH\), the permutations \(J^2,H^3\) differ on at most six sites. Moving a single slot in a circle changes at most three successor values, so \(HS\) differs from \(DH\) at at most six addresses. Compose on the right by \(DSD\) after writing \(HS=SDS\), \(DH=DSD\), to obtain the claim.

In the binary height quotient of the three-lobe calculation the sum on each ordinary through path is
\[
                  z_i+z_{Di}+z_{Hi}.
\]
The two exceptional paths have values \(z_{s_0}\) and \(z_{d_-}\). Every binary height for which all ordinary sums and both exceptional values vanish therefore descends to a character, modulo the one common vertex gauge. The dangling branches are traversed twice on one face and cancel.

## Counting every central fibre simultaneously

Let \(W_J=J^2\), \(W_H=H^3\), and let \(b\le6\) count their successor discrepancies. Every cycle of either permutation disjoint from those sites is a common oriented cycle. Hence at most \(b\) cycles on each side are exceptional, and the exceptional site sets agree as sets.

Make a bipartite graph as follows. On the first side take one vertex for each orbit of \(J\) on its \(W_J\) cycles. An orbit contains one or two cycles. On the other side use the action of \(H\) on its \(W_H\) cycles, with orbit size one or three. Each common cycle is an edge between its two packets. Keep each exceptional cycle as a marked half-edge. Write \(v_J,v_H,e\) for the two vertex counts and the count of ordinary edges. There are at most \(2b+1\) connected components: a component without a half-edge gives a union of sites closed under both \(J,H\), and \(D=JH^{-1}\) is transitive. Also \(e\le2v_J\).

Give a binary value to each \(J\) vertex and use it at every site of that vertex. Set the value to zero on each \(J\) vertex with an exception and on each \(J\) vertex meeting any \(H\) vertex with an exception. This costs \(O(b)\) linear constraints: each exceptional \(H\) packet has at most three power-cycles, the exceptional sites belong to the exceptional \(J\) vertices, and a common cycle meets only one \(J\) vertex. At each ordinary \(H\) vertex impose one further equation, the sum of the incident edge values with multiplicities equal to zero. A one-edge packet thus receives value zero. The resulting height satisfies \(z_{Ji}=z_i\) and \(z_{H^{-1}i}+z_i+z_{Hi}=0\). For a one-cycle packet the height is constant on the entire power-cycle. For a three-cycle packet the sum uses each of its three power-cycles once. Since \(D=JH^{-1}\) every ordinary path sum above vanishes. Setting the two exceptional path values zero and taking the vertex gauge costs at most three dimensions more. Thus vanishing binary first Betti number forces
\[
           e-v_J-v_H+\#\mathrm{components}=O(b+1).
\]

A bounded-degree graph of bounded cycle rank with a bounded number of components and marked half-edges has at most exponentially many unlabelled possibilities on \(O(k)\) vertices. Record a rooted plane spanning forest and the endpoints of the bounded number of additional edges. Store the positive length of every power-cycle, at exponential composition cost since their total over both sides is \(2k\). Within a packet the root carries each cycle to its successor in an order on at most three cycles, preserving their cyclic directions and shifting by one chosen phase on each. The product of the phase choices is at most exponential since \(\log \ell\le\ell\) for a cycle of length \(\ell\). Gluing the two presentations of each common cycle takes one further phase. On the exceptional cycles cut immediately after all successor discrepancies. The two lists are unions of the same at most \(b\) ordered intervals. The cut positions, gluing of intervals, and any chosen origins cost \(k^{O(b+1)}\). These records recover \(J,H\) up to simultaneous renaming. The full cycle \(D=JH^{-1}\) and \(S=HD^{-1}\) are then determined, and marking the two starts costs at most \(k^2\). This proves the exponential estimate.

The independent verifier compares the conjugacy equation to the genus of the actual \((X,Y)\) map for every nondegenerate choice through seven addresses, including cyclic origins. It also checks the bound on \(J^2,H^3\) for every planar assembly. [Permutation verifier](verify_nested_three_lobe_clocks.py)
