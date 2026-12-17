# An exponential bound for involutive full-cycle barbell readings

Fix the six-edge barbell. In degree \(d\) there are at most \(C^d\) sphere-producing actions with a full clock \(X\) and **any involution** \(Y\), allowing arbitrary fixed sheets and arbitrary image groups. More generally the count of planar readings with native binary first Betti number at most \(B\) is bounded by \(C^d d^{O(B)}\). This includes the finite fillings of order \(q=o(\log d)\) in the universal-cover approach, since their binary rank is at most \(\log_2 q\). [Barbell presentation and transfer](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) · [Finite-cover counting criterion](counting-finite-fillings-via-sphere-covers-of-the-barbell.md)

## A second map determined by the involution

Compose permutations rightmost first. Write \(T=X^{-1}Y,\ Z=T^{-1}YT,\ a=YZ,\ b=XZ,\ c=Zb^{-1}Z,\ p=aba^{-1}\). Both \(Y,Z\) are involutions with the same number \(f\) of fixed sites. The identity \(Y Z Y=X Y X^{-1}\) gives \(a^2=b a^{-1}c\), hence
\[
        p c=a^3,\qquad Y c Y=p^{-1},\qquad Y a Y=a^{-1},
        \qquad T=c a^{-1}.
\]
The oriented bipartite map with rotations \(p,c\) has faces given by the cycles of \(a^3\). The involution \(Y\) permutes its connected components. Let \(o\) be their number, \(g\) their total genus, and \(r\) the number preserved by \(Y\). Define
\[
 k=o(c,Y),\qquad v=o(a,Y),\qquad e=o(a^3,Y)
\]
where \(o(\cdot)\) counts joint orbits. Make a bipartite graph with the first two sets of orbits as vertices, and one edge per orbit in the third set, joining the two containing orbits. This makes sense because \(p=Yc^{-1}Y\) and \(a^3=pc\). The graph is connected since \(\langle c,Y,a\rangle\) contains \(Z=Ya,\ b=a^{-1}pa,\ X=bZ\). Let \(J=e-k-v+1\) be its cycle rank.

For the full-clock planar page \(c_0(b)=1+(d-f)/2\), writing \(c_0\) for the number of cycles of one permutation. Map Euler characteristic gives
\[
 2o-2g=2c_0(b)+c_0(a^3)-d=2-f+c_0(a^3).
\]
We have \(2k=o+r\). Whenever an involution \(Y\) inverts a permutation \(w\), exactly \((\mathrm{fix}(Y)+\mathrm{fix}(wY))/2\) of the \(w\)-cycles are \(Y\)-invariant. On an invariant cycle \(Y\) and \(wY\) are consecutive reflections with a total of two fixed sites. Exchanged cycles contribute none. Both \(aY\) and \(a^3Y\) are conjugate to \(Z\), so precisely \(f\) cycles of \(a\) and precisely \(f\) cycles of \(a^3\) are invariant. In particular \(2e=c_0(a^3)+f\). Thus
\[
                       k-v=J+g+r-f.
\]

## Paying for every fixed sheet

Assign one binary variable to each of the \(k\) component orbits. The resulting function \(h\) on sheets is invariant under \(Y,c,a^3\). Impose the triangle rows
\[
                    h_j+h_{a j}+h_{a^2j}=0.
\]
Then \(h\) is a native character. Indeed \(Z=Ya,\ T=ca^{-1}\), so \(h_{Zi}=h_i+h_{Ti}\) is precisely the triangle row at \(a^{-1}i\). One row suffices on each orbit under \(a,Y\), because rotation and reflection permute its three summands modulo \(a^3\).

The \(f\) invariant \(a\)-cycles have a stronger property. If the length is prime to three, all three terms belong to the same invariant face. If the length is divisible by three, the reflection fixes one of its three \(a^3\)-cycles and interchanges the other two. Their two values cancel. In either case this row only pins the value of the component containing an invariant face, itself invariant under \(Y\). All \(f\) rows together therefore have rank at most \(r\). The remaining \(v-f\) rows have rank at most \(v-f\). This proves
\[
               \dim H^1(G_{\mathrm{native}};\mathbf F_2)
                    \ \ge\ k-(v-f+r)=J+g .
\]

## Counting the remaining choices

For a sphere, every component map is planar and the incidence graph is a tree. At each of its \(k\) component nodes, encode the rooted connected map or pair of maps making up that node. Rooted planar maps of all sizes with total \(d\) edges, including an ordered composition of their sizes and their bipartite colours, have exponential inventory. A map exchanged with a mate can be reconstructed as its reversed copy with colours swapped. For a preserved component the image of one distinguished dart determines \(Y\) throughout, since the map rotations act transitively and \(Y\) interchanges their inverses. The product of the component sizes bounds all such choices exponentially. This also determines the intrinsically named ports at the node, namely its orbits of faces under \(Y\). [Rooted planar map enumeration](https://doi.org/10.4153/CJM-1963-029-x)

Root the incidence tree at a component. At each other component mark its parent port, and take the children in the intrinsic order of the remaining ports, for instance by a fixed traversal of the rooted map. An assembly node, one of the \(v\) nodes, has at most three ports. In fact it contains at most two \(a\)-cycles, either one reflected cycle or a pair exchanged by \(Y\). Each splits into at most three cycles under cubing, with corresponding faces exchanged on the paired cycles. These facts allow the tree and the assignments to its ports to be encoded at exponential cost, including at high-valence component nodes.

At each assembly node recover \(a\) as a cube root of the known face permutation on at most six face cycles. A root commutes with its cube. Its permutation on those at most six cycles and the image of one point in each cycle determine it, so there are at most \(6!m^6\) choices on \(m\) sites. The assembly node sizes sum to \(d\), giving exponential total cost. Finally \(Z=Ya,\ b=a^{-1}pa,\ X=bZ\) recover the original action. Naming an origin for the full clock costs at most \(d\).

If \(J+g\le B\), use a spanning tree for the incidence graph, mark unused local ports and record the other \(J\) edge attachments at cost \(d^{O(J)}2^{O(d)}\). A surface map of total genus \(g\) on \(d\) edges costs \(2^{O(d)}d^{O(g)}\): delete a dual spanning tree to obtain a connected one-face map, then record a primal spanning tree with the \(2g_i\) remaining edges on each component of genus \(g_i\). Rooted plane trees, the incidences of the deleted dual-tree edges, and their noncrossing reconnections inside the merged face cost exponentially. Endpoint choices and the pairing of the \(2g_i\) exceptional edges cost \(d^{O(g_i)}\). This proves the stated counting bound.

## Several cycles of the first permutation

For a transitive target action with arbitrary \(X\), put \(s=c_0(X)\), and let \(l=o(X,Z)\) be the number of components of the restricted page. Suppose all these pages are planar. The same construction gives
\[
                        J+g\le \beta_1+s-l .
\]
Here \(\beta_1\) is the native binary first Betti number after the usual connectors. Indeed page Euler gives \(c_0(b)=(d-f)/2+2l-s\), so the space of the constructed functions has dimension at least \(J+g+2l-s-1\). The incidence graph remains connected by target transitivity. Give zero to all \(x\)-steps and \(h_i\) to the \(y\)-steps. The triangle rows give zero on every lifted \(z\)-step, so the cochain kills every lifted based loop in the restricted subgroup. A coboundary among these functions comes from a potential constant on the joint \(X,Z\)-orbits, and these coboundaries have dimension at most \(l-1\). Subtracting proves the inequality. The covering projection is counted up to simultaneous relabelling by the same inverse. [Stabilizer quotient for disconnected pages](pulling-a-normally-generating-plane-edge-map-back-to-schreier-actions.md)

The [independent checker](verify_involutive_barbell_component_bound.py) compares the triangle pins with the rank obtained by transporting fundamental cycles in the actual Schreier graph. The [near-involution estimate](an-exponential-bound-near-involutive-full-cycle-barbell-readings.md) allows \(O(d/\log d)\) sites on longer cycles. The [index-two construction](an-index-two-involutive-model-for-every-six-edge-barbell.md) induces every barbell action to an involutive one and exhibits actual spheres with unbounded \(s-l\) and \(g\).
