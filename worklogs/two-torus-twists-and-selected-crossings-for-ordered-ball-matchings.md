# Two torus shears and ordered ball matchings

## A two-twist construction with fixed ambient markings

Let \(2\le d\le k\), with \(d\mid k\). Split the output order into \(d\) consecutive blocks of size \(k/d\). Let \(\mathcal F_{k,d}\) consist of the permutations for which the inputs assigned to each block occur there in increasing order. Then
\[
|\mathcal F_{k,d}|=\frac{k!}{((k/d)!)^d}.
\]
For \(d\to\infty\) and \(d=o(k)\), this has log cardinality \((1-o(1))k\log d\). Taking \(d\) to grow slowly makes this a thin subclass of \(S_k\).

**Theorem.** On a fixed standard Heegaard torus in \(S^3\), two oriented simple core paths with fixed starts admit every matching in \(\mathcal F_{k,d}\) by selecting \(k\) of their projected crossings. The complete diagram has \(kd+1\) crossings. The two paths, their starts, the complementary solid tori and the meridian markings of those solid tori are independent of the matching.

**Proof.** Use coordinates \(\mathbb R^2/\mathbb Z^2\) supplied by the two meridians. Take the horizontal curve and the curve of slope vector \((d,Q)\), where \(Q=kd+1\). The latter is primitive and is the image of the vertical curve under a horizontal twist of power \(d\) followed by a vertical twist of power \(k\), choosing signs to give positive shears. These twists specify a curve on the fixed interface. Neither complementary solid torus needs to be reglued.

Index crossings by horizontal order \(x=0,\ldots,Q-1\). Crossing \(t\) in the second curve's order has horizontal index \(dt\bmod Q\). Since \(d(-k)\equiv1\bmod Q\), the second index is \(t=-kx\bmod Q\). These formulas follow directly by parametrizing the second curve by \(s\mapsto(ds,Qs)\).

For each input \(i=0,\ldots,k-1\), choose a digit \(j_i\in\{0,\ldots,d-1\}\) and retain crossing
\[
x_i=di+j_i.
\]
The first curve visits these in input order, for every digit assignment. On the second curve their indices are
\[
t_i=i-kj_i\pmod Q.
\]
For each digit, these lie in a private interval of length \(k\), increasing with \(i\). Starting at index zero, the digit intervals occur in the fixed order \(0,d-1,d-2,\ldots,1\). Assign those digits to the output blocks in that order. Every desired permutation now specifies one digit per input, and its two induced linear orders are exactly the required orders.

Cut a small open segment out of each closed curve immediately before its zero crossing, avoiding all crossings. Push the two resulting paths to opposite levels of a torus collar. At each retained crossing join the levels by a vertical interval. These intervals are pairwise disjoint and meet the paths only at their ends. This gives the embedded graph of two ordered paths joined by matching edges. The fixed cuts retain the starts even after the coordinate labels are forgotten. ∎

## A sharp crossing inequality, including for variable slopes

Let \(D_k(Q_0)\) count the distinct ordered \(k\)-matchings obtainable by this selection procedure from **any** two primitive straight torus curves with at most \(Q_0\) transverse crossings. Allow arbitrary starts and directions on both curves. For \(Q_0\ge k\),
\[
D_k(Q_0)\ \le\ 4Q_0^4\binom{Q_0}{k}.
\]

Indeed, at determinant \(q\) a change of lattice basis makes the first curve horizontal and the second vector \((a,q)\), with \(a\) a unit modulo \(q\). Translation of the origins only changes cyclic starts. There are at most \(q\) multipliers, \(q^2\) pairs of starts, four direction choices and \(\binom qk\) retained subsets. Summing over \(q\le Q_0\) gives the inequality. The coordinate change here only counts possible orders. It requires no extension over either marked solid torus.

Consequently, for an absolute \(c>0\), an exponentially small fraction of \(\mathcal F_{k,d}\) can be represented with \(Q_0\le ckd\). In fact
\[
|\mathcal F_{k,d}|\ge(d/e)^k,\qquad
\binom{Q_0}{k}\le(eQ_0/k)^k,
\]
so the fraction is at most \(4Q_0^4(e^2c)^k\). Taking \(c<e^{-2}\) proves the claim, since \(d\le k\). Thus \(kd+1\) is optimal up to an absolute factor even for representing a typical member of this thin family. The standard primitive-slope description underlying the count is given in [Farb and Margalit, *A Primer on Mapping Class Groups*, §1.2](https://www.nzdr.ru/data/media/biblio/kolxoz/M/MD/Farb%20B.%2C%20Margalit%20D.%20A%20primer%20on%20mapping%20class%20groups%20%28PUP%2C%202011%29%28289s%29_MD_.pdf) .

## Extracting the ordered ball from a sphere mesh

A size-N triangulated sphere carrying the two disjoint marked paths and the selected matching arcs gives a registered tangle ball of size O(N). Connect the starts of the paths by an arc avoiding the graph in its interior, using a simple path in the tetrahedral dual graph and short endpoint segments. Its chart costs O(N). The joined path has a regular neighbourhood which is a ball with ball exterior. Trim the matching arcs at its frontier. Draw a longitudinal track on the frontier through their terminals in the order of the joined path, and a disjoint return track. At each path vertex there is at most one matching direction to visit. Each path edge has a product tube. The vertex link charts and edge tube charts have linear total incidence. The two tip disks close the tracks into the required ordered terminal circle. Disk-to-fan collars supply the standard boundary triangles. This adapts the [single-path extraction](expanding-matchings-and-recoverable-sphere-surgery.md).

Consequently a relative sphere mesh of subentropy size for the opposite levels would suffice without a further price for exposing the ports. A uniform thin subclass uses packets of d inputs with each digit occurring exactly once per packet, giving (d!)^(k/d) choices. In the output each digit block lists the packets in their original order. The open estimate is the size of a three-dimensional mesh carrying just the selected vertical segments.
