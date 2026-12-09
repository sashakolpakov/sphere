# Finite-index subgroups with spherical modular boundary

The spherical-link condition in Mednykh's cyclic unrooting formula can be evaluated on the **intermediate subgroup**. For each modular boundary component, compute its underlying genus and the images of its cusp and elliptic loops in the intermediate subgroup's abelianization. Only supports of size zero or two on each genus-zero component can contribute. Smith normal forms then count the cyclic epimorphisms satisfying these simultaneous restrictions. The number of supports and intermediate subgroups can still grow rapidly. [Mednykh, Theorem 1](https://arxiv.org/pdf/math/0403317#page=2)

## The marked coset statistic

Use $\Gamma=A_4*_{C_3}S_3$, with generators $a,b,t$ and relations
\[
a^3=b^3=(ab)^2=t^2=(at)^2=1 .
\]
Here $P=\langle b,t\rangle=C_3*C_2$ is the oriented modular boundary group and $p=b^{-1}t$ is a primitive parabolic. A transitive oriented flag action for $N$ tetrahedra has degree $d=12N$ and acts freely on the two finite factors. [Fine, *Fuchsian subgroups of the Picard group*](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/fuchsian-subgroups-of-the-picard-group/17E87BCDFBE76FC8B9773C7FC830E86E)

For a torsion-free $H\le\Gamma$ of index $d$, the vertex links are indexed by $H\backslash\Gamma/P$. The orbit representative $HgP$ gives $J=g^{-1}Hg\cap P$, since $Hgq=Hg$ holds exactly when $q\in J$ for $q\in P$. Write $s=[P:J]$ and $c=|J\backslash P/\langle p\rangle|$. The quotient modular surface has Euler characteristic $-s/6$ before compactification by adding its $c$ cusp points. Its compactification has genus $1+s/12-c/2$. Summing over all vertex orbits gives
\[
 v=|H\backslash\Gamma/P|,\qquad
 z=|H\backslash\Gamma/\langle p\rangle|,\qquad
 G=N+v-\tfrac12 z.
\]
Here $z/2$ counts primal edges because their two ends give distinct cusp occurrences, even at a loop edge. The integer $G$ is the sum of all compact link genera. Thus $G=0$ selects the closed manifolds. Equivalently $E=N+V$. In the unoriented model the corresponding Euler test requires separately excluding reversed edges. [Burton–Pettersson, Lemma 9](https://arxiv.org/pdf/1412.2169#page=5)

To obtain a rooted coefficient, fix $N$ regular copies of $A_4$ and its permutations $a,b$. Let $\mathcal T_N$ contain all involutions $t$ pairing distinct $a$-orbits and reversing their $a$-cycles, with three possible offsets per paired face. The centralizer of the prescribed $A_4$ action has size $12^N N!$. With $v(t)$ and $G(t)$ computed on the entire flag set define the formal series
\[
 F(x,u,q)=1+\sum_{N\ge1}\frac{x^N}{12^N N!}
                  \sum_{t\in\mathcal T_N}u^{v(t)}q^{G(t)} .
\]
The normalized mass is multiplicative under disjoint union, including repeated components through their symmetry factors. Both statistics are additive. Therefore $12x\,\partial_x\log F(x,u,0)$ counts connected, rooted, oriented closed-manifold triangulations by $N,v$. The exponent zero convention is $q^0=1$. Replacing $u^{v(t)}$ by the product of one marker per modular orbit retains its complete boundary profile.

## Intermediate subgroups and branch support

Let $K\le\Gamma$ have index $m=d/\ell$. For every $KgP\in K\backslash\Gamma/P$ take $J_g=g^{-1}Kg\cap P$. Mark one primitive peripheral loop at each cusp and one elliptic generator at each order-two or order-three orbifold point. Transport each mark from $J_g$ into $K$ by conjugation by $g$. Changing representatives or reversing a peripheral generator preserves the vanishing and order tests below. If this modular orbit has size $s$, with $f_2$ fixed points of $t$, $f_3$ fixed points of $b$, and $c$ cycles of $p$, its compactified underlying surface has genus
\[
 g_0=1+s/12-f_2/4-f_3/3-c/2 .
\]
Indeed the elliptic corrections to $-s/6$ are $f_2/2$ and $2f_3/3$, and adding the cusp points increases the Euler characteristic by $c$. [Stothers, modular subgroup signatures](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/abs/on-a-result-of-petersson-concerning-the-modular-group/1C2925C382FA5BE1A1529669C0D3D03F)

Fix an epimorphism $\phi:K\to C_\ell$ injective on finite subgroups, and put $H=\ker\phi$. The kernel is torsion-free because every finite subgroup of the amalgam fixes a vertex of its Bass–Serre tree. Set $e_g=|\phi(gJ_gg^{-1})|$. Exactly $\ell/e_g$ modular components in $H\backslash\Gamma/P$ lie over $KgP$. Each is a cyclic cover with local deck group of order $e_g$. Compactifying at the cusps extends it to a branched cover of the underlying compact surface. The branching index at a mark $w$ equals $\operatorname{ord}\phi(w)$, using the transported element in $K$.

**Support criterion.** All lifted links are spheres precisely when $g_0=0$ at every modular component of $K$ and exactly zero or two marks on each component have nonzero image. To see necessity, take a lifted sphere. A nontrivial finite cyclic group acts on it by rotations after conjugation. For instance, uniformize the compactified cover and conjugate the generator of the resulting finite cyclic Möbius group to a rotation. There are exactly two branch values and the quotient is a sphere. A trivial local group has no branching. Conversely, for genus-zero base the marked loops generate the orbifold group and their product is the identity. With the marked loops oriented coherently in the standard orbifold surface presentation, two nonzero images are additive inverses and each generates the whole local image. Inverting any chosen generator preserves its order and the support criterion. Riemann–Hurwitz gives $2e_g-2(e_g-1)=2$ for the compactified cover's Euler characteristic. If all marks vanish, $e_g=1$. This also explains why a single global cyclic order need not occur on every component.

## A finite abelian sum

Discard $K$ if any compactified modular component has positive genus, or if a finite vertex stabilizer of its Bass–Serre action is noncyclic. Otherwise let $A=K_{\rm ab}$. Take for $T$ generators of all prime-order subgroups in a list of representatives of its finite vertex stabilizers, viewed in $A$. Orders two and three are the only primes involved. Nonvanishing on every entry of $T$ is equivalent to torsion-freeness of the kernel.

For each modular component choose a support of zero or two marked occurrences. Let $B$ be their union, $Z$ the complementary occurrences, and $D=T\sqcup B$. For each $U\subseteq D$, let $r_U$ and $s_{i,U}$ be the free rank and finite invariant factors of $A/\langle Z\cup U\rangle$. Then the number of admissible cyclic epimorphisms on $K$ is
\[
 e_{\rm sph}(K,\ell)=
 \sum_B\sum_{U\subseteq D}(-1)^{|U|}
 \sum_{k\mid\ell}\mu(\ell/k)\,k^{r_U}\prod_i\gcd(k,s_{i,U}).
\]
The innermost sum is divisor Möbius inversion for surjectivity onto $C_\ell$. Inclusion–exclusion forces every entry of $D$ to be nonzero. Repeated entries remain valid as labelled occurrences. A chosen occurrence coinciding with a forced zero cancels automatically. Summing over exact supports counts each character once.

Mednykh's unrooting theorem now gives the ordinary oriented class count
\[
 \frac{1}{12N}\sum_{\ell m=12N}\ \sum_{[\Gamma:K]=m}e_{\rm sph}(K,\ell).
\]
The inner sum ranges over actual subgroups. If enumerating one representative per conjugacy class, weight it by $[\Gamma:N_\Gamma(K)]$. The automorphism group in this formula preserves the chosen orientation. For vertex-refined unrooting, each surviving character contributes $u^{\sum_g\ell/e_g}$. Retaining that weight requires tracking the order of a nonzero branch image on each two-mark support. Order-divisibility conditions can be imposed by requiring integer multiples of the corresponding element to vanish before applying divisor inversion.

More explicitly, for a two-mark support on component $g$, choose one of its marked elements $w_g$ and sum over divisors $e_g>1$ of $\ell$. For a zero-mark support put $e_g=1$. In the abelian sum, insert
\[
  u^{\sum_g\ell/e_g}
  \prod_{g:\,e_g>1}
   \left(\sum_{h_g\mid e_g}\mu(e_g/h_g)\,\mathbf 1_{\phi(h_gw_g)=0}\right).
\]
Evaluate each indicator by adjoining $h_gw_g$ to the subgroup of $A$ divided out in that summand. This produces the vertex-refined unrooted polynomial. A cusp of original width $w$ and branch order $j$ contributes $e_g/j$ cusps of width $wj$ to each lifted component, with $j=e_g$ for an occupied cusp mark and $j=1$ otherwise. Thus the same sum tracks the multiset of cusp widths on each lifted link. Distinguishing two dessins of identical signature requires retaining their full permutation actions.

## Small-index checks

The columns below are the inner sums over $K$. Omitted divisors contribute zero.

| $N$ | $\ell=1$ | $\ell=2$ | $\ell=3$ | $\ell=4$ | $\ell=6$ | Ordinary oriented classes |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 27 | 45 | 0 | 0 | 0 | 6 |
| 2 | 212 | 378 | 40 | 18 | 0 | 27 |
| 3 | 2661 | 2223 | 120 | 0 | 36 | 140 |

One verification starts from every ambient oriented triangulation, including those with singular links. For each orientation-preserving automorphism $h$, quotient its flag set by $\langle h\rangle$ and compute the elliptic marks and cusp monodromies there. Check the support criterion against the direct Euler characteristics upstairs. Every accepted class–automorphism pair contributes $12N/|\operatorname{Aut}|$ to the column indexed by $\operatorname{ord}(h)$. All 18, 237, and 1467 class–automorphism pairs passed at the three sizes. In the identity column, the rooted counts by positive vertex number are $(24,3)$, $(170,35,6,1)$, and $(2154,447,54,6)$. The corresponding ordinary counts by vertex number are $(5,1)$, $(20,5,1,1)$, and $(110,26,3,1)$. [Cyclic quotient audit](cyclic_audit.py) · [Marked census](marked_cosets.py)

A second verification starts directly from the intermediate subgroups at $N=1$. At $\ell=2$, the prescribed $A_4$ action on six quotient flags is its action on the tetrahedron's edges. This follows because the twelve lifted flags form one regular $A_4$ orbit, and its commuting order-two subgroups are conjugate. With this quotient $A_4$ action fixed, twelve involutions $t$ satisfy $(at)^2=1$. Solve the mod-two Schreier relation equations with spanning-tree values fixed to zero. Nine tables admit one character satisfying finite-stabilizer injectivity and the spherical support criterion and three admit two. The centralizer of $A_4$ on six edges has order two. Rooting on six points therefore gives $3(9+2\cdot3)=45$. This is the exponent-two case of the abelian calculation, implemented by linear algebra over $\mathbf F_2$ and enumeration of the resulting characters. At $\ell=3$, the tetrahedral action is on its four vertices. The rotation $a$ fixes a unique point, so $t$ fixes the same point because it conjugates $a$ to its inverse. The resulting involution in a point stabilizer cannot inject into $C_3$. All remaining nontrivial divisors exceed the possible orders in the centralizer of the regular $A_4$ action. The identity contribution is all 27 rooted gluings, since all size-one links are spheres. The size-two and size-three rows were checked by taking quotients by cyclic groups of automorphisms as above. [Size-one character calculation](n1_character.py)

## Polynomial work per intermediate subgroup for bounded vertex number

For triangulations with one vertex and \(\ell>1\), the intermediate subgroup \(K\) must have one genus-zero modular component and its cyclic image must be all of \(C_\ell\). There must be two nonzero marks. Use coherent peripheral generators: delete small disks at the marked points of the compact oriented quotient, orient their boundaries as induced from that surface, and choose paths to a common basepoint. Their classes sum to zero in the abelianization, including the finite-order relations at elliptic points. If the supplied generator at a mark is opposite to this boundary convention, insert a minus sign on its image in this relation. Choose the two coherently oriented marks and normalize the image of one to \(1\) in the additive cyclic group. The other is then \(-1\). Restore all choices of generator by multiplying the number of solutions by \(\varphi(\ell)\). The remaining marks vanish.

Discard \(K\) if it has a noncyclic finite vertex stabilizer. The nontrivial cyclic stabilizers are of orders two and three. Each order-two generator is forced to have the unique order-two image \(\ell/2\), or the contribution vanishes if \(\ell\) is odd. Every order-three subgroup of \(\Gamma\) is conjugate to \(\langle b\rangle\). If such a conjugate lies in \(K\), its point in the coset action has a \(b\)-fixed flag and hence determines one of the transported elliptic marks. Thus all order-three stabilizers are accounted for by requiring their marks to have order-three images. In particular an order-three mark outside the chosen support rules that support out.

After these conditions, the count for a support is the number of solutions to affine congruences on a presentation of \(K_{\mathrm{ab}}\). Compute it by integer Smith form. For example, include the abelian relations, the equations on the two selected marks, and the equations setting all unselected marks to zero. The known nonzero image \(1\) gives surjectivity. The number of possible supports is quadratic in the size of the quotient flag action.

For a fixed number \(V\) of lifted vertices there are at most \(V\) base components. Enumerate their zero or two-mark supports and the additive image of one coherently oriented mark in each nonzero support, then force the other coherently oriented image to be its negative. For independently chosen input generators, multiply each image by its boundary-orientation sign before imposing this equation. Test the prescribed orders at elliptic marks and the resulting value of \(\sum_g\ell/e_g\). The order-two stabilizer equations remain linear. To impose surjectivity, apply divisor Möbius inversion by counting solutions taking values in each subgroup of \(C_\ell\). For a subgroup of order \(q\mid\ell\), write every variable as \((\ell/q)\) times its value in \(C_q\) and divide the right-hand sides by \(\ell/q\) when possible. Thus each case again reduces to affine congruences, and the cost per \(K\) is polynomial in \(12N\) for fixed \(V\). Enumerating the intermediate \(K\)'s is a separate cost. The complementary [fixed-cyclic search](cyclic-fixed-census.md) evaluates the whole column by prescribed flag automorphisms.
