# Counting full-cycle barbell fillings near the inverse permutation

Take any [full-cycle barbell action](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md#exact-test-when-the-first-permutation-is-a-full-cycle) on d sheets. Let X be the full cycle, Y the extension, Z the restricted permutation and \(r=d-c(XZ)\), counting fixed points in c. Let h be the binary first Betti number of its native height presentation. The number of unlabelled actions with \(r\le R,\ h\le H\) is at most
\[
                  \exp\{O(d+(R+H)\log(2+R+H))\}.
\]
The constant is absolute. All sphere actions in this family with \(r=O(d/\log(2+d))\) have exponential inventory. This sums over all their restricted permutations and includes arbitrary natural symmetric images. In a planar action \(r=c(Z)-1\).

For a specific application take the numerical Z fixing 0 and cycling all other sites backwards. On degrees \(12g-1\) it admits \(\exp((d/12)\log d-O(d))\) distinct planar extensions as a lower bound, and generates the natural \(S_d\) together with X. Here \(XZ\) is one transposition. The present bound gives at most \(\exp(O(d))\) sphere completions over that exact same prescribed action. [Factorial construction](a-factorial-planar-fibre-over-one-full-symmetric-barbell-action.md)

## A graph read from the two permutation powers

With ordinary function composition put \(T=X^{-1}Y,\ U=X^{-1}T\). Then
\[
 X=TU^{-1},\qquad Z=U^{-1}T^2,\qquad XZ=T(U^{-2}T^3)T^{-1}.
\]
Consequently \(a=T^3\) and \(b=U^2\) disagree at a set D of at most \(2r\) sites. Every a-cycle disjoint from D is the identical directed b-cycle, and conversely.

Make one vertex for each T-cycle and each U-cycle. The slots of a T-vertex are its one or three a-cycles. The slots of a U-vertex are its one or two b-cycles. For each common cycle avoiding D join its two slots by one ordinary edge. On the remaining sites take the orbits of \(\langle a,b\rangle\). For each such orbit introduce a new vertex and join it to the slot of each a-cycle and each b-cycle it contains. There are at most \(2|D|\le4r\) of these last incidences, as each exceptional cycle meets D. The graph is connected because the permutation orbits of T and U together contain the full X-cycle. Its size is linear in d.

Every binary circulation on the ordinary subgraph gives a different binary character of the native group. Extend its edge values by zero on the added incidences. Put \(v_i\) equal to the value on its common cycle if ordinary, and zero at exceptional sites. At a U-vertex with two slots their values are equal by the circulation condition, while at a one-slot vertex the value is zero. Hence \(v_{Uj}=v_j\). At each T-vertex one has \(v_i+v_{Ti}+v_{T^2i}=0\), also in the one-slot case. Together these give \(v_{Zi}=v_i+v_{Ti}\), the native rows in characteristic two. A nonzero circulation is nonzero on some sheet. Spherehood forces the ordinary subgraph to be a forest. The cycle rank of the entire graph is at most \(h+4r\), by restoring the exceptional incidences.

## Reconstruction cost

Record the graph with vertex types, slot order under T or U, and ordinary or exceptional edges. An arbitrary cyclic order can be selected at the additional vertices. A connected graph with a rotation system, \(O(d)\) edges and cycle rank j has inventory at most \(\exp(O(d))(2j-1)!!\), with the factor one at zero. Record a rooted spanning plane tree, distribute the \(2j\) free ends in order in its corners, and pair them. Trees, end distributions and fixed-alphabet marks cost \(\exp(O(d))\).

For each a- and b-slot record its cycle length. The lengths on each side sum to d. Number each such circle from an arbitrary chosen origin in its direction. T takes an a-circle to the next slot by a translation since it commutes with a, so one offset specifies each arrow between successive slots. Likewise U on b-circles. Ordinary common circles need one offset each to identify their two numberings. All lengths and offsets cost at most exponentially in d, by compositions and the product bound \(\prod \ell_i\le2^{\sum\ell_i}\).

For the exceptional sites mark D in both circle systems, again at exponential cost. Delete every arrow starting at a member of D in both permutations. The remaining directed graphs agree on the actual sheets. Inside the exceptional circles these are lists of directed paths, one per deleted arrow, allowing a path of one site. Matching the two lists costs at most \(|D|!\). Equal lengths and directions then identify every site, including each isolated site. This recovers T,U up to simultaneous relabelling, hence X,Y as well. The estimates give the stated exponent. Naming the full numerical X adds at most a factor d. The argument allows arbitrary orders of T and U.

The [checker](verify_barbell_cycle_defect_bound.py) computes the graph independently of the binary height matrix and checks connectivity, the cycle-rank inequality and equality of the two cut path systems. It tests every named Y through degree seven, including nonplanar restrictions. The estimates hold at all degrees.
