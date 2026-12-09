I did not obtain a repeatable matching construction. I did obtain an explicit bounded-cost version of the proposed **shortcut off the cap axis**. Its failure to produce a remote incidence is concrete: the new private port has only local neighbours, and replacing it by the existing donor port destroys the embedded cut sphere.

All work was read-only.

The construction uses the actual paired fan banks in [the lifted-hexagon construction](/Users/sasha/Research/tetrahedral-enumeration/two-address-octahedral-mutation.md), not independent copies of the branch vertices.

**A six-tetrahedron cap shortcut.** Let \(x,t,y\) be consecutive vertices of the shared branch arc, with \(t\) a real target and \(x,y\) spacers. Suppose \(t\) is internal to the paired cap fans, away from their slit. Their two physical radial edges \(bt\) are distinct, although their endpoints agree.

Subdivide these radial edges at distinct vertices \(z_+,z_-\). The four cap triangles nearest \(t\) now form the embedded disk
\[
Q=\{xz_+t,\;z_+yt,\;yz_-t,\;z_-xt\}.
\]
Its boundary is \(x,z_+,y,z_-,x\). Unlike the untruncated fan patch, this disk does not contain the twice-occurring fan apex \(b\). The original reflection exchanges \(z_+,z_-\) and fixes \(x,t,y\).

Write the two balls bounded by the current sphere as \(B,C\). Modify their boundary identification as follows.

1. Insert a two-tetrahedron pillow on
   \[
   D=xz_-t\;\cup\;yz_-t.
   \]
   More explicitly, attach one tetrahedron \(xy z_-t\) to each cut ball along its two faces in \(D\). Glue the two new tetrahedra along their other faces \(xyt\) and \(xyz_-\). Each attachment is along a boundary disk, so both enlarged sides remain balls.

2. Stellarly subdivide the common face \(xyz_-\) at a new vertex \(h\). On **each** side, its added tetrahedron becomes
   \[
   hxyt,\qquad hyz_-t,\qquad hz_-xt.
   \]

The new seam patch is exactly
\[
Q'=\{xz_+t,\;z_+yt,\;yxt,\;
       xz_-h,\;z_-yh,\;yxh\}.
\]
It admits the simplicial reflection
\[
x\mapsto x,\quad y\mapsto y,\quad
z_+\leftrightarrow z_-,\quad t\leftrightarrow h.
\]
On \(\partial Q'\), this agrees with the original bank exchange. Consequently it extends by the original reflection on the rest of the cap sphere.

The fixed axis now uses the new edge \(xy\), bypassing \(t\). Nevertheless, the **same true vertex \(t\)** remains on the embedded sphere and is exchanged with \(h\). Thus the local fixed-axis conflict really can be removed.

This adds six tetrahedra in total, including both complementary sides. I checked the displayed face incidences directly; each added three-tetrahedron piece has the prescribed old attaching disk and new boundary disk.

**Cost and preservation limits.** In the untouched branched initializer, each physical radial edge \(bt\) off the branch curve has degree four. Subdividing both required lifts costs eight tetrahedra, giving fourteen for a standalone prepared patch.

For a bank of separated real targets, subdividing all \(L\) radial lifts costs \(4L\) tetrahedra per target. Separation by spacers ensures that these subdivisions do not interfere within a fan triangle. Thus this radial preparation remains \(O(q)\) for \(L=5\); it requires no unspecified setup.

These bounds apply to the initializer and the displayed local modification. They do **not** establish bounded radial degrees or available cap spheres after arbitrary earlier mutations.

Under the new reflection, every old record lying in the untouched complementary ball retains both true endpoints, including records incident with \(t\). Conversely, a record inside the moving ball incident with \(t\) acquires endpoint \(h\). The construction therefore still requires actual sheet-local separation of old records; it does not make that requirement disappear.

**Where the attempted matching scheme fails.** Before regluing, the new vertex has exactly
\[
N(h)=\{x,y,z_-,t\}.
\]
For a remote source \(m\), there is no edge \(mh\). Exchanging \(h,t\) therefore cannot write \(mt\). The added edge \(ht\) merely exchanges its own endpoints.

This is precisely where the local shortcut fails to connect with the lifted-hexagon write. That write needs an already existing donor edge, such as \(mH_\ell\), with the boundary map sending \(H_\ell\) to the selected shared target. The shortcut supplies a **fresh** \(h\), not that donor \(H_\ell\).

Two direct substitutions fail:

- Setting \(h=H_\ell\) while retaining the old section occurrence of \(H_\ell\) identifies two distinct points of the proposed sphere. The displayed embedded-sphere and two-ball decomposition no longer applies.
- Keeping the section map \(H_\ell\mapsto t\) while using this cap map \(h\mapsto t\) makes the boundary map noninjective.

Transporting the donor to the new port would require additional geometry across the intervening material. Neither the six-tetrahedron patch nor the retained long fan supplies those faces or their identifications. Retiring a target after one use does not repair this failure: it occurs before its first remote incidence is written.

The many-target cap does respect the connectivity diagnostic: its other shared targets remain on the cut boundary, rather than being assigned inconsistently to opposite sides. But that successful separation does not supply the missing donor adjacency.

Accordingly, the rigorous progress is a bounded-cost local shortcut with explicit complementary balls and endpoint bookkeeping. There is still no construction here realizing arbitrary \(\sigma,\tau\), no priced reset supporting subsequent choices, and no terminal matching graph to recover. The obstruction in this attempted extension is the missing remote donor incidence at the newly exposed port—not the length of the cap or the local fixed-axis symmetry.