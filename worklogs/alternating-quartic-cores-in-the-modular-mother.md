# One vertex colour and two edge types in the modular core

Let $S_N$ count unmarked generalized sphere triangulations with $N$
tetrahedra. Use $A_d,C_k$ for the fibre actions and the compressed
cores of the [modular free-rank test](the-rank-of-a-fibre-in-the-modular-mother.md).
There is a universal subfamily of the cores in which every vertex is a
cycle vertex of colour 4 and every vertex has degree four.

Take a connected multigraph on $m$ vertices, with red and blue edges,
loops and multiple edges allowed. Give each vertex a cyclic order of
its four incidences with alternating colours. A circuit traverses an
edge and leaves along the next incidence after its reverse. Take the
circuits on the whole graph, on red alone and on blue alone, using
the induced orders. Contract a spanning tree of the whole graph and
ask that these circuits normally generate its free group of rank $m+1$.
Let $B_m$ count the successes up to isomorphisms preserving the two
colours and the orders. Then
$$
       S_N\le B_{6N},\qquad
       B_m\le 48 S_{4m},\qquad
       B_m\le C_{m+1},\qquad B_m\le A_{4m}.                 \tag{1}
$$
The first two inequalities use the six-word dictionary. The last
two put this count directly in the modular mother.

## Three matchings

Take three fixed-point-free involutions $\rho,\tau,\sigma$ on $2m$
names, jointly transitive. At each $\tau$-pair $\{i,j\}$ place one
vertex with incidences
$$
                       r_i,\ b_i,\ r_j,\ b_j
$$
in this cyclic order. Pair the red incidences by $\rho$ and the blue
ones by $\sigma$. This graph is connected by transitivity. Conversely
a name is a red incidence with the blue incidence immediately following
it. The two names at a vertex are paired by $\tau$, and the edges give
$\rho,\sigma$. This includes loops. Thus simultaneous conjugacy classes
are exactly the alternating graphs.

Products of permutations act rightmost first. Apply the six-word test
to the normalized four-colour tuple
$$
                     (\rho^{-1},1,\tau,\tau\sigma).          \tag{2}
$$
In the **free group**, before evaluation, $\rho,\tau,\sigma$ are a
free basis. Indeed the three nonidentity entries of (2) recover them
by inversion and multiplication. Up to inversion and cyclic shifts,
the six comparisons are
$$
                \rho,\quad\tau,\quad\sigma,\quad
                \tau\rho,\quad\tau\sigma,\quad\tau\sigma\rho.
                                                               \tag{3}
$$
For example the last comparison starts by applying $\rho$, then
$\sigma$, then $\tau$. A cyclic shift simply moves the start of a
return and transports its access path.

Here is the group computation, valid first for arbitrary permutations.
Fill the three pure returns. Each cycle of each permutation becomes a
hub with one spoke per name. Travelling along a permutation arrow
means entering its hub and leaving by the spoke of the successor.
This is the free change of coordinates obtained by eliminating the
last arrow of the cycle against its return and taking the successive
partial paths as the spokes, with one spoke contracted. Now contract
the $\tau$ spokes, a disjoint union of stars. The remaining edges are
$r_i$ from the $\tau$-hub to the $\rho$-hub at $i$ and $b_i$ from the
$\tau$-hub to the $\sigma$-hub at $i$. At each $\tau$-hub alternate
$r_i,b_i$ as $i$ moves around the cycle. Rotate the red and blue
outer hubs by $\rho$ and $\sigma$, respectively.

The following lists are in traversal order. A bar reverses a spoke.

| Restriction | One step of the return | Next name |
| --- | --- | --- |
| Red | $r_i,\bar r_{\rho i}$ | $\tau\rho i$ |
| Blue | $b_i,\bar b_{\sigma i}$ | $\tau\sigma i$ |
| Both | $r_i,\bar r_{\rho i},b_{\rho i},\bar b_{\sigma\rho i}$ | $\tau\sigma\rho i$ |

Each list is exactly the next-incidence rule, with one start per
period of the indicated step. In the mixed case start by leaving a
$\tau$-hub on a red spoke. Every mixed circuit has such a start.
This identifies all remaining relations as words, including signs.
For the three matchings, every outer hub has degree two. Suppressing
it replaces its forced traversal by one edge. All $\tau$-hubs are
quartic, giving precisely the graph above.

## From the rank-coloured flags

Use the [six-word dictionary](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
on the flags of an $N$-tetrahedron input. There are $12N$ names on
the black shore. Write $D_j$ for the rank changes on all flags.
Normalize the four matchings by rank zero and take the order of ranks
$2,0,3,1$. On the black names this gives
$$
              (D_0D_2,1,D_0D_3,D_0D_1).
$$
It has form (2) with $\rho=D_2D_0$, $\tau=D_0D_3$ and
$\sigma=D_3D_1$. In each product the rank changes are nonadjacent,
so they commute and their product is an involution. No product fixes
a name since the two changes act on different flag entries, including
when two face occurrences in one tetrahedron are paired. Joint
transitivity follows from connectivity of the flag action.
We get $m=6N$. The inverse reading gives all four named matchings,
hence the original input by taking the orbits of ranks $0,1,2$ and
reading the rank-three identifications. This proves the injection.

Conversely a passing graph gives the successful four-colour table
(2) on $2m$ names and therefore an unmarked sphere with $4m$
tetrahedra. The same dictionary bounds the number of readings by
$24$ choices of colours on one tetrahedron and two choices of shore.
This argument counts unlabelled tables and needs no assumption on
their permutation image or centralizer.

## Inside the 15 restrictions

Store the **reverse** of each specified order at a cycle vertex of
colour 4. Use the following chains of cycle colours in the modular
core, inserting a site between consecutive entries.
$$
             \text{red }(4,3,4),\qquad
             \text{blue }(4,8,4).
$$
The two records are distinguished by their sets of surviving words,
read from the [nine-letter table](the-rank-of-a-fibre-in-the-modular-mother.md#free-basis-and-remaining-words).
They are respectively
$$
        \{AC23,BC12,BC23\},\qquad
        \{BC12,BD02,BD03,BD12\}.
$$
Only $BC12$ keeps both edge types. It has letter $-4$, so the circuit
order there is exactly the specified one. The other nonempty
restrictions give just the two separate colours. Each surviving
vertex then has degree two, where reversing the order has no effect.
Consequently these cores have the required test and recover the
graph with its rotations. Their rank is $2m-m+1=m+1$. Each of the
$2m$ chains uses two new sites, giving an explicit action on $4m$
names after adjoining the missing singleton cycles. The core recovers
the two records, proving both remaining inequalities of (1).

For a labelled target let $L_m$ be the number of successful transitive
triples of perfect matchings on $2m$ named points under (3).
The centralizer of a transitive action acts freely, so
$$
            \frac{L_m}{(2m)!}\le B_m\le\frac{2m L_m}{(2m)!}.
$$
Thus the question on this subfamily is exactly whether
$\log(L_m/(2m)!)/m$ is unbounded above, using zero counts as $-\infty$.

[Signed-word, core expansion, inverse naming and flag checks](verify_alternating_quartic_cores.py)
