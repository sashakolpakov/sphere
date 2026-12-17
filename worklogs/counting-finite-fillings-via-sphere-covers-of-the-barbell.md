# Counting finite barbell fillings by their simply connected lifts

In the [six-edge barbell](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md), let \(E(d,q)\) count conjugacy classes of index-\(d\) sheet stabilizers \(K\) with x a full cycle, planar restricted action and filled group of order exactly \(q\). Different presentations of a switch giving the same stabilizer count only once. Write \(S_N\) for the unrestricted unmarked sphere count. Then
\[
 E(d,q)\ \le\ 576 (288dq)^{\lfloor\log_2 q\rfloor} S_{12dq}.
\]
For cyclic filled groups of order \(q>1\), exponent one suffices. The statement allows the finite group to vary with the input.

The native table on \(12d\) tetrahedra has its three specified planar residues. Truncating its remaining vertices gives a connected orientable compact manifold with the filled group. Its first rational homology vanishes when this group is finite. Every boundary component is therefore a sphere by the half-lives/half-dies formula, and capping gives the native closed manifold with the same group. These are the same link and cone calculations used in the [direct native criterion](proper-normally-generating-folds-and-the-small-barbell.md#transferring-the-local-gluings-to-an-auxiliary-face-table). Its universal cover has exactly \(12dq\) tetrahedra and is a simply connected closed three-manifold, hence a sphere.

On a connected triangulation with \(N\) tetrahedra, specifying the image of one ordered tetrahedron determines an automorphism by propagation across face pairings. Its automorphism group has order at most \(24N\). The deck group is a subgroup of order \(q\). Such a group has a generating list of at most \(\lfloor\log_2 q\rfloor\) elements by the strict increases in order when enlarging a generated subgroup. Pad by identities to the indicated list length. Thus the number of quotient triangulations available over any one unmarked sphere is bounded by the displayed power of \(24N\). The subgroup specifies the simplicial quotient. Each eligible quotient has at most 576 readings of its connected projected barbell action by the [unmarked inverse](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md#direct-recovery-and-checks); this inverse uses the coloured table, the two shores and the image of a source dart, independently of its filled group.

The cover also has a direct subgroup description. In the notation \(L=\langle x,z\rangle\), put \(J=K\cap L\) and \(K'=\langle\!\langle J\rangle\!\rangle_K\). Then \(K'\) has index \(dq\) in the mother. On passing from \(K\) to \(K'\) the L-action splits into q isomorphic copies of the old planar action. Indeed L was transitive on the base, and the M-action on the relative fibre is trivial for \(M=K\cap L\). For representatives \(s\) of \(K/K'\), the component subgroups are \(sJs^{-1}\). Their normal closure inside \(K'\) is \(K'\) by its definition as the normal closure in K. The [coset pullback formula](pulling-a-normally-generating-plane-edge-map-back-to-schreier-actions.md) therefore kills the whole new group. The tetrahedron count above uses the actual unbranched universal cover.

In particular set \(E_{\le Q}(d)=\sum_{q\le Q} E(d,q)\) for a positive integer \(Q\). There is a single \(q\le Q\) with
\[
 \log S_{12dq}\ \ge\ \log E_{\le Q}(d)-\log(576Q)
          -\lfloor\log_2 Q\rfloor\log(288dQ).
\]
Thus a factorial inventory \(\log E_{\le Q}(d)\ge c d\log d\) along a sequence would suffice even for \(Q=o(\log d)\). More generally one can use any growth for which the right side divided by \(dQ\) tends to infinity. The [free Klein switch count](a-factorial-pool-of-free-klein-switches-and-a-three-sheet-sphere-completion.md) supplies a factorial inventory before imposing the conjugator and filling conditions. Its degree-twelve \(C_3\) example qualifies for the transfer with \(q=3\); the raw switch count alone supplies no lower bound on \(E_{\le Q}(d)\).
