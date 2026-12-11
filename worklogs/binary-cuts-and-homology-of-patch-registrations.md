# Binary cuts and the homology cost of registering patch bundles

Use the split bundle graph \(G\) from the [meridian patch decoder](patch-potentials-and-external-bundles.md). Its \(W\) vertices are split patches, and its edges are external red bundles. Attach one triangle on each good three-patch triple to form \(Y\), with \(C\) connected components. Take any binary tree whose leaves are the individual vertices of \(G\). At an internal node its leaf set \(U\) is split into its two children \(A,B\). Write \(Y[U]\) for the induced subcomplex and use homology over any fixed field.

The following is an all-size upper bound on the number of initial bundle registrations needed by the ordinary triangle-closure decoder:
\[
 s_{\mathcal T}= W-C+
 \sum_{U=A\sqcup B}
  \dim\frac{H_1(Y[U])}
  {\operatorname{im} H_1(Y[A])+\operatorname{im} H_1(Y[B])}.
 \tag{1}
\]
In particular one can minimize this expression over hierarchies depending on the unknown diagram. The decoder needs only the marked seed end classes and their pairing. It does not need the tree, its leaf labels or the induced complexes.

At \(U\) let \(M_U\) have a vertex for each bundle crossing from \(A\) to \(B\), and one edge for each good triangle in \(Y[U]\) with two crossing bundles, joining those two vertices. Register one crossing bundle in each connected component of \(M_U\), including isolated vertices. Once both children's internal bundles are registered, the triangle representing an edge of \(M_U\) has its same-child bundle registered. From either registered crossing bundle, the usual triangle implication installs the other one, with its actual spot and port correspondence. Induction from the leaves thus proves sufficiency for the collected seed set. Seed edges at different nodes are distinct, since each bundle crosses just its endpoints' lowest common ancestor.

To count these seeds, put height zero on the vertices in \(A\) and height one on those in \(B\), extending linearly over each simplex of \(Y[U]\). The midlevel is precisely the graph \(M_U\). The lower and upper closed half-spaces retract onto \(Y[A]\) and \(Y[B]\), and their intersection is the midlevel (or use slightly widened halves). The Mayer–Vietoris sequence gives
\[
 \#\pi_0(M_U)=
   \#\pi_0(Y[A])+\#\pi_0(Y[B])-\#\pi_0(Y[U])
   +\dim\frac{H_1(Y[U])}
   {\operatorname{im}H_1(Y[A])+\operatorname{im}H_1(Y[B])}.
\]
This includes an empty midlevel with component count zero. Summing telescopes the three component terms to \(W-C\), proving the exact cost of this choice of seeds in (1).

**Which edges can supply a seed.** For every node \(U\), each nonempty component of \(M_U\) contains an edge of \(G\) that either is traversed by a bad blue curve or lies in a good three-patch triangle with third vertex outside \(U\). To prove this, put value \(+1\), oriented from \(A\) to \(B\), on exactly the crossing bundles in the component and zero elsewhere. In each good triangle inside \(U\) its two crossing sides either both occur in this component with opposite traversal or both lie outside. A good triangle leaving \(U\) has at most one side in the component, and cannot have any unless one of the required outside-third-vertex witnesses exists. Good circuits using fewer than three patches project to zero. Without a bad-bundle witness, the cochain also annihilates every projected bad column. This contradicts full row rank of the projected meridian matrix over the rationals. In particular every component of the root midlevel contains an actual bad bundle, for *every* bipartition of the split vertices. At a proper node the external triangle alternative is essential to this argument.

Knowing the bad bundles at the root does not in general start a top-down reconstruction. To propagate from a known crossing edge along one midlevel edge requires the *same-child side* of that triangle as a second registration. Conversely, to recover a child's exposed side from a triangle reaching its exterior, one needs *both* of that triangle's crossing sides. The rank statement guarantees a witness, not this second registration. The [actual sphere patch with stalled triangle closure](simply-connected-patch-block-with-stalled-triangle-registration.md) has all bad bundles marked and no good face with two marked sides. Formula (1) uses the bottom-up induction instead.

**Counting cost.** For a class of size-\(N\) tables admitting charts with fixed bounds \(D\) on red degree and \(B\) on patch size after normalization, the known planar chart, auxiliary inverse data, and all local subset/serial records take \(O_{D,B}(N)\) bits. On tables admitting any hierarchy with (1) at most \(j\), the seed end subsets can also be marked in \(O_{D,B}(N)\) bits, and their pairing has at most \(2^j j!\) possibilities. Thus the count is at most \(C_{D,B}^N 2^j j!\) after increasing the constant. In particular \(j\log(2+j)=O(N)\) suffices for exponential counting in this class. For variable chart bounds use the original chart cost \(O(I+g\log(2+B))\) and the stabilization inverse. The sphere condition controls the full root homology, but gives no proved uniform bound here on the sum of relative ranks in proper induced subcomplexes. Consequently (1) supplies a global alternative to the single-vertex sweep. The unrestricted factorial estimate remains the separate coefficient \(10193298397/35361855747\), with arbitrary positive slack in the exponent. [Unrestricted estimate](greedy-runs-in-the-sphere-upper-bound.md)
