# Two half turns preserve the universal rear edge

The rear detachment admits a different choice when the priority is to keep every dormant slot on one true edge \(wM\). Its cost is eight tetrahedra. The two halves meet at the actual mount vertex \(M\). The angular positions of these halves can be far apart on the preserved edge.

In the link of \(w\), write the four-edge detachment path as \(x,C,M,G,y\), reversing it if necessary. Insert one pillow on \(w*(x,C,M)\) and one on \(w*(M,G,y)\). Their interiors are disjoint. The common edge \(wM\) is a boundary edge of both parameter disks. Their two new centres \(u,v\) give the replacement marked turn
\[
                        x,u,M,v,y .
\]
The four triangles on the old side of this route form a disk with boundary the new path and the old turn \(x,w,y\). In particular this is an isotopy of the individual strand. Each pillow preserves the old physical \(wM\) because it opens an interval in its link at an endpoint of the coned path. Each inserts its centre direction at the specific triangle on which its own half arrives. Every old sector outside these triangles retains its place in the link circle. The front and rear material rays and their dormant neighbours survive. [Single-pillow detachment](two-sparse-lookups-across-a-marked-rear-hub-reset.md)

For different turns on disks with disjoint interiors and distinct terminal triangles at \(wM\), these half insertions commute relative to their exterior. Indeed each operation reglues just the two banks of its own disk to its two new cones. Common boundary edges retain the old identification; at the shared axis each operation inserts a separate two-sector interval into its own split position of the old cyclic word. Consequently the resulting local tetrahedron table, with the red and green halves independently marked, depends only on the two lists of half insertions. Specifying which half from each list arrived in the same turn is extra data in this construction. This argument assumes the stated disjointness and does not address modifications supported in both half neighborhoods.

The native checker uses the sphere after the usual two rear contractions. It identifies all dormant original mount rows on one true edge, measures both new centre positions around that edge, and computes the shortest dual path from the green cuff-edge stars to the red cuff-edge stars avoiding every tetrahedron incident to \(F\) or \(Z\). The marked through-path has 48 edges in each chart, visits the mount once, and avoids \(w\). [Checker](verify_mount_ended_rear_turn.py)

| Rim | Green rank | Degree of the retained \(wM\) | Shorter separation in its link | Front-pole-free dual path in tetrahedra |
| ---: | ---: | ---: | ---: | ---: |
| 24 | 12 | 28 | 10 | 14 |
| 36 | 17 | 40 | 15 | 19 |
| 40 | 27 | 44 | 19 | 23 |
| 64 | 32 | 68 | 30 | 34 |
| 128 | 64 | 132 | 62 | 67 |
| 256 | 128 | 260 | 126 | 130 |

The original single pillow supplies a ten-cell corridor clear of the front poles on these charts. Here future station access through \(wM\) is still immediate, while the two marked directions at \(M\) need another registration for a joint clasp. A common vertex alone leaves the association between incident red and green arcs unspecified. [Single-pillow corridor](verify_detached_cuff_corridor.py)
