# Two permutation cycle families in one action of the three-involution mother

Let \(s:i\mapsto i+1\) on \(\mathbb Z/k\). Products act on the right, so \(i(\pi s)=\pi(i)+1\). Write \(W(u)\) for one positive word \(A_i A_{iu}\cdots\) per cycle of \(u\). For every registration \(\pi\in S_k\) there is a degree-\(218k\) action of \(M=C_2*C_2*C_2=\langle e,t,rt\rangle\) whose point stabilizer modulo the based first returns of \(r,er,te\) is exactly
\[
         \langle A_0,\ldots,A_{k-1}\mid W(\pi),W(\pi s)\rangle.
\]
The original registration is recoverable with \(\exp(O(k))\) possible markings. Both cycle families occur on the same named generators. A specific third matching family would suffice for the superexponential sphere bound.

## A subdivision on the actual cosets

Begin with the [degree-182k action with free basis indexed by the owners](detaching-a-pair-of-darts-in-the-three-involution-mother.md). On its auxiliary graph use reversal \(j=rt\), vertex rotation \(b=re\), and the signed orbit labels evaluated in that free basis. The junctions \(v_0,\ldots,v_k\) are the successive regions between the nested turns on the old joined orbit. They contain respectively position 0 and positions \(12i+6\) for \(0\le i<k\) in its previous numbering.

There is a branch vertex \(z_i\) per owner. The three paths in the table meet only at their indicated ends. Entries denote oriented old darts, with negative darts obtained using the edge reversal immediately after detachment and before the 14k insertions.

| Path | Darts in order, in the previous role numbering | Word |
|---|---|---|
| \(S_i:v_{i+1}\to z_i\) | −(17,0), −(1,2) | \(A_i A_i^{-1}\) |
| \(N_i:z_i\to v_i\) | −(22,2), −(1,1), \(h_i\), −(1,0), −(17,2), −(7,2) | \((A_i A_i^{-1})^3\) |
| \(X_i:z_i\to v_{\pi(i)+1}\) | +(13,2) | \(A_i\) |

Here \(h_i\) is the second inserted dart of the last step of the previous three-edge walk \(P_i\), i.e. dart \(168k+14i+5\). The restricted cyclic orders are as follows.

| Vertex | Order of path ends |
|---|---|
| \(z_i\) | \(S_i,N_i,X_i\) |
| \(v_h\), \(0<h<k\) | \(S_{h-1},X_{\pi^{-1}(h-1)},N_h\) |
| \(v_0\) | \(N_0\) |
| \(v_k\) | \(S_{k-1},X_{\pi^{-1}(k-1)}\) |

For the private incidences, take \(rt\) across each dart and read its \(re\)-orbit. These are fixed role tables, one ordinary and one with the detached pair. All interior vertices and \(z_i\) are private, including the four-dart orbit cut off within the pivot. The packet decomposition and the preceding two turns give the same private tables independent of the indices of the two visits. For the shared incidences the \(N_i\) end is at the pivot's preceding region, the \(S_i\) start at its following region, and the \(X_i\) end in the region of its packed visit. More explicitly the old-hub incidences are at positions \(30k-18i-3\) for \(S_i\), \(12i+4\) for \(N_i\), and \(12\pi(i)+11\) for \(X_i\). Substituting the joined-orbit positions \(12i+5,30k-18i-3,30k-18i-1\) of the preceding turns gives the order in the table. When owner indices coincide at a junction the three darts there stay distinct. [Dart lists and cyclic-order checker](verify_registered_permutation_returns.py)

## Installing both sets of words

Use all traversals with successor \(jb_0\), where \(b_0\) is the cyclic order restricted to the 9k edges of the subgraph. At each used corner insert two consecutive slots, outgoing then incoming. Match the outgoing slot at \(d\) by \(t\) with the incoming one at \(dj\). Match the incoming slot at \(d\) by \(e\) with the outgoing slot at \(d b_0\). These turns connect successive corners, so all are compatible, including at a leaf. The resulting action has \(182k+4(9k)=218k\) cosets. The old words remain, and each traversal supplies its word and its inverse. Marking the old darts recovers the previous action.

After a positive traversal of \(X_i\), the next positive arrow is \(X_{\pi(i)+1}\) when \(\pi(i)<k-1\). At \(v_k\) the missing \(N\)-edge sends the traversal backwards along the neutral chain. It turns at \(v_0\) and resumes with \(X_0\). A negative traversal of \(X_i\) is followed by the negative traversal of \(X_{\pi^{-1}(i)}\). The neutral edges form a subdivided path through every branch and junction, so every boundary traversal meets a charged edge. This proves the claimed presentation.

The abelianization is free of rank \(k+1-c(\pi)-c(\pi s)\). After reversing signs on one family, its relator matrix is the incidence matrix of the bipartite graph with cycles from the two families as vertices and a named edge per site. This graph is connected because the two permutations generate \(s\). If the rank vanishes, the graph is a tree and eliminating at its leaves kills the full group. If it is positive, the stabilizer quotient is infinite.

## One shifted matching suffices on a factorial family

Let \(k=2m\) with \(m\) odd. Write \(e_i=2i\), \(o_i=2i+1\) modulo \(2m\). Choose an involution \(f\in S_m\) fixing 0 and pairing the other \(m-1\) sites arbitrarily. Put
\[
    \pi(e_i)=o_{f(i)},\qquad \pi(o_i)=e_{f(i)},\qquad
    q(x)=\pi(x+1)-1 .
\]
Thus \(q=s\pi s^{-1}\) in the right-action convention. Both \(\pi\) and \(q\) are matchings. Their union is one alternating circuit. Indeed \(q(o_h)=e_{f(h+1)}\), hence a \(\pi\)-step followed by a \(q\)-step sends \(e_i\) to \(e_{f(f(i)+1)}\). This permutation of the even sites is conjugate by \(f\) to the full \(m\)-cycle. Every edge in the union joins an even to an odd site.

Consequently \(W(\pi)\) and \(W(q)\) together identify the even-site generators with a common generator and the odd-site generators with its inverse. Also \(\pi s\) fixes \(o_0\), since \(f(0)=0\). Its singleton word kills the common generator. In fact adding \(W(q)\) to the actual group above would kill the full stabilizer quotient on each of the \((m-2)!!\) registrations. Only a spanning path of the alternating circuit and this one singleton are needed. Equivalently the already installed odd cycles of \(\pi s\) give \(A_{e_i}=A_{o_i}=Y_i\), \(Y_{f(i)}=Y_i^{-1}\), and \(Y_0=1\). The missing matching then imposes precisely the numerical equalities \(Y_{j-1}=Y_j\).

For this prescription the named log count is \(\frac14 k\log k+O(k)\). A realization which preserves the old registration, has extra degree \(o(k\log k)\), and permits at most exponentially many readings in its final degree would therefore suffice. The count would still be superexponential after forgetting the marks, passing to the four-side triangulation, and selecting a common size among the outputs. The existing degree-218k action realizes \(W(\pi)\) and \(W(\pi s)\). The simultaneous realization of \(W(q)\) on these same generators and within that degree budget is the outstanding requirement of this construction.

A smaller sufficient batch uses one interval of pivots. For \(m=2h+1\) restrict \(f\) to pair \(1,\ldots,h\) bijectively with \(h+1,\ldots,2h\), fixing 0. This leaves \(h!\) registrations at \(k=4h+2\), with the same leading coefficient \(1/4\) in their logarithm. In the actual two-family presentation impose only
\[
               Y_{j-1}=Y_j,\qquad 1\le j\le h .
\]
Since \(Y_0=1\) and \(Y_{f(j)}=Y_j^{-1}\), these \(h\) rows suffice. Each is the consequence of one corresponding translated matching row and the old relations. They need only cover the first numerical interval. Realizing these extra rows together within the stated budget still requires proof.
