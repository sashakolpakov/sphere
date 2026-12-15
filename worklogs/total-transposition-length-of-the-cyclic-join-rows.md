# The total transposition length of the rows in a cyclic join

The [pole ring](pole-ring-permutation-actions.md) has \(s\) cyclic pole rows, \(k\) named station gaps, and one tetrahedron per row and gap. In row \(i\), the tetrahedron at the end of station gap \(j\) is joined to the one at the start of gap \(f_i(j)\). Glue the other banks by keeping the gap name through consecutive rows. The usual join of two circles has the same full cycle \(f_i\) in every row.

Write \(c(u)\) for the number of cycles of a permutation, including its fixed points, and \(d(u,v)=k-c(u^{-1}v)\) for transposition distance. Let \(h\) be the number of true station vertices and \(G\) the sum of their link genera before doing any repairs. Then
\[
 \sum_{i\bmod s} d(f_{i-1},f_i)=2(k-h+G).
\]
In particular a manifold has total row distance at most \(2(k-1)\), independent of the number of rows. This restriction sees arbitrary cycle splittings at the poles.

## Counting the station-link cells

At each end of the station interval of gap \(j\), the \(s\) corner triangles assemble cyclically around the direction of the gap. Together they make one parameter \(s\)-gon. There are \(2k\) such polygons. For each \(i,j\) the \(i\)-side of the end polygon of gap \(j\) is glued to the \(i\)-side of the start polygon of gap \(f_i(j)\), matching the endpoints at each pole level. The end and start polygons have opposite orientations. The result is the union of the closed orientable station links, with \(sk\) edges. At level \(i\), alternating across the two adjacent polygon sides takes an end-germ of gap \(j\) to the end-germ of \(f_i^{-1}f_{i-1}(j)\). The number of distinct corners at that level is \(c(f_i^{-1}f_{i-1})\). The total Euler characteristic is therefore both \(2h-2G\) and \(2k-\sum_i d(f_{i-1},f_i)\). This uses only the station links.

For a row tuple of total length at most \(D\), choose an initial permutation, at most \(D\) transpositions in sequence, and the cut positions between the row words. The number of such tuples with the gap names already supplied is at most
\[
 k! \binom{D+s}{s}\max\{1,\tbinom{k}{2}\}^{D}.
\]
The binomial coefficient counts weak \(s\)-part compositions of totals through \(D\). For each part choose a transposition word of exactly that length. Requiring cyclic closure or identifying names can only reduce the inventory. For \(s=k\), the entire manifold stock thus has logarithmic inventory \(O(k\log k)\), although the square mesh uses \(k^2\) tetrahedra. More generally, keeping \(\exp(\alpha k^2\log k)\) square row tables for any fixed \(\alpha>0\) requires total length \(\Omega(k^2)\) and total station-link genus \(\Omega(k^2)\) on at least some of them.

## Changes confined to a sparse part of the old grid

Suppose a replacement preserves all but \(b\) old tetrahedra, with their face-gluing maps between preserved tetrahedra unchanged apart from \(u\) old face pairings. Extra cells outside these surviving gluings can be arbitrary. If the replacement has spherical vertex links then \(G\le 6b+3u\).

In the original station links take the embedded ribbon dual to their corner triangulation. Its capped genus is \(G\). Remove the dual vertices corresponding to station corners of the \(b\) lost tetrahedra, at most two vertices per lost tetrahedron. Each is trivalent. Also remove the surviving dual edges at the \(u\) changed faces, at most three per face. This deletes at most \(6b+3u\) dual edges and afterwards can discard isolated vertices. Deleting a ribbon edge decreases total genus by at most one, as its band is one surface one-handle. Every remaining ribbon disk and band embeds with its original incidence and local order in the new vertex links. They lie at surviving corner triangles and pass only through surviving face pairings. Splitting an old material vertex can distribute this ribbon among new components but preserves the ribbon itself. The new links are spheres, so the surviving ribbon has genus zero, giving the claim.

Consequently a subfamily carrying \(\Omega(k^2\log k)\) nats of row data needs \(\Omega(k^2)\) changed old cells or face pairings on some inputs. The estimate counts changes to the actual cyclic-join grid. For a thinner entropy gain or a carrier rebuilt from the outset, the required size remains to be determined.
