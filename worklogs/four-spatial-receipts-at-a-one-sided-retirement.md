# Four spatial receipts at a one-sided retirement

A numerical tip shared by the two odd slots can name the preceding blue pole. The connection costs one subdivision of a guard edge. Keeping that tip on one further reset also names the following blue pole. The latter choice gives an archive with one midpoint per pair of even poles. In the checked examples both versions have the same red first Betti number. [Native verifier](verify_one_sided_shaved_receipts.py)

## The local incidence

Use the four-block chart with $2p$ writes, two spare ear sites and numerical axis $vu$. Process the odd sources in increasing spatial order. Their guards and tips are $a_i,P_i,b_i$ at positions $3i,3i+1,3i+2$. The guards at even sources, even targets and odd targets retain their independently permuted orders. Write $X$ for the last guard of the second spare site. Use the normalized shaved write at time $2i$. Its two tip daughters have separate blue receipt cones at the archived pole $T_{2i}$. [Retirement chart](retiring-spent-guards-from-the-shaved-frontier.md)

At time $2i+1$ use the raw write, retaining the physical identification of its two numerical tips. Denote this single material by $P_i$. On the working $tk$ circle, shave the target occurrence of $P_i$ at the triangle opposite the target's two guards. Shave the source occurrence of the printed target guard at the triangle opposite $P_i$ and the printing source flank. This leaves $a_i,P_i,b_i$ on the source part of the working frontier. The two original occurrences of $P_i$ on the independent $vu$ edge survive both moves. The archive boundary consists of the current guard polygon with the single intervening blue source tip. The checker enumerates the boundary edges of the union of the true $k$ star and the virgin triangles, checks their material vertices and degree two, and performs the pole split.

Remove $a_i$, then $P_i$, then $b_i$ from the new active frontier. At each step the retired direction has link square with opposite corners $k,T_{2i+1}$ and with the two current neighbours as its other corners. The triangle flip followed by the degree-three edge move therefore implements the claimed deletion. Previously retired odd source sites leave $X$ immediately before $a_i$. Retiring $a_i$ draws the diagonal $XP_i$ and leaves the triangle $Xa_iP_i$. The incoming true $Xa_i$ edge was already a side of the preceding even archive, so it also has a true incident triangle $Xa_iT_{2i}$. Bisect this incoming edge after all writes. Its new vertex $M_i$ consequently has blue edges to both $P_i$ and $T_{2i}$. This argument uses the actual two triangles at the incoming edge. The checker requires that there be a unique such edge, tests its incident pole and tip through the subdivision, and checks the newly created edges in the completed triangulation.

For the paired version retain $P_i$ when $i$ is even and $i+1<p$. Remove $a_i$ and $b_i$ but leave $P_i$ on the working frontier. The next even reset now supplies its true edge $P_iT_{2i+2}$. Remove $P_i$ immediately after that reset. Subdivide $Xa_i$ only for $i=0,2,\ldots$. The path $P_iM_iT_{2i}$ and the single edge $P_iT_{2i+2}$ have distinct roles. At intervening odd writes one can also shave the source occurrence of the raw tip before the reset. Its two numerical occurrences persist. This is the optional `--shave-omitted` control.

## Decoding and counting

Mark the oriented numerical edge with its starting corner, its tip positions and the four consecutive banks. Mark the selected cone-to-pole and cone-to-tip edges, and distinguish the midpoint path from the direct paired edge by fixed colours. No separate labels are required for the jobs. At odd source position $i$, the same material appears in a unique odd target position. At a retained anchor its marked midpoint path ends at one blue pole. The two marked cone paths out of that pole give its even source and even target. With paired anchors the direct edge out of the same odd material gives the next pole and its two marked cone paths. The intervening odd target still follows from equality at its own fixed odd source. The verifier recovers the ordered triple of permutations this way and compares it with its construction input. It verifies the full spatial word around the actual $vu$ edge, including the subdivision of the wraparound edge at $M_0$.

The source schedule and the four bank names are fixed. On any family where the local incidence hypotheses hold for all input choices, this archive distinguishes $(p!)^3$ choices. The number of selected edges, axis corners and colouring instructions is $O(p)$. This is a count of the information retained in the uncut marked blue complex. The native triangulations have long reset fans. A sphere enumeration bound would additionally require a price for disjoint complete cut disks and for the ambiguity of rejoining their scars.

The red palette consists of $H$, the original $H$-incident guard daughters, every odd archived pole, and every raw odd cap centre. The terminal pole and $k$ remain blue. The rank calculation uses the vertex-edge and edge-face boundary maps of the full induced red complex over $\mathbb F_2$. It checks connectedness and uses actual edge and triangle indices.

| Width $p$ | Seed | Anchor rule | Midpoint degrees before subdivision | Red first Betti number | Tetrahedra |
| ---: | ---: | --- | --- | ---: | ---: |
| 2 | 2 | Every odd source | 8, 6 | 6 | 486 |
| 2 | 2 | Every second odd source | 8 | 6 | 481 |
| 3 | 3 | Every odd source | 8, 6, 6 | 9 | 734 |
| 4 | 3 | Every odd source | 8, 6, 6, 6 | 12 | 998 |
| 4 | 3 | Every second odd source | 8, 6 | 12 | 988 |

Both width-two fixtures pass independent sphere recognition. Shaving the omitted source occurrences gives the same size and red rank in the paired width-two and width-four fixtures. These ranks are finite computations. At a rank of $3p$, the leading $3p\log p$ contribution of unrestricted scar pairing already matches the archive's leading information count. A strict counting gain therefore requires further geometric information about the pairings or a reduction in the number of required cuts.

The measured rank also appears on the selected blue paths. For each odd job, take the bigon of its two true $vP_i$ spokes. For each even job, close its two paths from $v$ through the receipt cones to its pole using the marked return through the assigned odd tip. In the paired case the second pole uses the direct return. These $3p$ blue cycles give a mod-two linking matrix of full row rank against cycles in the red graph for both width-two fixtures, the ordinary width-three fixture and the paired width-four fixture with shaved omissions. The optional linking check constructs the fundamental cycles of a red spanning tree and evaluates an integral linking cochain before reduction modulo two. Thus simply shortening the paired blue markings has preserved the measured homology obstruction in those examples.

```sh
python worklogs/verify_one_sided_shaved_receipts.py --width 2 --seed 2 --recognise --linking
python worklogs/verify_one_sided_shaved_receipts.py --width 3 --seed 3
python worklogs/verify_one_sided_shaved_receipts.py --width 4 --seed 3 --paired --shave-omitted
```
