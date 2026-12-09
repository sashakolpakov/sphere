I did not prove a saving. The strongest candidate I could make topologically complete is a **shared knotted exterior with a removable routing window**. It gives genuinely noncollapsible routing balls, but its measured cost still contains an uncontrolled registration term.

Start with the sphere \(S_t=X_t\cup V\) from [many-nonlocal-face-pairings.md](/Users/sasha/Research/tetrahedral-enumeration/many-nonlocal-face-pairings.md), where \(V=D^2\times S^1\). Its exterior costs \(O(t)\), and its meridional filling is \(S^3\): filling kills the common meridian \(a\), after which each relation
\[
ab_ja=b_jab_j
\]
kills \(b_j\). The resulting closed orientable manifold is simply connected.

Put \(n\) routing cores \(K_a=\{z_a\}\times S^1\) in \(V\). Reserve one additional core \(K_*\) in a separate, fixed triangulated neighbourhood. Choose a disk \(D_0\subset\operatorname{int}D^2\) containing all routing points but missing that neighbourhood, and an interval \(J\subset S^1\). Remove
\[
U=D_0\times J,\qquad B=S_t\setminus\operatorname{int}U.
\]
Here \(U\) is an embedded PL ball, so **\(B\) is a ball by PL Schoenflies**. Each \(K_a\setminus\operatorname{int}U\) is one proper arc in \(B\). All \(n\) arcs share the paid exterior \(X_t\); no exterior is copied per strand.

This supplies a concrete place to try the saving: independently register the two disk faces of the window with the incoming stations and the selected output endpoints. For the standard sparse fixture with an input disk and an output disk containing the \(k\) port patches, let \(w\in[k]^n\) be the assignment. Choose homeomorphisms of these disks, fixing their boundary coordinates, that send the two endpoints of strand \(a\) to the same \(z_a\). Such homeomorphisms exist. Their transported triangulations \(A_w,B_w\) each have \(O(n+k)\) triangles.

The difficulty is that they are **two different triangulations of the same disk with the marked points fixed**.

Put their edges in transverse position, and let \(I(w)\) count their interior intersections. Their common refinement has
\[
O(n+k+I(w))
\]
triangles. Using this refinement in the product part of \(V\), with collars back to the prescribed window meshes, gives a fully paid construction with
\[
\boxed{\quad T(B_w)\le C\bigl(t+n+k+I(w)\bigr).\quad}
\]
The constant is absolute. This includes the product region, the complementary annular region, the exterior attachment, and the boundary collars. The collars can be triangulated prism by prism with cost linear in the refinement. Thus neither the ball complement nor a boundary identification is being declared free.

The topology proof is unaffected by the two registrations: they change the boundary parametrization, while \(B\) remains the complement of the embedded ball \(U\). The resulting arcs have exactly the requested endpoint pairing. Their common knotting is permissible under the homotopy relaxation.

There is also a genuine noncollapsibility check, rather than merely inserting the word “knotted.” Keep the entire star of \(K_*\) fixed while refining the routing region. In the sphere obtained by coning \(\partial B_w\), the number \(f_{K_*}\) of triangles incident to its vertices remains bounded by an absolute constant \(C_*\). Replacing \(U\) by the cone does not change the knot exterior, so
\[
d\!\left(\pi_1(S^3\setminus K_*)\right)=t+1.
\]
The inequality proved in the supplied source gives
\[
\text{number of vertex-nonlocal gluings}\ge t+1-C_*.
\]
Choosing fixed \(t>C_*\) makes every such capped sphere non-2-LC. Consequently these routing balls cannot be collapsible. The protected knot and the routing arcs use the **same exterior**, although that fact alone produces no routing saving.

The precise failed step is now:
\[
\text{choose the two registrations so that }
I(w)\le \varepsilon(k)n+B(k),
\qquad \varepsilon(k)=o(\log k),
\]
uniformly over assignments and over arbitrarily large \(n\) for each fixed \(k\).

I have no proof of this estimate. Independently making each face mesh small does not make their common refinement small. Building the product from only one mesh leaves the other boundary registration unpaid; moving the mismatch into the window collar merely relocates that cost. Allowing enormous \(b(k)\) does not absorb an uncontrolled term growing with \(n\).

This is a specific failure of the **common-product-disk implementation** of shared knotting. It does not obstruct a nonproduct exterior that absorbs partial splices, a compatible branching spine, or arbitrary noncollapsible balls. The candidate passes the noncollapsibility filter and has a complete ball proof, but it has **no proved cost-saving mechanism**. Accordingly, it yields neither the requested superexponential lower bound nor a counterexample to its existence.

No files were modified.