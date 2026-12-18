# Alternating charged and neutral tracks in one registered packet

The [four-visit split packet](four-terminal-potentials-before-rejoining-either-hub.md) contains four simultaneous directed tracks from the exterior pivot. In its cyclic order the endpoints alternate between the long-face packed and pivot visits. This changes the order in which the two kinds of paths can enter a [paired star](a-pair-of-stars-for-shifted-cross-visit-schreier-returns.md). The construction applies independently to every owner of a registered family.

Number a positive corner edge at local left site i and colour c by 3i+c+1. A negative number traverses that edge backwards. The following are the four directed tracks, in the forward cyclic order at the exterior pivot.

| Track | Long-face terminal | Oriented edges | Word |
|---|---|---|---|
| 0 | packed | 5, 72 | B |
| 1 | pivot | 2, −35, −4, −54, 18, −3 | A B⁻¹ C⁻¹ A⁻¹ |
| 2 | packed | 2, −35, −4, 22, −6, −69, 72 | A B⁻¹ A B⁻¹ A |
| 3 | pivot | 2, −35, 53 | A C |

The words are read after the original short-row substitutions on A,B,C. No additional private port relators or identified pivot rails have been used. With the invertible change of generators b=B, r=AB⁻¹, w=AC the words in this order are
```
                         b,   r w⁻¹,   r³ b,   w.
```

## Certificate for simultaneous use

In the split graph take the forest with edge set {2,3,4,18,22,35,69,72}. Its three trees are rooted at the exterior pivot, long-face pivot, and long-face packed visit. Contract this forest in the rotation system and keep the four edges 5, −54, −6, 53, oriented out of the source tree. In the quotient the four edges have distinct ports. Restore the trees by replacing each end with its path along the unique tree route to its own root. At a branch run the required copies along its incident subtrees in contour order. Equivalently, subdivide the boundary of each rooted tree neighbourhood into consecutive intervals for its incident ports. Each subbranch occupies one interval, so its paths split into the children's consecutive groups without an alternating turn. The order on the other end of a repeated edge is reversed, as required by rt. This constructs the four walks simultaneously even though three share their first edge. Any finite number of parallel copies of each track is allowed, with the same reversal at both ends of an edge. The lift uses the listed paths of at most seven old edges per copy.

In the original cyclic cut of each visit the source order is 0,1,2,3. At the long-face pivot it is 1,3 and at the long-face packed visit it is 2,0. Both packed tracks end at the same old corner; their relative order there is determined by the forest. The [fixed-forest checker](verify_alternating_packet_tracks.py) expands every path, computes the contour orders with the actual visit cuts, and reads all four words. The rotation component containing these three terminals has 11 vertices, 28 edges and 17 boundary cycles. Its genus is one. Keeping the three roots and four alternating edges gives three vertices, four edges and one boundary cycle.

## Numerical order at the two stars

In increasing physical index order the source hub reads the reverse of its local cyclic order. A numerical source slot thus reads tracks 3,2,1,0 belonging to that pivot owner. A numerical target slot reads 1,3 from its pivot owner followed by 2,0 from the owner registered to its packed visit. For an arbitrary number of parallel copies this gives the exact ordered lists, with copy order reversed as above. A cyclic shift between the two lists specifies the star transitions.

With one copy per track the source-to-target role permutation, before the shift, is e = (0 1 2) fixing 3, in positions numbered 0,1,2,3 of these lists. A shift 4d+s gives the new role e(t)+s modulo four. It advances the numerical slot by d, plus one if e(t)+s ≥ 4, after applying π on the two packed tracks. Only s=3 gives three role cycles: it fixes neutral position 0 and charged position 1, and exchanges 2 and 3. The first two returns on slots are T^(d+1) and T^(d+1)π respectively, with T the numerical clock. The alternating four-track inventory consequently supplies new signed words; it does not by itself prove enough independent returns. Extra copies, variation of the selected slots, or additional compatible turns change the return calculation.
