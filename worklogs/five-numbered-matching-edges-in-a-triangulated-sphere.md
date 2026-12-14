# Five numbered matching edges in a triangulated sphere

A marked 122-tetrahedron sphere has ten distinct vertices on a marked simple
cycle and contains the five true edges
\[
       (0,7),\ (1,5),\ (2,9),\ (3,6),\ (4,8)
\]
in that cyclic numbering. Each successive write preserves all ten original
cycle edges and every earlier matching edge. The intermediate closed outputs
are spheres. A root, direction and fixed colours for the cycle and matching
edges recover the numbered pairs.

## A book with an independent numerical cycle

Form a cyclic book on \(n\ge 3\) pages. Page \(i\) consists of two
tetrahedra \(q,x,S,Z_i\) glued across their three facets containing \(Z_i\).
Attach successive pages at their remaining \(qxS\) facets. A page is a ball
bounded by the double of the triangle \(qxS\). Inserting another such ball
into a slit face preserves the initial sphere.

Bisect the common \(qS\) at \(R\). The lower tetrahedra are
\(qxRZ_i\) and the upper ones are \(SxRZ_i\). Each upper separator
\(SxR\) has \(Z_i,Z_{i+1}\) on opposite sides. The \(n\) native 2–3
moves on these separators have pairwise disjoint tetrahedron supports and
print the complete numerical cycle. The lower \(qx\) edge still sees every
site. Isolate \(n-1\) sites by their two adjacent \(R\) sectors using native
0–2 moves. This leaves a sphere on \(7n-2\) tetrahedra.

For the five-write chart start at \(n=10\). Insert a mixed pillow at the two
named station faces on different true \(qx\) edges. The two resulting
exceptional vertex links are tori. Fill the \(q\) link on its designated
one-sector curve and the \(x\) link on the curve in the table.
The resulting sizes and second cap lengths are

| Written edge | Second cap length | Tetrahedra after filling |
| --- | ---: | ---: |
| (0,7) | 3 | 78 |
| (1,5) | 3 | 88 |
| (2,9) | 2 | 96 |
| (3,6) | 4 | 108 |
| (4,8) | 5 | 122 |

## A first write with arbitrarily many additional working sites

After writing \((0,7)\), undo the isolation pillows at sites 4 and 3 and
reverse the degree-three upper flip between them. Both operations are
ordinary topology-preserving moves. The replay checks that exactly two
true faces now have these sites as opposite vertices. They are \(qxR\)
and \(SxR\), share just their true \(xR\) edge, and have four different
vertices in their union. Thus their union is an embedded disk. Each of its
two sides has a single opposite site, either 3 or 4.

Slit this disk and insert \(s\) pages. Each page is the cone from a new
distinct site on the double of the two-triangle disk. Its four tetrahedra
form a ball. Glue consecutive marked hemispheres. Flip the upper separator
at each of the \(s+1\) transitions, and isolate all \(s+2\) sites of this
interval again. Along the true lower \(qx\) the two sectors next to each
new site still have the common entry \(R\), exactly as in the original
construction. In the order along the interval, an isolation uses its
two incident lower faces and leaves the unprocessed portion on the
remaining edge. These insertions replace the old numerical edge \(3\!-
4\) by a path through the new sites, preserve the matching edge, and add
\(7s\) tetrahedra. The enlarged first-write sphere has \(78+7s\)
tetrahedra and \(8+s\) available unused sites.

This extension increases the number of available sites for the one-write
chart. The five recorded closures do not bound the cost or the number of
choices over an unbounded sequence of writes.

[Five native face traces](fixtures/numbered-book-matching.json) · [Regina replay](verify_numbered_book_matching.py)
