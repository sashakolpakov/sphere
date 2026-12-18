# Two banks of involutions on one fixed rotation

Let a connected plane permutation map have vertex rotation \(r\), dart reversal \(s(+i)=-i\), and one direction on each of its \(b\) edges. Keep this entire named map fixed. For a permutation \(u\) of the edge names, write \(d_u(+i)=-ui\), extending by involutivity. Define \(G(r,u)\) by one generator \(z_i\) per edge and the following two sets of cyclic words.

* Each cycle of \(u\) reads its generators in forward order.
* Each cycle of \(r d_u\) reads \(+i\) as \(z_i\) and \(-ui\) as \(z_i^{-1}\).

## Direct realization by first returns

There is a native four-colour sphere table precisely when this group is trivial in the following construction. On the \(2b\) black names take \(g(+i)=+ui,\ g(-i)=-u^{-1}i\), and define
\[
       \beta=s,\qquad h=\beta g,\qquad k=\beta r^{-1},\qquad f=k^{-1}g.
\]
The three returns in the identity chart are \(f,g,h\), using rows \(1,f^{-1},g^{-1},h^{-1}\). Relabelling the white names by \(g\) gives the same four matchings as \(g,k,1,\beta\). Here \(h\) is always a fixed-point-free involution. The rotation \(r\) is intrinsic to the named rows since \(\beta=hg^{-1}\), \(k=gf^{-1}\), and \(r=k^{-1}\beta\).

The three-colour chart \((1,\beta,g)\) has a planar component for each \(u\)-cycle, a dipole with opposite rotations. The chart \((1,\beta,k)\) is connected and planar since replacing the rotation \(r\) by \(k=\beta r^{-1}\) swaps vertex and face circuits, up to inversion and dart conjugation. Explicitly \(c(k)=c(r\beta)\) and \(c(\beta k)=c(r)\). Their filled intersection has one contractible component per \(\beta\)-pair, a bicoloured circuit with its filling disk. Thus filling these five colour-pair returns gives the graph of the two chart component sets with one edge \(E_i\) per \(\beta\)-pair. Orient the edges out of the single \(k\)-chart vertex. This graph-group assertion follows also by choosing a tree of basepaths in the simply connected charts and contracting one basepoint in every intersection disk.

The remaining \(g,k\)-cycles follow \(f=k^{-1}g\) on the black names. A step out of \(x\) traverses \(E_{[x]}E_{[gx]}^{-1}\), where brackets forget the sign. At \(+i\) this is \(z_i=E_i E_{ui}^{-1}\), and at \(-ui\) it is \(z_i^{-1}\). These \(z_i\) present the graph group with exactly its one forward product relation per \(u\)-cycle. Indeed within each dipole component one may take any one \(E_i\) as a tree edge and use successive ratios as free generators. Finally \(f= r d_u\) since \(d_u=\beta g\). This proves the exact nonabelian formula. The native filled-stabilizer criterion converts its triviality to an unmarked sphere on \(4b\) tetrahedra. [Native transfer](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)

For a fixed connected reference map, named successful \(u\)'s have multiplicity at most \(96b\) in unmarked outputs. Choose the black root tetrahedron and propagate the four colour ranks, with at most \(4b\cdot24\) choices. The restored reference \((r,\beta)\) is transitive, so its identification with the prescribed named one is determined by that root dart. The names recover \(u\) from \(g\).

## Arbitrary permutations become bipartite perfect matchings

Subdivide every oriented reference edge once in its direction, putting two new indices \(i0,i1\) in series. The rotation \(r'\) on the exterior darts \(+i0,-i1\) is the original \(r\) under this identification. The internal rotation has one 2-cycle \((-i0,+i1)\) per index. For an arbitrary input \(u\), define \(v\) to be the product of the disjoint transpositions
\[
                              (i0,\,(ui)1).
\]
This is a bijection from all permutations to the perfect matchings between the two prescribed index sets. **There is a canonical isomorphism \(G(r',v)\cong G(r,u)\) for every input.** The transposition relations say \(z_{(ui)1}=z_{i0}^{-1}\). On exterior darts, \(d_v\) pairs \(+i0\) with \(-(ui)1\), so their face circuits read precisely the old \(r d_u\) words in \(z_{i0}\). In the interior, \(r'd_v(-i0)=-(ui)0\), and its letter is \(z_{(ui)1}^{-1}=z_{i0}\). These circuits supply all forward \(u\)-cycle relations. The positive interior darts run in reverse and give the same cyclic relations inverted. Eliminate the \(z_{i1}\) generators. No quotient or homological approximation enters this calculation.

In the subdivided construction \(g,h,\beta=hg^{-1}\) are now three commuting fixed-point-free involutions. Their group acts regularly on blocks of four black names. The pair \((\beta,k)\) and the partition of index names into the two matching banks are fixed before choosing the matching. The native realization uses \(8b\) tetrahedra.

## Degreewise comparison with the unrestricted count

Let \(H_b\) be the maximum number of successful permutations on any one connected, oriented-edge reference plane map with \(b\) named edges. Equivalently one can count the successful bipartite matchings on its subdivided reference. Then
\[
   H_b\le 192 b S_{8b},\qquad
   \log S_N\le O(N)+57N\max_{1\le b\le57N}\frac{\log(H_b\vee1)}b.
\]
For the second inequality use the [full-triple registration](recoverable-mergers-and-the-pure-triple-sphere-fraction.md), then [open each full-circuit action along a spanning tree](simultaneous-seams-in-the-fixed-polygon-action.md#every-fixed-polygon-action-is-one-such-shuffle-at-the-same-degree). At most \(57N\) sites suffice and the rooted, marked tree templates have exponential inventory. Their fixed rotations \((r,s)\) have planar components by deletion in the dual of the passing *initial* tree action. Their complete seam group is the presentation above, also for a disconnected reference.

If this presentation is trivial, \(u\) preserves every component of the reference. In fact let \(c_i\) be the component of the old edge \(i\). Map \(z_i\mapsto p_{c_i}^{-1}p_{c_{ui}}\) into a free group on one symbol per component. Every \(u\)-cycle telescopes. The face word telescopes as well since these are vertex differences on each directed new edge from \(+i\) to \(-ui\), and \(r\) never changes the old component. A cross-component transition would have nonidentity image. After component preservation, generators and relations split as a free product on the old components. Thus one template with component sizes \(b_j\) contributes at most \(\prod_j H_{b_j}\) permutations. Their sizes sum to at most \(57N\), which proves the inequality, including the polynomial costs for the choice of degree. In that direction the original \(u\)-cycles even have length at most three since each reconnects the retained paths of one original triple.

Consequently a superexponential lower bound is equivalent to finding one connected plane reference per degree for which the logarithm of the count of successful perfect matchings between the two banks is unbounded per original edge. The conversion requires exactly two index names per edge and preserves every matching choice. It gives no estimate establishing that many pass.

## A second choice with every cycle of \(g\) of length three

Starting from the same universal input with \(u\)-cycles of length at most three, one may instead require **only triples**, keeping a single fixed plane map for an exponentially large fraction of the inputs. Here is a local extension that preserves the full group. Designate a target \(b\) in a short cycle, put \(a=u^{-1}b\), and replace \(a\to b\) by \(a\to j\to b\) for one new edge name \(j\). Insert the two new darts consecutively in the vertex order immediately after \(-b\), as \((-b,+j,-j,\ldots)\). This adds a plane loop at a fixed old corner. In the switched action \(+j\) is now a one-dart face, killing \(z_j\). The old face traversal at \(+a\) still goes to its former successor. The old occurrence at \(-b\) becomes the two occurrences \((-b,-j)\), reading \(z_j^{-1}z_a^{-1}\). All other face transitions agree after forgetting the new darts. The modified cycle relation differs by the insertion of \(z_j\), hence elimination recovers precisely the original presentation.

For each short cycle choose its least named target and repeat there until its length is three. The reference extension and its edge names depend only on the vector of zero, one, or two implants at each old target. There are at most \(3^b\) such vectors. Deleting the implanted indices recovers the original permutation, so one fixed extended reference retains at least a \(3^{-b}\) fraction of a given inventory on \(b\) old edges. It uses at most \(3b\) edge names. The direct realization now has \(g\) a product of disjoint triples, with \(h\) and \(hg^{-1}\) fixed-point-free involutions. Each orbit of \(\langle g,h\rangle\) is a regular six-site action of \(S_3\). Thus these six-site blocks also suffice to carry any superexponential inventory in the unrestricted problem, if there is one.
