# The slope polynomial and an exact two-layer stabilizer test

Use the [two-layer construction](grid_one_layer.md) in the flag
mother $\Gamma=A_4*_{C_3}S_3$. Put $H=P^2$, $K=PU$. Assume $H,U$
transitive together and $c(H)+c(U)+c(HU)=n+2$ on $n>0$ sites.
Write $q=c(K)$ and let $P$ have $k$ even cycles and $o$ odd ones.
On each $K$ cycle $C$ use a coprime pair $a_C,b_C$ with either
entry possibly zero. Signs in the following test are those of
$W_C^{a_C} D_i^{b_C}=1$, where $W_C$ starts at $i$ in reverse $K$
order and $D_i=e_i e_{Pi}$.

Make a $q$ by $k$ matrix $L$, with one column per even $P$ cycle.
Give its sites alternating signs and sum these in each $K$ cycle.
Write $O$ for the unsigned incidence matrix on the odd $P$ cycles.
All determinants of empty matrices are one.

**All coefficients.** The order of the abelianization of the
stabilizer quotient, with zero denoting infinite order, is
$$
 \boxed{
 \Delta=2^o\left|\sum_{\substack{I\subseteq\{C\}\\ |I|=k}}
  \det(L_I)^2 \prod_{C\in I}a_C
  \prod_{C\notin I}\left(b_C+\frac{|C|}{2}a_C\right)\right| .}        \tag{1}
$$
Here $L_I$ selects rows. For any choice of primitive pairs a pass
therefore requires $\Delta=1$. In particular $L$ must have
independent columns spanning a primitive sublattice, and
$$
      q\ge k+o,\qquad \#\{C: |C|\text{ odd}\}\ge o.                  \tag{2}
$$
In fact the rows of $[L\ O]$ with $a_C$ odd must span modulo two.

**One full coefficient.** Suppose $U$ or $HU$ is a full cycle.
The full nonabelian group is trivial if and only if
$$
 \boxed{\quad q=k+1,\quad
     o+\#\{C:|a_C|\ne1\}\le2,\quad
     2^o\left|\frac n2\prod_C a_C+
                \sum_C b_C\prod_{C'\ne C} a_{C'}\right|=1.\quad}     \tag{3}
$$
A zero horizontal exponent counts towards the middle test. There
exist passing slopes exactly when $q=k+1$ and $o\le1$. It suffices to
take $a_C=1$ throughout and put $\sum b_C=2^{-o}-n/2$, at one
cycle if desired. Thus in this case the subgroup criterion reduces
to two cycle counts before choosing exponents.

## Linear calculation with both parities

In the additive equations introduce one variable $d_C$ per $K$
cycle. The equations are precisely
$$
   x_i+x_{Pi}=d_{[i]_K},\qquad
   a_C\sum_{i\in C}x_i+b_C d_C=0 .
$$
This is a square presentation. Indeed adjoining $d_C$ replaces
the transport differences around $C$ by their common value, removing
one redundant difference. Abbreviate $d_{[i]_K}$ to $d_i$.

On an even $P$ cycle choose the first $x$ freely. The closing equation
is the corresponding coordinate of $L^\top d=0$. The free starts
enter the $K$ sums with coefficient matrix $L$. On an odd cycle
the equation determining its first $x$ has coefficient two. Eliminating
these starts over the rationals gives the external factor $2^o$.
If $L$ lacks full column rank the determinant is zero. Otherwise
put $r=q-k$, and let $B$ have as columns an integral lattice basis
of $\ker L^\top$. For $d\in\ker L^\top$ use zero free starts and let
$Rd$ be the resulting vector of $K$ sums. Extend this linear map
arbitrarily off the kernel.

We need the following identity, also with odd cycles present.
$$
             B^\top R B=B^\top\operatorname{diag}(|C|/2) B.          \tag{4}
$$
For the quadratic form use
$\sum_i x_i d_i=\tfrac12\sum_i d_i^2$, by $d_i=x_i+x_{Pi}$ and
permutation invariance. To see symmetry use two solutions as the
two coordinates of $x,d$. Put $S=K^{-1}P^{-1}$, so $SH=U^{-1}$,
and let $h_i=x_{P^{-1}i}$. Then
$$
       d_{Si}=h_{Pi}+h_i,\quad d_i=h_{Pi}+h_{Hi},\quad
       h_{Hi}-h_i=d_i-d_{Si}.
$$
The common differences telescope around $H$ and $S^{-1}$. By the
[two-tree integration](local-pair-slopes-in-the-cubic-mother.md#integrating-the-extra-relations)
they are $\ell_{Hi}-\ell_i$ with $\ell$ constant on $HS$ cycles.
That integration uses only the cycle equality and transitivity for
$H,S$. Here $S=(HU)^{-1}$, so both hold. Then $h_i=c_i+\ell_i$,
$d_{Si}=f_i+\ell_i$, with $c,f$ constant on $H,S$ respectively.
Consequently
$$
 \sum_i(h_i\wedge h_{Hi}+d_i\wedge d_{Si})
   =\sum_i(\ell_i\wedge\ell_{S^{-1}i}+\ell_i\wedge\ell_{Si})=0 .
$$
Indeed $\ell_{Hi}=\ell_{S^{-1}i}$ and the constant terms cancel
on their cycles. Substitution into the left side gives
$-2\sum_i x_i\wedge d_i$. This proves (4) by polarization.

Let $J$ be the index of the columns of $L$ in their saturation.
Temporarily take every $a_C$ nonzero. Removing one factor $a_C$
per slope row leaves the block determinant
$$
     \begin{pmatrix}0& L^\top\\L&R+\operatorname{diag}(b_C/a_C)\end{pmatrix}.
$$
Its absolute value is $J^2$ times the absolute determinant of the
lower right block restricted on both sides by $B$. To see this,
use unimodular row operations taking $L$ to a square block above
zero rows and use their transpose on the corresponding columns.
The final rows of the operation matrix can be taken to be $B^\top$.
Expanding twice gives the claim. Also
$|\det L_I|=J|\det B_{I^c}|$, by complementary minors of this
unimodular matrix and its inverse. Apply (4) and Cauchy–Binet.
Restoring the factors gives (1). The identity before absolute
values holds up to an overall sign independent of the slopes,
so it extends polynomially to zero entries.

For the divisibility assertion we must check that powers of two
in the denominator cannot cancel any factor of $J$. For integral
$d$ the doubled solution $2x$ is zero modulo two on every even
cycle and constant with value $(O^\top d)_j$ modulo two on odd
cycle $j$. Thus (4) implies
$$
       B^\top\operatorname{diag}(|C|) B
             \equiv B^\top O O^\top B\pmod 2 .                    \tag{5}
$$
For odd nonzero $a_C$, this proves that the restricted determinant
multiplied by $2^o$ has no denominator divisible by two. For general
$a_C$, expand first in the $b_C$. The coefficient at a set $T$ of
such factors uses $b_C$ on $T$ and $a_C$ elsewhere. Apart from
$2^{o-r+|T|}J^2$ and a sign it is the coefficient of
$\prod_{C\in T}z_C$ in
$$
       \det\!\left(B^\top\operatorname{diag}(|C|)B+
                         \sum_C z_C B_C^\top B_C\right)
$$
where $B_C$ denotes a row. In multilinear expansion at least
$r-|T|-o$ independent factors of two are available when this
number is positive. Indeed use row operations invertible modulo
two to make all but at most $o$ rows of the constant matrix even
by (5). At most $|T|$ rows can use variable entries. This proves
$J^2\mid\Delta$ in every case.

Finally put $d=0$ modulo two. Then $x$ is constant on each $P$
cycle. The only constraints are the indicated rows of $[L\ O]$
modulo two. A pass requires full rank. In particular $r\ge o$ and
$O^\top B$ has rank $o$ modulo two, since $B$ reduces to a basis
of the annihilator of $L$. Now the right side of (5) has rank $o$,
so at least $o$ rows have odd $|C|$. This proves (2).

## A full coefficient makes one incidence graph a tree

Call a pair of permutations plane when it is transitive and the
cycle counts of the pair and product sum to $n+2$. Choose
$$
     (T,V)=(P,U)\ \text{if }HU\text{ is full},\qquad
     (T,V)=(P^{-1},HU)\ \text{otherwise}.
$$
Then $TV=K$, $T^2V$ is full, and $(T^2,V)$ is plane. Its incidence
graph, one edge per site joining its two cycles, is a tree.
Passing from $T^2$ to $T$ identifies $k$ pairs of vertices. The
cycle inequality for $T,V$ gives $q\le k+1$, with equality
exactly for a plane pair.

In the other direction the alternating columns sum to zero down
each column, so their independence requires $q\ge k+1$. In
particular (2) now gives $o\le1$ on every pass.

The transport equations alone give a common central element
$D_i=D$. Indeed in the multiplicative version of the integration
above, $h_i=e_{P^{-1}i}$ satisfies
$h_i^{-1}h_{Hi}=D_{Si}^{-1}D_i$. Write
$h_i=c_i\ell_i,\ D_{Si}=f_i\ell_i$, where $c,f,\ell$ are constant
on $H,S,HS$ respectively. As in the
[local pair calculation](local-pair-slopes-in-the-cubic-mother.md#integrating-the-extra-relations),
$e_i=f_i c_i^{-1}$. If $HU$ is full, $f$ is constant. If $U$ is
full, $\ell$ is constant. Either way $e$ is constant on $H$ cycles,
then $D$ is constant on both $H,S$ cycles and therefore everywhere.
Transport makes it central. None of these substitutions uses even
cycle lengths.

## Recovering the nonabelian quotient

Assume $q=k+1$ and $o\le1$. Modulo $D$ the letters alternate with
their inverses on $T$, and the remaining equations are $W_C^{a_C}=1$.
We give a direct Schreier calculation including the possible odd
cycle. Work with the directed arrows $T^{-1},V^{-1}$ on the sites,
with group labels multiplied in traversal order. Use the following
return exponents.

* A pure $V^{-1}$ cycle has exponent one.
* A pure $T^{-1}$ cycle has exponent one for even length and two
  for odd length.
* A mixed $V^{-1}T^{-1}$ cycle $C$ has exponent $|a_C|$, meaning
  that the product to this power is one.

As usual pin a spanning tree of arrows, or equivalently allow
changes of labels at sites with identity change at a specified root.
One can uniquely put the $V^{-1}$ labels and the two-step
$T^{-2}$ labels equal to one. Their products around each relevant
cycle are one by the pure relations, and their incidence graph is
the tree of $(T^2,V)$. Integrate the changes along its cycles
starting at the root site and propagating outwards. The remaining
$T^{-1}$ labels at $i$ are precisely $e_i$, alternating as required.
The mixed products are exactly $W_C$. This proves the equivalence
over arbitrary groups.

To read a second presentation, orient the pure walks oppositely
to the mixed ones. Each original arrow occurs once on each side
with opposite sign. The graph on walks, joining them by the
arrows outside a spanning tree of sites, is a tree. Before omitting
the spanning tree it is connected, since at each site the two
types of pure walk meet a common mixed walk. A disconnecting cut
supported on the omitted arrows would be a nonempty binary
circulation in the spanning tree of sites, by summing the walks
on one shore. Finally there are $n+2$ walks by the plane equality
and $n+1$ retained arrows.

Root this second tree. At each nonroot start the walk with its
parent arrow and call the product $y_j$. It reads that arrow
followed by the inverses of the corresponding arrows at the
children, in some order. Eliminate parent arrows recursively from
the leaves. The root word is then the inverse of a product using
every other $y_j$ once. Thus the quotient modulo $D$ has one
generator per walk with its assigned power relation and a single
product of all generators equal to one.

In particular, imposing all powers one kills this quotient.
The corresponding additive test sets the odd $T$ letter to zero
and imposes all rows of $L$. It follows that $L$ has primitive
independent columns. Since $q=k+1$ and their sums vanish, every
maximal minor has absolute value one. Formula (1) gives the
last expression of (3).

If at most two powers differ from one the quotient modulo $D$
is cyclic. A group cyclic modulo a central subgroup is abelian,
so the determinant decides triviality here. With at least three
such powers, kill all generators except three, replacing any zero
power among these by two. This gives a nontrivial quotient. Here
is an explicit check for arbitrary powers $p,s,t\ge2$. Take
$X=\operatorname{diag}(\lambda,\lambda^{-1})$ with
$\lambda=\exp(\pi i/p)$, set $b=2\cos(\pi/s)$ and take
$$
 Y=\begin{pmatrix}w&1\\ w(b-w)-1&b-w\end{pmatrix},
 \qquad (\lambda-\lambda^{-1})w=2\cos(\pi/t)-\lambda^{-1}b .
$$
Then $X,Y,(XY)^{-1}$ multiply to one, have determinant one and
have respective orders $p,s,t$ modulo scalar matrices by their
traces. This proves the middle condition, hence (3).

## The cost of leaving the full-cycle case

More generally, for a binary pass write $u=c(U),v=c(HU)$.
The two transitive pairs $(P,U)$ and $(P^{-1},HU)$ each recover
the entire input. Their respective deficits from plane equality
are $k+v-q$ and $k+u-q$. It follows that with
$$
           \min(u,v)-\max(1,o)=O(n/\log(2n))
$$
the number of passing simultaneous conjugacy classes is exponential.
Indeed $q\ge k+\max(1,o)$ and either pair can be recorded by
a rotation of a connected bipartite graph. For deficit $d$, mark
a spanning tree and a disjoint tree on face cycles. The second
tree exists by the circulation argument above, applied to faces
of this rotation. Removing the second tree edges joins all face
cycles, leaving the spanning tree and $d$ extra edges. A rooted
ordered spanning tree and positions of the $2d$ extra ends cost
$O(n)$ bits, their pairing $O(d\log(2n))$ bits. On the sole
remaining cyclic boundary, the removed edges give a noncrossing
matching of marked gaps since each reinsertion splits a face.
This costs $O(n)$ further bits, including the multiplicities in
each gap. This argument also covers parallel edges.

[Checks of the determinant, parity, and full-cycle tests](verify_slope_polynomial.py)
