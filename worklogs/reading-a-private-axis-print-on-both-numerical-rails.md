# Reading a private-axis print on both numerical rails

The [first transverse print](a-printed-numerical-pair-survives-a-crossing-radial-slit.md) divides the shared numerical edge \(kt\). A different print can leave both \(kt\) and \(ku\) available. Its final edge identifies one original numerical receipt and the receipt of a return site. A substitute polygon vertex locates that return site on the original numerical circle.

## The print and the return disk

Start at the common material \(R\) produced by the large-bank sewing. Each of the two old receipt tetrahedra \(ktah\) has an adjacent tetrahedron \(ktaR\) across its own \(kta\) face. The two \(kaR\) triangles use different true \(ka\) edges and the same true \(Ra\). Insert a two-tetrahedron pillow on these two triangles along \(Ra\). Its transverse edge is a loop at \(k\). Its two ends are distinguished by the old true \(ka\) edges. The two \(kt\) receipts keep their numerical rail.

The two new copies of either chosen \(kaR\) face have the same true \(ka\) and \(kR\) sides and distinct \(Ra\) sides. They form a two-triangle disk whose boundary is the two-edge polygon at \(R,a\); \(k\) is an interior vertex. At the crossing site the virtual cap triangles \(mRa\) and \(vRa\) lie on opposite \(Ra\) copies. Insert this disk between them, using the copy corresponding to the numerical receipt to be displaced. Free \(k\) for its interior role by replacing the two numerical triangles \(tks,kus\) with \(tps,pus\). Here \(p\) is a substitute polygon vertex: the common \(ps\) and the external \(ts,us\) must be the same true edges at the joins. In the fixtures all the named vertices are distinct, and the two parallel \(Ra\) sides are genuinely different edges of the resulting fourteen-face disk.

In a fresh three-site donor subdivide the tetrahedron \(vmaR\) at a private vertex. Insert its pillow on the two \(Ra\) faces opposite this vertex and \(k\). The donor now has the same fourteen-face disk with an interior \(k\) and an exposed \(p\). Sew the two cut balls. In the bank convention of the replay, the old \(k\) divides into \(K\) and \(K'\): the old receipts all use \(K\), while the new receipt uses \(K'\). The former loop is a true \(KK'\) edge. Clear the duplicate directions at \(v\) and apply the local cone repair. The tetrahedron certifying the edge survives outside the repair.

## The numerical reading

In the eight-site history, write 6 and 4, merge the two receipt tails at site 2, then use site 3 for the private-axis return described above. The resulting closed sphere has 343 tetrahedra. A triangle on the true \(KK'\) edge has third vertex \(a\). Its true \(Ka,K'a\) sides are exactly the sides of the site-2 and site-3 receipt tetrahedra. The circumferential order at \(Kt\) includes the original receipt and those at sites 6, 4 and 2. The separate \(K't\) contains the site-3 receipt. Both circumferences pass through the same material \(p\) selected at the return. Thus a designated numerical guard \(p\) can locate the return address even though that receipt is absent from the main \(Kt\) edge. There is a single main \(Kt\) and a single main \(Ku\). All four remaining sites admit the ordinary ten-face disk.

The [native replay](verify_private_axis_radial_print.py) identifies the archival triangle by its true transverse edge, compares its two true sides with the entire receipt inventory, verifies the shared \(p\) on both actual rails, and checks the remaining gates individually. The input tags identify the intended receipt tetrahedra and the printed edge for this certificate.

Wider separation changes the available sites. With 21 sites, write 20 and 14, combine the tails at 3 and use 13 for the return. The 473-tetrahedron sphere retains both main rails. The edge now reads slots 3 and 13; the chosen return is next to the displaced slot 14. Every remaining site strictly between 3 and 13 fails the ordinary ten-face test; all other remaining sites pass. Run the same verifier with `--wide` for this case. Thus the two numerical rails and the printed association survive wide separation, while restoring the intervening working disks requires a further construction.

## Keeping both original addresses

The host and donor pillows carry complementary information. Write \(R_H\) for the tip corner of the host pillow after the return and \(R_D\) for the corresponding donor corner. The host transverse edge with its triangle to \(a\) reads the target and the return receipt. In the donor pillow the transverse edge joins \(K\) to the private vertex inserted in the donor tetrahedron. In the fixture below its triangle to \(a\) reads the source receipt on the main numerical edge. One actual \(R_H R_D\) edge connects these two records.

Take 21 numerical sites. After the initial write at 20, write the source at 14, combine its tail with the target at 3 and use the adjacent site 4 for the return. Omit the terminal \(abh\) triangle from the host and donor return disks. The numerical \(Kt\) circle suffices for this reading. After preparing the private host pillow and before sewing to the donor, take the two \(abR\) faces on a common true \(ab\) edge. A second zero-to-two move there produces a loop at \(R\). Both resulting thirteen-face return disks are embedded. The old true \(ab\) may split. These disks only require its occurrence in \(mab\).

After cross-sewing and repairing the \(v\)-star, the ends of that loop are precisely \(R_H,R_D\), which are distinct. The donor transverse edge reads receipt 2 at site 14. The host transverse edge reads receipts 3 and 4, of which only receipt 3, at site 3, is on the original numerical circle. Thus the two **original** addresses of the pair can be recovered from the marked tetrahedra and their incidences. This uses three types of marked tetrahedron and a bounded number of choices of corners per tetrahedron.

The [native replay of both original addresses](verify_reading_both_original_radial_slots.py) reconstructs each return disk as a triangulated surface, checks its injective material vertex map, reads the marked edges against the entire receipt inventory and recognises the final sphere. The result has 475 tetrahedra. All 17 unused original sites, including the nine strictly between 4 and 14, have ordinary nine-face disks. This is a one-pair result. Iteration requires compatible \(abR\) faces and usable \(mab\) triangles at subsequent choices, together with survival of the earlier records.

### How many pair records have to survive

Fix two ordered banks of \(d\) original slots. Suppose at least \(d!\,e^{-O(d)}\) bijections admit a construction of size at most \(Cd\), and a marking from a fixed finite palette recovers at least \(q=q(d)\) correct source–target pairs for each such construction. The recovered pairs may depend on the bijection. For one marked output any \(q\) of its recovered pairs leave at most \((d-q)!\) possible completions. A triangulation with at most \(Cd\) tetrahedra has at most \(e^{O_C(d)}\) such markings, including a bounded number of rooted flags. Consequently, for some \(n\le Cd\), the unrestricted count satisfies

\[
\log S_n\ \ge\ \log\frac{d!}{(d-q)!}-O_C(d).
\]

The factor from choosing \(n\) is absorbed in the error. In particular \(q=\lceil d\log^*d/\log d\rceil\) would suffice. For large \(d\), \(q\le d/2\) and the logarithm on the right is at least \(q\log(d/2)\). The original numerical addresses matter in this criterion: a target paired only to its own prescribed neighbour imposes no constraint on the source bijection. Obtaining the stated population of histories with \(q\) surviving original pairs is the unproved part.
