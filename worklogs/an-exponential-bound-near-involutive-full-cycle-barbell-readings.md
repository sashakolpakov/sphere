# Exponential growth near involutive barbell readings

Let \(X\) be the numerical full cycle on \(d\) sheets. Among the planar barbell readings with trivial binary first homology, those with at most \(s\) sheets on cycles of \(Y\) of length at least three number at most
\[
                        C^d(1+s)^{C s}
\]
for an absolute constant \(C\). In particular, \(s=O(d/\log(2+d))\) gives an exponential bound. This includes all the sphere readings at that distance from an involution. The count is for the based numerical clock, so forgetting marks preserves the upper bound.

## Erasing long cycles

Use rightmost-first composition. Write \(T=X^{-1}Y\), \(Z=T^{-1}YT\), and let \(b\) be the nullity over \(\mathbf F_2\) of the native rows \(h_i+h_{Ti}+h_{Zi}=0\). Define the input genus by
\[
          2g_X=d+1-c(Z)-c(ZX),
\]
where \(c\) counts permutation cycles. A planar reading has \(g_X=0\). [Native presentation and planarity test](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md)

Form the involution \(Y_0\) by fixing the sites in the long cycles of \(Y\) and retaining all other arrows. Use subscripts 0 for the resulting barbell data. Hamming distance and transposition distance of \(Y,Y_0\) are each at most \(s\). In the word \(Z=Y^{-1}XYX^{-1}Y\), changing the three occurrences of \(Y^{\pm1}\) therefore costs at most \(3s\) in either distance. At most \(s\) entries of \(T\) change, so at most \(4s\) native rows change. Each transposition changes a cycle count by one. Consequently
\[
              |g_{X,0}-g_X|\le3s,\qquad |b_0-b|\le4s.
\]

## An involution at positive input genus

Apply the [involutive map construction](an-exponential-bound-for-involutive-full-cycle-barbell-readings.md) to \(Y_0\). Denote its maps by \((p,c)\), their total genus by \(g\), and its connected bipartite incidence graph by \(D\). Put \(J=|E(D)|-|V(D)|+1\). Then
\[
                      J+g\le b_0+2g_{X,0}.
\]
To see the genus correction, put \(a=Y_0 Z_0\), \(f=|\operatorname{Fix}(Y_0)|\) and write \(o\) for the number of map components. The rotations \(p,c\) have the same cycle counts as \(XZ_0\) and \(pc=a^3\). Since \(Y_0\) and \(Z_0\) are conjugate involutions, Euler's identity reads
\[
                    2o-2g=2-4g_{X,0}-f+c(a^3).
\]
Use \(r\) for the number of components preserved by \(Y_0\), \(k=(o+r)/2\) for the number of local map nodes and \(v\) for the number of dihedral nodes. There are \(e=(c(a^3)+f)/2\) incidence edges and \(J=e-k-v+1\). The binary triangle equations on \(k\) variables have rank at most \(v-f+r\): the \(f\) reflection-type equations pin the single invariant face orbit at their node and use only the \(r\) preserved map components. This computation uses the permutation identities alone. Substitution in Euler's identity gives the claimed inequality. For general \(Y\) it yields
\[
                          J+g\le b+2g_X+10s.
\]

## Encoding the defects

The tree reconstruction of the involutive chart still applies after specifying the handles of the local maps and the extra joins. A connected rooted orientable map of \(m\) edges and genus \(h\) has a code of size at most \(C^m(4h-1)!!\), with \((-1)!!=1\). Select a spanning tree and a disjoint dual spanning tree. Delete the dual tree edges to obtain a one-face map and contract the primal tree. There are \(4h\) remaining darts around the resulting vertex, paired in at most \((4h-1)!!\) ways. For the inverse, record the rooted plane primal tree and place these darts in order among its corners, at exponential cost in \(m\). The restored one-face map has a disk face. The omitted dual edges are noncrossing arcs in that disk, described by their ordered endpoint insertions and a noncrossing matching, also at exponential cost. Roots, the bipartition and the local involution registrations have exponential total cost as in the involutive construction. Multiplying the pairing counts over components costs at most \((4g-1)!!\).

Select a spanning tree of \(D\). At the local map nodes mark the \(J\) face ports left outside the tree, using a subset of the known list of ports. At each dihedral node mark which of its at most three ports are deferred. Give the remaining incidence data by the same rooted tree code, ordering the children at every local map node by its intrinsic port order. There are at most \(J!\) bijections between the deferred ports on the two shores. The cubic face interleavings can now be recorded in the completed graph just as for a tree. Their cost is exponential in the total number of darts. This proves a bound \(C^d(4g-1)!!\,J!\) at fixed defect counts, allowing an additional exponential factor to sum the counts.

For a planar reading with \(b=0\), one has \(g+J\le10s\). Finally mark the erased subset of sites, then give the old permutation there in at most \(s!\) ways. These factors give the asserted bound.

The [verifier](verify_near_involution_barbell.py) checks the rank and genus estimates for all 46,233 permutations in degrees one through eight, including nonplanar inputs and involutions of positive input genus. Exactly 804 of those inputs meet the planar zero-nullity hypothesis.
