# Counting bivalent completions at every first Betti number

Fix the actual registrations of all $g$ cubic generator pairs in a signed plane chart with a positive bipartite refinement. There remain $k$ plus and $k$ minus bivalent spots to match. Trace the circuits obtained by following registered cubic turns and going straight through the bivalent spots. Reading just the cubic generators on each circuit gives a column of the mod-two exponent matrix $W_0$. Put $b_0=g-\operatorname{rank}W_0$. For $g=0$ use the one alternating boundary circle with its empty word and $b_0=0$. For a completed sewing $s$, let $b(s)=\dim H_1(G_s;\mathbb F_2)$ for the group of its actual cycle words. Then for every integer $B\ge0$ the number of completions with $b(s)\le B$ is at most
$$
  \sum_{j=0}^{\min(k,B-b_0)}
       \binom{k}{j}^{\!2}\, j!\, 2^j 4^{k-j}.                      \tag{1}
$$
The sum is empty for $B<b_0$. For $B\ge b_0$ this is at most $C^k(k+1)^{B-b_0}$ with an absolute $C$. In particular, the coefficient of the Betti allowance in the exponent is one. At $B=b_0$ the exact count is the product of the Catalan numbers of the traced circuits, including when $b_0>0$ and the cubic group is nontrivial. The established zero-Betti disk calculation gives the starting case for spheres. [Low-valence matching theorem](../low-valence-heegaard-matchings.md) · [Signed cubic chart and positive realization](removing-all-bivalent-generators-from-native-sphere-sewings.md)

## The exact change in homology

Use the presentation complex with one vertex, one loop per generator and one disk per cycle word. The link of its vertex is the specified turn graph. A small closed neighbourhood $U$ of the vertex and the cubic loops retracts onto their bouquet. The rest consists of compact connected surfaces $F_i$ with boundary attached along the traced circuits. This follows by splitting the three incident sectors along each cubic loop and separating their ends in the vertex link. All other edge interiors have exactly two incident polygon sides. Every surface component meets the boundary, as each polygon has a corner in the link of the one vertex. Keep the bivalent loops outside $U$ as disjoint properly embedded arcs. Cutting all these arcs divides each $F_i$ into its original truncated polygon disks. When $g=0$ use the vertex neighbourhood alone. [Surface normalization and the boundary orders](removing-all-bivalent-generators-from-native-sphere-sewings.md#why-every-catalan-matching-respects-the-two-parts)

Let $j=\sum_i\dim H_1(F_i;\mathbb F_2)$. Group the columns of $W_0$ by the component containing the corresponding boundary and replace the columns in each group by their sum to get $W$. The pair exact sequence, with coefficients in $\mathbb F_2$, gives
$$
                   b(s)=g-\operatorname{rank}W+j.                    \tag{2}
$$
Indeed, excision gives one relative fundamental class in degree two per surface, whose boundary traces all its boundary circuits once in the bouquet. The image of the boundary map thus has rank $\operatorname{rank}W$. Relative degree one on each surface has dimension $\dim H_1(F_i)$ by surface duality. The map on degree zero from $U$ to the full complex is an isomorphism since both are connected. These computations require no orientability of the normalized surfaces.

If $r_i$ is the number of boundary circles of $F_i$, merging columns can decrease rank by at most $\sum_i(r_i-1)$. This sum is at most $j$ by the homology of a surface with boundary. It follows in particular that
$$
                   b_0+j\le b(s)\le b_0+2j.                          \tag{3}
$$
Thus the number of arcs one has to record is controlled by the **excess above the Betti number of the particular cubic registration**, even when that excess is much smaller than the total Betti number.

## Recording just the arcs needed to cut the surfaces to disks

Use the dual adjacency graph of the polygon disks in one $F_i$, with one edge per bivalent arc. Choose a spanning tree. Gluing the disks across tree arcs gives one disk, since each successive gluing joins two disks along a proper interval. All arc ends on the boundary are distinct in the normalized model. If $F_i$ has $v_i$ disks and $e_i$ arcs then it retracts to the dual graph, as is also seen by attaching one band for each arc to the disks. Exactly $e_i-v_i+1=\dim H_1(F_i;\mathbb F_2)$ arcs remain cut. Applying this to all components selects precisely $j$ physical pairs whose removal cuts the surfaces into disks.

Record the $j$ plus ends and $j$ minus ends, their bijection, and either correspondence of the two sides at each named pair. This costs at most $\binom kj^2 j!2^j$ choices. The old boundary circuits and those correspondences determine the cut boundary circles by splicing the oriented ends locally, regardless of orientability before cutting. For a valid record each new boundary circle bounds a separate disk. The remaining $k-j$ chords are noncrossing on those disks. Their number is bounded by $4^{k-j}$ since a disk with $2a$ marked ends has at most $\mathrm{Cat}_a\le4^a$ noncrossing matchings and its chord sides determine the bivalent registration. This proves (1) using (3). At the minimum $b(s)=b_0$, all $F_i$ must be disks and conversely disks leave $W=W_0$. Along any original traced circuit the bivalent signs alternate, so every noncrossing matching on it pairs opposite signs. This proves the exact minimum count.

In particular, let $U_a$ count the cubic registrations with $b_0=a$. The entire native coset has at most
$$
                  C^k\sum_{a=0}^{B} U_a (k+1)^{B-a}
$$
registrations with mod-two first Betti number at most $B$. Any upper bound of the form $U_a\le D^g(g+1)^a$ on all cubic strata would therefore transfer with coefficient one to every positive mixed chart, with an exponential factor in its size. Normal generation must still be imposed if the intended count is for spheres.

## Sharpness on the whole range of Betti allowances

Consider the single alternating $2k$-cycle turn graph with only bivalent spots. For $k\ge1$, uniformly over integers $0\le B\le k$, its count $L_k(B)$ of sewings with $b(s)\le B$ satisfies
$$
                  \log L_k(B)=B\log(k+1)+O(k).                      \tag{4}
$$
For a lower bound take the largest odd $h\le\min(k,B+1)$. Pair minus spot $\pi(i)$ to plus spot $i$, preserving the two alternating edge types. On the first $h$ sites choose both $\pi$ and $r_h\pi$ full cycles, where $r_h$ is the ordinary circular successor. For odd $h$ there are exactly $2(h-1)!/(h+1)$ choices. Extend $\pi$ by the identity on the last $k-h$ sites. One edge type of the sewing has $1+k-h$ cycles and the other has one, since replacing $r_h$ by $r_k$ inserts a chain of fixed sites into that one cycle. The presentation complex is a closed surface with one vertex, $k$ edges and $k-h+2$ faces. Its mod-two first Betti number is $h-1\le B$. All the choices give distinct registrations. [Full-cycle factorization and surface construction](high-betti-survivors-on-the-bivalent-native-coset.md)

Finally $0\le B-(h-1)\le2$, and $x\log((k+1)/x)=O(k)$ for $1\le x\le k$. Stirling's estimate gives the lower side of (4), including the bounded values of $h$ by enlarging the absolute constant. Equation (1) gives the upper side. Thus an estimate that spends fewer than one factor of order $k$ per unit of Betti allowance would fail uniformly already on this family, up to exponential-in-size factors.

The [independent finite check](verify_bivalent_betti_strata.py) computes both ranks directly on mixed charts, including positive cubic minima and strict loss of rank when boundary columns merge.
