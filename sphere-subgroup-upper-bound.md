# Counting sphere triangulations by representations in wreath products

This note develops the upper-bound direction of the sphere-growth problem. An exponential bound is a hypothesis to test, not an assumed conclusion. An explicit superexponential family of sphere-producing subgroups would settle the question in the other direction. See [the two alternatives and the requirements for a lower-bound construction](sphere-growth-alternatives.md).

Let \(\Gamma=A_4*_{C_3}S_3\), \(P=\langle b,t\rangle\cong C_3*C_2\), and \(p=b^{-1}t\). Start with every transitive action \(\sigma:\Gamma\to S_n\), \(n=12N\), which acts freely on both finite factors. Its stabilizer \(H\) is free of rank \(N+1\). Truncation of all the triangulation vertices gives a connected compact orientable 3-manifold \(X_\sigma\). The components of its boundary are the compactified modular links, of possibly positive genus. Its dual handle decomposition has one 0-handle per tetrahedron, one 1-handle per triangular face pair, and one 2-handle per edge. Therefore
\[
 \Pi_\sigma=\pi_1(X_\sigma)
       =H/\langle\!\langle w_c:\ c\text{ a cycle of }\sigma(p)\rangle\!\rangle_H .
\]
For a cycle of length \(j\) at \(Hg\), the word \(w_c=gp^jg^{-1}\) reads the dual-edge meridian. The two ends of each primal edge impose the same normal relation. Freeness on the two finite factors guarantees the ends are separate peripheral cycles. [Subgroup and cusp conventions](filtered-subgroups.md) · [Truncation and absence of edge reversal](sphere-coxeter-quotient.md)

**Normal generation alone selects the sphere.** If \(H_1(X_\sigma;\mathbb F_2)=0\), Poincaré–Lefschetz duality gives \(H_2(X_\sigma,\partial X_\sigma;\mathbb F_2)=H^1(X_\sigma;\mathbb F_2)=0\). Exactness of the pair now gives \(H_1(\partial X_\sigma;\mathbb F_2)=0\). Every boundary component is consequently a sphere. Capping by balls preserves the fundamental group and gives a closed oriented mod-2 homology sphere \(M_\sigma\). In particular \(\Pi_\sigma=1\) forces \(M_\sigma=S^3\) by Poincaré, and every sphere supplies such an action. The desired bound is \(C^N\) for the number of actual free subgroups of index \(12N\) whose peripheral words normally generate \(H\). Passing to conjugacy classes costs at most a factor \(12N\).

The finite-target lift identity and labelled exponential formula below apply to the full class of free actions and to its subclass with spherical vertex links. In formulas written for **admissible** actions, that term denotes the spherical-link subclass. The separate test using the number of lifted \(P\)-orbits uses the spherical-link hypothesis. Using the peripheral cycle-product version over all free actions permits the mod-2 homology test itself to select sphere links, since \(\operatorname{Hom}(\Pi_\sigma,C_2)\) is trivial exactly when \(H_1(X_\sigma;\mathbb F_2)=0\). Further imposing vanishing odd-order abelianization then selects the integral homology spheres. The ambient group throughout is the tetrahedral flag group \(\Gamma\). [Finite-target homology projector](homology-conditioned-wreath-counts.md)

## Which subgroup counts are known

**Evaluated homology restriction in the original group.** Let $D_H$ be the integral edge-meridian matrix with $r=N+1$ rows. Vanishing rational first homology of $X_H$ is equivalent to full row rank, and duality then forces all vertex links to be spheres. The [thirteen-twenty-fifths matrix theorem combined with short meridians](three-entry-tree-pivots.md) establishes
$$
 \#\{H\le\Gamma:[\Gamma:H]=12N,\ H\text{ free},\ \operatorname{rank}_{\mathbb Q}D_H=r\}
 \le\sum_H\det(D_HD_H^{\mathsf T})
 \le C^N N^{6N/19}.
$$
This is an upper bound over the entire rational homology sphere class and hence every sphere subgroup, with no normality assumption. All sums are over actual embedded subgroups. Conjugacy and reflection change only factors absorbed in $C^N$. It is a strict improvement on the all-manifold leading coefficient, but it is not exponential.

The [positive wreath formula](positive-homology-count.md) expresses the number of maximal minors nonzero modulo a prime through peripheral cycles with prescribed independent return values. It gives a precise event whose probability under the actual lift distribution must be compared with the uniform wreath-product law. The current bound gives comparison factor $C^N N^{6N/19}$; the factor $e^{O(N)}$ needed for an exponential homology-sphere count remains open. This is a specialization and further counting problem within Müller's framework, not a consequence of its unrestricted finite-factor asymptotic. [Fixed-quotient alternative and literature comparison](rational-homology-subgroups.md)

Krattenthaler–Müller’s Proposition 7(iii) and equation (7.7)(c) apply to this amalgam with \(m_\Gamma=12\) and \(|C_3|=3\). For the number \(f_N\) of **all** actual free subgroups of index \(12N\), they give \(f_1=27\) and \(f_{N+1}=12(N+1)f_N+\sum_{j=1}^{N-1}f_jf_{N-j}\). The sphere condition asks which of these free subgroups are normally generated by their own edge meridians. The recurrence sums over the finite factors and supplies the denominator of the conditioned wreath law. [Krattenthaler–Müller, §7.2, equation (7.7)](https://arxiv.org/pdf/1608.03538#page=12) · [Specialization to the flag group](free-subgroups.md)

Müller's free subgroup asymptotic gives \(12\sqrt{N/\pi}(12N/e)^N(1+o(1))\) individual free subgroups of index \(12N\) in \(\Gamma\). Schlage-Puchta computes the unfiltered subgroup growth coefficient of a finite graph of finite groups by optimizing compatible restrictions to its finite vertex and edge groups. At our regular restrictions its value is \(1/12\) on the index scale. Müller–Schlage-Puchta classify and count finite-index subgroups of free products of cyclic groups of prime order and a free group by their abstract Kurosh type. Tracking these quantities alone leaves the normal closure of the lifted powers of \(p\) inside \(H\) undetermined. All the \(H\)'s under consideration have the same rank at fixed \(N\). Even the complete restricted action \(\sigma|_P\) can occur for a unique sphere realization and \(\exp((N/6)\log N+O(N))\) manifold realizations at \(N=3k\). [Müller, free subgroup asymptotics](https://doi.org/10.1112/jlms/s2-44.1.75) · [Schlage-Puchta, Theorem 3](https://arxiv.org/pdf/1105.1297) · [Müller–Schlage-Puchta, free products](https://doi.org/10.1016/j.aim.2003.09.005) · [Complete link example](mixed-cyclic-links.md)

## The wreath-product specialization

Fix a finite group \(Q\) and the projection \(Q\wr S_n=Q^n\rtimes S_n\to S_n\). A lift of \(\sigma\) labels transport along the action groupoid of \(\Gamma\) on the flags by elements of \(Q\). Around a cycle of \(\sigma(p)\) take the ordered product of the successive labels for \(p\). Changing the starting flag conjugates this product. Let \(L_Q(\sigma)\) be the set of lifts in which every such product equals the identity. Then
\[
                |L_Q(\sigma)|=|Q|^{n-1}|\operatorname{Hom}(\Pi_\sigma,Q)|.
\]
Indeed, choose a base flag and paths to every other flag. Transport along those paths gives \(n-1\) arbitrary elements of \(Q\). The remaining datum is the homomorphism \(H\to Q\) given by based loop transport. Conversely these choices determine transport along every groupoid arrow by composing its two chosen paths with the resulting based loop. The cycle products are transports of the \(w_c\), up to conjugation. Requiring them to be trivial is precisely descent to \(\Pi_\sigma\). With the cycle restrictions removed the right-hand side becomes \(|Q|^{n-1}|Q|^{N+1}\), independently of the manifold. Müller's unrestricted theorem supplies a generating function for representations in finite wreath products. The cycle restriction here is an additional specialization. [Müller, *Enumerating representations in finite wreath products*](https://doi.org/10.1006/aima.1998.1885)

There is an equivalent test involving the fixed subgroup \(P\) and two permutation actions at once. Regard a wreath lift as acting on \(Q\times\{1,\dots,n\}\) by regular translations on fibres. Put \(v(\tau)=|\operatorname{Orb}_P(\tau)|\). Then
\[
            \widehat\sigma\in L_Q(\sigma)
             \quad\Longleftrightarrow\quad
            v(\widehat\sigma)=|Q|\,v(\sigma).
\]
Above a base \(P\)-orbit with point stabilizer \(J\le P\), the number of lifted \(P\)-orbits is \([Q:\phi(J)]\), where \(\phi\) is loop transport at that point. This is at most \(|Q|\). The component has spherical compactification, so \(J\) is the fundamental group of a punctured sphere and is generated by suitably based cusp loops. Equality on this orbit means exactly that all its cusp transports vanish. Equality in the sum forces equality on each orbit. Equivalently each \(P\)-orbit splits into \(|Q|\) unchanged copies.

For possibly disconnected labelled actions admit disjoint unions of admissible components and include the empty action. Define
\[
 Z_Q(x)=\sum_{N\ge0}\frac{x^N}{|Q|^{12N}(12N)!}
           \sum_{\sigma\ {\rm admissible\ on}\ [12N]} |L_Q(\sigma)|.
\]
The restrictions and choices of lifts factor over connected components. The labelled exponential formula and the \((n-1)!\) transitive labelled actions for each individual point stabilizer therefore give
\[
 [x^N]\log Z_Q(x)
       =\frac{1}{|Q|\,12N}
          \sum_{\substack{[\Gamma:H]=12N\\H\ {\rm admissible}}}
                |\operatorname{Hom}(\Pi_H,Q)|,\qquad N\ge1 .
\]
The sum runs over actual subgroups. Equivalently the component weight in the logarithm is \(|\operatorname{Hom}(\Pi_H,Q)|/(|Q|\,|\operatorname{Aut}\sigma|)\) for each action up to isomorphism.

## An exact target for the sphere condition

For a complex affine algebraic group \(Q\), the same path decomposition identifies the scheme of constrained lifts over a fixed \(\sigma\) with \(Q^{n-1}\times\operatorname{Hom}(\Pi_\sigma,Q)\). The maps in both directions use multiplication and inversion. Fixing identity path transports removes the first factor. With \(Q=\mathrm{SL}_2(\mathbb C)\), the remaining space has just the trivial complex point precisely when \(M_\sigma=S^3\). If \(H_1(M_\sigma;\mathbb Z)\ne0\), a nontrivial character of this finitely generated abelian group gives a diagonal representation. For a nonspherical integral homology sphere, Zentner's theorem supplies an irreducible representation. Its conjugation orbit has dimension three, since the centralizer is the center of \(\mathrm{SL}_2\). Heusener and Zentner use this dimension test after checking integral homology. It concerns the entire variety. For every integral homology sphere the trivial point has zero tangent space, since at the trivial representation the tangent vectors are homomorphisms from the abelianization to the additive Lie algebra. Nakayama's lemma gives a reduced isolated point there even when another component contains an irreducible representation. [Zentner, *Integer homology 3-spheres admit irreducible representations in SL(2,C)*](https://arxiv.org/abs/1605.08530) · [Heusener–Zentner, *A new algorithm for 3-sphere recognition*](https://arxiv.org/abs/1610.04092)

For each fixed \(N\), one can also choose a common rational prime \(p_N\) so that \(Q=\mathrm{SL}_2(\mathbb F_{p_N})\) detects every nonsphere of that size. For each nonsphere choose a nontrivial representation over \(\overline{\mathbb Q}\). Such a point exists because the equations have integer coefficients and nontriviality is a finite union of conditions that some matrix entry differs from the identity. The Nullstellensatz allows a point over \(\overline{\mathbb Q}\) in any such nonempty open subset. There are finitely many choices at size \(N\). Take the Galois closure of the compositum of their coefficient fields and a rational prime splitting completely there, avoiding the finitely many denominators and norms of the chosen nonzero entry differences. Reduction gives the required representations simultaneously. Infinitely many completely split primes exist by the Chebotarev theorem. This argument gives no small common prime or asymptotic count. Fixed finite target lists miss explicit nonspherical manifolds as \(N\) grows. Every integral homology sphere has perfect fundamental group, hence every homomorphism from it to a solvable group is trivial. [Examples and tetrahedron bounds](sphere-finite-quotients.md)

## A specific upper-bound problem

A common finite simple target now gives an exact positive alternative on the entire actual free-subgroup pool. There is \(Q_N=\mathrm{PSL}_{2D+1}(\mathbb F_p)\) with \(\log|Q_N|\le e^{CN}\) such that each nonsphere through size \(N\) has at least \(p\) homomorphisms into \(Q_N\), where \(p\) exceeds the entire ambient subgroup count. Consequently
\[
 \#\{H\in\mathcal H_N:\Pi_H=1\}
   =\left\lfloor\sum_{H\in\mathcal H_N}
                       |\operatorname{Hom}(\Pi_H,Q_N)|^{-1}\right\rfloor .
\]
The target order matches the earlier common-target lower bound on the doubly exponential scale. This uses a growing-rank prime-field simple group, and no hypothesis on zeta zeros. The reciprocal sum is an inverse-fibre statistic; Müller's ordinary wreath formula supplies linear counts and moments, not an evaluated estimate for these reciprocals. Bounding this sum exponentially remains equivalent to the sphere upper target. Direct independent lift sampling still has a large normalization cost, even on the Poincaré homology sphere. [Construction, exact formula and sampling limitation](universal-simple-sphere-detector.md)

Write \(A\) for the number of admissible actual subgroups at index \(12N\). For finite \(Q\) put \(B_Q=12N\,|Q|\,[x^N]\log Z_Q\). For a uniformly chosen admissible \(H\) set \(X=|\operatorname{Hom}(\Pi_H,Q)|-1\). Every sphere has \(X=0\). The first two moments of \(X\) come from \(Q\) and \(Q\times Q\), since homomorphisms into a direct product are ordered pairs of homomorphisms. Cauchy–Schwarz on the nonzero values gives the following upper bound for the number of rooted oriented spheres whenever the denominator is positive:
\[
 A-\frac{(B_Q-A)^2}{B_{Q\times Q}-2B_Q+A}.
\]
If the denominator vanishes all candidates pass this test. The displayed quantity equals \(\min_a\sum_H(1-aX_H)^2\). It is superexponential on the full manifold ensemble for every choice of nontrivial finite target, as shown below. A different question is to impose \(H_1(M;\mathbb Z)=0\) first and estimate the proportion of integral homology spheres with no nontrivial representations. The ambient finite-factor asymptotics leave the exponential upper bound for sphere triangulations open.

## A restricted wreath sum with an upper estimate

Let $s(T_H)$ be the minimum perfect-matching forcing number of a maximal meridian occurrence minor, allowing every dual spanning tree. For every finite target $Q$ and every $0\le k\le N+1$, the [occurrence-matching argument](determinant-forcing.md) proves
$$
 \sum_{\substack{H\text{ actual free},\ [\Gamma:H]=12N\\s(T_H)\le k}}
       |\operatorname{Hom}(\Pi_H,Q)|
       \le C^N N^k |Q|^k,
$$
with $C$ independent of $Q$. The counting proof records at most $k$ arbitrary face pairs, followed by face identifications along current edges. The same matching pivots express every other dual generator in the initial ones, hence $\Pi_H$ needs at most $k$ generators. Specifying a set of $e$ omitted edge relations on each subgroup increases the representation weight by at most the factor $|Q|^e$. The lift identity above supplies the corresponding bound in the wreath-product normalization.

This is an evaluated estimate for a restricted class. A uniform $s(T)=O(N/\log N)$ on sphere triangulations is false: the twelve-edge connected-sum trefoil examples have $s(T)=\Omega(N)$. Their knot-complement group gives the inequality $s(T)\ge d(\pi_1(S^3\setminus K))-e(K)$ for every tree and minor. Counting the large-forcing sphere class, or estimating the signed homology expressions without this restriction, remains necessary.

## An obstruction for unconditioned moments

Let \(N=3d\), \(q=|Q|\ge2\), and \(0\le k\le d-2\). The finite target may vary with \(d\). Let \(f\) be any real polynomial of degree at most \(k\), with \(f(1)\ge1\) and \(f(W_H)\ge0\) for every admissible \(H\), where \(W_H=|\operatorname{Hom}(\Pi_H,Q)|\). There is an absolute constant \(c>0\) such that
\[
                  \sum_{H\ {\rm admissible}} f(W_H)
                      \ \ge\ \frac{c\,d!}{72\,d^2 k!}.
\]
The bound also holds for a sum over ordinary oriented triangulations. The proof counts distinct unlabelled sources.

**Subfamilies.** For each \(0\le j\le k\) use the three-tetrahedron branched covering construction with \(x\) a \(d\)-cycle and \(y\) a \((d-j)\)-cycle together with \(j\) fixed points. Every pair is transitive. The covered graph of two meridian circles, after attaching one disk per monochromatic cycle, retracts onto a connected graph of rank \(h=d+1-1-(j+1)=d-1-j\). Thus \(\Pi_H=F_h\) and \(W_H=q^{d-1-j}\). There are \((d-1)!\cdot d!/((d-j)j!)\) labelled pairs, since \(d-j\ge2\) distinguishes the long cycle. Forgetting sheet labels costs at most \(d!\). On each source there are at most 72 projections to the fixed three-tetrahedron base, since the image of one complete flag determines the map. Consequently each subfamily contains at least \(d!/(72\,d(d-j)j!)\ge d!/(72d^2 k!)\) distinct triangulations. [Base and projection bound](branched-lower-bound.md) · [Free rank of the branched covering manifold](cover-enumeration.md)

**Interpolation.** Order the nodes as \(u_i=q^{d-1-k+i}\), \(0\le i\le k\), and write \(\ell_i\) for their Lagrange basis. All nodes exceed one. Set \(C_0=\prod_{s\ge1}(1-2^{-s})^{-1}<\infty\). In \(|\ell_i(1)|\) the factor from a smaller node \(u_t\) is at most \(q^{t-i}/(1-q^{t-i})\). The factor from a larger node \(u_t\) is at most \(1/(1-q^{i-t})\). Hence
\[
 |\ell_i(1)|\le C_0^2 2^{-i(i+1)/2},\qquad
 \sum_{i=0}^k|\ell_i(1)|\le C_0^2\sum_{i\ge0}2^{-i(i+1)/2}=1/c .
\]
Since \(1\le f(1)=\sum_i f(u_i)\ell_i(1)\) and each \(f(u_i)\) is nonnegative, some \(f(u_i)\ge c\). The corresponding subfamily proves the bound.

For \(k=o(d)\) the lower bound retains leading logarithm \(d\log d+o(d\log d)\), or \((N/3)\log N+o(N\log N)\). More generally \(\log(d!/k!)\ge(d-k)\log d-O(d)\), so an exponential bound from such an unconditioned polynomial majorant would require \(k\ge d-O(d/\log d)\) on these sizes. This includes the two-moment estimate by taking \(f(w)=(1-a(w-1))^2\). Restricting first to \(H_1(M;\mathbb Z)=0\) removes every positive-rank example in this proof. The corresponding conditional moments, computed by imposing the homology condition componentwise in \(Z_Q\), remain a possible route.

For several targets, the restriction to free groups is a sum of exponentials whose bases are products of target orders. Newton interpolation bounds the number of distinct such products required for an exponential majorant. [Several finite targets](sphere-wreath-moment-obstruction.md)


## Two simple targets after the integral homology restriction

For all integral homology sphere inputs of size at most $N$, a common prime-field pair $A_5,L_N=\mathrm{PSL}_2(\mathbb F_{p_N})$ detects every nonsphere by an epimorphism. For large $N$, the number of simple quotient kernels of these two types is
\[
 q_H=\frac{|\operatorname{Hom}(\Pi_H,L_N)|-1}{2|L_N|}
      -\frac{|\operatorname{Hom}(\Pi_H,A_5)|-1}{120}.
\]
It is a nonnegative integer vanishing exactly on sphere inputs. Its moments are mixed homomorphism counts supplied by the conditioned peripheral wreath formulas. Moreover, the sum of $|\operatorname{Hom}(\Pi_H,L_N)|^{-1}$ over all actual subgroups in this pool has floor equal to the sphere count, with nonsphere error at most $\exp(O(N\log(N+1))-e^{cN})$. An exponential estimate of the sum remains open. The usual positive even Bonferroni truncations fail already on one fixed hyperbolic integral homology sphere, for all positive even depths below $8|L_N|-118$. This excludes those truncations, not general estimates from the subgroup dictionary. [Complete theorem, formula and scope](simple-quotient-sphere-sieve.md)


Ordinary conditioned moments give positive upper counts modulo primes and prime powers. Divisor averaging controls their off-sphere surplus and required moment order; it does not yet bound their sphere contribution. [Modular formulas and tradeoff](modular-peripheral-moments.md).

## A reconstruction bound for the factors of the representation count

The original native decomposition is an oriented connected sum, so all local homomorphism counts multiply in the same finite target. A second decomposition uses the matching-covered blocks of the Heegaard intersection graph. It applies even inside one large singular component. Crucially, the [block reconstruction](matching-covered-heegaard-count.md) bounds the number of original triangulations by an exponential factor times the product of the numbers of their raw block presentations; there is no uncontrolled ordering or labelling factorial.

For $g=N+1$, a finite group $Q$ and real $z$, let $B_b(Q,z)$ sum $|\operatorname{Hom}(G_P,Q)|^z$ over unlabelled geometric integral homology sphere presentations on $b$ generators with at most three occurrences per generator and connected matching-covered intersection graph. On one-vertex inputs,
\[
 \sum_T |\operatorname{Hom}(\pi_1T,Q)|^z
 \le C^g\max_{b_1+\cdots+b_s=g}
          \prod_i\max\{1,B_{b_i}(Q,z)\}.
\]
The constant is independent of $Q,z$, and marking an oriented flag gives the corresponding bound for actual mother-group subgroups. Positive integer powers are the ordinary peripheral wreath moments; negative one is the positive reciprocal count. The inverse estimate is proved by a deterministic queue of connected spot sets, with retests charged to changed endpoints. Its positive-position entropy and all remaining port identifications are linear in $g$.

The block sums can further be reduced, with exponential inverse multiplicity and unchanged represented group, to presentations in which every generator occurs exactly three times. Degree-two generators form a forest on the relators. Eliminating them merges relator disks; noncrossing chords recover them. Thus the full exponential sphere bound is equivalent to bounding exponentially the number of connected matching-covered geometric presentations
\[
 \langle x_1,\ldots,x_a\mid w_1,\ldots,w_a\rangle,
 \qquad \sum_j\operatorname{occ}_{x_i}(w_j)=3,
 \qquad \langle\!\langle w_1,\ldots,w_a\rangle\!\rangle=F_a,
\]
up to signed generator permutations and the usual relator permutations, inversions and cyclic rotations. Raw occurrences are retained. The exact-three reduction and weighted identities are proved; the exponential estimate for this remaining class is open. [Complete proof](matching-covered-heegaard-count.md#recovering-all-degree-two-generators-from-a-diagram-with-three-crossings-per-generator)

There are evaluated restrictions. Intersection blocks of cycle ranks $k_B$ with $\sum_B k_B\log(k_B+1)\le D$ give at most $\exp(CN+D)$ one-vertex integral homology sphere triangulations. Independently, a primal spanning tree and $s$ additional edges missing $k$ tetrahedra give $C^N(N+1)^{b+s+k}$, where $b=b_1(M;\mathbb F_2)$. Neither condition is known to have linear total logarithmic cost on every sphere. [Selected-edge bound](tetrahedra-met-by-primal-edges.md)

A proposed pointwise simplification must also account for the [one-meridian example](one-omitted-meridian.md): on actual sphere actions, deleting only one edge relation at the prime-field detecting target increases the representation count by $\exp(\Omega(N\log p))$, including surjective kernels. This excludes that specified pointwise relaxation, while leaving aggregate estimates with all meridians imposed open.

## An equivalent single-word problem in a smaller amalgam

The remaining presentation count can now require exactly three crossings on **every curve of both systems**. The [direct construction](cubic-heegaard-count.md) takes a one-vertex native genus-$g$ integral homology sphere diagram to genus at most $387g$, preserving its group. A bounded alphabet of marks recovers the original raw presentation with exponential multiplicity. This holds for arbitrary nonnegative group-dependent weights, including positive homomorphism moments and reciprocals. It needs no preliminary decomposition into matching-covered blocks.

Put $\Lambda=\langle r,s,t\mid r^3=s^2=t^2=(rt)^2=(st)^3=1\rangle\cong S_3*_{C_2}S_3$, $p=rs$, and
$$
R_H=\langle\!\langle H\cap x\langle p\rangle x^{-1}:x\in\Lambda\rangle\!\rangle_H.
$$
The exponential bound for all uncoloured sphere triangulations is equivalent to an exponential bound in $a$ for all actual torsion-free index-$6a$ subgroups $H\le\Lambda$ with $H=R_H$. A degree-$6a$ action gives two systems of cubic curves on a connected oriented surface. Attach 2-handles along them on opposite sides of its product collar. The curve disks retract onto the quotient Bass–Serre graph; the remaining face disks attach along precisely the returning powers of $p$. The resulting compact manifold has group $H/R_H$. If trivial, all its boundary components are spheres, and capping gives $S^3$ with a recoverable marked triangulation of size $O(a)$. This includes multiple cut-surface components and redundant disk systems. [Full proof](cubic-peripheral-amalgam.md)

The unrestricted recurrence is $f_1=8$ and $f_{a+1}=6(a+1)f_a+\sum_{i=1}^{a-1}f_i f_{a-i}$. It counts all actual free subgroups and has $\log f_a=a\log a+O(a)$. For a fixed transitive action, the return-constrained lifts to $Q\wr S_{6a}$ number
$$
|Q|^{6a-1}|\operatorname{Hom}(H/R_H,Q)|.
$$
Thus Müller's representation framework applies with the sphere quotient retained. Estimating the zero-quotient class remains the unresolved step. The subgroup $\Lambda^+=\langle r,u\rangle=C_3*C_3$, with $u=st$, has index two and $p^2=[r,u]$. The distinction from the ordinary parabolic cusp word matters: cusp-counting estimates alone do not bound this normal-generation restriction. The original group $\Gamma$ still gives the exact dictionary at index $12N$; the new comparison changes size linearly.

An evaluated sector survives before the cubic regularization. If $h$ relators have length at least three in a connected matching-covered rank-$a$ exact-three-generator diagram, all integral homology sphere presentations in that sector number at most $e^{Ca}(h+1)^h$. Their nonnegative $z$-moment is at most $e^{Ca}(h+1)^h|Q|^{zh}$. Contracting the two-letter forest preserves the group, while a plane-map code and noncrossing reconstruction give the multiplicity bound. This yields exponential growth when $h\log(h+1)=O(a)$; spheres with $h=a$ prevent assuming the condition universally. [Proof and explicit endpoint examples](exact-three-relator-count.md)

## Evaluating the new homology restriction

For all sphere subgroups, and more generally the entire mod-two homology-zero class, the current bound is $C^a(a+1)^{3a/7}$. The binary matrix theorem retains four sevenths of the rank in blocks of order at most three. Reducing overlapping squares and using odd matching parity gives an oriented graph of maximum total degree four; the feedback-vertex bound supplies the retained fraction. At Betti budget $b$ the exponent is $(3a+11b)/7$, with the corresponding reciprocal additive-target estimate in characteristic two. [Proof and primary theorem](cubic-four-sevenths-minors.md)

Over every coefficient field the entire new amalgam pool satisfies
$$
\#\{H:[\Lambda:H]=6a,\ H\text{ torsion-free},\ b_1(H/R_H;F)=0\}
\le C^a(a+1)^{4a/9}.
$$
Cutting along one system gives planar cubic maps whose three-ended spots are paired. The projected opposite curves have full rank in the graph of cut components. The five-ninths matrix theorem and signed-port reconstruction recover at least $5/9$ of the cotree pairs up to one lost unit. Its proof uses the Baste–Rautenbach–Sau matching algorithm and bounded invertible blocks for its six exceptional patterns. [Matrix theorem](cubic-five-ninths-minors.md) Entire cut maps cost only exponentially, and the decoder's degree bound is on their ports, not on the sizes of the maps. The proof covers every field, multiple cut components and arbitrary square supports. At fixed sewn genus $g$ the exponent is $4g/9$. For Betti budget $b$, allowing the smaller-genus cut side gives exponent $(4a+14b)/9$, and the reciprocal additive-field sum has exponent $4a/9$ when the field order is at least $(a+1)^{14/9}$. [Full proof and field argument](cubic-spot-pairing-count.md)

The earlier independent graph bound remains useful at larger Betti budgets:
$$
\#\{H:[\Lambda:H]=6a,\ H\text{ torsion-free},\ b_1(H/R_H;F)\le b\}
\le C^a(a+1)^{(127a+64b)/191}.
$$
Each edge of the cubic quotient graph appears four times in the full return system. A four-entry matrix lemma retains 64/191 of the return rank in bounded invertible blocks. Their circulations give insertion paths of linear total length, leaving the complementary rows as freely specified edges. This is an evaluated constrained count. For $q\ge(a+1)^{64/191}$ its additive-field reciprocal sum is at most $C^a(a+1)^{127a/191}$. That reciprocal still assigns weight one to every integral homology sphere. [Proof and all-field normalization](bounded-block-four-entry-minors.md)

At sewn genus $g$, sphere subgroups satisfy $a\le2g+1$ and number at most $C^a(g+1)^{(3g-a)/2}$. Both redundant disk systems have a controlled inverse at total retained genus $g$. A tree choice leaves at most $4g-a$ intersections; contraction of the two-occurrence forests supplies the exponent. The same estimate holds for the union of all mod-two homology-sphere outputs. [Genus-dependent proof](cubic-redundant-disk-count.md)

Inside $H_0=[C_3*C_3,C_3*C_3]$, the nine returns are the square words of $K_{3,3}$. Two prescribed square permutations with combined support at most $k$ give $C^n(n+1)^{b+6k}$ actual subgroups of index $n$ in $H_0$ and quotient Betti number at most $b$. When both are identities, the quotient is a closed surface group and the compact manifold is a punctured surface product. The sphere class is counted exactly by rooted planar hypermaps. One prescribed identity alone still contains the full sphere problem, even when all other square permutations are fixed-point-free. [Exact class and support bound](even-cubic-sphere-subgroups.md)

Counting many $p$-cycles cannot replace these quotient conditions. Explicit complete diagrams with one planar cut component, exactly $a+2$ cycles and positive-rank free quotient already occur superexponentially. The uniform free-product word measures in Puder–Zimhoni have a different law from pairs simultaneously inverted by the required involution. [Counterexamples and source hypotheses](cubic-glide-cycle-moments.md) The exact index-two operation also retains odd-return relations as squares; it is a branched double cover, not an automatic sphere cover. [Topology of squared returns](cubic-squared-returns.md)

The full one-trivial-square class now has a stronger direct count. Its based four-coloured homology spheres with $2n$ tetrahedra number at most $C^n(n+1)^{5n/18}$. Two planar residues give an incidence graph of rank $g\le n/3$; the missing returns have total raw length $2n$. A random ordering of a matched rank minor gives $g^2/(2n)$ directly recoverable port pairs. Unbounded polygon lengths cause no additional factorial cost. This includes all eight other square permutations being fixed-point-free. [All-field proof](coloured-return-pairing-count.md)

For $Q=\mathrm{PSL}_2(q)$, the same circuit order gives the positive-moment estimate $C^{(1+z)n}(n+1)^{5n/18}|Q|^{zn/3}q^{-zn/18}$ over this homology-sphere class. Its mixed-word bound is uniform in all specialized coefficients and in $q$. Integer moments are normalized return-constrained wreath counts. The estimate uses the shared equations, beyond the unrestricted Müller identity; the needed exponential reciprocal estimate is still missing. [Proof and normalization](coloured-psl2-return-moments.md)

An initial simplifying wave cannot be required in a general cubic sphere reduction: explicit complete wave-free examples exist in every genus divisible by four. Complementary pairs meeting once always exist, but controlling other intersections through successive cancellations remains a possible route. [Construction and distinction](cubic-wave-free-unknot-tower.md)

There is now an exact obstruction to treating proper collections of return types separately. In the four-coloured model all 63 proper collections give free or surface groups determined by ten cycle/component counts. A recoverable linear-size construction puts every orientable triangulation through a specified size bound at one common profile while preserving its manifold. This profile retains the full sphere problem and contains superexponentially many nonspheres. Even all finite-target counts of every proper quotient, regarded as standalone scalar data, fail to distinguish these topologies. The conclusion does not apply to shared-variable representation equations or to compatible quotient maps; their joint constraint can restore all six types. [Proof and precise scope](proper-colour-return-quotients.md)


The latest characteristic-two count in the full one-square class is $C^n(n+1)^{8n/29}$. A sweep through a binary minor on ports of perimeter at most six retains one fifth of its order. A bounded-degree parity decoder permits repeated visits. Combined with raw priorities this gives a saving of at least $(11r-2n)/29$ at rank $r$. The every-field $5n/18$ estimate remains separate. The same geometric model identifies the six shared constraints with the intersection of the two handlebody representation sets inside that of their common Heegaard surface. [Proof and exact maps](coloured-jacket-sweep.md)

On integral homology spheres central target extensions have unique lifts, while $(\mathbb F_q^2)^k\rtimes\mathrm{SL}_2(q)$ amplifies every nontrivial $\mathrm{PSL}_2(q)$ representation by at least $q^{2k}$. The exact formula retains twisted first cohomology and all relations on one representation. Its reciprocal aggregate still needs an exponential estimate. Separately, explicit cancellation grids have a permanent obstruction to reducing genus at linear size, while a single bigon removal can erase exponential matching multiplicity. A geometric reconstruction argument must permit simplification or compression. [Target identities and literature](shared-return-targets.md) · [Cancellation obstruction and its limit](cubic-pivot-permanent.md)


## Original-size improvement and a count allowing bigon removals

The short-edge-meridian charge and stronger sparse-matrix theorem improve the full original tetrahedral count to $C^N N^{6N/19}$, also for rational homology spheres and the positive determinant-weighted actual-subgroup count. The exact Müller recurrence remains the ambient normalization; the extra saving comes from estimating the meridian restriction. [Complete improvement](three-entry-tree-pivots.md)

There is also a counting bound for complete three-crossing Heegaard diagrams that permits arbitrary isotopies between complementary-pair cancellations. With $t$ branching binary pivots and residual genus $k$, the count is $C^a(a+1)^{\min(a,k+3t)}$. At original one-vertex tetrahedron size, $a=N+1$. More precisely, on original binary support components of orders $r_i$ the exponent outside $C^a$ is $\sum_i\min(r_i,k_i+3t_i)\log(r_i+1)$. A temporary endpoint graph determines where seed mates may lie before any pair is chosen, so the component refinement has an explicit inverse. The full exponential sphere target would require controlling this weighted cost, or a different count retaining full normal generation. [Proof and limits of the cancellation condition](cubic-pivots-with-bigons.md)


For the full shared representation count, a single simple binary target now has the uniform perfect-group gap $h_{\mathrm{SL}_m(2)}=1$ or $h_{\mathrm{SL}_m(2)}\ge2^{3m^2/4-2m-2}$. Thus dimension of order $\sqrt{n\log(n+1)}$ suppresses the aggregate of all detected integral homology spheres below one. A nontrivial non-Haken prime summand guarantees detection at dimension at most $\exp(CN)$ in this prescribed characteristic. This does not estimate the remaining sphere mass. [Gap, topology and sharp scale of common-target size](binary-linear-sphere-targets.md)
