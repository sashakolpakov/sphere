# All proper subsets of the six colour returns

Let $M$ be a connected orientable four-coloured manifold triangulation on $2n$ tetrahedra, rooted at a positive tetrahedron. Its bipartite dual graph $Y$ has four perfect matchings. For $ij\in E(K_4)$ let $c_{ij}$ count its alternating $ij$ circles, and for three distinct colours let $v_{ijk}$ count its $ijk$ components. For $S\subseteq E(K_4)$ define $Y_S$ by attaching the return disk along **every** circle of each type $ij\in S$, and put $G_S=\pi_1Y_S$. In the one-trivial-square subgroup model the six types are the six distinct differences. Counting a repeated word as a seventh or eighth distinct test would duplicate its disk relations. The full $G_{E(K_4)}$ is $\pi_1M$. [One-square dictionary](even-cubic-sphere-subgroups.md) · [Six-return spine](coloured-return-pairing-count.md)

**Every proper $G_S$ is a free group or a closed orientable surface group. Its isomorphism type is determined by the ten integers $(c_{ij},v_{ijk})$.** The exceptional pattern that can give a positive-genus closed surface is four retained types forming a four-cycle in $K_4$. Thus these ten numbers determine all 63 proper-subset homomorphism counts, their reciprocals and every function of these scalar data, simultaneously for every finite target. The same conclusion holds for epimorphism counts.

The Euler characteristic of the closed three-manifold gives $2n=\sum_{ij}c_{ij}-\sum_{ijk}v_{ijk}$, so the ten counts also determine the size in the formulas below.

## Groups for the proper subsets

Suppose two opposite types are both missing, say $01$ and $23$. The other four types form the cycle with cyclic colour order $0,2,1,3$. The complex $Y$ with the four corresponding disk families is a closed connected orientable surface: give the four incident colours at a positive vertex this cyclic order, and give the negative vertices its reverse. Its ribbon faces are exactly the four sets of alternating circles. Its genus $u$ satisfies
$$
 2-2u=-2n+c_{02}+c_{12}+c_{13}+c_{03}.
$$
If all four types are retained this proves the surface assertion. Otherwise at least one of its disks is omitted; removing these open cells gives the fundamental group of the surface punctured once in each omitted disk. This follows by replacing each omitted open disk by a missing small disk around its centre, and then retracting the intervening annulus onto its original boundary. The group is free of rank $1+2n-\sum_{ij\in S}c_{ij}$.

For every other proper mask, choose an omitted type $k\ell$. The opposite type $ij$ is retained. Split the complex into its $ijk$ and $ij\ell$ pieces, including each retained face in those pieces. Every component of either three-colour piece is a vertex link sphere filled at some or all of its faces: before any faces were omitted it was exactly that closed spherical cell structure. Keeping only the appropriate disks gives either the whole sphere or a complex homotopy equivalent to that sphere with a positive number of punctures as above. A triple component is fully filled exactly when all three of its two-colour types are retained, since it has at least one face of each type. The two pieces meet along the disjoint $ij$ circles **with their disks included**, hence along contractible components. Joining connected components along these disks gives a free product of their fundamental groups and the free group of their incidence graph. Their second homology is the direct sum of the fully filled sphere contributions by Mayer–Vietoris. All first homology therefore comes from a free group, of rank
$$
 1+2n-\sum_{ij\in S}c_{ij}
  +\sum_{\{i,j,k\}:\ E(\{i,j,k\})\subseteq S}v_{ijk},
$$
using $\chi(Y_S)=-2n+\sum_{ij\in S}c_{ij}$. This covers every proper subset without assumptions on the lengths of its alternating circles or on transitivity of individual triple restrictions.

## One common profile at linear size

For each $N$ there is a single $n=O(N)$ and ten numerical invariants into which every connected closed orientable generalized triangulation with at most $N$ tetrahedra can be encoded, preserving its underlying manifold with at most $e^{O(N)}$ inverse ambiguity.

First subdivide twice to obtain an honest triangulation with $t\le L=24^2N$ tetrahedra and $v\le4L$ vertices. Sum with an honest triangulated sphere by excising an open tetrahedron from each summand and matching their boundaries. A sphere with $t_0$ tetrahedra and $v_0$ vertices increments $(t,v)$ by $(t_0-2,v_0-4)$. The boundary of the 4-simplex gives $(3,1)$. Use copies to raise every input to $v_*=4L$ vertices and some $t_*\le13L$. There are two simplicial 3-spheres on eight vertices with 16 and 17 tetrahedra. Use the boundary of the four-dimensional cross-polytope, then do one $2\to3$ move on two adjacent facets. Their opposite vertices form an antipodal pair, so the new diagonal is absent. Put $m=13L$. Append exactly $m$ such sphere balls, using the larger type $m-t_*$ times. Their increments are $(14,4)$ and $(15,4)$; every output now has $T=15m$ and $V=v_*+4m$.

All substitutions may be nested inside the first excised tetrahedron, always choosing the next site in its replacement ball. Only the original outer interface and old side need marking. A fixed alphabet on the final simplices recovers the old exterior, to which one restores the excised tetrahedron. Each original barycentric subdivision is inverted using rank colours, or with at most 24 initial chart choices. The final simplex marks permit at most $e^{O(N)}$ possible inputs per unmarked output. Choosing a positive root cannot decrease the number of distinct outputs.

For any padded simplicial triangulation the final barycentric subdivision gives $2n=24T$. Its six circle counts and four triple counts in lexicographic order are
$$
 (4T,6T,6T,4T,6T,2(T+V)),\qquad (T,2T,T+V,V).
$$
An $ij$ circle records one incident pair of old faces of the complementary ranks; a triple component is one old face of the omitted rank. The cycles have width two (nonconsecutive deleted ranks) or three (deleted ranks $01$ or $12$), except position $23$ whose widths are the old edge degrees. Here width is cycle length on the $n$ positive sheets, half the alternating polygon perimeter. This follows by listing flags in the rank-two interval or around the old edge. In particular all six permutations are fixed-point-free. [Subdivision, marks and inversion](bounded-edge-retriangulation.md)

## Counting consequence and scope

These common profiles retain the full exponential sphere-count question: an exponential bound on the sphere inputs at the specified profile for each $N$ would bound all sphere triangulations through $N$ by $e^{O(N)}$. Conversely the general sphere bound would bound each profile, since it lies at size $O(N)$ and colourings, orientation and rooting cost at most exponentially. The same reasoning works if both sides are restricted to integral homology spheres. For all sufficiently large $N$ the profile contains distinct topologies even after that restriction, for example the Poincaré homology sphere and $S^3$.

Before integral-homology conditioning the very same profile also contains at least $\exp(cN\log N)$ nonspherical actual subgroups for all large $N$. To see this without any assertion about growth of homology spheres, fix an honest triangulation with $t_0$ tetrahedra of $\#^2(S^1\times S^2)$ and put $d=\lfloor N/t_0\rfloor$. Its group $F_2$ has at least $d!$ actual index-$d$ subgroups (one generator is a full cycle and the other permutation is arbitrary, dividing by the $(d-1)!$ nonroot labels). Their connected lifted triangulations have $dt_0$ tetrahedra and fundamental group free of rank $1+d$. Forgetting the cover has at most exponential ambiguity: simplexwise maps back to the fixed triangulation and a based lift require finitely many labels per simplex and at most $O(d)$ choices of a sheet. Apply the common-profile encoding. Its further exponential ambiguity leaves the claimed lower bound. Rooted colour-ordered outputs are actual one-square subgroups.

Thus a sphere majorant depending only on these standalone proper-quotient group types, or any scalar functions of their finite-target counts, must assign its sphere weight to this entire profile. It cannot have an exponential aggregate over all coloured manifold inputs. On the integral-homology-conditioned ensemble this gives indistinguishability and full counting equivalence at one profile; no factorial lower bound for integral homology spheres is being used. The result does not determine the diagrams of quotient homomorphisms, or the joint lift constraints when the **same** representation is required to satisfy words drawn from different masks. Their union may contain all six types and then retains the global group.
