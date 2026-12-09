# Reciprocal representation sums over refinements of a four-coloured template

The full reciprocal sum over integral homology spheres is exponential on the following class. At coloured degree \(n\), require an intermediate template of relative degree \(d\ge c\log(n+1)\) whose finite fundamental group has order at least \(d/E\), for fixed \(c,E\). The target is a single binary linear group of dimension of order \(\sqrt{n\log(n+1)}\). The class includes nonnormal sphere refinements of arbitrarily large relative degree. [The estimate and examples](#an-exponential-sphere-containing-stratum-with-unbounded-block-size)

For a fixed manifold template with infinite fundamental group the full reciprocal representation sum over every marked refinement tends to zero, allowing arbitrary ramification at its edges. For a finite fundamental group the sum concentrates on refinements through the universal cover. A separate estimate over **varying** intermediate templates improves the bound at the original coloured degree for imprimitive actions admitting small blocks, including their sphere terms.

## The image in a template and the based count

A rooted four-coloured template of degree \(t\) is an actual subgroup \(B\le F_3\) of index \(t\). Collapsing the colour-zero matching gives its labelled three-generator graph. A refinement is an actual subgroup \(H\le B\) of relative degree \(d=[B:H]\) and full degree \(n=td\). Write \(P_B=B/R_B\), where \(R_B\) is the normal closure inside \(B\) of every based cycle return of the six unordered colour pairs. This is the fundamental group of the truncated triangulation, and of the closed manifold when its vertex links are spheres. Write \(P_H\) likewise. [Six simultaneous relations and actual subgroup normalization](even-cubic-sphere-subgroups.md#one-trivial-square-gives-coloured-tetrahedra)

A colour cycle of \(H\) covers a colour cycle of \(B\) in a positive integral degree. Its based return projects to a conjugate of that power of the smaller return. Consequently \(R_H\le R_B\), so \(P_H\) surjects onto \(J=HR_B/R_B\le P_B\). The index \([P_B:J]=[B:HR_B]\) divides \(d\). The map of tetrahedra gives an ordinary covering away from primal edges and vertices and the indicated branching along the edges. If the refinement is a manifold then so is the template. Each component above a vertex link maps onto that link by a positive-degree branched cover of orientable closed surfaces, since it covers the three-colour graph and fills its bicoloured circles by disks. A sphere cannot so cover a positive-genus surface by Riemann–Hurwitz.

There are at most \(A(t,d)=(d!)^{2t+1}/(d-1)!=d(d!)^{2t}\) actual refinements over fixed based \(B\). Indeed \(B\) is free of rank \(2t+1\), and each index-\(d\) subgroup has precisely \((d-1)!\) based labelings. Counting pairs \((H,B)\) may overcount an unmarked \(H\) with several intermediate subgroups.

## One finite quotient for all cover images

Let \(G=P_B\) be the group of a compact connected 3-manifold. By Aschenbrenner–Friedl it has a finite-index residually-\(p\) subgroup for some prime \(p\); its normal core \(K\) is still residually \(p\). Set \(E=(G/K)\times C_p\). Every nontrivial subgroup \(J\le G\) maps nontrivially to \(E\). Projection to \(G/K\) works unless \(J\le K\); in that case residual \(p\) gives a nontrivial finite \(p\)-group image of \(J\), which itself has a quotient \(C_p\). For finite \(G\) take \(E=G\). [Aschenbrenner–Friedl, main theorem](https://arxiv.org/abs/1004.3619)

For \(G_m=\mathrm{GL}_m(2)=\mathrm{PSL}_m(2)\), \(m\ge\max(3,|E|)\), and \(h_m(P)=|\operatorname{Hom}(P,G_m)|\), any nontrivial homomorphism \(P\to E\) implies
\[
       h_m(P)\ge 2^{(m^2-|E|^2)/2-2}.
\]
Take \(\lfloor m/|E|\rfloor\) copies of the regular binary permutation module and pad by \(s<|E|\) trivial dimensions. A nontrivial image element of order \(\ell\) acts as \(k=(m-s)/\ell\) regular copies of \(C_\ell\) and \(s\) fixed coordinates. Its commuting algebra has dimension \(\ell k^2+2ks+s^2\): homomorphisms between two regular modules have dimension \(\ell\), and those between a regular and a trivial module have dimension one in either direction, including even \(\ell\). This equals \(m^2/\ell+(1-1/\ell)s^2\le(m^2+s^2)/2\). Conjugate the whole representation in \(G_m\), of order at least \(2^{m^2-2}\). The orbit comprises distinct based homomorphisms, without a perfectness or homology assumption. [Order and perfect-group amplification](binary-linear-sphere-targets.md#amplification-within-one-simple-target)

Put \(Z_{B,m}(d)=\sum_{H\le B,\,[B:H]=d}1/h_m(P_H)\). For infinite \(G\), every image \(J\) has finite index and is nontrivial. Hence
\[
             Z_{B,m}(d)\le A(t,d)\,2^{-(m^2-|E|^2)/2+2}.
\]
This includes refinements with nonspherical vertex links and nonzero homology. For each fixed template the bound is \(2^{-c n\log(n+1)}\) or smaller for \(m=C\sqrt{n\log(n+1)}\) rounded up, sufficiently large absolute \(C\) and sufficiently large \(n\) depending on the template. There are no spheres in this infinite-image stratum. The earlier gcd test already excludes those spheres by the index of the image; this estimate retains and bounds the representations of every refinement. [Meridian gcd and image index](primitive-branch-width-obstructions.md)

For finite \(G\) of order \(h\), the image \(J\) is trivial exactly for \(H\le R_B\). The degree-\(h\) template relative to \(B\) corresponding to \(R_B\) is an ordinary universal cover when the template is a closed manifold: all base returns map to the identity on \(G\), so every relative width is one and the covering extends over the edges and vertex balls. Equivalently the graph cover is the pullback of the universal manifold cover to the graph spine's one-skeleton. Fixing its root above the template root, the same actual \(H\) has index \(d/h\) in \(R_B\). Therefore
\[
 0\le Z_{B,m}(d)-\mathbf1_{h\mid d}Z_{R_B,m}(d/h)
       \le A(t,d)\,2^{-(m^2-h^2)/2+2}\qquad(m\ge\max(3,h)).
\]
The second sum is zero when \(h\nmid d\). There is no factor \(h\) for this based indexing. Both inequalities persist after restricting to any common subset of the ultimate based \(H\)'s. For the sphere count the equality with the universal lift has zero error. The latter can itself have sphere refinements.

## Varying intermediate templates and a nonabelian restriction inequality

For a finite group \(Q\) let \(Z_Q(t)\) sum \(1/|\operatorname{Hom}(P_B,Q)|\) over all based degree-\(t\) **manifold** templates. Let \(Z_Q(n;d)\) be the analogous sum over degree-\(n\) manifold inputs admitting at least one intermediate template of relative block size \(d\), where \(d\mid n\) and \(t=n/d\). Then
\[
                  Z_Q(n;d)\le A(t,d)|Q|^{\lfloor\log_2 d\rfloor} Z_Q(t).
\]
In fact the image \(J\) and at most \(\lfloor\log_2[G:J]\rfloor\) additional elements generate \(G=P_B\). Adjoining an element outside the current subgroup increases its index over \(J\) by a factor of at least two. Composing a homomorphism out of \(G\) with \(P_H\to J\) fixes all its values on \(J\). Each resulting fiber thus has at most \(|Q|^{\lfloor\log_2d\rfloor}\) elements. This compares the actual intersection sizes of the two handlebody representation loci on each base and refinement, imposing all six returns on the same homomorphism. The bound now follows by summing over actual intermediate pairs. It includes every imprimitive action with this block size; one action with multiple block systems can occur several times on the upper-bound side.

Choose \(Q=\mathrm{GL}_m(2)\) with \(m\ge3\) the least rank such that \(2^{\lfloor m^2/4\rfloor}\ge(n+1)^{11/29}\). Its order is polynomial in \(n\). By its elementary abelian rectangular subgroup and the coloured additive estimate, \(Z_Q(t)\le C^t(t+1)^{8t/29}\). Hence
\[
             Z_Q(n;d)\le
              \exp\!\big(O(n\log(d+1)+\log(n+1)\log(d+1))\big)
                         (n/d+1)^{8n/(29d)} .
\]
The same bound works for every larger binary rank by block inclusion, and also bounds the unweighted sphere population in this imprimitive class. At fixed \(d\ge2\) its factorial coefficient at the original degree is \(8/(29d)\). If \(d\to\infty\) with \(\log d=o(\log n)\), it is \(n^{o(n)}\); for \(d\) of order \(\log n\) it is \(\exp(O(n\log\log n))\). For sphere inputs alone one can get the same fixed-\(d\) coefficient from \(|P_B|\mid d\), hence \(b_1(P_B;\mathbb F_2)\le\log_2 d\), and the ordinary refinement count. The numerical gain uses block imprimitivity and the previous homology estimate. The fiber inequality works for every target and every ultimate manifold, without independent-locus or random-gluing assumptions. It gives no control over primitive actions or a universal exponential bound. [Coloured additive estimate](coloured-jacket-sweep.md#recovering-pairs-even-when-an-entry-cancels-modulo-two) · [Binary target comparison](binary-linear-sphere-targets.md#amplification-within-one-simple-target)

## An exponential sphere-containing stratum with unbounded block size

Fix \(c>0\) and an integer \(E\ge1\). Consider based integral-homology-sphere inputs of degree \(n\) admitting some intermediate template of relative degree \(d\ge c\log(n+1)\) whose finite fundamental group has order \(h\ge d/E\). Neither subgroup is required to be normal. At \(m=\lceil C\sqrt{n\log(n+1)}\rceil\), for a sufficiently large absolute \(C\), the full reciprocal sum on this union is at most \(C_{c,E}^{n}\). Its actual sphere count has the same bound.

For sphere inputs there is a direct ordinary subgroup count. If \(P_H=1\), then \(H\le R_B\), so \(h\mid d\) and \(e=[R_B:H]=d/h\le E\). At \(t=n/d\) the number of possible based templates is at most \(t(t!)^2\), using three free generators. Once \(B\) is specified, \(R_B\) is determined and free of rank \(2ht+1\). Thus the number of refinements is at most
\[
                 A(ht,e)=e(e!)^{2ht}=e(e!)^{2n/e}.
\]
The first count is \(\exp(O_c(n))\) since \(t\log(t+1)=O_c(n)\), and the second is \(\exp(O_E(n))\). Summing over at most \(n\) choices of \(d\) retains the exponential estimate. The improvement over \(A(t,d)\) uses full vanishing of the return quotient. At fixed \(d,h\) with \(h\mid d\), a more precise bound for this part is
\[
      C^t(t+1)^{(8t+11\log_2 h)/29}\, e(e!)^{2n/e},
\]
since the intermediate manifold has mod-two first Betti number at most \(\log_2 h\). Neither expression asserts equality after forgetting the intermediate subgroup.

For the reciprocal estimate, count first all inputs with an admissible intermediate subgroup on which \(J=1\). Their total is bounded by the ordinary lift estimate above, whether or not a different intermediate subgroup has nontrivial image. Every remaining input has some witness \(B\) with nontrivial \(J\). The intermediate link argument gives a closed orientable manifold; by elliptization its finite fundamental group acts on the round three-sphere by orientation-preserving isometries. The map \(\mathrm{SO}(4)\to\mathrm{SO}(3)\times\mathrm{SO}(3)\) has central kernel of order two, by the double covering from the product of the unit quaternions with itself. The subgroup \(J\) is perfect as an image of an integral-homology-sphere group. A nontrivial such subgroup has a nontrivial projection to at least one coordinate. Its image must be \(A_5\) by the classification of finite rotation groups: the cyclic, dihedral, tetrahedral and octahedral cases are solvable. This gives a nontrivial binary representation of dimension four through \(A_5\simeq\mathrm{SL}_2(4)\), uniformly over all templates and orders, including \(h>d\). By the perfect-group gap the total reciprocal contribution of this second class is at most \((n!)^3 2^{-3m^2/4+2m+2}<1\) for large \(n\). Each input in this class is counted once. [Elliptization](https://www.math.ucla.edu/~matthias/pdf/3-manifold-groups.pdf#page=12) · [Etingof, finite rotation groups, Theorem 10.2](https://math.mit.edu/~etingof/groups.pdf#page=22) · [Binary conjugacy gap](binary-linear-sphere-targets.md#amplification-within-one-simple-target)

For examples with an unbounded prime factor, take the simplicial sphere \(C_p*C_p\) for a prime \(p\ge5\) and divide by simultaneous rotations of its two cyclic factors. The diagonal \(C_p\) action is free even on each end circle of the join, preserves orientation, and has manifold quotient with fundamental group of order \(p\). Barycentric subdivision gives a four-coloured quotient template with \(t=12p\), since the upstairs complex has \(24p^2\) subdivided tetrahedra. Its universal lift has \(d=h=p\). One can also take the double branched cover of that universal sphere along the three-edge boundary of a single subdivided triangle. This curve bounds an embedded disk and is an unknot; the double branched cover is again a sphere. Lifting tetrahedra from their interiors and completing around the triangle yields a four-coloured refinement of relative degree \(e=2\). Its branch curve is not preserved by the deck group of order \(p>3\), which acts freely on vertices and hence cannot preserve this set of three vertices. If the ultimate based graph subgroup were normal in \(B\), every deck element of the intermediate ordinary universal cover would lift to a deck transformation of the composite graph cover and would preserve its branch widths. Therefore the ultimate subgroup is nonnormal in \(B\), hence also in \(F_3\). Here \(d=2p\) and \(n=24p^2\). The estimates leave primitive actions and a simply connected intermediate template with large relative degree unrestricted.
