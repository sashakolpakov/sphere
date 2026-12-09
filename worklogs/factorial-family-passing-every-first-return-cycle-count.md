# A factorial family passes the cycle-sum test on every subset

For q=2n use the fixed connected planar anchor with matchings 1,1,R,
where R is the cyclic successor on the q slots. Allow D to be any
fixed-point-free involution pairing an odd slot to an even slot.
There are exactly n! such fourth matchings. The planar anchor is
the connected three-colour residue with Euler characteristic
c(1)+c(R)+c(R)-q=2.

For every D in this family and every nonempty subset I, the three
first returns have at least |I|+2 cycles in total. In fact the first
two are the restriction by first return of D. If I contains p whole
matched pairs and u single ends, they contribute 2(p+u)=|I|+u.
The third is the first return of R^(-1)D, which preserves parity.
When u>=1 the third return adds at least one cycle. When u=0, I
contains an entire odd-even pair, so both parities occur and the
third return adds at least two cycles. This proves the claim.

This includes every partially exposed fibre: the numerical test at
a given candidate deletes precisely the slots outside its residual
domain. Thus its failure to bound arbitrary families already occurs
at a single connected planar anchor, including tests on two or three
remaining slots.

## Which matchings actually give spheres

Put f=c(R^(-1)D). The chord diagram gives a connected orientable
ribbon graph with one vertex, n edges and f boundary cycles. Capping
those cycles gives a closed surface of genus (n+1-f)/2. This is
also the surface represented by the (1,R,D) three-colour residue
(up to reversal of its orientation). Its Euler characteristic is
1+n+f-2n=1-n+f.

The full return presentation has two identical families of D-pair
relations, identifying each variable with its mate's inverse. The
remaining cyclic words are precisely the boundaries of the f faces
of this oriented ribbon surface, in the n chord generators with one
vertex. Its mod-two first Betti number is n+1-f. Equivalently the
face-edge boundary matrix is the incidence matrix of the connected
dual graph and has rank f-1, including any loops counted twice.
The redundant D family matters for the difference between rank and
the numerical cycle sum.

In particular the completion is spherical exactly when f=n+1. If
the genus is positive, the residue is a nonspherical vertex link.
At genus zero the return presentation is trivial and the truncated
manifold criterion gives S³. A one-vertex oriented chord diagram is
planar exactly when its cyclic chord matching is noncrossing: in a
sphere the complement of a small vertex disk is a disk containing
disjoint edge arcs, and disjoint arcs give the converse embedding.
Every noncrossing perfect matching pairs opposite parities, since
each interval cut off by a chord has an even number of endpoints.
The exact number of genuine numbered spheres in this family is
therefore Catalan(n)=binom(2n,n)/(n+1).

Thus all n! candidates obey every numerical first-return inequality
at this valid anchor, while an exact calculation singles out the
exponential-sized sphere family. A bound using that inequality
alone cannot cover arbitrary sets of candidates. The full rank,
simultaneous residue planarity or the group words provide genuinely
additional information. [Return presentation and topology](small-cycle-cosets-of-spherical-fourth-matchings.md)

## Exact rank accounting at a general connected planar anchor

There is a way to keep precisely the rank information lost by the
cycle sum. Work over a field F, on the full nonempty set of q slots.
For each colour let V_i be the subspace spanned by the cycle
indicators of f_i=c_i^(-1)D, and let c_i' be their count. The
dimension o_ij of V_i intersect V_j counts the orbits of f_i,f_j.
The triple intersection consists of constants, since the relative
products include a conjugate of the transitive anchor group. Put

    kappa_F = dim((V_1+V_2) intersect V_3)
              - dim((V_1 intersect V_3)+(V_2 intersect V_3)).

Ordinary dimension addition gives
rank = sum c_i' - sum o_ij + 1 - kappa_F for the whole return matrix.
In the residue built from i,j,D let g_ij be the sum of the genera of
its components. Then 2(o_ij-g_ij)=c_i'+c_j'+k_ij-q, where k_ij
counts the bicoloured circuits of the two fixed colours. The
connected planar anchor gives sum k_ij=q+2. Substitution yields

    q - rank = sum_(i<j) g_ij + kappa_F.

Thus full rank simultaneously forces planarity at all the other
residues and the equality of the two subspaces in the defect
definition. Once all vertex links are spheres, kappa_F is the
first Betti number over F of the associated closed 3-manifold.
The formula uses the full-slot connected planar anchor. Restricted
first returns on an arbitrary subset can change the relative
anchor permutations. No corresponding planarity is assumed there.

As a check on the face-pairing convention, Regina 7.4.1 sphere
recognition on all 153 labelled candidates for 1<=n<=5 agreed with
the genus-zero condition. A separate cycle computation checked all
6,531 nonempty subset tests for 1<=n<=4, and the Catalan count
through n=6. The arguments above hold for every n.

## Its complete cosets are small as well

This same n!-element family already satisfies an exponential
ceiling for every group coset it contains. In fact any coset D0 K
consisting of involutions has abelian K: D0 is an involution, and
(D0 k)^2=1 says conjugation by D0 takes k to its inverse for every
k. Inversion is then an automorphism of K and all its elements commute.

Here products of two of the allowed odd-even matchings preserve the
two shores. An element of K is determined by its action on the odd
shore: D0 k on that shore specifies all the pairs, which specify D0 k
on the even shore as well. Thus K embeds in S_n. The image of an
abelian group on each orbit is regular, so its order is at most the
product of its orbit sizes, at most 3^(n/3). This example therefore
satisfies both the numerical test for every subset and the whole-coset
order test while retaining factorial cardinality. Its exact full-rank
and sphere computations identify the missing condition.

For an arbitrary nonempty I, retain the joint-orbit count o_123 on
the restricted slots. The exact nullity is d-sum c_i'+sum o_ij-o_123
+kappa_F(I), without an anchor assumption. For the odd-even family
the repeated space makes the defect zero for every I. The matrix
after erasing its duplicate family is the incidence matrix of the
bipartite graph between D-pair rows and R^(-1)D-cycle rows with
one edge per slot. Removing slots deletes edges. Restricted full
rank therefore means that the selected edges form a forest, and
every minimal failure is a graphic circuit. An independent headless
audit checked this interpretation and the full-slot identity.

For any candidate at any anchor, the cycle-sum test on all
subsets also has a direct matching interpretation. In the
bipartite incidence graph between slots and named return cycles,
the cycles of a first return to I are exactly the old cycles
meeting I. The numerical condition is therefore
|neighbours(I)|>=|I|+2 for every nonempty set of slots. By Hall's
theorem this is equivalent to the existence of a matching
saturating the slots after deleting any two named return cycles.
The odd-even construction satisfies this whole collection of
matching certificates despite its factorial size. The prescribed
cycle coefficients in the true matrix carry additional information.

## Arbitrary separate-first-return extensions at this particular anchor

For the original (1,1,R,D) family, genus zero is necessary even after
adding any number of auxiliary identity slots. In the (1,B,D) residue
of a putative extension take the bipartite ribbon map with rotations
B_full^-1 and D_full on the slot edges. It is planar in a sphere
extension. Deleting the auxiliary slot edges gives the inherited
rotations R^-1 and D on the surviving graph, since erasing entries
from a cycle commutes with inversion. This is the single cyclic
vertex with subdivided chords described above. A positive-genus
ribbon subgraph cannot lie in a planar ribbon graph. Thus only the
Catalan(n) noncrossing inputs admit any extension in this encoding.
The [three-involution source](universal-involution-first-return-sphere-extensions.md)
avoids this obstruction and every one of its inputs has a finite
sphere extension.
