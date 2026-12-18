# A fixed, nearly involutive product of three matchings

For every \(N,k\ge1\) fix two explicitly given permutations \(p,w\) on \(n=12kN\) letters. Every oriented \(N\)-tetrahedron sphere determines a recoverable passing triple of fixed-point-free involutions in the [three-matching mother](three-perfect-matchings-over-the-three-point-flag-action.md) satisfying
\[
     CT=p,\qquad UCT=w,\qquad
     p\text{ of type }(3k)^{4N},\qquad
     w\text{ of type }2^{6(k-1)N}3^{4N}.
\]
Thus only the fraction \(1/k\) of the letters lies outside transpositions of \(w\). The permutations themselves, including \(U=wp^{-1}\), can be kept in the same coordinates for all the inputs. The matching \(C\) carries the original face pairings. The sphere test uses all first returns of \(CT,CU,UCT\) in the stabilizer for \(C_2*C_2*C_2\).

## The three matchings

Start with twelve darts in each tetrahedron: a dart specifies a face and one of its three edges. Let \(p\) advance the edge using the induced boundary orientation of that face. Let \(U\) exchange the two faces of the tetrahedron incident to the designated edge, retaining that edge. Thus \((p,U)\) is the oriented tetrahedral map \(K_4\), dual to the tetrahedron boundary. The cycles of \(Up\) are its four triangles. Number all oriented parameter tetrahedra by the same reference orientation to fix these maps in advance.

Let \(C\) send each dart across the actual face gluing to its paired face and image edge. It reverses the rotations, so \(CpC=p^{-1}\). Since two distinct parameter facets are paired, both \(C\) and \(T=Cp\) are fixed-point-free involutions. The colour names then recover \(p=CT\), \(U\), the individual tetrahedra and their oriented face matchings. An affine map of a triangle is determined by its permutation of the three edges. This also handles two different facets of the same tetrahedron glued together.

For the group computation change generators to \(p,U,C\). Their defining relations are \(U^2=C^2=1\) and \(CpC=p^{-1}\). First fill the \(p\)- and \(Up\)-returns in the subgraph on \(p,U\). This is the ordinary map presentation: the \(p\)-cycles give vertex disks and the \(Up\)-cycles fill map faces. Each component is the filled \(K_4\) rotation and contracts for the fundamental group. One vertex of the resulting graph represents each tetrahedron. The relation \(CpC=p^{-1}\) identifies all three \(C\)-crossings along a named face with the same oriented edge of that graph, and \(C^2=1\) gives its reverse. There are no other relations at this stage. Each remaining \(CU\)-circuit now reads exactly the ordinary dual circuit about an original physical edge. Both traversal directions occur. Consequently the filled group is the dual presentation of the original triangulation, including its based access paths. The full action is transitive by connectivity of the original face pairing. These are statements for arbitrary oriented closed manifold inputs as well.

## Forcing most of the third rows to be transpositions

Replace each edge of each \(K_4\) by \(k\) parallel edges. At each old dart \(i\) put the slots \((i,j)\), \(0\le j<k\), consecutive in that order in its vertex rotation. The last slot advances to \((pi,0)\). Denote the resulting rotation by \(p'\) and put
\[
 U'(i,j)=(Ui,k-1-j),\qquad C'(i,j)=(Ci,k-1-j),\qquad T'=C'p'.
\]
The expanded vertex rotation still reverses under \(C'\). At \(j=k-1\) the product \(U'p'\) acts by the old \(Up\); at \(j<k-1\) it sends \((i,j)\) to \((Ui,k-2-j)\), an involution without fixed sites. This proves the claimed types. The filled maps on \(p',U'\) are spheres. The old triangles remain and the new parallel edges bound digons. Pairing the vertex disks by \(C'\) gives exactly the same graph on the tetrahedra and its face edges. Finally \(C'U'(i,j)=(CUi,j)\). Every old edge word occurs \(k\) times, with precisely its old orientation and face names. Thus the group is unchanged. For the inverse, the ordered packets at a vertex are just its groups of parallel edges to its three different neighbours. Collapsing them returns the old oriented \(K_4\) maps and all face pairings. The degree spectra satisfy \(c_j(C'U')=2k e_j\), where \(e_j\) is the original edge-degree multiplicity. [Native checks on three closed inputs](verify_nearly_involutive_three_matching_returns.py)

Every recovered input contributes a distinct matching-triple class. Forgetting the action costs at most twelve in the [three-matching sphere transfer](three-perfect-matchings-over-the-three-point-flag-action.md), which uses \(6kN\) tetrahedra. If the unrestricted logarithmic rate \(r_N=\log S_N/N\) is unbounded, choose a divergent subsequence and \(k_N\to\infty\) with \(k_N=o(r_N)\). On that subsequence the displayed fixed profiles still have unbounded logarithmic count per letter, while \(\lvert\operatorname{supp}(w^2)\rvert/n\to0\).

## The exact involution case

Write \(q=CU\), so that \(C\) inverts \(p,q\). Then \(w=Cqp\), \(w^2=q^{-1}p^{-1}qp\). If \(w^2=1\), imposing this power preserves the based return test. The ambient group is \(D=\mathbb Z^2\rtimes\langle C\rangle\) with \(p,q\) the two unit translations and \(C\) acting by negation. The four reflection classes are distinguished by translation offset modulo \(2\mathbb Z^2\): \(C,T,U\) account for three classes and \(w\) for the fourth. Stabilizers of eligible actions avoid the first three classes.

An eligible stabilizer contained in the translations is a lattice \(V\). Its filled group is trivial exactly when \(V\) is generated by its least positive multiples of the two coordinate vectors, hence when \(V=\alpha\mathbb Z\oplus\beta\mathbb Z\). The degree is \(2\alpha\beta\) and \(w\) has no fixed sites. Otherwise the stabilizer has translation lattice \(V\) and one coset of reflections. Avoidance of the first three classes forces \(V\subseteq2\mathbb Z^2\) and the offset of the reflections to have both coordinates odd. For every \(V=2\Lambda\) there is exactly one such subgroup up to conjugacy in \(D\), since a conjugation by translation changes the offset by twice that translation. Every reflection in it is a conjugate of \(w\) and is killed; their products generate \(V\). All these actions pass, have degree \(4[\mathbb Z^2:\Lambda]\), and \(w\) has exactly four fixed sites. Indeed its fixed cosets solve a soluble equation \(2x=b\bmod V\) with four solutions.

The exact number of passing triple classes at degree \(n\) with \(w^2=1\) is therefore
\[
       \mathbf1_{2\mid n}\,\tau(n/2)+\mathbf1_{4\mid n}\,\sigma_1(n/4).
\]
The first count uses ordered rectangular side lengths, the second Hermite normal forms for a two-dimensional lattice.

## A quantitative boundary for perturbations

Write \(h=\lvert\operatorname{supp}(w^2)\rvert\). There are at most \(n^{O(h+1)}\) transitive triple classes with this value, even before imposing normal generation. Indeed \(h\) counts sources where \(q p\) and \(p q\) disagree. A \(p\)-cycle free of such a source is mapped by \(q\) equivariantly onto a whole \(p\)-cycle. This gives a partial one-to-one transition on the \(p\)-cycles. Its components are closed chains, or chains from a missing image to a cycle with at least one discrepancy; single cycles with neither transition are allowed as one-term chains. There are at most \(h\) open chains. Each closed chain is a whole orbit of \(\langle p,q\rangle\). This normal subgroup of \(\langle C,T,U\rangle\) has index at most two, so there are at most two such chains in a transitive triple.

Name the chains in any order. Store the common cycle width and the number of cycles in each, and choose origins successively so the clean \(q\)-transports have zero shift. One closing shift per closed chain then suffices. On a terminal cycle with discrepancies cut the \(p\)-circle just after every discrepant source. The images under \(q\) of the resulting runs follow \(p\) consecutively. They lie in initial cycles of open chains. The source cuts and the initial target site of each of the \(h\) runs specify every remaining \(q\)-arrow. This costs \(O((h+1)\log(2n))\) bits. Two possible \(C\)'s for the same pair \(p,q\) differ by an element of its centralizer. Such an element is determined by one image on each of at most two orbits, costing at most \(n^2\). This establishes the estimate.

In particular the counts with \(h=O(n/\log(2n))\) are exponential. The parallel-edge construction gives the opposite implication for a vanishing defect proportion: if any superexponential sphere inventory exists, it occurs already among fixed products of the displayed form along a sequence with \(n/\log n\ll h\ll n\). The choice of packet size in that implication depends on the growth rate of the original inventory; it supplies no independent divergence of the rate.
