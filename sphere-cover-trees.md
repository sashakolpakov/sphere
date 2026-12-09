# Exact sphere counts in the two-tetrahedron branched-cover family

Use the marked two-tetrahedron base whose complement has group \(\mathbb Z*C_3=\langle x,z\mid z^3=1\rangle\), with meridian \(x\). A connected degree-\(d\) cover is a transitive pair of sheet permutations \((x,z)\) with \(z^3=1\). Extending over the marked loop edge as a branched cover gives a closed oriented triangulation on \(2d\) tetrahedra. A sheet root is one marked sheet, and relabelling must preserve it. These data retain the projection to the base. [Base, branched covering and fundamental group of the resulting manifold](two-tet-torsion.md)

Sphere lifts occur only for \(d=3m\), \(m\ge1\). There are exactly \(\binom{3m}{m}/(2m+1)\) sheet-rooted sphere lifts. If \(a_j\) counts \(j\)-cycles of \(x\), the count at a prescribed profile is \(3(2m)!/\prod_j a_j!\) when \(\sum_j a_j=2m+1\) and \(\sum_j ja_j=3m\), and zero otherwise. The profile determines the entire multiset of oriented vertex links. A \(j\)-cycle gives the unique degree-\(j\) cover of the twice-punctured base link, compactified by adjoining its punctures. That link has \(8j\) corner triangles.

Form the bipartite multigraph whose two colors are the cycles of \(x\) and \(z\), and whose edges are the sheets, with cyclic orders given by the permutations. Transitivity gives connectivity. If \(z\) has \(f\) fixed points and \(m\) three-cycles, the resulting manifold has fundamental group with \(f\) factors \(C_3\). Its free rank is the first Betti number of the bipartite graph, \(2m+1-c(x)\), as computed in the [base proof](two-tet-torsion.md). By the Poincaré theorem the lift is a sphere exactly when \(z\) has no fixed points and the graph is a tree.

For counting, use white vertices for \(z\), all of degree three, and black for \(x\). Rooting at a sheet distinguishes one edge, with endpoints distinguished by color. Set \(\Phi(u)=\sum_{j\ge1}v_j u^{j-1}\), where \(v_j\) marks black vertices of degree \(j\), and let \(w\) count white vertices. At a white vertex reached along an edge, its two other edges give an ordered pair of black branches. Each black vertex reached from a white vertex has \(j-1\) ordered white branches. Thus the white-branch series is \(H=w\Phi(H)^2\). At the white endpoint of the root the distinguished edge marks a first black branch, so the rooted series is \(A=w\Phi(H)^3=H\Phi(H)\).

Lagrange inversion gives
\[
 [w^m]A=\frac1m[u^{m-1}]
 (\Phi(u)+u\Phi'(u))\Phi(u)^{2m}
 =\frac{3}{2m+1}[u^{m-1}]\Phi(u)^{2m+1}.
\]
Multinomial expansion proves the profile formula. With all \(v_j=1\), the second expression gives the ternary Fuss–Catalan number. These trees also appear in counting minimal full-cycle factorizations. [Goulden–Jackson on trees and cacti](https://www-users.cse.umn.edu/~reiner/Classes/Math8680Fall2014Papers/GouldenJacksonOnCacti.pdf)

Forgetting the root and projection loses at most \(48d\) per unlabelled triangulation, since there are at most 48 images of one ordered tetrahedron in the base and at most \(d\) root sheets. For example, take \(a_1=m+2,\ a_2=m-1\), with other \(a_j=0\). The sheet-rooted count is \(3(2m)!/((m+2)!(m-1)!)\), of order \(4^m\) up to polynomial factors. This gives exponentially many \(6m\)-tetrahedron sphere triangulations with a fixed complete multiset of \(2m+1\) links, before any vertex-merging moves.

An independent check enumerated the \(x\) permutations against a fixed representative \(z\) of cycle type \(3^m\) for \(m=1,2,3\), checked connectivity and the required cycle count, and used Regina to verify the resulting spheres and vertex-link triangle counts. The sheet-rooted totals are \(1,3,12\). At \(m=3\) the two profiles have respectively 3 and 9 rooted lifts.
