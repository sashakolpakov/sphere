# Cut-space distance in the four-return mother

Work over the binary field. Use the [signed form notation](the-signed-interlacement-form-in-the-two-order-mother.md)
for pairwise compatible $U,W,R$ on $2m$ sites, $R$ a perfect
matching and $c(U)+c(W)=m+2$. Assume the stacked incidence matrix
is nonsingular over this field. The signed form calculation then
holds over this field, with all ranks and inverses taken there.
Write $r=c(U)-1$, $b=c(W)-1$, $r+b=m$.

## Order independence

Keep $D=UW^{-1}$ fixed. For each matching let $G=R U^{-1}$ and
take the binary subspace
$$
       \mathcal B_G=\operatorname{im}(\partial_D C_G)\subseteq V(D).
$$
This space has dimension $b$ since $M=C_W^\top\partial_D C_G$ is
invertible. If $D$ is itself a perfect matching, read only one
coordinate on each $D$ pair. Then $\mathcal B_G$ is exactly the
ordinary binary cut space of the graph with vertex set the $G$
cycles and one edge per $D$ pair, in the prescribed edge names.

For any two passing matchings, in the coordinates of *any one*
common upper order, the exact identity is
$$
   \operatorname{rank}(X_1-X_2)
             =b-\dim(\mathcal B_{G_1}\cap\mathcal B_{G_2}).
$$
In particular the [odd matrix bound](matchings-isotropic-for-an-odd-form-in-the-mother.md) applies at a fixed labelled
graphic matroid on the $D$ pairs. It does not require the rotations,
vertex names, or even the underlying graph beyond its cut space.

Indeed choose $Y=UL^{-1}$ and $Z=WL^{-1}$, so $D=YZ^{-1}$ and
$Y\le D$. Define a linear map
$$
         \Phi:V(D)\longrightarrow\mathbb F_2^r\oplus\mathbb F_2^b,
       \qquad \partial_D g\longmapsto (x,C_W^\top\partial_D g)
$$
by requiring $g+C_U x$ constant on $Y$ cycles. This determines $x$
uniquely by the same tree on $U,Y$ as in the mixed form calculation.
Changing $g$ by a $D$-constant list preserves this condition because
$Y\le D$.

The map is an isomorphism. For a kernel element $g$ is $Y$-constant,
so $\partial_D g=\partial_{Z^{-1}} g$. This vector is also in
$V(W)$ by the second coordinate. The spaces $V(W)$ and $V(Z)$
intersect trivially by the $W,Z$ tree. Dimensions agree since
$|D|=m$. The tree formula for $X M$ shows that
$\Phi(\mathcal B_G)$ consists precisely of the pairs $(Xv,v)$.
Intersecting two such graphs proves the identity.


In fact the difference matrix itself is independent of $L$ if the
deleted root cycles stay fixed. Every chart has the same second
coordinate. On its kernel, the vectors $\partial_D C_U a$ give
a basis, since for $U$-constant $g$ one has
$\partial_D g=\partial_{W^{-1}}g$ and the map is injective after
normalization by transitivity. On these vectors every chart gives
the same first coordinate $a$. Consequently a change of common
order sends $(x,v)$ to $(x+Qv,v)$ for a fixed binary matrix $Q$,
translating every mixed matrix by the same amount.

## A packing criterion with fixed edge names

In the [four-return mother](two-hamilton-cycles-in-the-four-return-mother.md)
denote the two involutions by $D,R$ and the infinite cyclic
generator by $U$. Put $W=DU$, so $G=RU^{-1}$.
Then the pair $U,W$ is compatible, and the [binary square rank](changing-the-order-on-a-generating-subset-of-the-matching.md#generating-sets-and-orders)
gives exactly the required column independence. The graph for
$\mathcal B_G$ has the $m$ prescribed $D$ pairs as edges.
It is connected since $C_W^\top\partial_D C_G$ is nonsingular.
It has a plane rotation system since
$c(G)+c(GD)=m+2$, using $GD=RW^{-1}$.

For fixed $U,D$ and $a\ge0$ consider a family of passing $R$
for which distinct members have
$$
           b-\dim(\mathcal B_G\cap\mathcal B_{G'})>a .             \tag{1}
$$
The distance can be evaluated by stacking two ordinary incidence
matrices with identical edge names and subtracting $b$ from
their combined binary rank. No choice of a common order is needed.

Let $P_m(a)$ denote the largest size over the fixed pairs of
a family satisfying (1), using both Hamilton conditions and
the full stabilizer generation test. If $L_m$ is the total
number of passing simultaneous classes from the four-return
theorem, then for integer $a\ge0$,
$$
           P_m(a)\le 2m L_m,\qquad
           L_m\le C^m(2a)!\, P_m(a).                              \tag{2}
$$
Indeed $U,D$ are transitive together, leaving at most $2m$
renamings, and there are only exponentially many compatible
pairs $U,D$ up to names. At each fixed pair take a maximal
family satisfying (1). Every remaining candidate lies within
distance $a$ of one of them and the rank bound applies at
each such centre.

For example take $a=\lfloor m/\log(2m)\rfloor$. Then the
two counts in (2) agree up to exponential factors. By the
linear comparison for $L_m$, superexponential growth of $S_N$
is equivalent to unbounded normalized logarithms for these
packings at fixed $U,D$.

One can even require separation much larger than $m/\log m$
along some sequence. If $\log L_m/m=t_m\to\infty$ there, take
$a_m=\lfloor m\sqrt{t_m}/\log(2m)\rfloor$. The trivial count of
three permutations gives $t_m=O(\log(2m))$, so the logarithmic
loss in (2) is $O(m(1+\sqrt{t_m}))=o(m t_m)$. This allows an
arbitrarily slow divergence of the rate.

[Checks](verify_odd_incidence.py) compute the binary matrices
independently from interlacements and compare their differences
and the incidence ranks over changes of common order.
