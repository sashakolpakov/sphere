# Exact one-letter search on the polar port circle

Given the [common signed port word](polar-switch-curve-systems.md#one-word-and-redundant-meridians), the [finder](find_one_letter_polar_certificate.py) forms the intersection graph of the switch chords. Each switch is also an edge of the multigraph on seed indices.

At a search state the deleted switches form a seed forest. Breadth-first two-colouring of the remaining intersection graph either succeeds or gives an actual odd cycle. Any feasible extension must delete a switch on that cycle. The search branches on every such switch whose seed edge preserves the forest. Once two-colouring succeeds, extending the deletion to any spanning tree preserves two-colourability. Each colour supplies its noncrossing disk chords. Leaf elimination in the seed relations proves normal generation in the full group. Exhaustion establishes infeasibility of this one-letter test for the given word. The independent brute-force mode enumerates every seed spanning tree and checks its complement by parity constraints. The self-test compares both methods on 9,636 connected word/multigraph inputs with both possible outcomes.

At depth two, all histories pass. With four seeds the five switches leave precisely two letters outside any spanning tree. They can be placed on opposite disks.

## A genus-five family

Take depth three, seed period four, and any twelve distinct stations in increasing order. Use their ranks in this table. Nodes have binary heap indices, with children of n numbered 2n and 2n+1.

| Node | Station ranks in angular sheet order |
| --- | --- |
| 1 | 9, 8, 11, 3 |
| 2 | 6, 2 |
| 3 | 7, 4 |
| 4 | 1 |
| 5 | 10 |
| 6 | 12 |
| 7 | 5 |

All ranks are fresh. With the root and orientation used by the [Regina port extractor](verify_polar_switch_ports.py), the north matching is (0,29), (1,25), (4,23), (10,21), (13,18). The south matching uses (2,17), (5,15), (6,11), (19,30), (22,27), in the same north-index convention. The actual table extraction, the forest search, the spanning-tree enumeration and the [full word checker](check_polar_filling.py) agree. There are five curves at each pole and ten switch arc occurrences in total. Simplification of the full presentation leaves zero generators.

The port word with switch names indexed by rank and its certificate are preserved when the ranks are replaced by any increasing twelve stations. Each extra gap repeats an ownership permutation, so every switch has the same two seeds, two angular sheets, and relative order. This supplies at least the binomial coefficient C(k,12) in distinct marked histories for k available stations, or C(k−3,12) when keeping three indices unused for bypasses. The depth stays fixed.

With Regina available to Python the positive search can be reproduced from the repository root.

```sh
python3 worklogs/find_one_letter_polar_certificate.py --depth 3 --stations 12 --brute-force --node-choices '{"1":[9,8,11,3],"2":[6,2],"3":[7,4],"4":[1],"5":[10],"6":[12],"7":[5]}'
```

## Depth needed for multi-letter curves

In the normalized cyclic word the ports in angular sheet t form a single interval, with its exceptional ports in decreasing station order followed by its regular ports in increasing station order. A switch connects two distinct angular sheets. Two different switches of the same page between the same pair of sheets have different station indices, since at a given station the switch transpositions have disjoint endpoints. The common ordering in the two sheet intervals makes those chords alternate. Switches of opposite pages between the same two sheets also alternate, since the exceptional endpoint comes first in both intervals.

Consequently any one-pole collection of distinct noncrossing singleton chords contracts to a simple outerplanar graph on B sheet vertices. Contract the sheet intervals around the circle and separate the local spokes in their original rotation. The bound is 2B−3 edges, by completing a polygon dissection to a triangulation. Repeating a letter adds nothing to its normal closure. The two poles can supply at most 4B−6 distinct single letters. Their required abelian rank is 2g=(J−2)B+2, which is larger for J≥6. The bounded-copy multi-letter criterion still allows unbounded depth.

## Adjacent differences in parallel angular bundles

Group all switches joining the same two angular sheets. Their endpoint order in both intervals is the same, with exceptional rows decreasing before regular rows increasing. Write the switches in one bundle as e₁,…,eₙ. A two-letter curve for eᵢ,eᵢ₊₁ joins those two consecutive bundle ends in each of their two angular intervals. Its word identifies the letters up to inversion. The collection of n−1 such differences, together with the singleton e₁, normally kills the bundle. Alternating the difference curves between the poles prevents consecutive differences from sharing a port. Put the singleton in the opposite pole from the first difference. Each switch is used at most twice in total.

For several bundles, choose which ones omit the singleton. Require all seed edges in those omitted bundles to form a forest. Killing the anchored bundles leaves the seed relations on this forest, which kill each remaining letter by leaf pruning. For any choice of omitted bundles, the [routing utility](route_parallel_polar_switches.py) constructs the curves with the prescribed relative poles in each bundle. Each crossing or shared port between curves imposes a binary inequality on their pole assignments. Solving these parity constraints decides exactly whether this particular system is disjoint. The checker reads its output in the original north indexing.

This restricted system supports at most O(B) distinct angular pairs. The singleton anchors on each pole project to a simple outerplanar graph on B sheets, with at most 2B−3 edges for B≥2. The omitted bundles contain at most B−1 seed edges in total. For any fixed O(B)-edge angular support, each station on each page is determined by the subset of its edges that switch, a matching on the angular sheets. From the initial ownership bijections these switches determine the owner table at every gap. Choosing the possible support costs O(B log B) bits and selecting its active rows costs O(Bk) bits. Thus the entire family passing this particular anchored-bundle criterion has at most exp(O(Bk+B log B)) marked tables under fixed chart conventions. Since log B=J≤k, this certificate alone cannot establish a superexponential count at terminal budget O(Bk).

## Simultaneously routing every seed trajectory of one page

On either page the full increasing-station words w(a) of all seeds a have disjoint representatives on one polar link, using exactly two copies of each switch. Take one copy for traversal by each of its two seeds, in opposite directions. Inside a fixed angular-sheet interval join the arrival at one switch to the departure at the next station of this page. Between switches the seed owner is constant on that sheet, so these arcs read precisely the desired words. The two ends at each original port can be ordered so that the connection to the preceding gap precedes the connection to the following gap when the sheet interval is traversed in increasing station order. At the partner port the parallel copies reverse their order, as required since each trajectory arrives on the sheet on which the other departs. All the intermediate chords then pair consecutive doubled ends in the restricted page word.

There remains one source and one terminal end for each nonempty sheet interval. The bottom ownership is the identity in the north angular convention. Regular source t therefore terminates in interval R(t)=B−1−t. The exceptional endpoint map is E(t)=B−2−t modulo B. Both maps are reflections of the angular polygon. Close the source in each interval to its own terminal end in the reflected interval. For a transposed pair of intervals t,u, the ends within each interval are consistently source then terminal, up to a global reversal. The two new chords Sₜ–Fᵤ and Fₜ–Sᵤ are nested. Different transposed pairs are noninterlacing because the polygon reflection pairs parallel chords. At a fixed interval its source and terminal use one local closing chord. A sheet with no switches stays fixed under the entire owner trajectory and requires no curve. Deleting all unused ports of the other page preserves noncrossing. The resulting curves represent all nonempty w(a), up to orientation and cyclic starting point. [Endpoint permutations](terminal-block-surface-groups.md#boundary-labels-connectivity-and-genera)

The command `python3 worklogs/route_parallel_polar_switches.py WORD.json --trajectories` emits the regular system on the north disk and the exceptional system on the south disk. Its `--self-test` reconstructs the two-letter bundles at lengths 1 through 39 and reads the signed trajectory words for both pages from 15 actual Regina face tables, at depths 1 through 5 with ordinary, mixed, and all-bypass choices. The geometric assertion above holds for all synchronized fresh histories. The identities w_R(a)=w_E(a) already hold in the exterior group, and the sum of the abelianized w_R(a) is zero because each switch occurs with opposite signs. These two routed systems together generate a homology subgroup of rank at most B−1. The rank needed for a sphere is (J−2)B+2, which exceeds B−1 for J≥3.
