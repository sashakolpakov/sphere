# Destroying old fold pairs by activating their faces

Write \(A(z)=\sum a_nz^n\) for fully flagged one-vertex sphere triangulations. In the [arbitrary-size leaf construction](arbitrary-size-leaves-on-one-vertex-sphere-centres.md), the initial centre can be *any* flagged one-vertex sphere. Certain old separating pairs must be hit by the activated sites. The activations are themselves joins to arbitrary one-vertex spheres and need no auxiliary marks.

Use the [one-vertex return](one-vertex-return-for-independent-face-trees.md) at independently chosen distinct physical centre faces. Each occupied slot contributes \(x=216z^{10}A(z)\). Set aside centre faces between two *distinct* folded tetrahedra; all other faces are allowed, including self-pairings. Write \(s(P)\) for the allowed face count of the centre \(P\) of size \(n\). A folded tetrahedron has at most two nonloop bank occurrences, so \(n\le s(P)\le2n\).

## A vertex-cover condition on every centre

On the folded tetrahedra of \(P\), form a graph connecting two different tetrahedra when deleting both chambers from the original dual leaves at least two nonempty components. If an occupied self-pairing meets each edge of this graph, no two surviving centre folds can separate the output. An occupied self-pairing has opened the old loop. If both deleted chambers had been original folds and the surviving original centre is connected, old paths lift through the connected branch networks substituted for its occupied faces. Each such network is attached at a surviving bank: a site between the two deleted folds was excluded, and neither could survive occupation of its own self-pairing.

The marked centre chamber is never removed in the test for detached sets. Thus an original centre of size one has no candidate pair, and with two original chambers the only putative pair deleting the entire body would contain the mark. Initially empty remainders need not be classed as disconnected. A one-tetrahedron centre may have two self-pairings, but the graph has no edges there. For a larger connected centre a folded tetrahedron has just one self-pairing. These faces are allowed and are distinct at different folded vertices. It is also permissible to omit all edges incident to the marked chamber from this cover test.

Consequently every vertex cover \(W\) supplies the weight \(x^{|W|}(1+x)^{s(P)-|W|}\) on this centre by mandating the corresponding self-pairings. Alternatively sum over *occupations*, counting each just once, for which the activated self-pairings form a cover. No choice of a particular cover inside the activated set forms part of a record.

## Six disjoint ways to destroy each locally plausible old seam

Here is a smaller obstruction and its exact activation weight. Call a fold an arch candidate when its paired-face map fixes the common edge pointwise, as in the two inserted Matveev arches. Test pairs of candidates avoiding the marked chamber. Require that deletion leave precisely two components, and that each component contain one exterior neighbour of each candidate. On each side the two neighbours must be distinct and joined by at least two direct dual edges. Call such a pair collared. These tests use the unmarked dual and the single face map at each candidate; the inserted pair at every true join satisfies them. The four neighbour chambers of a collared pair are loop-free because each has two incidences to its mate and another to an arch.

The collared pairs in the original centre form a matching. If \(t,t'\) form a pair and \(w\) is any folded chamber other than these, deleting \(w\) alone leaves the rest connected. Indeed its at most two exterior edges cannot attach it to two different components with one edge each, since a connected even-degree graph has no bridge. The four wing chambers survive. Any subsequent route through \(t\) can instead pass through the wing neighbours on its two sides and through \(t'\). Thus deleting \(t,w\) leaves the surviving graph connected. In particular \(t\) belongs to no other collared pair.

For each collared pair there are six different allowed activation slots: its two self-pairings and its four faces leading to its loop-free neighbours. These sets of slots are disjoint between pairs: every slot is incident to exactly one of the paired folds and cannot be the exterior face of a different one. Occupying either self-pairing destroys its candidate. Occupying an exterior face also destroys the collared test. The new exterior neighbour at that bank is a chamber in the first pillow, and its only twice-parallel neighbour is the other first-pillow chamber of the very same face. That mate's exterior bank would need to be the other old folded candidate; faces between distinct folded chambers are excluded. The first-pillow chambers and the four inner-pillow chambers on the two sides of a join have no self-loops. Therefore a final collared pair in the centre has had none of its four exterior faces substituted. Its neighbours are the original ones, and direct adjacency between original chambers can only be lost during substitution. Since every branch still touches a surviving bank when both candidate folds are deleted, a qualifying pair in the centre had already been collared in the original centre.

To decode, among final collared pairs take the inclusion-maximal components detached from the marked chamber. Mixed pairs do not disconnect: cutting conceptually at the true join, a single old folded chamber can be removed from one capped side without disconnecting it, and the loop-free slit chambers retain direct parallel alternatives. The same argument excludes two old candidates from different bodies. A detached component made by two old candidates in a leaf is strictly inside that leaf's true side because the two neighbouring inner-pillow chambers and both true arches still attach to the centre. A true pair is always collared. If the six-slot condition hits each collared centre pair, no old centre pair can compete, so the marked output recovers exactly the true joins. Recapping and reversing both pillows recovers the complete centre, each unrestricted leaf, the occupied slots and all \(216\) choices per join. The decoder need not be told which old obstructions existed.

With \(b(P)\) the number of original collared pairs avoiding the mark, this proves the coefficientwise lower inequality
\[
 A(z)\ \ge\ \sum_P z^{|P|}
             (1+x)^{s(P)-6b(P)}\big((1+x)^6-1\big)^{b(P)},
 \qquad x=216z^{10}A(z).
\]
The polynomial at each centre counts all occupations hitting each disjoint six-slot set, including any further arbitrary occupations. The size restriction on a centre and the size restriction on its leaves can be chosen independently.

## Rate consequence

Suppose \(R=\operatorname{rad}A>0\). Write \(D(x)=-\log(1-(1+x)^{-6})\) at positive real \(x\). Fix any \(z<R\) and put \(x_z=216z^{10}A(z)\). The contribution of a centre with \(b(P)\le\eta |P|\) is at least
\[
  \left[z(1+x_z)\exp(-\eta D(x_z))\right]^{|P|},
\]
using \(s(P)\ge|P|\). Convergence of \(A(z)\) bounds the limsup exponential rate of these centres by the reciprocal of the bracket. Taking \(z\uparrow R\), let \(x_R=216R^{10}A(R)>0\); its finiteness follows already from the one-tetrahedron-centre quadratic in the [mixed star estimate](arbitrary-size-leaves-on-one-vertex-sphere-centres.md). For every
\[
      0\le\eta<\frac{\log(1+x_R)}{-\log(1-(1+x_R)^{-6})},
\]
the family with \(b(P)\le\eta|P|\) has strictly smaller rate than \(1/R\). In particular any subclass with a sublinear number of these local old pairs has a strict rate gap. The nonpositive-density sector cannot by itself supply the full finite rate; at least one full-rate sector must have a positive linear number of pairwise-disjoint locally plausible archives. This pressure test does not establish that all such pairs are genuine sphere joins in the original centre.

The packing sharpens both bounds. Each of the four wings incident to a pair uses at least two of its four dual incidences to its mate, so can serve at most two pair incidences. Therefore the pairs account for at least \(2b\) distinct wings in addition to their \(2b\) folded members. Any forbidden face has both banks outside these \(4b\) or more chambers: a paired fold's exterior neighbours are all wings and none of the wings is folded. Each remaining folded chamber offers at most two nonloop bank occurrences, so the number of forbidden faces is at most \(n-4b\). We obtain \(b\le n/4\) and \(s\ge n+4b\). For \(y=1+x_z\), the amplification relative to \(z^n\) is consequently at least
\[
  y^n\big[y^4(1-y^{-6})\big]^b
  \ \ge\ \min\{y,(y^8-y^2)^{1/4}\}^{\,n}.
\]
If \(y_R=1+x_R\) had \(y_R^8-y_R^2>1\), the right side would imply convergence of \(A\) strictly beyond \(R\) by taking \(z\) sufficiently close to \(R\), since this bound holds for *every* centre. A finite positive radius thus requires \(y_R^8-y_R^2\le1\), equivalently \(D(x_R)\ge8\log y_R\). In the sparse-pair consequence one may replace the bound on \(\eta\) by the stronger
\[
             \eta<\frac{\log y_R}{D(x_R)-4\log y_R}.
\]
The [native verifier](verify_activating_old_fold_pairs.py) uses a one-vertex centre with two old collared pairs, then uses copies of this same centre as unrestricted leaves. It checks all six activating sites of both old pairs across random relabellings and all 144 resulting choices of original centre root, including old folds. In every case the maximal surviving collared cuts recover the new leaves.

## Unrestricted activations with a weighted inverse

Allow every subset of the allowed slots on every centre. For \(0<\theta<1\), independently mark each final collared candidate avoiding the root as new with probability \(\theta\). Decode the inclusion-maximal shores among the new candidates. A particular history is recovered if every planted pair is marked new and every surviving candidate in its centre is marked old. Marks inside leaves are unrestricted: such shores are strictly contained in their planted shore. There are no candidates straddling different pieces, and the previously proved collar test shows that every surviving candidate in the centre came from an original six-slot package with none of its slots occupied.

If \(k\) slots were occupied and \(u\) original packages were completely unhit, the recovery event consequently has probability at least \(\theta^k(1-\theta)^u\); an unhit package can also disappear for other reasons, which only increases the recovery probability. The successful recovery events of distinct histories on the same flagged output are disjoint because the decoder returns a unique set of seams and the ordinary inverse then determines every choice. This gives the stronger coefficientwise inequality
\[
 A(z)\ \ge\ \sum_P z^{|P|}
     (1+\theta x)^{s(P)-6b(P)}
     \big((1+\theta x)^6-\theta\big)^{b(P)},
 \qquad x=216z^{10}A(z).
\]
Indeed the empty choice on a six-slot package has weight \(1-\theta\) and a nonempty choice has the product of its ordinary slot weights with \(\theta\) per occupied slot. Charges depend only on the new joins and competing old candidates in the centre, not on the size or internal complexity of the leaves.

For centres with \(b(P)/s(P)\le c\), at positive \(z\) the amplification per eligible slot is at least
\[
 F_c(\theta,x)=
 (1+\theta x)\{1-\theta(1+\theta x)^{-6}\}^c .
\]
At \(\theta=0\), \(F_c=1\) and \(\partial_\theta\log F_c=x-c\). Thus if \(R>0\) and \(c<x_R\), take a fixed sufficiently small positive \(\theta\) so \(F_c(\theta,x_R)>1\), then \(z<R\) sufficiently close to \(R\). Convergence forces a strict growth-rate gap on this class because \(s(P)\ge|P|\). For arbitrary finite \(\theta\) the same argument works whenever
\[
   c<\frac{\log(1+\theta x_R)}
            {-\log(1-\theta(1+\theta x_R)^{-6})}.
\]
The linear small-\(\theta\) test uses every occupation, including those that leave old potential seams intact.

## One seed per inclusion-minimal old detached region

There is an independent inverse cost that can be sublinear even when \(b(P)\) is linear. In the original centre, take the tetrahedron set away from its distinguished root for each collared pair avoiding that root. Let \(w(P)\) be the number of inclusion-minimal such sets; set \(w(P)=0\) when there are no pairs. Put one additional marker on a canonically selected chamber in every minimal set, using the original root flag to break ties. The markers form an unordered set.

These minimal sets are pairwise disjoint. Suppress the two folded tetrahedra of every collared pair by replacing each with an edge between its two exterior neighbours. None is the root and the pairs are disjoint. The resulting dual graph is connected of even degree, and a collared pair gives a two-edge cut. Each of its two edges has the other as its unique possible cut partner: after any different single edge deletion a route between its endpoints still uses the other cut edge and surviving alternatives in the two parallel wings. Distinct two-edge cuts of this kind cannot cross. Indeed if two partitions cross, their four sectors each have boundary at least two. Equality forces exactly one edge on each side of the cycle of four sectors and no diagonal edges. An edge of the first cut would then have a second partner from the other cut. The sectors away from a common root are therefore nested or disjoint. Restoring the suppressed chambers preserves this property, placing a chamber on the same side as its unsplit edge except when that very chamber is removed. Thus each minimal set is a terminal region of this family of separators.

Allow *every* occupation of the safe centre slots and supply the extra markers in the completed triangulation. Run the maximal-collared-shore decoder discarding a candidate if its removed pair or its detached shore contains a marker. For an old pair that survives in the centre, its detached side still contains every original centre chamber of its old detached side. The original surviving dual paths lift, and the attached networks have exactly their original face banks as exterior attachments. In particular this pair either touches an extra marker or detaches one. No pair in a true new join touches a centre marker or detaches one. Inside leaves the earlier containment argument still applies. Hence the complete centre and the arbitrary leaves are recovered. A centre whose old detached sets form a single long chain uses just one extra marker.

For \(0<\delta\le1/2\) restrict to \(w(P)\le\delta |P|\). At output size \(N\) there are at most \(\sum_{j\le\delta N}{N\choose j}\le e^{N h(\delta)}\) choices of auxiliary markers, where \(h(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)\). Therefore for every \(z<R e^{-h(\delta)}\),
\[
 \sum_{w(P)\le\delta|P|} z^{|P|}(1+x_z)^{s(P)}
       \ \le\ A(ze^{h(\delta)})<\infty .
\]
Writing \(R_{\delta}\) for the radius of the flagged centre class with this restriction, the bound \(s(P)\ge |P|\) and monotone convergence give
\[
 R_{\delta}\ \ge\ R e^{-h(\delta)}
                \left(1+216\bigl(R e^{-h(\delta)}\bigr)^{10}
                          A\bigl(R e^{-h(\delta)}\bigr)\right).
\]
As \(\delta\downarrow0\) this tends to \(R(1+x_R)>R\). It follows that under finite growth some \(\delta>0\) gives a strict rate gap for all centres with \(w(P)\le\delta|P|\), even when they have linearly many old collared pairs. Full-rate finite growth requires linearly many mutually disjoint terminal old regions. Since these regions are disjoint subsets of the original chambers, at least \(\delta n/2\) have size at most \(2/\delta\) whenever \(w(P)>\delta n\).
