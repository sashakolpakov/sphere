# Same-degree Nielsen operations and the full native return quotient

## Result

There is an exact, nontrivial restricted preservation rule:

\[
                 (a,a,b)\longmapsto(1,a,b).
\tag{1}
\]

It is the Nielsen operation \(x\mapsto xy^{-1}\), evaluated on the triple, and preserves the **full** return quotient for every transitive pair \((a,b)\). The proof is a direct identification of presentations, not an argument about the finite monodromy image. On its sphere locus it preserves the number \(2q\) of tetrahedra. It is bijective between the indicated loci of unlabelled coloured actions and can produce distinct \(\Gamma\)-conjugacy classes.

However, the unrestricted elementary move

\[
                  T:(a,b,c)\longmapsto(ab,b,c)
\tag{2}
\]

does **not** preserve the sphere event or even the full return quotient. For every odd \(q\ge3\), with \(s\) a \(q\)-cycle,

\[
 Q(s,s,1)=1,\qquad
 Q(s^2,s,1)\cong\pi_1(\Sigma_{(q-1)/2}).
\tag{3}
\]

The first action is a sphere crystallization. Both triples generate exactly the same transitive cyclic permutation group. At \(q=3\), the second quotient is explicitly \(\mathbb Z^2\). This is a failure of normal generation inside the stabilizer, despite preservation of the monodromy image and its generating property.

More sharply, the entire \(q\)-endpoint orbit of \((s,s,1)\) under powers of \(T\) has exactly two sphere endpoints when \(q>1\). Thus even this elementary product-replacement orbit cannot be regarded as a sphere-preserving walk. Rule (1) supplies a genuine restricted bridge, but no unbounded enrichment or superexponential sphere lower bound is established here.

## The presentation being compared

Use \(F=F(x,y,z)\), with \(x=t_1t_0\), \(y=t_2t_0\), \(z=t_3t_0\), and right permutation actions. Let \(X_\rho\) be the complete Stallings graph on the \(q\) black vertices. Each vertex has an outgoing edge of each of the three labels. Its based fundamental group is the index-\(q\) subgroup \(H_\rho\), of rank \(2q+1\).

After contracting the colour-zero matching, the six peripheral conjugacy classes can be represented by

\[
             \mathcal P=\{x,y,z,xy^{-1},xz^{-1},yz^{-1}\}.
\]

For each \(w\in\mathcal P\), attach one disk along each first-return cycle of \(w\) in \(X_\rho\). If a cycle has length \(\ell\) and a path \(u\) connects the base vertex to its starting vertex, its based relation is \(uw^\ell u^{-1}\in H_\rho\). Choices of starting vertex and connecting paths only conjugate or invert the relations. Write

\[
 Q(\rho)=H_\rho/R_\rho,
 \qquad R_\rho=\langle\!\langle\text{all these based returns}\rangle\!\rangle_{H_\rho}.
\]

This is the actual full native return quotient in the supplied dictionary. No proper-subset surrogate is used below.

For \(\alpha\in\operatorname{Aut}(F)\), let \(\rho'=\rho\circ\alpha\). Then \(H_{\rho'}=\alpha^{-1}(H_\rho)\). Under the isomorphism \(\alpha:H_{\rho'}\to H_\rho\), the new return subgroup becomes the normal closure of the first returns of **\(\alpha(\mathcal P)\)** in the old action. Thus the relevant exact test is

\[
 \langle\!\langle\operatorname{Ret}_{\rho}(\alpha(\mathcal P))\rangle\!\rangle_{H_\rho}
 \stackrel{?}{=}
 \langle\!\langle\operatorname{Ret}_{\rho}(\mathcal P)\rangle\!\rangle_{H_\rho}.
\tag{4}
\]

Abstract quotient isomorphism could also be proved by another identification; equality (4) is the test for the canonical one. For \(T\), \(\alpha(x)=xy\), \(\alpha(y)=y\), \(\alpha(z)=z\), and

\[
 \alpha(\mathcal P)=\{xy,y,z,x,xyz^{-1},yz^{-1}\}.
\]

In particular, \(xy^{-1}\) and \(xz^{-1}\) have been replaced. A Nielsen change of ambient free basis has not merely changed the written basis of the same peripheral presentation.

## Exact preservation on the duplicate-colour locus

Let \(\langle a,b\rangle\) act transitively. Compare

\[
                  \rho=(a,a,b),\qquad \rho'=(1,a,b).
\]

In \(X_\rho\), the \(x\)-edge and \(y\)-edge from each vertex have the same endpoint. Every \(xy^{-1}\) return is consequently a bigon. Its relation identifies those two oriented edges. Eliminating the \(x\)-edges with these relations leaves the two-letter graph with \(y\)-action \(a\) and \(z\)-action \(b\). The remaining disk relations are:

* the \(y\)-cycles, twice if their duplicate \(x\)-cycles are retained;
* the \(z\)-cycles;
* the \(yz^{-1}\)-cycles, twice if their duplicate \(xz^{-1}\)-cycles are retained.

Duplicate relators have no effect on the quotient.

In \(X_{\rho'}\), every \(x\)-edge is a loop and its one-step \(x\) return kills it. Eliminating these loops leaves exactly the same two-letter graph. The \(xy^{-1}\) returns become the inverse \(y\)-cycle relations; the \(xz^{-1}\) returns become the inverse \(z\)-cycle relations. The other three families are the \(y,z,yz^{-1}\) families just described. The two presentations therefore give a specified isomorphism

\[
 Q(a,a,b)\cong Q(1,a,b)
 \cong \pi_1 X(a,b)/\langle\!\langle
       \text{all }y,z,yz^{-1}\text{ returns}
                              \rangle\!\rangle.
\tag{5}
\]

These eliminations can be made after choosing any common spanning tree in the surviving two-letter graph, so they are ordinary presentation/Tietze eliminations in the respective stabilizers.

For clarity, this common quotient is a surface group. Restore the contracted zero matching: one obtains the connected bipartite three-coloured graph with matchings \(1,a,b\), filled along all its two-colour circles. Give positive and negative vertices opposite cyclic colour orders. This is a closed orientable surface: each vertex has a circular link, and each edge borders two disks. If \(c(u)\) denotes the number of cycles, including fixed points, its genus satisfies

\[
             2-2g=c(a)+c(b)+c(ab^{-1})-q.
\tag{6}
\]

The surface identification is also a presentation proof: after the zero matching contracts, its edge and face presentation is exactly the last presentation in (5).

Thus (1) preserves every quotient on this locus, not just the trivial quotient. Its sphere locus is precisely the planar locus \(g=0\). The three-colour residues involving both duplicate matchings and one other matching are planar component by component: a component of size \(m\) has two equal matchings and one cyclic matching, with \(m+2\) bicoloured circles. The other residues are copies of the surface in (6). Consequently, when \(g=0\), both four-coloured graphs have spherical vertex links, and (5) gives trivial fundamental group. They are closed orientable simply connected 3-manifolds, hence spheres. This verifies the manifold condition directly, in addition to full normal generation.

This is a substantial parameterized class: any transitive pair whose associated three-coloured surface is planar is allowed. There is no claimed counting richness sufficient for the research target. The identity depends on the duplicate matching and does not extend by the same proof to arbitrary triples.

## An explicit obstruction to the unrestricted move

Set \(\rho=(s,s,1)\), with \(s=(0\ 1\ \cdots\ q-1)\). Killing the \(z\)-loops and identifying the parallel \(x,y\)-edges reduces its full presentation to a single directed \(q\)-cycle with a disk attached. Therefore \(Q(\rho)=1\). Every three-colour residue is connected and planar: its three bicoloured counts are \(q,1,1\). The input is indeed a sphere crystallization with four vertices.

The new action is \(T\rho=(s^2,s,1)\). Again the \(z\)-loops are killed. Its \(xz^{-1}\) and \(yz^{-1}\) returns then duplicate the \(x\)- and \(y\)-cycle relations. What remains is the surface presentation for matchings \(1,s^2,s\). For odd \(q\), all of \(s^2,s,s^2s^{-1}\) are \(q\)-cycles. Equation (6) gives genus \((q-1)/2\), proving (3).

Here is the explicit small presentation, requiring no search. At \(q=3\), write \(a_i\) for the \(x\)-edge \(i\to i+2\), and \(b_i\) for the \(y\)-edge \(i\to i+1\), with subscripts modulo three. Contract \(b_0,b_1\); the \(y\)-cycle relation kills \(b_2\). The \(x\)-cycle follows indices \(0,2,1\), while the \(xy^{-1}\)-cycle follows \(0,1,2\). Hence

\[
 Q(s^2,s,1)=
 \langle a_0,a_1,a_2\mid a_0a_2a_1, a_0a_1a_2\rangle.
\]

Eliminate \(a_2=a_1^{-1}a_0^{-1}\) using the second relation. The first becomes \(a_0a_1^{-1}a_0^{-1}a_1\). Thus

\[
                         Q(s^2,s,1)\cong\mathbb Z^2.
\]

In particular the new return subgroup is proper already after abelianization. There cannot be an Andrews–Curtis or Tietze certificate identifying the full old and new normal closures under any stabilizer isomorphism: the quotients are not isomorphic.

The output has positive-genus vertex links. This does not weaken the counterexample: staying in the native sphere sector requires preventing exactly this failure. The example does not assert failure on every possible specially constrained manifold-to-manifold Nielsen domain.

## All endpoints of this single Nielsen orbit

For any integer \(k\),

\[
                       T^k\rho=(s^{k+1},s,1).
\]

There are exactly \(q\) such endpoints even after simultaneous conjugation: a conjugacy between two endpoints must centralize the second coordinate \(s\), and hence cannot change the first power of \(s\). Their full quotients are surface groups of genus

\[
 g_k=\frac{q+1-\gcd(q,k+1)-\gcd(q,k)}2,
\tag{7}
\]

where \(\gcd(q,0)=q\). If neither \(k\) nor \(k+1\) is divisible by \(q\), both gcds are proper divisors, each at most \(q/2\); their sum is smaller than \(q+1\). If either is divisible by \(q\), the other gcd is one. Thus

\[
 Q(T^k\rho)=1
 \quad\Longleftrightarrow\quad
 k\equiv0\text{ or }-1\pmod q.
\]

Those two endpoints are \((s,s,1)\) and \((1,s,1)\), exactly the pair supplied by (1). All endpoints have the same monodromy image \(C_q\). The argument works for even as well as odd \(q>1\); the odd assumption was only used to simplify (3).

## Conjugacy classes, inverse fibres, and the counting gap

Every fixed Nielsen automorphism gives a bijection on transitive labelled triples and commutes with simultaneous conjugation. It therefore gives a bijection on \(F\)-conjugacy classes of index-\(q\) subgroups. In particular (1), restricted to its source and target loci, has inverse \((1,a,b)\mapsto(a,a,b)\) and inverse fibre exactly one on coloured unbased classes. This is not a simultaneous relabelling.

It need not descend to a function on \(\Gamma\)-conjugacy classes without choosing a coloured representative. Nevertheless the inverse ambiguity is bounded. For a fixed subgroup \(H\le F\), the subgroups in its \(\Gamma\)-conjugacy class that lie in \(F\) occupy at most \([\Gamma:F]=24\) different \(F\)-conjugacy classes. Indeed, write a conjugating element as \(fr\), using 24 representatives \(r\) for \(F\backslash\Gamma\) and \(f\in F\); its conjugate is \(F\)-conjugate to \(rHr^{-1}\). Consequently, choosing one admissible representative per source \(\Gamma\)-class gives at most 24 source classes per target class under this injective map on \(F\)-classes.

The example above shows actual new uncoloured endpoints: \((s,s,1)\) has four triangulation vertices, whereas \((1,s,1)\) has \(q+3\). For the latter, the residue on the three identity matchings has \(q\) components and each other three-colour residue is connected. For \(q>1\) these cannot be the same uncoloured triangulation or \(\Gamma\)-conjugacy class. Both have \(2q\) tetrahedra.

Bounded inverse fibres for **one** operation only transfer existing counts. An enrichment requires a large set of distinct certified sphere endpoints per input, with controlled collisions after forgetting the input and operation parameter. Long words in Nielsen generators do not supply such a set merely by being distinct words. The exact orbit computation (7) demonstrates the distinction at fixed degree: its many distinct endpoints yield just two spheres.

Likewise, an Andrews–Curtis operation on the return relators inside a fixed \(H\) preserves their normal closure but leaves the action unchanged unless one separately realizes the altered relations as all six actual return families of another degree-\(q\) action. Formula (4) is the missing realization test. Product replacement preserves the generated finite permutation group; (3) proves that this is insufficient even when the image itself is unchanged. Forcing natural \(A_q/S_q\) monodromy with extra sheets does not supply a realization or retention proof at the original degree.

An expansion argument would need certified retention of the full normal-generation event in its **endpoint** space. Neither preservation of the finite image nor a spectral gap for a larger product-replacement space proves that retention. No such estimate is obtained here.

## Status

**Proved:** the exact restricted quotient-preserving Nielsen transformation (1); preservation of spheres on its planar locus; injectivity on \(F\)-conjugacy classes and constant inverse ambiguity on chosen \(\Gamma\)-representatives; examples of distinct uncoloured sphere endpoints; and the explicit unrestricted obstruction (3), strengthened to the complete endpoint criterion (7).

**Unresolved:** a same-degree transformation system on a sphere class that yields an unbounded logarithmic gain per tetrahedron after endpoint collisions. No assertion that all possible Nielsen-based mechanisms fail is justified. The obstruction is precise: the peripheral first-return normal closure is not invariant under an elementary Nielsen transvection, and the duplicate-colour identity only repairs this on its specified locus. There is no superexponential lower bound from the present result.

Inputs used: [native primitive sphere actions](../native-primitive-sphere-actions.md), the presentation and proper-mask discussion in [proper colour return quotients](../proper-colour-return-quotients.md), and [permutation expander sphere sector](permutation-expander-sphere-sector.md). All calculations above are direct presentation arguments; no census, symbolic enumeration, geometric gadget family, or additional process was used.
