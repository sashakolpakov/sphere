# Simultaneous realizations of one planar vertex link

Fix \(d=12N\) darts and retain the conventions of the [symmetric-group formula](character-count.md). Let \(Q_N\) be the sum, over isomorphism types of connected oriented planar links, of \(F(F-1)/|\operatorname{Aut}(L)|\), where \(F\) counts realizations on the chosen labelled link. This is the mass of ordered pairs of distinct tetrahedral permutations over the same link, with each isomorphism class of ordered pairs weighted by the reciprocal of its automorphism order. Two distinct permutations in an ordered pair may describe isomorphic triangulations, since a link automorphism can conjugate one to the other. The count concerns one-vertex triangulations of closed oriented manifolds.

## The action of a virtually abelian group

Given two tetrahedral permutations \(a,a'\) on the same link \((b,t)\), write
\[
 u=ab,\qquad u'=a'b,\qquad s=at,\qquad s'=a't,\qquad
 p=us=b^{-1}t,\qquad g=u'u=s's=a'a^{-1}.
\]
The first four permutations are fixed-point-free involutions. The restrictions to the finite factors are free, and \(s,s'\) are conjugates of \(t\) in the respective groups of order six. The equalities for \(g\) use both \(u^{-1}=u\) and \(s^{-1}=s\). Conjugation by either \(u\) or \(s\) inverts \(g\), so \(g\) commutes with \(p=us\). Also \(u\) inverts both \(p\) and \(g\). This gives an action of
\[
  D=(\mathbb Z p\oplus\mathbb Z g)\rtimes\langle u\rangle ,
  \qquad u^2=1,\quad u(p,g)u=(-p,-g)
\]
in additive coordinates on the translation subgroup. The four conjugacy classes of elements outside that subgroup are determined by the coordinate parities modulo two: conjugation by a translation changes the translation coordinate of a reflection by twice that translation. The involutions \(u,u',s,s'\) represent the four classes. Hence no point stabilizer contains a reflection.

Every point stabilizer is consequently a finite-index sublattice \(\Lambda\le\mathbb Z^2\). It is normal in \(D\), because inversion preserves it. Each orbit is the regular action of \(D/\Lambda\) of size \(2m\), \(m=[\mathbb Z^2:\Lambda]\). Distinct lattices give nonisomorphic actions with the named generators fixed. For \(n_\Lambda\) copies of each lattice the full centralizer order is
\[
  Z(\boldsymbol n)=\prod_\Lambda (2m)^{n_\Lambda} n_\Lambda!.
\]

Use the Hermite form \(\Lambda=\langle(h,0),(r,w)\rangle\), \(h,w\ge1\), \(0\le r<h\), with ordered coordinate directions \(p,g\). Here \(m=hw\) and the order of \(p\) on this orbit is \(h\). There are \(2w\) cycles of \(p\). The required degree and genus-zero conditions become
\[
     \sum_\Lambda n_\Lambda\,hw=6N,\qquad
     \sum_\Lambda n_\Lambda\,w=N+1 .
\]
The second condition uses the fact that the vertex link is connected, which is imposed below.

## An exact reconstruction from the lattice orbits

For each such multiset, use its regular permutation models and put \(s=up,\ s'=gup\). If \(g\) acts trivially everywhere, omit the multiset: it describes coincident tetrahedral permutations. Write \(\mathcal C_3\) for cycle type \(3^{4N}\). Then
\[
 Q_N=\sum_{\boldsymbol n}\frac{1}{Z(\boldsymbol n)}
 \#\{\,t:\ t\text{ a perfect matching},\
           st,\ s't,\ t p^{-1}\in\mathcal C_3,\
           \langle p,t\rangle\text{ transitive}\,\}.
\]

Indeed a matching satisfying these tests gives \(b=t p^{-1}\), \(a=st\) and \(a'=s't\). Then \(ab=u\) and \(a'b=gu=u'\) are fixed-point-free involutions. The permutations \(a,b\) have order three and generate a quotient action of \(A_4\); its restrictions to the conjugacy classes of prime-order subgroups act freely, by the conditions on \(b,u\). Likewise \(a,t\) generate a free action of the order-six factor since \(at=s\), \(a\) and \(t\) have the prescribed types. The argument for \(a'\) is identical. The link is connected since \(\langle b,t\rangle=\langle p,t\rangle\), and it has \(2N+2\) cusps by the lattice sum, hence compactifies to a sphere. Thus every matching counted is an actual pair over an oriented planar link; the three cycle-type conditions are required in addition to the lattice data. Conversely the construction in the previous section recovers the lattice multiset and matching from every pair. The quotient by the centralizer gives exactly its reciprocal-automorphism mass.

There are at most \(\exp(O(N^{2/3}))\) multisets in the sum, even before imposing the cusp count. The number of index-\(m\) sublattices is \(\sigma_1(m)=\sum_{h\mid m}h\). Their multiset generating function is \(\prod_{m\ge1}(1-x^m)^{-\sigma_1(m)}\). At \(x=\exp(-\tau)\) its logarithm is bounded by \(C\tau^{-2}\), using
\[
  \sum_{h,w\ge1}h e^{-\tau h w}
       \le \sum_{w\ge1}(\tau w)^{-2},\qquad
 \sum_{\ell\ge1}\ell^{-3}<\infty.
\]
Taking \(\tau=N^{-1/3}\) proves the claim. This bound on the outer sum does not give a bound of that order on the number of matchings tested for each multiset.

For example, a single lattice orbit requires \(w=N+1\) and \(h(N+1)=6N\), so it can occur only at \(N=1,2,5\). This condition is necessary; the existence of a suitable matching must still be checked. More generally the first two cycle-type tests alone count an intersection number of the perfect matching association scheme: both \(t\cup s\) and \(t\cup s'\) must consist entirely of alternating hexagons. This intersection number depends only on the cycle lengths of \(ss'\). The third test \(tp^{-1}\in\mathcal C_3\) depends on the other translation \(p\) and must still be imposed for a planar link. [Perfect matching scheme](https://alco.centre-mersenne.org/articles/10.5802/alco.104/)

## Geometric meaning

The group for an ordered pair of actions agreeing on the modular subgroup is the genuine amalgam
\(\Delta=\Gamma *_P\Gamma\), where \(P=\langle b,t\rangle\). In the octahedral model this is the orbifold group of the double of the uncoloured oriented core across its geodesic modular boundary. In the abstract amalgam \(g=a'a^{-1}\) is a cyclically reduced word of length two: each of \(a,a'\) denotes a face rotation outside \(P\) in its factor. Thus its nonzero powers cannot belong to \(P\), whereas \(p\) has infinite order inside \(P\). This verifies that the two commuting translations really span a \(\mathbb Z^2\) in the universal group. In a transitive finite action the full inverse image of the modular boundary has one component precisely when \(P\) is transitive. The imposed characteristic then makes it one embedded punctured sphere. [The uncoloured core and its modular boundary, Zhang §3.1](https://arxiv.org/pdf/2111.10277v2) · [Octahedral relative handlebodies, Costantino–Frigerio–Martelli–Petronio §1](https://arxiv.org/pdf/math/0402339)

A geometric cover with this property splits along that sphere into the two relative handlebodies described by \(a\) and \(a'\). Each edge of each triangulation gives a cusp annulus with one end on each of its two corresponding punctures. In the double, these annuli are joined according to the alternating components of the two matchings on cusp cycles, giving one torus per component. On each torus, the boundary curves of the punctured sphere are parallel primitive curves. Dehn filling the torus along that slope caps these curves by disjoint meridian disks. Cutting the added solid torus along the disks gives a cyclic sequence of balls, one for each annular sector, each serving as a two-handle on its adjacent relative handlebody. Thus the sphere obtained by capping the punctures separates the two represented manifolds with one open ball removed from each. The result of this particular Dehn filling is their connected sum, with the second orientation chosen to form the oriented double. The retraction identifying the two copies \(\Gamma\) yields the diagonal choices \(a=a'\), which are excluded from \(Q_N\). These subgroups contribute to unrestricted subgroup growth of the double, but give no lower bound on the number of distinct pairs over a planar link.

If both triangulations represent \(S^3\), the double has at least two cusps. Indeed, with only one cusp the specified Dehn filling would produce \(S^3\), so the core of the attached solid torus would be a knot in \(S^3\) whose complement is this hyperbolic double. The double is tiled by \(2N\) regular ideal octahedra. It covers the orbifold of the regular octahedral tessellation, whose group is arithmetic. By Reid's arithmetic knot theorem the complement would be the figure-eight knot complement, of volume \(2.02988\ldots\). Even at \(N=1\) the double has larger volume, since each octahedron has volume \(3.66386\ldots\). Thus the contributions with one cusp in the table below cannot come from a pair of triangulations of \(S^3\). [Goerner, §5.2 and Table 8](https://nyjm.albany.edu/j/2017/23-24p.pdf#page=18) · [Reid, *Arithmeticity of knot complements*](https://doi.org/10.1112/jlms/s2-43.1.171) · [Thurston, Chapter 7, octahedral volume](https://library.slmath.org/books/gt3m/PDF/7.pdf#page=11) · [Adams, *Hyperbolic knots*, §3, figure-eight volume](https://arxiv.org/abs/math/0309466)

The modular boundary also restricts congruence constructions. A spherical vertex orbit has a torsion-free genus-zero stabilizer in \(P=\mathrm{PSL}_2(\mathbb Z)\). Sebbar's classification gives maximum index 60 for such congruence subgroups. Thus whenever all vertex stabilizers contain a principal modular congruence subgroup, their orbit sizes give \(12N\le60V\). Every one-vertex realization with \(N\ge6\) has a noncongruence modular stabilizer. For a matrix congruence cover of the octahedral double this bound applies when the modular embedding is the standard one up to conjugation over the field of definition. Indeed for each defining reduction modulo a fixed ideal, clearing the denominators of that conjugation shows that every modular matrix congruent to the identity modulo a sufficiently divisible rational integer lies in its kernel. This excludes such one-vertex double covers at \(N\ge6\) independently of the represented manifold. [Sebbar, classification theorem and table](https://mysite.science.uottawa.ca/asebbar/publi/proc1.pdf#page=6)

## Pairs that have many orbits

There is a useful bound in the opposite order of enumeration. Fix the link and a first true triangulation \(a\). On its \(2N+2\) cusp cycles, \(u\) induces a perfect matching between cycles of equal width. The second involution \(u'\) similarly induces a matching. The components of their union are even alternating cycles, including double edges when a pair is unchanged. Their number \(k\) is exactly the number of \(D\)-orbits: they are the orbits of \(\langle u,u'\rangle\) on the \(p\)-cycles, and \(D=\langle u,u',p\rangle\) includes the rotation along each cycle. A lattice with parameters \(h,w\) contributes a component of \(2w\) cusps of width \(h\).

Let \(m_j\) be the number of first-matching pairs at width \(j\), and prescribe \(k_j\) alternating components at that width. The exact number of candidates \(u'\) satisfying the cusp-matching conditions is
\[
       \prod_{j:m_j>0} j^{m_j}\,2^{m_j-k_j}
                     \left[{m_j\atop k_j}\right],
\]
where the brackets count permutations by number of cycles. For one width ignore offsets first, and add the last fixed pair on two new cusps. The second matching either joins the new pair to itself, increasing the component count, or inserts it into one of the \(m-1\) edges of the old second matching in either order. Thus the generating polynomial is \(x(x+2)\cdots(x+2m-2)\). Restore the \(j\) reversing offsets per new pair. The formula counts candidates before the tetrahedral relations are imposed.

Since \(\sum m_j=N+1\) and \(\sum j m_j=6N\), the offset factor is at most \(6^{N+1}\). The coefficient \(\left[{m\atop k}\right]\le\binom{m}{m-k}m^{m-k}\), by the elementary symmetric function of \(0,1,\ldots,m-1\). Summing over the possible \(k_j\) with \(\sum k_j\ge K\) therefore gives at most \(\exp(O(N))N^{N+1-K}\) choices of the second realization per first one. The number of possible vectors of component counts is at most \(2^{N+1}\).

Weighting the first triangulations by their automorphisms costs no more than their ordinary count. The earlier [general upper bound](block-upper-bound.md) therefore gives a contribution to \(Q_N\) from \(k\ge(0.51+\epsilon)N\) of at most
\[
          \exp(O(N))\,N^{(0.98-\epsilon)N}
\]
for each fixed \(\epsilon>0\). This estimate gives separate control by number of alternating components. The [planar separator bound](planar-link-growth.md) now gives the smaller upper bound \(Q_N\le N^{2N/3}\exp(O(N\log\log(N+3)))\) over all components together. Indeed each triangulation of a fixed connected link \(L\) gives at most \(|\operatorname{Aut}L|\le12N\) distinct permutations on it. The number of connected planar link types is exponential by planar-map enumeration. Thus \(F(L)\le12N U_N\), which yields the stated estimate after summation. For even \(N\), one link has at least \(\exp(-O(N))N^{N/3}\) distinct manifold triangulations by the [two-tetrahedron construction](two-tet-torsion.md). For this link, the term \(F(F-1)/|\operatorname{Aut}L|\) gives the matching lower coefficient \(2/3\) in the limsup. A bound with only an exponential error on the upper side remains open here.

## Independent finite checks

The [verification program](verify_paired_realizations.py) enumerates the Hermite forms with the two required sums. It tests all \(10{,}395\) perfect matchings on each of the 22 size-one profiles and compares the result with a separate planar-link enumeration. At size two it enumerates qualifying matchings by imposing \(t=z^{-1}t z^{-1}t z^{-1}\) for \(z=s,s',p^{-1}\); the identity follows from \((tz)^3=1\). It checks the completed tables directly and compares against the independent list of 191 planar links.

| \(N\) | Degree and cusp compatible lattice multisets | \(Q_N\) | Diagonal mass | Contributions to \(Q_N\) by increasing \(k\) |
|---:|---:|---:|---:|---|
| 1 | 22 | \(4\) | \(2\) | \(2,2\) |
| 2 | 444 | \(133/12\) | \(85/12\) | \(4,4,37/12\) |

The commands are \(\mathtt{python3\ -B\ verify\_paired\_realizations.py\ 1}\) and the same with argument \(2\).
