# The depth cost cancels between supported splits and old-bank mergers

Suppose a disk fan on the front of a three-dimensional construction has a chain of distinct supporting vertices \(P=(p_0,\ldots,p_h)\), with \(p_0\) the front apex. A reserved rim slot \(x\) carries the actual triangular sheet \(x*P\). A reserved bank edge \(cd\) carries the tetrahedra \(cd*P\) on its designated side. These are incidence conditions; repeated occurrences of a physical edge in a link require their own bank specifications. A split at two slots costs exactly \(2h\) additional tetrahedra under the disk hypotheses below. A merger across an older bank with \(h\) private vertices on each side and \(k\ge1\) intervening link vertices has **net** change \(k-2h-1\). A split and a merger at this same height therefore change the final count by \(k-1\). The operations may touch arbitrarily large sectors of old tetrahedra. Unaffected prescribed boundary and register faces keep their face identifications.

## Supplying the initial slots

For an ordinary cyclic rim \(C\) with \(s\) slots, assign each slot a height \(h_x\in\{0,\ldots,h\}\), with at least three reaching \(h\). The two complete boundary fans \(p_0*C,p_h*C\) bound a three-ball of exactly
\[
                \sum_{x\in C}h_x+2\bigl(s-\#\{x:h_x=h\}\bigr)
\]
tetrahedra. At every slot the consecutive pole triangles \(xp_{j-1}p_j\) exist precisely for \(1\le j\le h_x\). In particular a depth-\(h\) supply at \(A\) designated slots and zero at the others costs \(hA+2(s-A)\).

In a convex parameter polygon let \(C_j\) be the cyclic polygon on the slots of height at least \(j\), including the full \(C_0=C\). Use \(p_{j-1}p_j*C_j\) at each level \(j=1,\ldots,h\). In every polygon cut off between \(C_j\) and \(C_{j+1}\), use a triangulation coned from both \(p_j\) and the rear pole \(p_h\), for \(0\le j<h\). These pieces form a ball. One can start with the full tower on \(C_h\) and enlarge the nested rims from the deepest level toward the front. Across an edge \(ab\) of \(C_{j+1}\) expanded to a path in \(C_j\), the front \(p_0,\ldots,p_j\) layers over \(ab\) are replaced by those layers over the path. The gap polygon has one cone from \(p_j\) and one from \(p_h\). This replaces a parameter ball by one with the same end side sheets and the two expanded rim fans; the gap is attached only along its own rim edge. Equivalently in each gap the variable upper strip and its two gap cones form a ball by successive joins along disks. This includes \(j=0\), when only the two cones are needed. There is one core tetrahedron per occupied slot per level, and two gap tetrahedra per removed slot. Heights can consequently be reassigned within a fresh ball with the two prescribed boundary fans fixed, at the difference of these exact counts.

There is also an interval version. For an interval of \(s\) fine edges with its two end sheets fixed through all \(h\) levels, the count is \(h+\sum_{\rm interior}h_x+2\#\{x\ {\rm interior}:h_x<h\}\). For example a newly accessed fine slot can be exposed only to depth \(l<h\) at net cost \(l\), although both end sheets extend to full depth \(h\). This repricing applies to a homogeneous, unmarked ball with the specified boundary. A collection of sectors from older mergers may still carry additional identifications at its rear.

## A direct split that supports the new chord

Let \(a,b\) be two distinct rim slots of full required height. The two slot sheets at \(a,b\) form the disk \(P*\{a,b\}\) meeting the current front along \(a p_0 b\). Use a regular parameter star in which this is a slit from the front, with its other two boundary edges at \(p_h\) held together. At each interior pole to be split its link sees the simple cycle with corners \(a,p_{j-1},b,p_{j+1}\). At the front the cut path in the link is \(a,p_1,b\). These data suffice locally when their disk and neighbourhood are embedded, their side choices agree along the actual pole edges, and all fixed exterior faces are outside the slit. They hold in the initial ball just described. Slitting duplicates \(p_0,\ldots,p_{h-1}\) on the two sides. Call the resulting chains \(L_0,\ldots,L_{h-1}\) and \(R_0,\ldots,R_{h-1}\); they still end at the same \(p_h\). Reassign the incidences in each old pole star on its respective side.

Fill the opening directly by
\[
            [a,b]*(L_0,\ldots,L_{h-1},p_h,R_{h-1},\ldots,R_0),
\]
where the parenthesized factor is an edge path. This join is a ball. Its boundary is precisely the two copies of the slit disk and the two new front triangles \(abL_0,abR_0\). The exterior is fixed. Each resulting face has a full supporting bank at its new chord \(ab\). A slot \(x\) away from the slit keeps its old support prefix on its own side: at each reached pole its incident sheet lies on one side of the link cut, and consecutive triangles of \(x*P\) determine the same side along their shared pole edge. The added join has \(2h\) tetrahedra. At height one this direct fill uses two tetrahedra; the [split followed by a boundary flip](splitting-a-meridian-fan-along-two-link-edges.md) uses three.

## Merging across a different old bank

Require the two physical bank charts and legal embedded folds of the [distinct-pole merger](merging-two-front-fans-with-distinct-backing-poles.md) at the successive rungs. The old link of \(cd\) in order is
\[
       L_0,\ldots,L_{h-1},x_1,\ldots,x_k,R_{h-1},\ldots,R_0 .
\]
The two front apices are boundary vertices, and the private poles \(L_j,R_j\) for \(j>0\) are interior. Use distinct corners and the specified physical angular sectors. Attach the boundary flip, then fill the same bipyramid as the two cones from \(c,d\) on a triangulated polygon. For \(0\le j<h-1\) use the two triangles of the quadrilateral with ordered corners \(L_j,R_j,R_{j+1},L_{j+1}\), with diagonal \(R_jL_{j+1}\). At the deepest pair use \(L_{h-1}R_{h-1}x_1\) and fill the rest by the fan from \(x_1\).

Collapse the rungs \(L_jR_j\) from deepest to front. Each interior rung has four tetrahedra when reached: two cones from \(c,d\) over each of its two remaining incident polygon triangles. Its collapse pairs the two copies of the next deeper direction. The final front rung has two tetrahedra and link an interval, giving the inverse of a front vertex split. This identifies the corresponding **physical pole edges** of the left and right chains, granting \(h-1\) common support levels in the resulting front. An older parallel edge is a separate physical edge, as in the distinct-pole lemma. Legal folds on the true face table are essential. For a forest of erasures, disjoint angular charts and true poles belonging to different remaining components allow the same inductions as there.

There were \(2h+k-1\) tetrahedra on the original bank. The polygon fill, including the front flip in its boundary, has \(2(2h+k-2)\). The collapses remove \(4(h-1)+2\). Subtracting the original count gives \(k-2h-1\). This cancellation concerns the eventual stock of tetrahedra. It does not require a bound on the time to find all old incidences.

The [folded-rear seam construction](folded-rear-directions-on-a-restored-meridian-seam.md) also permits a shared deepest pole appearing in two different angular positions. It uses the parameter edge link for the shell refill and checks the actual rungs separately before collapse. Its solid-torus fixture uses a direct split and then a different restored bank. This extends the distinct-corner case above.

## Application to the sphere count

In a batch at fixed height with \(s\) such splits and \(e\) erasures the net change is
\[
             2h(s-e)+\sum_{\rm erased}(k-1).
\]
Thus a history with many local changes need not pay \(h\) tetrahedra per change. For the [rare-switch stock](linear-overlay-edits-for-rare-switch-rank-windows.md), the number of switches and fragment edits is \(O(m)\) while the log count is \(\Omega(m\log\log m)\). [Opening twins before the wall](opening-rare-switch-twins-before-the-rank-wall.md) leaves at most two cross-child red bridges. The geometric estimates still needed include the initial and surviving support material, any intervening bank length \(k\), and any additional surgery not represented by these split/merge pairs. In particular assigning \(\Theta(\log m)\) support levels to every initially reserved slot and counting the full initial tower already exceeds the sought \(o(m\log\log m)\) total. A tall tower becomes useful only where supply and retirement of slots, or a final relative replacement, pays for this material.

The [native verifier](verify_sparse_fan_towers.py) rebuilds balls with nonuniform slot heights and identical prescribed front and rear fans. It computes the components of actual cut pole links, makes repeated splits on their two sides and verifies the resulting balls and reserved pole sheets. It folds older seam ladders of heights up to 16, tests every contraction in Regina, compares the inherited edge identities on the two sides, and verifies the exact net tetrahedron count.
