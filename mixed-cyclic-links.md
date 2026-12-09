# A complete planar link realized by a unique sphere triangulation and superexponentially many manifold triangulations

For every $k\ge1$ there is an explicit oriented triangulated sphere $L_k$ with $36k$ darts. It has exactly
\[
 B_k=J_k+1+[k\text{ odd}],\qquad
 J_k=\sum_{j=0}^{\lfloor k/2\rfloor}\frac{k!}{(k-2j)!\,j!}
\]
tetrahedral completions on fixed darts. Each completion is a closed orientable one-vertex triangulation with $3k$ tetrahedra. **Exactly one completion gives $S^3$, even on fixed darts.** The summand indexed by $j$ counts the triangulations in this sector of
\[
 \mathop{\#}^{\,k-2j}\mathbb RP^3\ \#\ \mathop{\#}^{\,j}(S^2\times S^1).
\]
For odd $k$ there is one further completion of $\mathbb RP^3$. Relative to $N=3k$ tetrahedra, this one link has $\exp(\tfrac16 N\log N+O(N))$ oriented isomorphism classes of manifold triangulations. [Certificate and exact counts](mixed_cyclic_links.py)

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fixed-dart completions | 3 | 4 | 9 | 26 | 83 | 332 | 1,305 | 5,938 |
| Oriented isomorphism classes | 3 | 4 | 5 | 12 | 17 | 61 | 127 | 530 |
| Sphere completions | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

## The cyclic covering link

Use darts $(i,x)$, with $i\in\mathbb Z/k$ and $0\le x<36$. The triangle rotation $b$ increments $x$ cyclically in each consecutive triple. At $k=1$ the side involution $t_0$ consists of the pairs
\[
\begin{split}
 &(0,24),(1,17),(2,30),(3,15),(4,33),(5,13),(6,21),(7,35),(8,27),\\
 &(9,18),(10,22),(11,31),(12,14),(16,23),(19,20),(25,26),(28,29),(32,34).
\end{split}
\]
Put $\nu(32)=1,\ \nu(34)=-1$, with $\nu(x)=0$ elsewhere. Set $t(i,x)=(i+\nu(x),t_0(x))$. This constructs the cyclic cover of the base sphere branched at the two endpoints of side $(32,34)$. The monodromy around either endpoint generates the sheet translations, so the cover is connected. It has $12k$ triangles, $18k$ edges and $6k+2$ vertices obtained by adjoining the cusps, giving Euler characteristic two. The base is the mixed link in the three-tetrahedron census. [Base census](sphere-fibres.md)

Write $P=b^{-1}t_0$. Its four width-eight cycles are
\[
\begin{array}{ll}
 A=(0,26,24,2,32,33,3,17),& B=(7,34,31,10,21,8,29,27),\\
 C=(1,16,22,9,20,18,11,30),& D=(4,35,6,23,15,5,12,13).
\end{array}
\]
There are four width-one cycles, at $14,19,25,28$. The lifted cusp permutation $p=b^{-1}t$ sends $(i,x)$ to $(i+\nu(x),P x)$. The long cycles have entries
\[
 A^*[8h+j]=(h+\alpha_j,A_j),\qquad B^*[8h+j]=(-h+\beta_j,B_j)
\]
where $\alpha=(0,0,0,0,0,1,1,1)$ and $\beta=(0,0,-1,-1,-1,-1,-1,-1)$. The cycles $C,D$ and the monogons stay in their individual sheets.

## Forcing the possible completions

The completion involution $u$ reverses the cyclic orders of distinct matched equal-width cusps. The permutation $a=ub^{-1}$ has cycles of length three. These conditions characterize the orientable manifold completions of a connected planar link. [Completion criterion](link-completion.md)

For $k\ge2$ the two width-$8k$ cusps pair with each other. Write $u(A^*[r])=B^*[8m+s-r]$, $0\le s<8$, and set $z=-m-1\bmod k$. Record an implied family $u(i,x)=(i+h,y)$ as $x\mapsto(y,h)$, where $h$ is affine in $z$. To initialize row $s$, write $s-j=8q+l$, $0\le l<8$. Then
\[
 A_j\ \mapsto\ (B_l,\ z+1-q+\beta_l-\alpha_j).
\]
The following operations only impose necessary equalities.

1. Pairing $x\mapsto(y,h)$ implies $y\mapsto(x,-h)$.
2. Cusp reversal implies $Px\mapsto(P^{-1}y,h-\nu(x)-\nu(P^{-1}y))$.
3. If $b^{-1}y\mapsto(w,g)$ is known, the cubic law implies $b^{-1}w\mapsto(bx,-h-g)$.

Different target types for one source discard the row. Two displacements with the same target give a congruence on $z$. Applying the rules until no further type is determined gives the following finite calculation on integer coefficient pairs.

| $s$ | Result | Determined out of 36 types |
|---:|---|---:|
| 0, 1, 4, 6, 7 | conflicting target types | |
| 2 | $z=0$ | 16 |
| 3 | $z=0$ | 36 |
| 5 | $2z+1=0$ | 36 |

In each full row the base cusps match in distinct pairs, and the induced $a$ on types has cycles of length three. The congruences and closure rules enforce inverse pairs, cusp reversal and the cubic law, so each permitted $z$ gives a completion. The row $s=3$ always contributes one and $s=5$ contributes one for odd $k$. At $k=1$ all four larger cusps have the same width. Direct enumeration of the eight cusp cycles gives three realizations on the prescribed labelled link and three oriented classes. They are precisely the specializations $s=2,3,5$. [Direct base enumerator](dessin_census.py) · [Base realizations checked against Regina](mixed_cyclic_links.py)

### The row $s=2$ is a two-colored involution

Replace the sheet index $i$ of triangle type $v=\lfloor x/3\rfloor$ by $i-w_v$, with $w_8=-1,\ w_9=1$ and all other $w_v=0$. The 16 known images now lie inside their individual sheets. For each fixed arrow its original displacement is $w_{\lfloor y/3\rfloor}-w_{\lfloor x/3\rfloor}$. This change preserves the sheet of each short-cusp successor and each $b$-step. All long-cusp reversals are already satisfied by the 16 forced images. Thus the remaining constraints are invariant under arbitrary permutations of the reindexed sheets.

Pick $C$ in an unassigned sheet. Match it to $E$ at offset $h$ by $C[r]\leftrightarrow E[h-r]$. Include the resulting pairs and the forced pairs on each sheet involved. Inside these one or two sheets impose inverse pairs, short-cusp reversal and the cubic rule. Reject a contradictory pair, a fixed dart, or a match to the same short cusp. The 24 choices give the following complete matchings.

| Partner $E$ | Only surviving offset | Determined darts |
|---|---:|---:|
| $D$ in the same sheet | 6 | 36 |
| $D$ in a distinct sheet | 6 | 72 |
| $C$ in a distinct sheet | 4 | 72 |

Each matching passes the cubic and short-cusp relations. Combining disjoint parts retains the long-cusp pairing and satisfies all relations. The complete matching uniquely specifies which sheets were paired and by which rule. Fixed sheets of an involution have one realization and each transposition has two colors. Choosing $j$ disjoint transpositions and their colors gives $k!/((k-2j)!\,j!)$ realizations.

## The underlying three-manifolds

For $s=2$, take the unique vertex as basepoint for the cellular fundamental group presentation. Choose a positive end of each three-dimensional edge, with the signed dart generator pointing into its named end. A triangular face gives the cyclic word of the three signed cusp generators in an $a$-orbit. The rotation $b^{-1}$ turns at that corner to the other edge of the face, and $u$ moves to its other end. Using both sides of each face repeats its relation up to cyclic permutation and inversion.

After the change of sheet index, $a$ stays inside each part. The paired long cusp gives the same generator $g_1$ in every part. Every other generator corresponds to two short cusps belonging to a single part. Hence the global presentation combines the local presentations with just $g_1$ identified. In all three cases the relator $g_1^{-1}g_1^{-1}g_1$ kills $g_1$. The remaining triangular relations give the following groups in the verifier's numbering.

| Part | Relations after $g_1=1$ | Group |
|---|---|---|
| Single sheet | $g_4=g_2$, $g_3=g_2^{-1}$, $g_2^2=1$ | $C_2$ |
| Two sheets, either color | $g_7=g_2$, $g_6=g_3$, $g_5=g_2$, $g_4=g_3$, $g_3=g_2$ | $\mathbb Z$ |

The fundamental group of the resulting closed manifold is the free product of $k-2j$ copies of $C_2$ and $j$ copies of $\mathbb Z$. Its abelianization distinguishes all possible $j$ at fixed $k$, and is nonzero for every $k\ge1$. The connected-sum description follows by realization of free product decompositions of closed orientable three-manifold groups, prime decomposition, and the classification of the primes with trivial, order-two or infinite cyclic fundamental group. [Aschenbrenner–Friedl–Wilton, *3-Manifold Groups*, §§1.2 and 2.1](https://www.mat.univie.ac.at/~maschenbrenner/pdf/3-manifold-groups.pdf#page=19) · [Hatcher, *The Classification of 3-Manifolds*, pp. 3–4](https://pi.math.cornell.edu/~hatcher/Papers/3Msurvey.pdf#page=4)

For $s=3,5$ every forced pair has an affine sheet displacement. Translating all sheets by one commutes with $b,t,u$. Forgetting sheets maps each tetrahedron and each face bijectively to its base cell, since the local $A_4$ and $S_3$ actions are regular at both levels. The short cusp widths stay constant. The two end cusps of the distinguished base edge have width multiplied by $k$ and each has just one preimage. Thus the map is a connected cyclic $k$-fold cover branched just over the knot formed by this loop edge. At the unique vertex the local model is the cone on the cyclic sphere cover with two branch points.

At $k=1$ the $s=3$ closure has signature **dLQbcbchxcb** and is $S^3$. Drilling the distinguished edge gives a solid torus, so the edge is an unknot. Its cyclic branched covers are all $S^3$. The $s=5$ closure has signature **dLQabccbcor** with first homology $C_2$. Its distinguished edge also has solid torus exterior. The verifier identifies the actual directed edge from the marked cusp, drills it with Regina's pinchEdge and checks isSolidTorus. [Finite topology verifier](mixed_cyclic_links.py) · [Regina’s drilling and solid-torus recognition](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html)

For $s=5$ the base is obtained by Dehn filling a solid-torus exterior. The knot meridian represents $\pm2$ in the exterior's infinite cyclic fundamental group, since this Dehn filling gives homology $C_2$. The lifted exterior is again a solid torus and represents the index-$k$ subgroup. A meridian of the totally branched lifted edge projects to $k$ times the original meridian, so its class is again $\pm2$ in the lifted exterior's generator. The resulting Dehn filling is $\mathbb RP^3$. This also identifies the base. The same argument with coefficient $\pm1$ proves the sphere assertion.

## The oriented isomorphism classes

For $k\ge2$, an oriented automorphism of $L_k$ preserves or exchanges the two width-$8k$ cusps. On each eight-step period around either cusp there is just one dart for which the cusp across its side has width one. The image of this distinguished dart has at most $2k$ choices, and a connected oriented link automorphism is determined by its value on a dart. The $k$ sheet translations exist. A further involution sends $(i,x)$ to $(-i,\rho(x))$, where $\rho$ is the base oriented link map carrying dart 0 to 8. The verifier checks its dart map, including the exchange of sides 32 and 34 and of $C,D$. It sends $w_{\lfloor x/3\rfloor}$ to its negative on the image triangle, hence acts on reindexed sheets by negation. It preserves the transposition colors, distinguished by matching like or unlike short-cusp types. These maps generate the full group of order $2k$. The $s=3,5$ realizations are each fixed. For $k\ge2$ their homology distinguishes them from each other and from every $s=2$ realization. The size-one case was checked directly.

For a permutation of the sheets with $m_\ell$ cycles of length $\ell$, the number of invariant two-colored involutions is
\[
 H(m)=\prod_{\ell\ge1}\sum_{r=0}^{\lfloor m_\ell/2\rfloor}
 \frac{m_\ell!\,\ell^r(1+2[\ell\ \mathrm{even}])^{m_\ell-2r}}{r!(m_\ell-2r)!}.
\]
A cycle mapped to itself can consist of fixed sheets, or, when $\ell$ is even, can be paired antipodally in either color. Two exchanged cycles of equal length have $\ell$ alignments and two colors. Picking the pairs gives the formula. The oriented count is
\[
 1+[k\text{ odd}]+\frac1{2k}\sum_{\gamma}H(m(\gamma)),
 \qquad \gamma(i)=\pm i+d,\quad d\in\mathbb Z/k,
\]
where the $2k$ maps are counted with multiplicity. By Stirling's formula the term of $J_k$ with $j=\lfloor k/2\rfloor$ has logarithm $(k/2)\log k+O(k)$. Each term is at most $2^k(2k)^{k/2}$ by first choosing the $2j$ moved points and then ordering the partners and colors. The sum over $j$ and the quotient by a group of order $2k$ preserve this logarithmic estimate.

## A common marked face is impossible for the sphere and involution sectors

On the fixed link darts, an occurrence of a tetrahedral face groups the three corner-side darts in an orbit of $a=ub^{-1}$. For each of its three darts $(i,x)$ record $\lfloor x/12\rfloor$, its base tetrahedron in the original sphere model. For the sphere case all three numbers of every face occurrence coincide. For every realization in the case parametrized by two-colored involutions each face occurrence has at least two different numbers.

This distinction is a 36-type calculation independent of the number of sheets. In the sphere case forget the sheet displacements in the full $s=3$ table. In the $s=2$ case each $a$-orbit stays in a singleton or a transposition part after the sheet reindexing, which leaves $x$ unaltered. In each of the three local tables the residue of $u(i,x)$ modulo 36 depends only on $x$, including for the two-sheet tables. The verifier forms the twelve projected $a$-cycles for each table and tests the stated conditions. Consequently there is no shared face-side triple, even allowing arbitrary reorderings of the corners. Changing the link identification cannot create one since a link automorphism preserves the unique sphere realization on the prescribed labelled link and permutes its faces. [Projection check](mixed_cyclic_links.py)

## Linear recognition and recovery of the topology

Given an arbitrary connected oriented link on $36k$ darts, membership in this family can be decided in $O(k)$ time. For $k\ge2$ compute cusp cycles and choose a dart on a width-$8k$ cusp whose paired side lies on a width-one cusp. Reject if it does not exist. In the explicit reference link all such darts form one orbit, by the eight-step periods, sheet translations and the pole exchange above. Hence a single simultaneous traversal from the chosen input dart and the corresponding reference dart $(0,26)$ decides isomorphism of the oriented links. Constructing the reference and visiting every dart cost $O(k)$. For $k=1$ the reference has constant size.

If a completion is supplied, carry its $u$ across that traversal. Reading $u(A^*[0])$ gives the long-pair residue $s$. It recognizes the sphere precisely when $s=3$. For $s=2$, read the partner of $C[0]$ in each reindexed sheet, count the fixed sheets, and obtain $j$ and the entire connected-sum decomposition. Isomorphism of the two-colored sheet involutions under the dihedral action is needed only for comparing triangulations. Thus the underlying homeomorphism type of any supplied completion in this family is recovered in $O(k)$ time.

The verifier checks the local tables with integer arithmetic. The optional topology checks use Regina and the independent SAT enumeration uses Z3. [Program](mixed_cyclic_links.py)

~~~sh
python3 -B mixed_cyclic_links.py --topology --sat 5
~~~
