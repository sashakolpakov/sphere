# Alternating cyclic packet pairs

Start with B=2^h cyclically ordered bases with 4h ordered slots each. At a temporal prefix t of depth d<h the inherited spatial partition has B/2^d cyclic blocks. Select one pivot in every block. Child t0 concatenates the suffix after the even block's pivot with the prefix before the next odd block's pivot. Child t1 concatenates the suffix of the odd block with the prefix of the next even block, cyclically. Keep the ordered paired blocks and their designated starts. All spatial partitions are fixed by t and independent of the choices. Each base's surviving slots remain contiguous within its packet. This construction uses a different spatial pairing for the two children.

## Many valid independent pivots

Put s=floor(h^(1/3)). Give each of the Bh decisions an independent uniform integer ξ in [−s,s]. For an old width r use pivot position floor((r+1)/2)+ξ, with slots numbered from 1. Propagate the integer formulas before enforcing positivity. For a pair i,j the new width is

    (r_i+r_j)/2 − 1 + ξ_j−ξ_i + b_j−b_i,

where b_i=floor((r_i+1)/2)−(r_i+1)/2 lies in {−1/2,0}. Unfold the fixed binary predecessor recursion of one state at depth d. Its spatial predecessors in any single generation are disjoint. The rounding corrections have total absolute value at most d/2. The remaining deviation from 4h−d is a sum of independent ξ variables: generation a back from the incoming step contributes 2^(a+1) coefficients of absolute value 2^(−a), for 0≤a<d. The sum of their squares is less than four. Hoeffding's inequality gives probability at most 2 exp(−c h²/s²) for this sum to exceed h in absolute value, for an absolute c>0. Across all B(h+1) states the probability of any such event tends to zero. Otherwise all widths are between 3h/2 and 11h/2, so every pivot is actually available for large h. This proves at least (1−o(1))(2s+1)^(Bh) valid codes.

## Unordered incidence readout

Join each selected pivot's base to its temporal prefix. After the last stage join every residual slot's base to its temporal leaf, allowing parallel edges. There are exactly 4Bh incidences. At a given prefix t exactly one neighbour comes from each of its known spatial blocks. This identifies the pivot's base b in that block. The total incidence multiplicity from b to all descendants of t0, including t0 itself and its leaves, counts exactly the b slots sent to t0. No other spatial block of t contains b. Thus this is the number of slots before the pivot within its b sublist if t0 takes the prefix, or the number after it if t0 takes the suffix. The previous levels give the old ordered lists, so the pivot index and ξ are recovered. Forgetting the base and temporal names costs at most B!(2B−1)!, with the two sides distinguished. Thus exp(Ω(Bh log h)) unlabelled bipartite graphs with edge multiplicities and O(Bh) incidences remain. This estimate includes the terminal multiplicities.

## Single prescribed sphere chart

Suppose the actual link of an interior W_t is an embedded sphere with its candidates on an equator grouped by the stated cyclic spatial blocks. Each block has its own north and south apex, each adjacent to all candidates. Suppose consecutive apices are joined in their respective hemispheres, with distinct selected/intermediate germs and disjoint arcs in the designated sectors. Connect successive pivots u_i,u_(i+1) via their two north apices for even i and their two south apices for odd i. This simple circle γ has 3m edges for m old blocks (the two-block case needs the two different hemispherical routes). It separates the suffix–prefix intervals retained by the two shifted children.

Write L0,L1 for the two link disks. Replace W_t*(L0∪L1) by W0*L0, W1*L1, and the joins [W0,W_t]*γ, [W_t,W1]*γ. The join of the path W0–W_t–W1 with γ is a ball with boundary W0*γ ∪ W1*γ. The two other balls attach to this one on its two named disks, giving a ball with precisely the old boundary sphere. This costs 2|γ| extra tetrahedra. The old W_t has a physical edge to every selected station, and W_i has link L_i∪(W_t*γ). The base identity of a station still needs a fixed exterior incidence.

The next-level backing faces across the merged half-blocks are a separate geometric requirement. In particular the two children want different cyclic spatial pairings. The sphere cut alone does not establish simultaneous contractions of the spatial back edges with compatible marked links.

## The common boundary between two successive blocks

For the unshifted prefix/suffix rule, let each consecutive block have a boundary guard at either end. In the temporal hub link take the path from its left guard through its north pole, pivot, and south pole to its right guard. Concatenate these paths around the spatial circle. Assume the resulting material circle is embedded and has distinct pole germs as required. Both children keep an actual rim after the respective cap flips across the missing half of each block.

Here is the guard update on an actual parameter disk. Write $z$ for the guard between blocks $A,B$, $a$ for the last station of $A$, and $b$ for the first station of $B$. The old temporal vertex $W$ in the link of $z$ has the cyclic neighbours

    N_A, a, S_A, S_B, b, N_B.

The cut uses $S_A,z,N_B$ there. Write $W_1$ for the child on the side of $a$ and $W_0$ for the child on the side of $b$. Initially their two cones in the guard link have base arcs $N_B,N_A,a,S_A$ and $S_A,S_B,b,N_B$ respectively. Beside them lie the four triangles from the two edges of the path $W_1,W,W_0$ to $S_A,N_B$. The cap flip on the face $W_1 W N_B$ inserts $zu_B$, where $u_B$ is the chosen pivot in $B$. The flip on $W_0 W S_A$ inserts $zu_A$. Each new edge has its own physical germ at $z$. In this disk the old separating arc $a,W,b$ can now be replaced by

    a, W_1, u_B, W, u_A, W_0, b.

Following the listed cone triangles and the two new subdivisions of the guard-link triangles verifies all six edges. The arc separates $N_A,N_B$ from $S_A,S_B$ and has the same two boundary ends. It uses four additional edges. Choosing interior pivots through width three ensures $a,b,u_A,u_B$ are distinct in this chart. Substitutions in disjoint old disks therefore update any existing embedded guard-link frontier at linear cost in the number of divided sectors.

This update also identifies a restriction on north–south splitting of the guard. Suppose the frontier $δ$ is a simple circle in the guard link. Split $z$ into $z_N,z_S$ on its two sides. The link of $z_N$ contains the cone from one $z_S$ direction to the entire frontier. Choose three distinct live temporal directions on that frontier. If one actual edge $z_N N_A$ and one actual edge $z_N N_B$ each had a triangle with all three chosen directions using their frontier radials, the link would contain $K_{3,3}$. Hence this requirement is impossible in a sphere link. In the displayed single-sector chart $W_0$ misses $N_A$ at the guard and $W_1$ misses $S_B$. Consequently two consecutive [selected radial contractions](selected-radial-edge-collapse.md) through the shared guard cannot be justified by assuming all the required pages at the common frontier. Other physical carrier edges or multiple material direction occurrences require their own incidence checks.
