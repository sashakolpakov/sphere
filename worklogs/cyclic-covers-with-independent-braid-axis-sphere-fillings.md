# Independent sphere fillings of one cyclically covered braid exterior

There is a fixed six-component link exterior with a connected cyclic
degree-$d$ cover $E_d$ on which $2d$ filling slopes can vary independently.
For $d\ge2$ and $1\le a_i,b_i\le K$, the fillings are spheres with a
four-component link; after forgetting all component names and orientations
there are at least $K^{2d}/(4d)$ different link types. The crossing-circle
cores, covering projection and choice of a page can all be discarded.
The sphere with its link has a mesh of size
$$
                            O\left(d+\sum_{i=1}^d(a_i+b_i)\right).
$$
The exterior cover is the same for all exponent choices at given $d$.
The varying slopes give fillings of that cover. Extending its projection
over a single fixed filling downstairs would impose extra conditions.

The displayed multiplicity counts link types in $S^3$. To transfer it
to bare triangulations, mark the link edges by one finite simplex role
and use the uniform finite-colour subdivision with its uncoloured
inverse. This gives at least $K^{2d}/(4d)$ uncoloured sphere types of
size at most $C d(1+K)$ for an absolute $C$. Some exact size in that
range has at least this count divided by $1+\lfloor C d(1+K)\rfloor$.
Simply erasing the mark on the original mesh can instead lose an
exponential factor. The bound on link types alone does not remove it.
[Finite-colour subdivision and inverse](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery)

## The exterior and the fillings

Take the axis $A$ of the trivial closed three-strand braid. Label its
three closed strands $P_1,P_2,P_3$ for the construction. Put two
crossing circles in separate small time intervals of the solid torus
complementary to the axis. The first bounds a disk intersecting just
strands 1 and 2, once each, and the second bounds a disk intersecting
just 2 and 3, once each. Choose the ordinary crossing-circle framing
given by these disks. Delete tubes of all six components.

The homomorphism given by linking with $A$ modulo $d$ yields $E_d$.
It is surjective on the axis meridian. On the complement of $A$ this
is the usual time circle cover, and the lift of the trivial braid
still has three components. The cyclic branched completion along $A$
is $S^3$: the cyclic cover of its complementary solid torus is a solid
torus, and filling the primitive lift of the axis meridian recovers
the meridian-longitude genus-one splitting. Each lifted crossing
circle bounds its own crossing disk between the indicated neighbouring
strands. All $2d$ disks lie in separate time intervals. In particular
these surgery circles form an unlink after the four retained link
components are forgotten.

At interval $i$ choose the $1/a_i$ and $-1/b_i$ slopes, with signs
of the crossing-circle convention chosen to introduce respectively
$a_i$ positive and $b_i$ negative full twists. Each is surgery with
numerator one on an unknotted component of the split unlink; all can
be performed simultaneously in disjoint balls. The ambient manifold
remains $S^3$. The retained four components are the axis and the
closure of the pure braid
$$
                 \prod_{i=1}^d \sigma_1^{2a_i}\sigma_2^{-2b_i}.
$$
To price the actual triangulation, lift one fixed mesh of the exterior
and its marked boundary coordinates. The original axis and strand
tubes cost $O(d)$ altogether by their standard cyclic solid-torus
models. Every crossing-circle torus is a degree-one copy of its fixed
base chart, since both of its peripheral generators have zero linking
with $A$. One meridional-coordinate change by a unit longitudinal
twist uses a fixed triangulated torus collar, repeatable on the
same-sized end chart. Use $a_i$ or $b_i$ collars and attach a standard
solid torus. This gives the claimed cost, retaining the four link cores
as a marked subcomplex.

## Reading all run lengths from four unnamed link components

The axis links each of the other three components with absolute value
one. Strands 1 and 3 have linking number zero, and the two adjacent
strand pairs have absolute linking numbers $\sum a_i$ and $\sum b_i$.
Both are at least two. Thus the unique component linking all the others
with absolute value one identifies the axis.

In the link exterior the cohomology class $u$ of linking with this
axis is determined up to sign. It fibres the exterior with page a
four-punctured sphere $F$, interpreting boundary collars as punctures.
Its kernel is $\pi_1(F)$. Intersections with the peripheral subgroups
give its four peripheral cyclic groups up to conjugacy. Consider the
double cover of $F$ in which every puncture loop interchanges sheets,
and fill its four punctures. This gives a torus, the double cover of
the sphere branched at four points. A lift of the monodromy acts on
its first homology. The resulting matrix up to sign, integral change
of basis and inversion depends only on the unmarked link. Indeed an
element with $u=1$ acts by conjugation on $\ker u$; changing that
element changes this action by an inner automorphism. On homology of
the capped double fibre an inner basepoint change can introduce only
the deck involution, which acts by $-I$. Reversing $u$ gives the inverse.
Equivalently the torus homology is obtained by abelianizing the
index-two subgroup of $\ker u$ and killing the lifts of the puncture
loops going twice around their punctures.

The neighbouring half twists on the page lift to Dehn twists on torus
curves intersecting once. With a common choice of basis the two
generators $\sigma_1$ and $\sigma_2^{-1}$ have matrices in
$\mathrm{PSL}_2(\mathbb Z)$ given by
$$
 R=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 L=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
$$
The torus lift can be seen directly by doubling a small disk about
each exchanged pair of punctures to an annulus; the lifted half twist
is one core twist. Adjacent lifting arcs have one common branch point
and their core curves intersect there once.
[Four-punctured sphere, torus and braid generators](https://ems.press/content/serial-article-files/32908#page=26)

In the free product presentation
$\mathrm{PSL}_2(\mathbb Z)=\langle S,U\mid S^2=U^3=1\rangle$ take
$S=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and
$U=SR$. Then $R=SU$ and $L=SU^{-1}$ projectively. The positive word
$\prod R^{2a_i}L^{2b_i}$ is a cyclically reduced free product word.
Two such words are conjugate in the free product precisely when their
syllables agree after a cyclic permutation. A reading can start only
where an $L$-run ends and an $R$-run begins, giving at most $d$
ordered exponent lists. Integral changes of basis with negative
determinant and passage to the inverse each introduce at most a
factor two. This proves the $4d$ ambiguity bound for the unmarked
four-component link.
[Free product presentation](https://orbilu.uni.lu/bitstream/10993/38798/1/CAMF-arXiv-v1.pdf#page=46)

## The number of slopes carried by a given solid-torus volume

Fix the triangulated exterior and require the cap charts to match
its boundary triangulations, including the actual gluing maps. With
arbitrary triangulated solid-torus caps of total size at most $T$,
at most $\exp(O(T))$ different lists of meridian slopes can occur.
This conclusion counts slope lists. Different cap interiors can give
different triangulations with the same list.

For a cap with $t$ tetrahedra contract a primal spanning tree for the
cellular calculation. Each triangle relation on the remaining oriented
edges has Euclidean norm at most three, including repeated occurrences.
There are $r=O(t)$ such edges. The integer one-cocycles on them have
rank one since the result has one vertex and the cap is a solid torus.
Choose $r-1$ independent triangle rows. The vector of their signed
maximal minors spans their nullspace and has entries at most $3^{r-1}$
by Hadamard's bound. Dividing by its gcd gives a generator of integral
cohomology, extended by zero on the contracted tree.

Fix a tree-cotree basis on that exterior boundary torus. Its two loops
have length $O(t)$ in the attaching chart: the primal tree and the two
remaining edges give a one-face torus spine after complementary faces
are merged. The two cocycle evaluations $x,y$ therefore have absolute
values $O(t3^{r-1})$. The inclusion of the boundary surjects on the
solid torus's first homology. Hence $\gcd(x,y)=1$ and its kernel, the
meridian, has slope $(y,-x)$ in this basis up to simultaneous sign.
There are at most $\exp(O(t))$ possibilities. Multiply this bound over
cusps and sum over cap-size compositions of total at most $T$.
Each cap has at least one tetrahedron. Relative collars implementing
boundary changes are included in the cap size.

Consequently the varying-exponent braids provide independent choices
that survive both the filling and the loss of extra markers, with
exponential capacity in material size. For this slope channel an
unbounded logarithmic count per tetrahedron requires additional
information, for example from varying the exterior cover itself.
