# Which end disks must be connected in the two-wall construction?

Use the [stationary sheet permutations](stationary-permutation-length-and-page-genus.md) \(\alpha,\beta\), the full cycle \(Y\) on \(k\) tags, and the wall rotation \(P=Y^a\) with \(d\) orbits of length \(\ell\ge2\). Use the two actual wall disks without a spare. Assume the incoming and outgoing end pages are connected. Join their graphs along a nonempty collection of disjoint inactive strips, each running between the two time copies of a single stationary end disk and mapping to the constant path in the shared-disk spine.

Index an outgoing \(X\)-band by its B slot \(x\). Attach a strip at an A disk containing \(Yx\), or at a B disk containing \(x\). The joined pages map onto the ambient handlebody group **if and only if** the A strips meet every orbit of \(\langle Y^{-1}\alpha Y,P\rangle\) and the B strips meet every orbit of \(\langle\beta,P\rangle\). A disk has a single orbit class in this statement. Each chosen disk has an inactive exterior strip along the half's stationary sheets, so one strip in each required class attains the minimum. The necessity applies also to any smaller subpage using just those strips.

## The outgoing words seen after killing the incoming page

Use the [groupoid presentation after coning the incoming page](stationary-permutation-length-and-page-genus.md). The quotient group is \(Q=F_{d-1}*C_\ell\), with \(u_{Px}=u_xt\), \(t^\ell=1\), and \(u_0=1\). Choose the common frame of end disks and inactive strips; in that frame all top end vertices map to the cone vertex. Orient bands A to B. The two outgoing paths starting at slot \(Yx\) have images

\[
       u_{Yx}u_x^{-1},\qquad u_{Yx}t u_{Px}^{-1}=u_{Yx}u_x^{-1}.
\]

Since \(PY=YP\), this common word is unchanged on replacing \(x\) by \(Px\). Denote it by \(w_j\) for the \(P\)-orbit \(j\). These \(d\) words are a basis of \(H_1(Q;\mathbb F_p)\) for every prime \(p\mid\ell\). Indeed choose representatives \(0,Y0,\ldots,Y^{d-1}0\). Write \(Y^d=P^s\) with \(s\) invertible modulo \(\ell\). The first \(d-1\) words successively recover all representative spokes and the last recovers \(t^s\). The quotient has mod-\(p\) dimension \(d\). This also works when \(d=1\).

Form a bipartite graph with one vertex per A orbit class and one per B orbit class from the criterion. Each \(P\)-orbit contributes a single oriented edge, from its A class to its B class. The projection of the outgoing graph to this graph sends both outgoing bands labelled \(w_j\) to the same edge. It respects all end incidences, including the B endpoint at \(Px\) of the second band. The graph is connected because the outgoing page is connected.

After coning the incoming page, the selected connector endpoints map to a common base vertex. Thus mod \(p\) a closed path supplies a flow on the bipartite graph, with conservation at every vertex having no connector. The coefficient of edge \(j\) is exactly its \(w_j\) coordinate. At each unanchored vertex the conservation equation is a nonzero linear constraint: its incident edges are distinct coordinates all oriented into it or all oriented out. Surjectivity requires every vertex to be anchored.

## Sufficiency in the free group before coning

The [literal spoke calculation](one-connector-surjection-for-paired-stationary-banks.md) gives central access vertices \(O_x,O'_x\) on the two pages. On the incoming page the two spokes from the end disks at \(x\) have labels \(a_x,b_x\); on the outgoing page they have labels \(a_{Yx},b_x\). On both pages a \(t\) edge goes from tag \(x\) to tag \(Px\). A strip at an A disk identifies the two time copies of that disk. Folding identically labelled spokes gives \(O_{Yx}=O'_x\) there; further equal folds propagate this relation under \(Y^{-1}\alpha Y\) and \(P\). Strips meeting all the A orbit classes give that relation at every tag. The B strips in the same way give \(O_x=O'_x\) at every tag, using \(\beta\) and \(P\). Thus \(O_x=O_{Yx}\) throughout. The full cycle \(Y\) merges all central vertices, and the spokes and \(t\) fold to the ambient graph itself. This proves surjectivity before any normal quotient.

For the alternating Hamiltonian pairings with \(Y^n=P=\alpha\) on \(2n\) tags, there are \(n\) A classes and a single B class. A generating mixed page using these direct strips therefore needs at least \(n+1\) strips, one on each A pair and one on the B side. The [rank-exact mixed face](primitive-mixed-pages-for-the-paired-hamiltonian-banks.md) attains this number with a disk as its outgoing portion. Its cap must also account for the order of the \(n\) attachments.
