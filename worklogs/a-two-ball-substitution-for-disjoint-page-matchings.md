# A two-ball substitution for disjoint page matchings

An ordered pair of unused pages admits a fixed sixteen-tetrahedron operation in a triangulated three-sphere. It joins the two selected vertices by a genuine edge. The operation can be repeated for every pair of a matching. Its two output balls explain exactly what information the unmarked sphere retains.

## The pages

Take two copies of the tetrahedron `(q,X,S,Z_i)` for every index $i$ modulo $n$. Glue the copies across their three faces containing $Z_i$, by matching corner names. Glue the remaining face of the second copy to the remaining face of the first copy of the next index. The two tetrahedra at one index form the cone from $Z_i$ on a two-triangle sphere. With one index the whole triangulation is the double of a tetrahedron. Each further index inserts one of these balls along an embedded $qXS$ triangle, preserving the sphere.

For $i=0,\ldots,n-2$, perform a $0\to2$ move on the common $qX$ edge at the two occurrences of $S$ immediately before and after $Z_i$. This isolates its page. Write $K_i$ for the two original tetrahedra together with the new tetrahedron on the $Z_i$ side. The other new tetrahedron belongs to the exterior. The two exterior attaching triangles of $K_i$ are $qSS$ and $XSS$. Their common equator is the loop $SS$. Each triangle is a cone on that equator. After isolation there are $4n-2$ tetrahedra.

## The relative substitution

Choose distinct isolated pages $a,b$. Slit the two true $qXZ$ faces at $Z_a,Z_b$ and insert two $qXZ_aZ_b$ tetrahedra. The new edge has endpoints $Z_a,Z_b$. The links of $q,X$ are both tori. Compress the first along the one-edge circuit from the $qSS$ face of page $a$. Compress the second along the two-edge circuit supported by a $qXS$ face from each chosen page. Finally fold the two $qXS$ faces of the inner tetrahedron of $K_a$ through $q$. The complete corner orders, which specify the sides at repeated vertex names, are in [the verifier](verify_relative_two_page_matching.py).

**Relative table.** Cut the result from the exterior at the same four attaching face flags as before. The resulting complex consists of two three-balls. At each page the identity on the two exterior triangles identifies its old and new boundary spheres, including the orientations of the loop-edge occurrences.

| Exterior attachment | Old tetrahedra in the new ball | New tetrahedra, in creation order starting at 0 | Size |
|---|---|---|---:|
| Donor $a$ | The inner tetrahedron of $K_a$ | 2, 3, 12, 13, 14, 15 | 7 |
| Recipient $b$ | The two original donor tetrahedra and all three tetrahedra of $K_b$ | 0, 1, 4, 5, 6, 7, 8, 9, 10, 11 | 15 |

This is a finite table on six original tetrahedra and sixteen added tetrahedra. The verifier retains exactly their internal face gluings, recognizes the two resulting balls, checks their cell lists, and compares the boundary vertex and oriented-edge identifications using the exterior corner flags. Every ordered pair of unused pages supplies the same local corner table. Alternatively the construction can be performed by installing the two verified balls directly. The boundary identifications extend over the balls, so each installation preserves the ambient PL type, including when different attaching faces elsewhere use the same true edge.

It follows that any matching of $r$ disjoint ordered pairs gives a three-sphere with $4n-2+16r$ tetrahedra. The old $Z$ vertices in each pair are the two distinct endpoints of its new edge. Later substitutions take place in other pages and leave these edges intact.

## Recovering the inputs

Both endpoint vertices and the printed edge lie in the fifteen-tetrahedron recipient ball. The seven-tetrahedron donor ball has identical marked boundary and internal gluing table for every recipient. Likewise the marked recipient ball is independent of which donor supplied the first endpoint. Consequently, for fixed disjoint sets of donor and recipient pages, every bijection between them gives the **same unmarked triangulation** in this undecorated book. The proof identifies the exterior by the identity and uses the same local ball isomorphism at each corresponding boundary. The verifier also compares the canonical signatures for two different assignments on eight pages.

A marking intended to recover a matching must distinguish the donor of the endpoint inside the recipient ball using data that survive the substitution. The relative table locates the two halves of the final fold in different balls.
