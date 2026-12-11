# Matching two polygons gives tetrahedral three-spheres at the convex entropy scale

Take two cyclically ordered sets of \(m\) points on unit circles, with angular coordinates \(\theta_i,\phi_j\). In each circle perturb each regular \(m\)-gon angle by less than \(1/(100m)\). Use fixed generic perturbations throughout all permutations. For \(\pi\in S_m\) form the four-dimensional hull
\[
 P_\pi=\operatorname{conv}\{(\cos\theta_i,\sin\theta_i,
                         \cos\phi_{\pi(i)},\sin\phi_{\pi(i)}):i=1,\dots,m\}.
\]
For a uniform permutation, the expected number of edges and the expected number of boundary tetrahedra are both \(\Theta(m\log m)\). Among hulls with at most \(C m\log m\) tetrahedra there are at least \(\exp(m\log m-O(m\log\log m))\) distinct unmarked combinatorial three-spheres.

The distribution here has two fixed sets of nearly regular stations, each used exactly once. Magazinov proved the same order of facet growth for a homogeneous Poisson process on the Clifford torus. The permutation statement below follows from direct exposure and sampling without replacement. [Magazinov, *Asymptotics for some combinatorial characteristics of the convex hull of a Poisson point process in the Clifford torus*](https://arxiv.org/abs/1010.6013)

### The registered face lattice

In the full product of the two polygons every one of its \(m^2\) vertices is extreme, and every pair of one edge from each factor gives a quadrilateral face. A triangulation respecting this entire face lattice retains the \(m^2\) vertices before any particular flips are chosen. A tetrahedral triangulation of its boundary uses at least that many tetrahedra, since the link of each vertex has at least four triangles. The sparse hull above keeps only one pair in each row and column.

All \(m\) paired points are extreme by the first projection. A supporting line to any edge of the first polygon, applied to the first two coordinates alone, exposes exactly the corresponding segment of the hull. Thus its graph contains the entire first projection cycle. The second projection gives a second Hamiltonian cycle in the same graph. For \(m\ge5\) choose the angular perturbations so every five paired vertices are affinely independent for every permutation. Each forbidden determinant is a nonzero real-analytic function of the angles: five points can be chosen affinely independently on the product of circles, whose affine span is four-dimensional, and each of the five pairs has independent angle variables. Its zero set has empty interior. There are only finitely many determinants for each \(m\). The resulting hulls are simplicial. Euler's relation on the boundary and \(f_2=2f_3\) give \(f_3=f_1-m\).

### A lower bound from exposed edges

Write \(s,t\) for the shorter cyclic index distances in the two coordinates of a pair. Let \(a,b\) be their respective short-arc angular midpoints and \(\alpha,\beta\) the respective angular separations. In the range used below the pairs are not antipodal. Consider the function
\[
     \frac{1-\cos(\theta-a)}{1-\cos(\alpha/2)}
        +\frac{1-\cos(\phi-b)}{1-\cos(\beta/2)} .
\]
It is a constant minus a linear functional of the four hull coordinates. Both endpoints have value two. Its sublevel set of value at most two lies in a cyclic rectangle containing at most \(C_0s\) first-coordinate stations and \(C_0t\) second-coordinate stations, for an absolute \(C_0\). Indeed, on \([0,\pi]\) the cosine loss is bounded above and below by positive constant multiples of squared angular distance. The prescribed jitter compares angular arc lengths to station counts uniformly.

Condition on the two endpoint assignments. The expected number of other permutation points in the rectangle is at most \(C_0^2 st/(m-2)\). When \(st\le c m\) for a sufficiently small absolute \(c>0\), the rectangle is empty of additional points with probability at least one half. The displayed functional then exposes the edge. For each \(1\le s\le\sqrt m\) there are \(m\) unordered pairs at this first-coordinate gap for large \(m\). Their probability of a second gap at most \(\lfloor cm/s\rfloor\) is at least a fixed multiple of \(1/s\). Summing over these gaps gives \(\mathbb E f_1\ge c' m\log m\).

### An upper bound from empty rectangles

Partition the stations on each circle into 96 consecutive bins of sizes differing by at most one. Put \(h=\lceil K\log m\rceil\) for a sufficiently large constant \(K\). Except with probability \(O(m^{-6})\), every run of \(h\) consecutive stations in either circle has a match in every bin of the other circle. For a fixed run and target bin, sampling without replacement gives probability at most \((1-1/100)^h\) of a miss for all sufficiently large \(m\). Take a union bound over the \(192m\) choices. Call this the density event.

On that event, any pair of angular targets \(a,b\) has a permutation point within \(\pi/12\) of both. The first angular interval of radius \(\pi/12\) contains a run of \(h\) stations, and the second contains a full bin. Every linear support functional on the product of circles has the form
\[
       f(\theta)+g(\phi)=A\cos(\theta-a)+B\cos(\phi-b),
       \qquad A,B\ge0 .
\]
Write \(M\) for its maximum on the paired points and \(c_0=\cos(\pi/12)\). Then \(M\ge c_0(A+B)\). Consider an exposed edge and any functional exposing it. If either coefficient is zero the edge is a projection edge. Otherwise interchange the two coordinates as necessary so that \(A\ge B>0\). Both endpoints have \(f\ge(2c_0-1)A>0\); the short first-coordinate arc between them stays in the positive semicircle, where \(f\) is concave.

Suppose both index gaps exceed \(4h+10\). If the smaller endpoint value of \(g\) were at most \(B/2\), the first half of the first-coordinate arc starting at that endpoint would have \(f\ge M-3B/4\). This follows by concavity and by averaging the endpoint values of \(f=M-g\). That half-arc contains \(h\) consecutive stations in its interior, even after the angular perturbations. One matches a station within \(\pi/12\) of \(b\), giving \(f+g>M\). Thus both endpoints also have \(g>B/2\), and the short second-coordinate arc stays where \(g\) is concave.

In the angular rectangle formed by these two short arcs, the endpoints are opposite corners and \(f+g\) is strictly concave. Separability gives a sum of exactly \(2M\) at the other two corners, so one of them has value at least \(M\). The interior of the triangle spanned by that corner and the two endpoints has value greater than \(M\). Consequently it contains no other permutation point. Each of the two possible triangles contains a rectangular test box determined by the endpoint coordinates alone. For example with endpoints normalized to \((0,0),(1,1)\), use \([1/8,1/4]\times[3/4,7/8]\) on the upper side and the reverse box below. Each box contains at least \(c_1s\) rows and \(c_1t\) rank stations for all sufficiently large gaps, and excludes the endpoint stations in both coordinates.

Given the pair assignments, the probability one fixed box has no point is at most \(\exp(-c_1^2st/(m-2))\) by sampling without replacement. This probability is taken before conditioning on the density event. The implication just proved therefore bounds the probability of an edge *and* the density event by twice this quantity for pairs with both gaps large. The shorter angular and index arcs agree in the positive semicircles used here. Pairs with either index gap at most \(4h+10\) number \(O(m\log m)\) deterministically. For the remainder there are at most \(m\) first-circle pairs of each gap and, for any such pair, the probability of a specified second gap is at most \(2/(m-1)\). Thus their expected contribution is bounded by a constant times
\[
       \sum_{s,t=1}^{\lfloor m/2\rfloor}\exp(-c_2st/m)
       \le C_2 m\sum_{s=1}^{\lfloor m/2\rfloor}\frac1s .
\]
On failure of the density event the number of edges is at most \(\binom m2\). This proves the upper bound.

### How many facets can an adaptively chosen edge forest touch?

For any candidate pair \(i,j\), write \(D_{ij}\) for its edge degree in the boundary triangulation, taking zero if the edge is absent. A present edge has a circular link, so its degree counts both incident tetrahedra and choices of a third vertex making a triangle. For a cyclic first-coordinate gap \(a\) we claim
\[
      \mathbb E D_{ij}^2=O(1/a),\qquad
      \mathbb E\sum_{i<j}D_{ij}^2=O(m\log m).
\]

First consider a fixed triple with cyclic row diameter \(s\) and rank diameter \(t\), using the maximum of the three shorter cyclic distances. Conditional on its three rank values and optionally one further rank assignment, its probability of forming a triangular face *on the density event* is at most \(C\exp(-cst/m)\). For this implication use a linear functional exposing that triangular face. Both coefficients must be positive since a normal in just one coordinate exposes at most two points. The stronger coordinate is in a positive semicircle at all three points, as above.

If the weakest-coordinate cosine is greater than \(1/2\) at all three, at least two of the three pair distances are at least half the diameter in each coordinate, by the triangle inequality. Some pair satisfies both bounds. Its two test boxes above give the estimate. If either diameter is below a fixed constant, increase \(C\) to cover cases in which a box has no complete station. Otherwise all relevant row and rank counts in the boxes grow proportionally to the diameters.

For the remaining case, take an endpoint minimizing the weaker cosine, which is at most \(1/2\). One of the other endpoints has stronger-coordinate distance at least half the stronger-coordinate diameter \(w\). On the first half of this angular arc the stronger term is at least the maximum minus \(3/4\) of the weaker coefficient. Thus a whole coarse bin of the weaker coordinate has no matches in a run of at least \(c'w-O(1)\) stronger stations. The possible runs come from the at most six ordered endpoint pairs, and the target bin has at most 96 choices. Even given four assignments the probability is at most \(C'\exp(-c''w)\), by sampling without replacement on the other stations. This implies the stated bound since \(w\) is \(s\) or \(t\) and \(st/m\le\min(s,t)\). This argument handles small and large gaps without a logarithmic cutoff.

Given fixed rows \(i,j,h,l\) with all four distinct, write \(s_h,s_l\) for the row diameters of the triples containing \(i,j,h\) and \(i,j,l\), and \(t_h,t_l\) for their rank diameters. The conditional probability of **both** faces on the density event is at most \(C\exp[-c\max(s_ht_h,s_lt_l)/m]\); the two tests need no independence. Fix the rank of \(i\). Let \(x,y,z\) be the cyclic rank distances to \(j,h,l\) respectively. Each distance has at most two possible rank values. The maximum in the exponent is at least
\[
 \big[\max(s_h,s_l)x+s_h y+s_l z\big]/3 .
\]
Average over the other three ranks using the uniform probability \(1/[(m-1)(m-2)(m-3)]\) of each ordered triple. Summing three geometric series bounds the joint probability by \(C/[\max(s_h,s_l)s_hs_l]\). The corresponding one-face estimate, using the distances from \(i\) to \(j,h\), is \(C/s_h^2\).

To sum over third vertices, write \(r_h,r_l\) for their cyclic row distances from \(i\), with at most two choices at each radius. One has \(s_h\ge\max(a,r_h)\) and likewise for \(l\). Order \(r_h\le r_l\) and double the bound. When both radii are at most \(a\), the contribution is \(O(a^2/a^3)\). The rest is bounded by a constant times
\[
     \sum_{r>a}\frac{1+\log(r/a)}{r^2}=O(1/a).
\]
The diagonal terms \(h=l\) contribute \(O(1/a)\) from the one-face estimate. Off the density event \(D_{ij}^2\le m^2\); its exceptional probability was chosen small enough to absorb this term. This proves the claim.

As a first consequence, all tetrahedra touching an edge of cyclic jump at most \(d\) in either register number \(O(m\log(d+1))\) in expectation, since \(D_{ij}\le D_{ij}^2\). A stronger bound allows the actual edge set to be selected *after* seeing the hull. For any family of at most \(b\) selected edges, Cauchy–Schwarz and the second moment bound show that the expected maximum number of touched tetrahedra is at most
\[
       \mathbb E\sqrt{b\sum_{i<j}D_{ij}^2}=O(\sqrt{b m\log m}).
\]
In particular, a spanning forest touches only \(O(m\sqrt{\log m})\) tetrahedra in expectation. Every program that changes only the originally incident tetrahedra of \(o(m\log m)\) selected edges leaves \(\Omega(m\log m)\) tetrahedra with probability tending to one. For the last assertion apply Markov to the touched count and use the high-probability lower count below. This is a restriction on the support of a replacement. A sequence which changes the later edge links or cuts out additional regions needs its own accounting.

### How much information survives in unmarked spheres

By Markov's inequality at least half the permutations have \(f_1\le C m\log m\). Fix the unmarked graph of one such hull. Each of its two directed Hamiltonian cycles chooses one successor per vertex, so the number of choices with their initial vertices is at most
\[
     m^2\prod_v\deg(v)^2\le m^2(2f_1/m)^{2m}.
\]
The two rooted directed cycles specify the permutation by comparing the positions of the same vertex. This gives the claimed lower bound on distinct spheres, even allowing automorphisms. There are \(O(m\log m)\) possible sizes in the stock, so a single size retains the bound after a polynomial loss.

There are at most exponentially many shellable simplicial three-spheres by their tetrahedron count. The same obstruction covers arbitrary straight triangulations of a convex four-polytope boundary: radial projection from its interior realizes each tetrahedron as a geodesic simplex of the standard unit three-sphere, and the geometric counting theorem gives at most \(C^N\) such combinatorial types at \(N\) tetrahedra. Thus the logarithmic tetrahedron charge is the right scale for retaining a factorial-order stock by convex sparse hulls. For a superexponential lower bound the output would need to leave these classes while retaining the two cycle orders or a sufficient part of their information. [Benedetti–Ziegler on locally constructible spheres](https://arxiv.org/abs/0902.0436) · [Adiprasito–Benedetti on geometric triangulations](https://ems.press/journals/aihpd/articles/16946)

In particular, the chance that a uniform input has fewer than \(c m\log m\) facets is exponentially small in \(m\log m\) for a sufficiently small \(c>0\). If the shellable-sphere bound has base \(A>1\), there are at most \(\exp[(c\log A+o(1))m\log m]\) sphere types up to that cutoff. The cycle-pair bound costs only \(\exp(O(m\log\log m))\) readings per type, and there are \(m!\) equiprobable inputs. Take \(c\log A<1\).

The [exact small-hull check](verify_paired_polygon_hulls.py) enumerates facets using integer orientation determinants, recovers both projection cycles, and verifies the boundary face counts.
