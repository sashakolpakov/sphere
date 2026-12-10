# Nonlocal subdivision pairs in the partial-surface test

The [partial-support test](projective-plane-cuts-for-registered-returns.md#a-test-using-longer-relators) admits an explicit nonlocal move preserving its residual group. It adds two generators and two normalized prevertices. Its two omitted corners may be arbitrarily far apart in one omitted return. The same formula joining two different returns increases rational first homology. Subsequent group-preserving subdivisions and projective-plane cuts cannot remove that increase.

Throughout, \(P\) and \(A=\sigma^{-1}P\sigma\) are oriented noncrossing triple partitions of the same rooted circle. The selected slot set \(I\) is a union of cycles of \(\sigma\). Each generator has either zero or two selected occurrences. The selected normalized surfaces have Euler characteristic one or two. A selected generator has precisely one omitted occurrence.

## One subdivision and its exact nonlocal window

Write a selected target triple as \((a,b,c)\), with \(a,b\in I\) and \(c\notin I\). Its input triple is
\[
  (\alpha,\beta,\gamma)
   =(\sigma^{-1}a,\sigma^{-1}b,\sigma^{-1}c).
\]
Add a target triple \((e_a,e_b,e_c)\). Insert its three slots consecutively on the circle in the order \(e_c,e_a,e_b\). Prefix \(e_a\) to the occurrence \(a\) in its return, prefix \(e_b\) to \(b\), and fix \(e_c\). The input triple above becomes the two triples
\[
                  (\alpha,\beta,e_c),\qquad(e_a,e_b,\gamma).
\]

If the packet is immediately before \(\gamma\), both new triples are oriented noncrossing. The same is true before a distant old slot \(\delta\) precisely under the following condition. In the circular interval from \(\beta\) to \(\gamma\), \(\delta\) occurs after \(\beta\) and no later than \(\gamma\), and the slots strictly between \(\beta\) and \(\delta\) form a union of whole other input triples. Thus \(\delta\) is a gap between the outermost subblocks in that sector. It may be a distant omitted corner.

For necessity, the orientation of the first new triple and its noncrossing relation with the second put the packet in the \(\beta\)-to-\(\gamma\) sector. The long edge of the second triple separates its suffix from its prefix. Another triple cannot have slots on both sides. For sufficiency, that prefix and suffix are unions of whole noncrossing subpartitions. The two replacement triples enclose them separately. The new target triple is consecutive, so the target partition stays noncrossing as well.

In the selected polygons this replaces each of the two occurrences of a generator \(x\) by \(ex\). It subdivides one selected edge. The additional omitted relator is \(e\), so it identifies the new potential with the old tail potential. The full presentation and its residual presentation are unchanged up to Tietze transformations. The numbers change by
\[
              q\mapsto q+1,\qquad v-c\mapsto v-c+1.
\]
The unused generators and the selected surface types are unchanged. The linear marked thickening therefore supplies actual positive families with arbitrarily many normalized prevertices.

There is an exact loss in the canonical version with the packet always immediately before \(\gamma\). Fix \(p\) original selected edges and allow subdivision of any of their current daughters. After \(n\) steps, the endpoint depends only on the \(p\) subdivision lengths. There are exactly
\[
                         \binom{n+p-1}{p-1}
\]
endpoints with the original slots retained. Every endpoint has exactly \(n!\) insertion histories. Along each original edge, the selected word and the consecutive new target packets record the same subdivided chain. Inserting into a daughter only inserts one new member into this common order. For prescribed lengths \(n_1,\ldots,n_p\), there are \(n!/(\prod n_i!)\) interleavings of the chains and \(\prod n_i!\) histories inside them. Their product is \(n!\).

For the nonlocal version, subdivision divides the allowed sector into a prefix for the new generator and a suffix for the old one. Repeated subdivisions of the old generator can only advance the cut through its suffix. The available distant corners do not reset independently. Each added generator still has a fixed occurrence, so this operation supplies unit pins.

## A paired move without new singletons

Take two distinct selected target triples
\[
 x=(a,b,c),\qquad y=(d,e,f),
\]
where \(c,f\) are omitted. Write their input triples as
\[
 (\alpha,\beta,\gamma)
   =(\sigma^{-1}a,\sigma^{-1}b,\sigma^{-1}c),\qquad
 (\delta,\epsilon,\zeta)
   =(\sigma^{-1}d,\sigma^{-1}e,\sigma^{-1}f).
\]
Add target triples \(E=(E_a,E_b,E_c)\) and \(F=(F_a,F_b,F_c)\). Insert the packet \(E_c,E_a,E_b\) immediately before \(\zeta\), and \(F_c,F_a,F_b\) immediately before \(\gamma\). The two anchors are distinct. Define the new permutation as follows.

* Prefix \(E_a,E_b\) to \(a,b\), respectively, in their selected cycles.
* Prefix \(F_a,F_b\) to \(d,e\), respectively.
* Replace the old arrows \(\gamma\mapsto c\) and \(\zeta\mapsto f\) by \(\gamma\mapsto f\) and \(\zeta\mapsto c\).
* Make \(E_c,F_c\) a two-cycle.

The four affected input triples are exactly
\[
 (\alpha,\beta,F_c),\quad(F_a,F_b,\gamma),\quad
 (\delta,\epsilon,E_c),\quad(E_a,E_b,\zeta).
\]
At each old input triple this is the canonical local refinement proved above. Both target triples are consecutive. Hence the new registration is admissible for every choice of the two selected generators, including when their omitted corners are far apart. No supplied transport port is used.

Select the four new occurrences \(E_a,E_b,F_a,F_b\). Each of the selected edges \(x,y\) is subdivided once. All normalized surface components retain their type, and the number of nonroot vertices increases by two. The new omitted bigon is \(EF\).

## The two group calculations

First suppose \(c,f\) lie in one omitted cycle. Write its old word, based at \(c\), as \(AB\), with \(A\) beginning in \(x\) and \(B\) beginning in \(y\). Each of these generators occurs only once among the omitted slots. The new omitted cycles have the old slot strings \(A\) and \(B\), separately, together with \(EF\).

Use the new free basis \(X=Ex\), \(Y=Fy\), leaving all other old generators unchanged. The selected relators become precisely the old ones in \(X,Y\). The three affected omitted relators become
\[
                         E^{-1}A,\qquad F^{-1}B,\qquad EF.
\]
Eliminating \(E=A\) and \(F=B\) leaves exactly the old relation \(AB\). This is a Tietze equivalence of the full groups. It identifies the old selected edge with its subdivided path, so it also identifies the normal subgroups of the selected surfaces. The residual groups are therefore isomorphic. In particular this move preserves every finite-order certificate in the partial-support test, with \(q\mapsto q+2\) and \(v-c\mapsto v-c+2\).

Now suppose \(c,f\) lie in distinct omitted cycles, whose old based words are \(A,B\). They merge into one cycle. In the same basis its word is \(E^{-1}AF^{-1}B\), and the new bigon is \(EF\). Eliminating \(F\) gives
\[
                              E^{-1}AEB.
\]
Thus the move replaces the two relations \(A=1,B=1\) by one conjugacy relation and adds the generator \(E\). It gives a free factor \(\mathbb Z\) when \(A,B\) already follow from the other relations. In general the remaining words matter. For example \(A=u,B=u^{-1}\) gives \(\mathbb Z^2\), and \(A=B=u\) gives the Klein-bottle group when no further relations remain.

This distinction has a uniform homological consequence. Let \(H_0\) be rational first homology with these two old relations omitted, and let \(a,b\in H_0\) be their classes. Then
\[
 H_1^{\rm old}=H_0/\langle a,b\rangle,\qquad
 H_1^{\rm new}=(H_0/\langle a+b\rangle)\oplus\mathbb Q\langle E\rangle.
\]
Consequently rational first Betti number increases by
\[
             1+\dim\langle a,b\rangle-\dim\langle a+b\rangle,
\]
which is either one or two. This calculation applies equally after killing the selected surface groups. Same-cycle moves preserve the residual group, and actual projective-plane cuts remove \(C_2\) free factors without changing rational first homology. These operations cannot restore a finite residual group after a different-cycle merge. A further operation supplying an independent relation would be required.

## An exact counted family of sequential splits

Start with the planar anchor having colour permutations \((1,1,c_q)\), where \(c_q\) is a full cycle, and identity registration of the generator names. Use the [common-circle construction](two-noncrossing-triple-partitions.md) with its oriented partitions. In the convention of the verifier the omitted return is \(c_q^{-1}\). Reversing this fixed cycle has no effect on the counts below. Select the two singleton return families. The selected normalization consists of \(q\) spheres, each with one vertex, one loop edge, and two monogons. The group and the residual group are trivial.

Apply \(q-1\) paired same-cycle moves, always choosing two original generators. The new bigons are never used as input. Stop when every original omitted slot is a singleton. If the chosen original omitted slots are \(c,f\), their permutation changes by left multiplication by \((c\,f)\). Thus these histories are exactly the minimal transposition factorizations of the fixed omitted full cycle, read in the corresponding reverse multiplication convention. Every move splits one cycle, and the number of histories is \(q^{q-2}\).

Two consecutive moves on disjoint pairs of original generators commute in the complete registered table after forgetting the new slot names. Their selected prefix insertions use disjoint original slots. Their omitted updates exchange incoming arrows to disjoint target pairs, so neither changes the other pair's incoming source slots. These are precisely the anchors of the new packets. The packets therefore occupy the same rim gaps in either order. This proves commutation for the circle, both triple partitions, and the return permutation. The swapped sequence is still a minimal factorization, so both swapped steps still split cycles.

Conversely the endpoint recovers the order of all events sharing an original generator. In the selected sphere containing an original generator \(x\), its two selected monogons have become two copies of one edge cycle. Starting just after the old selected occurrence of \(x\) and following the return direction lists the new edges in their insertion order at \(x\). Each new omitted bigon identifies the two new edges belonging to one event. Its two selected sphere components identify the pair of original generators used by that event. The event graph is a tree because the transpositions form a minimal factorization of a full cycle, so no event pair repeats.

These recovered lists determine the partial order generated by the event orders at every original generator. Any two histories with those lists are linear extensions of the same partial order. Any two linear extensions are connected by swaps of adjacent incomparable events. Incomparable events use disjoint generator pairs. Hence two histories give the same endpoint if and only if they differ by commuting adjacent disjoint transpositions.

It follows that the number of distinct rooted, marked endpoints is exactly
\[
                         \frac{1}{2q-1}\binom{3q-3}{q-1}.
\]
The count of these commutation classes, with precisely this convention of commuting disjoint transpositions, is stated in Goulden, Jackson and Latour, [*Inequivalent Transitive Factorizations into Transpositions*, §1.2, p. 759](https://doi.org/10.4153/CJM-2001-031-x). The same section gives the generating function \(H=1+zH^3\).

The old labels require only finite cell roles. Mark the original equatorial slots, the selected slots, and the directed root of the equator. Restricting its circular order to the original slots recovers their fixed initial order and hence their original generator names. No separately labelled dictionary is supplied. The [marked linear thickening](projective-plane-cuts-for-registered-returns.md) retains these roles and the return strips, so the endpoint decoder applies to its actual table.

Every endpoint has \(3q-2\) generators, \(2q-2\) nonroot normalized vertices, and trivial residual group. Thus this is a positive linear-size sphere-producing family with unboundedly many prevertices. Its exact endpoint count is exponential in \(q\), with exponential base \(27/4\) before the linear size conversion and finite-role forgetting. It does not give a superexponential lower bound. The larger number \(q^{q-2}\) counts histories whose independent events lose their relative chronology.

## Counting scope and checks

The same-cycle move gives a positive all-size closure operation. It does not establish a superexponential endpoint count. It splits the old omitted cycle into two cyclic intervals and creates one new bigon. No omitted cycle gets longer. Repeated uses of a new bigon only produce two singleton cycles and a successor bigon. Any counting argument must retain distinct endpoints through those splits, rather than count insertion histories.

The [standalone verifier](verify_nonlocal_partial_surface_subdivisions.py) checks the exact nonlocal window, literal noncrossing partitions after the paired move, the normalized surface data, and residual rational homology calculated independently from the new cycle words. It includes a family with one long omitted cycle and the cube's partial projective-plane certificate. It uses only the Python standard library.

Run:

```text
python3 -B worklogs/verify_nonlocal_partial_surface_subdivisions.py
```

The maintained default run passes 70,434 placement tests and 1,601 paired moves. Among the latter, all 552 same-cycle moves preserve the independently computed residual Betti number. The 1,049 different-cycle moves increase it by one in 15 cases and by two in 1,034 cases. The selected surface types and the increase of two nonroot vertices are checked directly from the new permutations. These are table and presentation checks. No sphere-recognition computation is used.

Additional independent inline checks preceding this note tested all 533,106 one-subdivision placements through six triples. Every placement agreed with the stated sector criterion. Canonical subdivision checks for \(p=1,2,3\) and \(n\le5\) gave the exact binomial endpoint counts and the \(n!\) fibres, including all 2,520 histories at \(p=3,n=5\).

The verifier also enumerates the sequential split family through \(q=6\) by default. It reads the incident event orders directly from each final table, compares them with the generating history, and checks that endpoints and commutation classes have identical fibres. The endpoint counts for \(q=2,\ldots,6\) are \(1,3,12,55,273\). The command below includes \(q=7\), where 16,807 histories give exactly 1,428 endpoints.

    python3 -B worklogs/verify_nonlocal_partial_surface_subdivisions.py --count-max-q 7
