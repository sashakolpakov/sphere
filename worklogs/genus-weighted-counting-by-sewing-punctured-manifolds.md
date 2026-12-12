# Counting by sewing punctured manifolds with the tetrahedra, vertices and handles weighted

Let \(F(N,V,b)\) count unlabelled closed generalized triangulations of \(M_b=\#^b(S^2\times S^1)\) with \(N\ge1\) tetrahedra and \(V\) vertices, with \(M_0=S^3\). Suppose every sufficiently large input with \(3b<N-V\) admits a connected punctured copy as described below, recoverable up to \(\exp(O(N))\) choices. If it uses \(n=O(N)\) tetrahedra and has \(p\) spherical boundary components, a uniform estimate \(N-n+ap\ge\delta N\) for some fixed \(0\le a<3\) and \(\delta>0\) would imply \(\sum_V F(N,V,b)\le C^N N^b\). This includes the exponential bound for spheres. The geometric estimate is open. The [two-disk construction](#two-disk-registrations-for-every-spherical-boundary-chart) proves this implication for arbitrary triangulated boundary spheres. Sewing whole spheres first gives the simpler coefficient \(a<3/2\).

**Required geometric reduction.** Fix \(0\le a<3/2,\ 0\le\theta<1,\ \delta>0,\ \kappa\ge1\), and \(h<\infty\). For all sufficiently large \(N\) and \(3b<N-V\), suppose each input admits a connected triangulated copy \(K\) of \(M_b\) with \(p\ge0\) open balls removed. Write \(1\le n\le\kappa N\) and \(V_K\) for its tetrahedron and vertex counts. Its boundary components must be genuine, mutually vertex-disjoint triangulated spheres. Let \(v_j\) count the vertices on the \(j\)-th sphere. Require
\[
   N-n+\theta\left(V_K-V-\tfrac12\sum_{j=1}^p v_j\right)
               +a\max(0,p-1)\ \ge\ \delta N.                  \tag{1}
\]
At fixed \(N,V,b\), each unmarked \(K\) may occur for at most \(\exp(hN)\) input isomorphism classes, including all restoration records. Shapes, orientations and multiplicities of the boundary spheres may vary freely.

In particular, removing a fixed fraction of the tetrahedra suffices by taking \(a=\theta=0\). With \(\theta=0\), one may instead spend any fixed amount below \(3/2\) additional tetrahedra per hole, provided the uniform linear margin in (1) is met. If the original vertices are retained and all boundary vertices are new, then \(V_K-V\ge\sum v_j\). A triangulated sphere has at least three vertices by Euler's formula. Thus the allowed price from the two terms together can approach three additional tetrahedra per hole in that setting.

**The cost of the chart types.** Choose one such core per input and orient it. Group inputs by \(n,V_K\) and the multiset of oriented boundary sphere types. Write \(p_i\) for the multiplicity of type \(i\) and \(f_i\) for its face count. There are at most \(A^f\) oriented sphere charts of size \(f\) for an absolute \(A\), by the rooted planar map encoding. Generalized surface tables can also be encoded by a fixed derived subdivision with the original cells marked. The total boundary size \(\sum_i p_i f_i\) is at most \(4n\). A list of the codes in a fixed sorted order, with their lengths, costs \(O(n)\) bits, so the number of groups is \(\exp(O(N))\).

Use natural logarithms and suppose \(p>0\). Choose \(c\) so that the masses \(\exp(-cf_i)\) over all oriented types sum to at most one. For the empirical distribution \(P_i=p_i/p\), the entropy inequality gives
\[
             pH(P)\le c\sum_i p_i f_i\le4cn .
\]
Consequently \(\log\prod_i p_i!\ge p\log p-O(n)\), by \(\sum_i p_i\log p_i=p\log p-pH(P)\) and \(p=O(n)\).

**Two independent inputs.** Pick a largest group and consider every ordered pair of its inputs, allowing equality. Take the first oriented core and reverse the orientation of the second. For each original type \(i\), choose any bijection between its two sets of \(p_i\) holes. Use one simplicial identification reversing the induced boundary orientation for each matched pair. Reflection of the second core ensures existence even for chiral charts of odd multiplicity. The first sewing is a connected sum of the capped manifolds with the remaining holes retained. Each later sewing of two spheres in one connected component adds a handle. Indeed the two capped balls and a joining arc have a ball neighbourhood, and the replacement inside it is a punctured \(S^2\times S^1\). The result is \(M_{2b+p-1}\), with \(2n\) tetrahedra and \(V'=2V_K-\sum_j v_j\) vertices.

Mark the union of the seam triangles, one of at most \(2^{4n}\) subsets of the target faces. Cutting the disjoint embedded spheres recovers the two cores and which components of their boundaries were mated. Swapping the cores costs at most two. On a pair of fixed representatives, two bijections giving isomorphic marked outputs differ by core automorphisms and a possible swap. Each core has at most \(24n\) automorphisms because the image of one tetrahedron with its vertex bijection propagates across the connected interior dual graph. Choosing or forgetting the orientations also costs a constant. The cores have at most \(\exp(2hN)\) ordered input preimages. This justifies counting independent hole bijections without assigning free names to holes.

Including the number of groups, for the parameters of the largest group this gives
\[
       F(N,V,b)^2\le\exp(O(N))\, F(2n,V',2b+p-1)/p^p
            \qquad(p>0).                                      \tag{2}
\]
If \(p=0\) in that group, a single input gives \(F(N,V,b)\le\exp(O(N))F(n,V_K,b)\). The earlier [sparse socket construction](sparse-socket-sums-and-the-rank-cost.md) sews holes in one prescribed family. The independent inputs here allow arbitrarily different holes in any single core.

**Iteration.** Write \(Y=\log F(N,V,b)-b\log N\) for a nonempty entry. The [all-manifold estimate](../sharp-multiscale-planar-links.md) gives \(Y\le c_0N\) whenever \(3b\ge N-V\); enlarge \(c_0\) to cover all small sizes. For a low-rank entry put
\[
 L=N-\theta V-2ab\ \ge\ (1-2a/3)(N-V)+(1-\theta)V
                    \ \ge\ \ell N,\qquad
              \ell=\min(1-2a/3,1-\theta)>0.
\]
Also \(L\le N\). Use \(X=Y/L\) on these entries. For \(p>0\), subtracting \(2b\log N\) in (2), the terms beyond the target \(Y'\) are \(p\log(2n/p)+2b\log(2n/N)-\log(2n)\). They sum to at most \(2n/e+2b\log(2\kappa)=O(N)\). For \(p=0\) the corresponding term \(b\log(n/N)\) is at most \(b\log\kappa=O(N)\). If the target is high-rank or small, its \(Y'\) is \(O(N)\), whence \(X=O(1)\).

For a large low-rank target define \(L'\) using its own counts. When \(p>0\),
\[
 \tfrac12 L'=n-\theta(V_K-\tfrac12\sum_j v_j)-2ab-a(p-1).
\]
Thus (1) gives \(L'/2\le L-\delta N\le(1-\delta)L\). At \(p=0\), the same conclusion holds with \(L'\) in place of \(L'/2\). One may decrease the positive \(\delta\) to be less than one. Consequently every sufficiently large \(X\) has a nonempty successor with
\[
               X\le A_0+\rho X',\quad 0<\rho\le1-\delta,
                       \qquad N'\le2\kappa N                   \tag{3}
\]
for a fixed \(A_0\). All constants depend only on the reduction constants. Take \(B\ge\max(0,A_0/\delta)\) large enough to cover small entries and the high-rank successor case. If \(X>B\), then \(X'-B\ge(X-B)/(1-\delta)\). Every successive entry thus remains eligible for (3). After \(t\) steps this excess grows geometrically, whereas the all-manifold estimate bounds \(X_t\) above by \(\ell^{-1}[c_0+\tfrac13(\log N+t\log(2\kappa))]\). This contradiction proves \(Y=O(N)\) at all entries. Summing over \(V\le4N\) gives the stated conclusion.

**Ordinary induction for balanced shapes.** In the special case \(n\le(1-\delta)N\), if the oriented shapes already admit an orientation-reversing pairing within a single core, each self-mirror type with \(s\) holes contributes \((s-1)!!\) pairings and each balanced chiral pair with \(q\) holes of either orientation contributes \(q!\). The same entropy estimate gives \(\exp(-O(n))p^{p/2}\) pairings. Sewing gives \(M_{b+p/2}\) on \(n\) tetrahedra, and ordinary induction gives \(C^N N^b\) since \((n/p)^{p/2}\le e^{n/(2e)}\). At \(p=0\) the factor is one.

**One-step vertex estimate.** Applying the all-manifold estimate at the exact \(V'\) in (2), dividing by two and using \(p\log(n/p)\le n/e\) bounds the logarithm of the input population at given core parameters by
\[
            O(N)+\tfrac13\left(n-V_K+\tfrac12\sum_j(v_j-3)\right)\log n .
\]
The same expression holds at \(p=0\). This single step only requires a closed orientable manifold output and therefore also applies across different source manifold types. The reconstruction hypothesis is then taken across that whole source population.

For an honest simplicial input \(T\) on \(N\) tetrahedra and \(V\) vertices, let \(P(T)\) maximize \(\sum_x(3f_x-2)/4\) over sets of vertices at mutual graph distance at least three, where \(f_x\) is the triangle count of the link. Their closed stars are vertex-disjoint embedded cone balls. Their punctured complement recovers the original table by coning each boundary. Here \(V_K=V-p\), \(n=N-\sum_x f_x\), and \(v_x=2+f_x/2\). The bracket in the display is exactly \(N-V-P(T)\) for a maximizing set. Every boundary triangle uses a facet of a remaining tetrahedron, so \(N-n\le4n\). Replacing \(\log n\) by \(\log N\) costs \(O(N)\). Thus the number of closed orientable simplicial triangulations with fixed \(N,V\) and \(P(T)\ge A\) has logarithm at most
\[
              O(N)+\tfrac13(N-V-A)\log N .
\]
There are only \(\exp(O(N))\) chart profiles and \(O(N)\) possible quarter-integer credits. Choosing vertices of minimum random priority in their closed graph-distance-two neighbourhoods gives \(P(T)\ge\sum_x(3f_x-2)/(4|B_2(x)|)\). At maximum graph degree \(D\), one has \(|B_2(x)|\le1+D^2\), \(4\le f_x\le2D-4\), and \(\sum_x f_x=4N\). This yields \(P(T)\ge 5N/((D-2)(1+D^2))\).

The unproved requirement is the reversible size estimate (1) for *all* sufficiently large low-rank tables, including one-vertex inputs and the tables reached after sewing. Removing open parameter tetrahedra can identify the vertices of the proposed boundary spheres and can create positive genus in an old vertex link after sewing. The one-step estimate for honest vertex stars applies without an iteration assumption. Sewings can merge neighbours of removed vertices and produce generalized triangulations, so the same packing bound need not hold at the next input.

## A single cycle of folded spherical holes

There is a separate criterion with \(0\le a<3\), \(0\le\theta<1\) and \(L=N-\theta V-a b\). Keep the hypotheses on \(n,\kappa,h,\delta\) and restoration multiplicity above, including \(n\ge1\). For \(p>0\) require each boundary component of \(K\) to have the following genuine spherical chart. It consists of two one-triangle disks, each a cone on the same one-vertex equatorial circle. Each disk has its own true apex, distinct from the rim vertex. The \(p\) components have mutually disjoint vertex sets. Orient the core and identify each boundary with one oriented model, with its disks distinguished as positive and negative and its rim coherently parameterized. Require

\[
 N-n+\theta(V_K-2p+1-V)+a(p-1)\ \ge\ \delta N.
\]

For \(p=0\) require \(N-n+\theta(V_K-V)\ge\delta N\). If the appropriate reduction is available for every sufficiently large low-rank input, the conclusion is again \(\sum_VF(N,V,b)\le C^N N^b\).

For \(p>0\) choose an oriented cycle \(\pi\) on all holes. Glue the positive disk of \(i\) to the negative disk of \(\pi(i)\) by their common model, respecting the rim parameter. This reverses the induced disk orientations. All former rims become one circle. The \(p\) paired disks are the pages around that circle, in cyclic order with identity return on the rim. A regular neighbourhood is the neighbourhood of \(p\) disk pages of the standard disk open book of the unknot in \(S^3\). Explicitly, each closed sector between successive pages, with its two copies of the equator identified, is a ball, and truncating its interior leaves the corresponding boundary sphere of the neighbourhood. For \(p=1\) the page neighbourhood is a ball. Thus the neighbourhood is a sphere with \(p\) balls removed and attaches to a collared copy of \(K\) at its \(p\) boundary spheres. The first joining forms a connected sum and the next \(p-1\) add \(S^2\times S^1\) factors. The closed table represents \(M_{b+p-1}\). The \(2p\) apices merge in pairs and the \(p\) rim vertices merge into one, giving precisely \(V'=V_K-2p+1\) vertices and \(n\) tetrahedra.

Mark the seam triangles and their bank directions. Cut all marked face pairings simultaneously and rebuild the edge and vertex classes using the remaining face maps. This recovers the old disks and their distinct rims even though the seams meet along a circle in the closed output. On fixed representatives one reads the cycle from the old mate pairs. The \((p-1)!\) cycles are subject to at most the \(24n\) core automorphisms and exponentially many finite markings and input restorations. Grouping by the numerical parameters as above gives, for the largest group,

\[
 F(N,V,b)\le e^{O(N)}\frac{F(n,V_K-2p+1,b+p-1)}{p^p}\qquad(p>0).
\]

For \(p=0\), use \(F(N,V,b)\le e^{O(N)}F(n,V_K,b)\). The one-step all-manifold estimate at positive \(p\) has logarithm at most \(O(N)+(n-V_K-p-1)\log n/3\), since \(p\log(n/p)\le n/e\).

For iteration subtract \(b\log N\). At \(p>0\) the extra term beyond the successor's \(Y'\) is \(p\log(n/p)+b\log(n/N)-\log n\le O(N)\). At \(p=0\) it is \(b\log(n/N)\le O(N)\). On low-rank inputs \(L\ge(1-a/3)(N-V)+(1-\theta)V\ge\min(1-a/3,1-\theta)N\). In both cases the geometric hypothesis gives \(L'\le L-\delta N\). The same iteration of \(Y/L\) therefore applies with successor size at most \(\kappa N\). The stronger per-hole credit depends on the specified folded chart and the uniform reversible reduction.

## Two disk registrations for every spherical boundary chart

The per-hole coefficient \(a<3\) also works for arbitrary boundary shapes using two independent inputs. In each oriented sphere type choose one simple edge circle of length \(\ell_i\le3\). A loop edge gives length one, two parallel edges between distinct vertices give length two, and in the remaining simple one-skeleton any triangular face gives length three. The surface manifold condition makes the first two circles embedded as well. Each circle separates the sphere into two actual triangulated disks. Fix the circle coordinates, the two disk roles, and an identification of every boundary occurrence with its oriented chart representative. Write \(s\) for the number of occupied types, \(p_i\) for their multiplicities, and \(v_i\) for their vertex counts.

For \(p=\sum_i p_i>0\), group two independent inputs as in (2) and reverse the orientation of the second core. At each type, pair copies of the first disk across the two cores by any bijection and pair copies of the second disk by a second bijection whose relative permutation is a single \(p_i\)-cycle. Use the fixed chart coordinates for all gluings. There are \(p_i!(p_i-1)!\) choices at this type, including one when \(p_i=1\). The entropy estimate above and \(\sum_i\log p_i\le p\) give at least \(p^{2p}\exp(-O(n))\) total choices.

All \(2p_i\) old circles of that type become one circle with identity coordinate return. The paired disks form \(2p_i\) pages with a single cyclic order about it. A regular neighbourhood of this book is \(S^3\) minus \(2p_i\) open balls. Indeed the local sectors round the binding are the cyclic alternation determined by the two bijections. The intervening regions in a collar of the old boundaries have one outer sphere for each of the \(2p_i\) old spheres: on each shore its two disks meet along the old circle. Equivalently this oriented binding and its cyclic disk pages give the regular neighbourhood of \(2p_i\) fixed pages of the disk open book of the unknot. In particular the gluing produces a manifold along the binding, including a one-edge binding. The two collared cores and the \(s\) book neighbourhoods form a connected graph of pieces joined along \(2p\) spheres. Its cycle rank is \(2p-s-1\), so the result represents \(M_{2b+2p-s-1}\).

Away from the circle, each chart vertex is identified in pairs. At each of the \(\ell_i\) circle vertices, all \(2p_i\) copies become one. Thus the target has \(2n\) tetrahedra and exactly
\[
         V'=2V_K-\sum_i p_i(v_i+\ell_i)+\sum_i\ell_i .
\]
Mark the seam triangles and the binding edges. Unpair all marked faces simultaneously and recalculate vertex and edge equivalence classes from the remaining face maps. This recovers the two original cores even at a shared binding. For fixed representatives their seam face mates recover both disk bijections, up to the two core automorphisms and a possible swap. The fixed disk coordinates used in construction need not be supplied separately in the inverse: an isomorphism on the cut cores determines the permutation of their old boundary components and their disk subsets. The seam and binding roles cost \(\exp(O(n))\). Consequently the largest group satisfies
\[
     F(N,V,b)^2\le \exp(O(N))\,
              F(2n,V',2b+2p-s-1)/p^{2p}.                       \tag{4}
\]

For \(0\le a<3,\ 0\le\theta<1\), use \(L=N-\theta V-ab\). It is at least \(\min(1-a/3,1-\theta)N\) on the same low-rank range. The precise required discount at \(p>0\) is
\[
 N-n+\theta\left(V_K-V-\tfrac12\sum_i p_i(v_i+\ell_i)
                              +\tfrac12\sum_i\ell_i\right)
             +a\left(p-\tfrac{s+1}{2}\right) \ \ge\ \delta N .  \tag{5}
\]
The left side equals \(L-L'/2\). At \(p=0\) use the one-copy condition \(N-n+\theta(V_K-V)\ge\delta N\). To apply (3), the terms beyond the successor's \(Y'\) in (4), after subtracting \(2b\log N\), are \(2p\log(2n/p)+2b\log(2n/N)-(s+1)\log(2n)\), bounded above by \(O(N)\). This proves the same endpoint implication under (5).

In fact \(s=O(n/\log(n+2))\) uniformly. The \(s\) distinct oriented types with the uniform distribution have entropy \(\log s\), and their total size is at most \(4n\); hence \(s\log s=O(n)\) by the same chart code. When \(s>\sqrt n\) this gives the claim, and when \(s\le\sqrt n\) the claim holds directly. Consequently with \(\theta=0\) it suffices for arbitrary charts to have \(N-n+ap\ge\delta N\) at \(p>0\): the lost \(a(s+1)/2\) is \(o(N)\) since \(n\le\kappa N\). The geometric reduction providing this gain for all eligible inputs remains open.
