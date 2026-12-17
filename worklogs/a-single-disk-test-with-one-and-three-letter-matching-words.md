# Three simultaneous native path families on one disk for every hidden matching

For any even \(N\) and any perfect matching \(\mu\) of \(N\) ordered sites, put the following \(6N\) marked ports on one disk:
\[
 (Y_i,Z_i,y_i)_{i=0}^{N-1},\qquad (x_i,z_i,X_i)_{i=N-1}^{0}.
\]
An imprimitive sphere test in size \(O(N)\) allows an arbitrary partial noncrossing cap on these ports. Its native path words on \(N\) generators \(g_i\) are
\[
 x_i\longrightarrow X_{\mu i}:\ g_i,\qquad
 y_i\longrightarrow Y_{\mu i}:\ g_i,\qquad
 z_i\longrightarrow Z_i:\ g_i g_{\mu i}.
\]
Take the alternating closed circuits of these native paths and the cap, reading inverses backwards. Their words are the complete relators. A trivial group gives a sphere and the original matching is recovered up to at most exponential ambiguity from the fixed path and role markings. The construction below first establishes the four-port specialization that results from capping each adjacent \(Z_i,y_i\), then opens it to give the three stated independent path families.

Let \(N\) be even and let \(\mu\) be any perfect matching on the ordered set \(0,\ldots,N-1\), regarded as a fixed-point-free involution. Place \(4N\) distinct ports on a circle in the order
\[
 Y_0,\ldots,Y_{N-1},\quad
 (x_{N-1},y_{N-1},X_{N-1}),\ldots,(x_0,y_0,X_0).
\]
Choose any partial noncrossing matching of the ports in the disk. There is an imprimitive prism action of size \(O(N)\) whose full native group has generators \(z_0,\ldots,z_{N-1}\) and the following relations. Trace the alternating circuits of the chosen matching and the native directed paths
\[
 x_i\longrightarrow X_{\mu i}:\ z_i,
 \qquad
 y_i\longrightarrow Y_{\mu i}:\ z_i z_{\mu i} z_i.
\]
Read inverses backwards and impose each circuit word. An alternating component ending in a stub gives no relation. The ordinary chart is planar for every allowed disk matching. In particular triviality of this explicit group certifies a sphere. Marking the original hole order and roles recovers \(\mu\) with at most exponential ambiguity in \(N\), by the path inverse in the [terminal construction](a-terminal-that-deletes-the-cyclic-factor-of-the-prism-path.md).

## Keeping the old transfer without its second exterior cap

Use \(h=N+4\) holes. Reserve the initial corrected terminal, the two following free indices \(5,8\) paired to each other, and the two free indices of the last hole paired to each other. Apply the [adjacent cap switch and last-hole repair](two-cap-switches-that-kill-individual-prism-matching-generators.md) to these two reserved pairs. The ordinary path then retains a fixed prefix and suffix. On the remaining unused indices \(l=11+3t\), \(0\le t<N\), use the prescribed matching \(\pi(l)=11+3\mu(t)\).

At every regular tree edge where the second upper tree cap is to be opened, write \(i\) for its outgoing index, \(k=\pi i\) for the incoming index and \(j=\tau k\) for the free index of the receiving hole. The standard bottom paths, in their indicated directions, are
\[
 A_k\longrightarrow D_{\tau^{-1}i}: b_i^{-1} d_i d_{\tau i},
 \qquad
 C_i\longrightarrow D_k: a_i^{-1} b_k^{-1} P_k.
\]
The first port of each displayed path lies on the receiving and sending hole respectively. Join the two paths by bottom caps \((A_k,D_k)\), \((C_i,D_{\tau^{-1}i})\) inside their respective disks. Each pair is consecutive on its own end face and distinct from all the earlier lower comparisons. The original outgoing row gives \(d_i d_{\tau i}=a_i\), so this circuit imposes \(P_k=b_k b_i\).

Keep the first top tree cap, which gives \(c_k=P_i\). The unchanged original words give
\[
 c_i b_k=P_i,\qquad P_k=b_k a_i b_k^{-1}P_i b_i,
 \qquad d_k d_j=c_i^{-1}a_i^{-1}c_i.
\]
It follows that \(b_k=P_i a_i\) and \(c_i=P_i a_i^{-1}P_i^{-1}\). The corrected forward transfer has \(P_i=1\) after its fixed prefix. Therefore \(c_i=a_i^{-1}=d_kd_j\), exactly the equality formerly supplied by the second top tree cap, whose ports were \(C_i,D_k\). Conversely the corrected terminal solution has \(P_k=b_k b_i\). Carrying the induction forward now recovers all old backbone relations. The fixed prefix retains the original initial top transfer; its exceptional terminal edge requires separate paths. Opening the old inverse comparisons on the interior unused indices does not change the backbone calculation: at a free index the two old words already give \(d_l d_{\tau l}=1\) and \(b_l=c_{\pi l}^{-1}P_{\pi l}\) from the two \(A\) units. The inverse relation itself only paired the free \(c\) letters. Before capping any of the new ports the residual is thus free on all \(N\) directed letters \(z_t=c_{11+3t}\).

## The four ports per site

For each nonreserved \(j\) switch square \(D_j\) horizontally. Open its old second top tree cap and the upper free comparison \((A_j,C_j)\), retaining the latter's bottom cap. Use the top ports
\[
 x_t=A_l,\quad X_t=D_{k(l)},\quad y_t=C_l,\quad Y_t=C_{i(l)},
 \qquad l=11+3t,\ k(l)=l-1,\ i(l)=l-5 .
\]
The new open top path from \(A_l\) to \(D_{k(\pi l)}\) reads \(a_l c_l d_{k(\pi l)}^{-1}=c_l\). In the other direction, top \(C_{i(\pi l)}\) runs to bottom \(A_l\) with word \(c_{i(\pi l)} d_{\pi l}^{-1}b_{\pi l}=c_l^{-1}\). It continues across the lower cap and backwards along the \(C_l\) through path, whose forward word is \(c_l b_l^{-1}a_l=c_l c_{\pi l}\). Reversing the combined path gives \(c_l c_{\pi l}c_l\) from \(y_t\) to \(Y_{\mu t}\). This substitution uses only actual backbone and original free-square words. It supplies the two native paths in the test for all cap choices.

The one remaining upper tree cap per active edge joins the holes in a chain. Reading its free exterior ports in boundary order gives \(Y_t\mapsto Y_{t+1}\) except at the last site, which goes to \(x_{N-1}\). At each site the next two are \(x_t\mapsto y_t\mapsto X_t\), after which the order goes to \(x_{t-1}\), or to \(Y_0\) at the first site. These successors follow from the private \(R\)-cycle by crossing each retained upper cap in turn and ignoring stubs. The reserved end segments insert no live ports. Thus all four types occur on one common face with precisely the displayed circle. The original chart before the new arcs is connected and planar. Arbitrary noncrossing partial caps in that face preserve both properties.

## Opening a third family

Replace the lower cap joining \(A_l,C_l\) by two lower caps joining \(A_l,A_{l-2}\) and \(C_l,D_{l-2}\). The spare throughs at the outgoing index \(l-2\) in roles \(A,D\) each read one after the backbone elimination. The relevant cyclic order on this lower disk is \(A_{l-2},\ldots,A_l,C_l,\ldots,D_{l-2}\). The two new arcs coexist with the consecutive lower tree caps, so they preserve the ordinary planar construction. They split the path previously carrying three letters.

Now use \(x_t=A_l\), \(X_t=D_{k(l)}\), \(y_t=A_{l-2}\), \(Y_t=C_{i(l)}\), \(z_t=C_l\), and \(Z_t=D_{l-2}\) on the top. The \(x\)-path is unchanged. The reverse of the displaced path from \(C_{i(\pi l)}\) to the lower \(A_l\) now runs from \(y_t\) to \(Y_{\mu t}\) and reads \(c_l\). The \(C_l\) through continues through the other local lower arc and the trivial \(D_{l-2}\) through; from \(z_t\) to \(Z_t\) it reads \(c_l c_{\pi l}\). Naming \(g_t=c_{11+3t}\) gives the introductory formulas. These open paths have disjoint actual endpoints. The retained top rotation now gives the first triple \(Y_t,Z_t,y_t\) at every site in increasing order and the second triple \(x_t,z_t,X_t\) in decreasing order. Because the old root and end switches are the same and the new lower arcs are private, every noncrossing partial cap on this one circle gives a connected planar ordinary chart.

The [verifier](verify_single_disk_prism_matching_words.py) checks the uncapped native free presentations, independently traces the complete physical boundary, and compares the original signed words with both abstract path systems on 96 partial matchings, including 48 noncrossing ones.

## Binary rank for the four-port specialization

On the four-port disk the cubic path has binary label \(e_{\mu i}\); the single path has binary label \(e_i\). Fix a complete cap matching \(M\), with crossings also permitted for this counting argument. Add the fixed auxiliary pairing \(L\) joining \(x_i,Y_i\) and \(X_i,y_i\) for all \(i\). The circles of \(M\cup L\) are the vertex disks of a signed ribbon graph. At each embedded \(L\)-pair mark an edge end using its two ports as flags. For binary coordinate \(i\), attach a rectangular band from the \((x_i,Y_i)\) end to the \((X_{\mu i},y_{\mu i})\) end, with its long sides given by the two native paths labelled \(e_i\). Edge bands may be twisted. The surface after capping its boundary components is closed, and its faces are exactly the alternating native-cap circuits.

The binary relator matrix is the face-edge incidence of this ribbon graph, hence the vertex-edge incidence of its dual. Write \(V,E,F,K\) for the numbers of vertices, edges, faces and connected components. Then the dimension of the residual binary abelianization is \(b=E-F+K\). If \(b=0\), each dual component is a tree. In each connected component \(F=E+1\), so its surface Euler characteristic is \(V+1\). It has just one vertex and is a sphere. Consequently the band ends on each fixed \(M\cup L\) circle form a noncrossing matching. At most exponentially many \(\mu\)'s pass this test for a fixed \(M\). A partial cap can be extended to an arbitrary full matching on the stubs before applying the upper count, since every previous closed circuit persists.

More generally, the number with binary rank at most \(b\) for fixed \(M\) is at most \(C^N N^{O(b)}\). Euler gives \(V-K\le b\). Choose which named vertex circles lie in the same surface component using at most \(b\) joining pairs, at a cost of \(N^{O(b)}\). For each such component encode its dual ribbon graph by a spanning plane tree, the endpoints and insertion order of its additional edges, and twist bits. A component of dual excess \(b_j\) costs \(C^{E_j}N^{O(b_j)}\): root a tree, add the \(b_j\) missing edges one at a time at specified corners, and track a local orientation and the edge twist bits. Dualizing restores the vertex circles. In a one-vertex component it suffices to choose the initial dart and a sense. In each other component match the recovered vertices to its prescribed circles and choose their initial darts and senses. There are at most \(2b\) vertices in nonsingleton components. The product of the initial-dart choices over singleton components is exponential in the total number of darts. Finally the band ending at \((x_i,Y_i)\) determines \(\mu i\). The number of partial noncrossing input caps is itself exponential in \(N\). In particular bounded-order finite residuals cannot give superexponential inventory through the four-port specialization. The six-port presentation has four binary occurrences of each hidden generator and needs a different analysis.
