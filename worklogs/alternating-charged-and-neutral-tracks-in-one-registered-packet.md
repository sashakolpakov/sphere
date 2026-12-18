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

## Uniform multiplicities and one full star

There is a stronger restriction when every packet supplies the same positive numbers of copies of the four displayed paths, every copy runs into the one common pair of stars, and the old rows and these star returns are the entire prescription. For any cyclic star shift and any nonidentity π, the resulting group has positive rational rank. The proof counts cyclic words on the role positions before tracking the k physical indices.

In a numerical source slot put X = [copies of w, copies of r³b], Y = [copies of rw⁻¹], Z = [copies of b], in that order. The target slot puts them in order Y,X,Z. Number the R roles in a slot cyclically and let η be their successor. The role return ρ is this three-block exchange followed by a cyclic shift. Copies of any one path go to their corresponding copies in the same numerical order: the reversal between its two ends is compensated by reading one hub in reverse. Let S consist of the three block starts, including 0. The commutator ρ⁻¹ηρη⁻¹ fixes t exactly where ρ(t−1)+1 = ρ(t) modulo R. Its support is precisely S, so it is a 3-cycle. At most two ρ-cycles meet S. Otherwise multiplying ρ by this 3-cycle merges three different cycles, although ηρη⁻¹ has the same cycle count as ρ.

Mark also the position m where r³b begins inside X. A cyclic role itinerary records the word label, whether to apply π to the physical index, and whether the angular shift adds an extra one to its common advance. A role cycle avoiding S and m has exactly the same itinerary as its one-role translate to the left. Indeed on each of its steps ρ takes the two consecutive roles to consecutive roles, and they have the same label. If their shifts differed in the extra one, the next right-hand role would be 0. No role in the cycle can be 0. Thus the translate is again a complete ρ-cycle of the same length. Repeatedly moving the starting role to the left reaches a marked cycle, so every itinerary occurs on one of the at most three cycles meeting S or m.

Each distinct itinerary yields one family of relators indexed by the cycles of its induced permutation of the k numerical slots. Duplicate itineraries give the same cyclic words with the same relative index changes. Each family therefore gives at most k rows, with equality only if its induced permutation is the identity. The old two-phase table has 3k generators after its short rows are eliminated and one remaining long word. The unique old long tour follows from the [straight passage at every packet](a-pair-of-stars-for-shifted-cross-visit-schreier-returns.md#a-factorial-family-and-the-rank-actually-removed); the other tours stay in their own fixed packet. In one such packet the original shorter tours have lengths 1, 2 (29 times), 3 and 7. Deleting their one- and two-letter rows after substitution leaves the three free letters. The star adds one generator. Thus finite abelianization would require three distinct itineraries each with identity slot permutation.

In that case m lies on a ρ-cycle disjoint from S. Compare its trajectory to the one starting at m−1. At every step but m the two trajectories have identical labels and carries. At m they follow respectively r³b and w, with the same carry. On slots those two steps differ just by applying π before the common translation. Simultaneously requiring the slot permutations of both full trajectories to be identity therefore forces π to be identity, by cancellation of the identical factors on the two sides of this step. This proves the restriction. Selecting different tracks in different packets or retaining additional circuit rows changes the count being tested here.
