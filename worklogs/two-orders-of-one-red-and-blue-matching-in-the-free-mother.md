# Two orders of one red and blue matching in the free mother

Use permutations acting on the left and products rightmost first.
Write $|X|=n-c(X)$ for transposition length. Use $X\le C$ to
mean $|X|+|X^{-1}C|=|C|$. A compatible pair generates transitively
and has $c(X)+c(Y)+c(XY^{-1})=n+2$.

The [earlier two orders of one matching](one-matching-in-two-full-schreier-orders.md)
use a pair of complementary spanning trees. Here we identify
that construction inside the quaternion action at three phases,
count completions at a fixed first order, and prove a noncrossing
selection lemma extending the two trees to arbitrary cycle lengths.

## Just one varying order

On $n$ even names take the numerical full cycle $C$. Fix a perfect
matching $R$, coloured red and blue. Let $A$ swap the red pairs
and $B$ the blue pairs, fixing all other sites. Require
$A,B\le C$. Thus each colour separately is noncrossing.
Red and blue are allowed to cross.

Count full cyclic orders $K$ with $A,B\le K$. Put
$$
                 U=A C,\qquad W=K^{-1} B .
$$
Use the following two tests.

* $U,W$ are compatible.
* In every group, for lists $u_i,w_i$ constant on cycles of $U,W$
  respectively, require
  $$
                u_i w_i=u_{Ri} w_{Ri}\quad\text{for every }i
                 \quad\Longrightarrow\quad u,w\text{ both constant}.    \tag{1}
  $$

Write $J_n$ for the maximum number of passing $K$ at one fixed
coloured matching. For an absolute $D$,
$$
    J_n\le48n S_{2n},\qquad
    S_N\le D^N\max_{N\le m\le 2N+2}J_{12m}.                        \tag{2}
$$
For the second estimate the numbers of red and blue pairs can
be prescribed to be $m+1$ and $5m-1$ respectively.

This gives universality of the
[two minimal products in the quaternion action](two-minimal-permutation-products-in-the-quaternion-action.md)
already at $k=3$. In the earlier interval notation the two orders
are $P=UA=A C A$ and $Q=WB=K^{-1}$, with $X$ there equal to $R$.
Conjugating the first order by $A$ leaves both colour matchings
unchanged. The two lists in the quaternion action are
$$
                  (C^{-1}, A, U),\qquad (B^{-1}, K, W).             \tag{3}
$$
The first two phases have compatible pairs by the prefix conditions.
The first phase requires a list constant on $B$, the second one
constant on $A$. Together this is constancy on $R$. The third
phase asks that the same list be $u_i w_i$. If this product is
constant then both factors are constant by transitivity of $U,W$.
Thus the group condition there is exactly (1). Our first estimate
in (2) uses the shorter flag mother transfer.

## The count

For every candidate $K$, the pairs $R,U$ and $R,W$ are compatible.
Indeed the group orbits of $R,U$ are preserved by $A$ and hence
by $C=A U$. Similarly those of $R,W$ are preserved by $K=B W^{-1}$.
Also
$$
 c(U)=1+|A|,\qquad c(R^{-1}U)=c(B C)=1+|B|,\qquad
 c(R)=n-|A|-|B|.
$$
For $W$ the counts interchange, since
$c(R^{-1}W)=c(W^{-1}R)=c(K A)$.
Thus (1) is exactly the [one matching test in the flag mother](one-free-involution-in-the-flag-mother.md)
after normalizing $u,w$ at one site. To normalize replace
$u_i,w_i$ by $u_j^{-1}u_i,w_i w_j^{-1}$ respectively.
The ordered permutation triple up to names costs at most 48
choices per unmarked output in $S_{2n}$. With $R,U$ fixed a
renaming belongs to their joint centralizer, of size at most
$n$ by transitivity. Each $W$ recovers $K=B W^{-1}$.

Conversely, take the one-vertex inputs of size $m$ in the same
flag mother theorem. Its compatible triple $U,W,R$ has
$$
                c(U)=m+2,\quad c(W)=5m,\quad c(R)=6m .
$$
The binary matrix of (1) has one row per pair $i,j$ of $R$,
with entries the sum of the two $U$ endpoints and the two $W$
endpoints, deleting a root column of each type. This is a
square nonsingular matrix. Expand its determinant along the
$U$ columns. One term has both minors nonsingular. Colour its
$U$ rows red and all other rows blue. Thus the red pairs are
a tree on the $U$ cycles, the blue pairs a tree on the $W$
cycles, by the incidence matrix criterion.

It follows that $C=A U$ and $K=B W^{-1}$ are full cycles.
Indeed successive transpositions of a tree always join two
distinct current cycles. This proves $A\le C,B\le K$, and
compatibility with $R$ then gives $B\le C,A\le K$ by the same
cycle identities used above. Name $C$ numerically. There are
at most $4^{2n}$ choices for $A,B$ by the prefix count.
The triple is recovered up to names from (3). If the original
$U,W$ were fixed in named coordinates, this loses at most $n$
choices again by transitivity. The one matching theorem therefore
bounds the one-vertex count by $4^{6n} n J_n$ for $n=12m$.
Apply the [unrestricted count comparison](../sphere-reduction.md#starting-from-generalized-face-pairings)
to obtain (2).

## Arbitrary cycle lengths and complementary choices

The two orders also exist when $R$ is an arbitrary permutation
in a pairwise compatible triple $R,U,W$, under the assumptions
$$
              c(R)+c(U)+c(W)=n+2
$$
and that the additive rational version of (1) forces both lists
constant. There is a prefix $X\le R$ such that, on putting
$$
 A=X^{-1},\quad B=X^{-1}R,\quad C=A U,\quad K=B W^{-1},
$$
both $C,K$ are full and $A,B\le C,K$. In (3) now read
$U=A^{-1}C$ as required by the new definition of $A$.
The original $R$ cycles are the joint orbits of $A,B$, since
$A^{-1}B=R$ and the two factors preserve each cycle. This
still makes (1) the simultaneous product test.

For a permutation $D$ let $E_D$ be the vector space spanned by
$e_i-e_{Di}$, thus all vectors of sum zero on every $D$ cycle.
On $E_R$ take the two projections $f,g$ summing coordinates
on the $U,W$ cycles, respectively, each omitting one root cycle.
Their combined map is an isomorphism. In fact its transpose
kernel is exactly the additive test, with one pin of each kind.
The dimensions agree by the cycle count.

Choose bases in the separate $R$ cycles and expand this determinant
as before. This allocates $a_\lambda$ basis vectors from cycle
$\lambda$ to $f$ and the remaining $b_\lambda$ to $g$, with
the two selected lists mapping to bases. We can replace the two
lists on $\lambda$ by bases of $E_X$ and $E_{X^{-1}R}$ on that
cycle for a common noncrossing choice of $X$. Indeed quotient
the two targets by the spans of the currently selected images
from the other cycles. The maps on $\lambda$ have full ranks
$a_\lambda,b_\lambda$, so use the lemma below. Process each
cycle in turn, retaining the two basis properties.

Thus the shortest transposition lists for $A,B$ project to
spanning trees for $U,W$ respectively. The same joins as
before make $C,K$ full with $A\le C,B\le K$. For the other
two prefixes use $B^{-1}C=R^{-1}U$ and $A^{-1}K=RW^{-1}$,
together with compatibility of $R,U$ and $R,W$.

### A noncrossing selection lemma

Take one cycle $R=(1\,2\,\ldots\,l)$, $E=E_R$ and any two
surjective linear maps on $E$ of ranks $a,b$ with
$a+b=l-1$. There exists a prefix $X\le R$ such that the
first map is an isomorphism on $E_X$ and the second on
$E_{X^{-1}R}$. This works over any field.

Use the basis $d_i=e_i-e_{i+1}$ for $1\le i<l$. Define the
nonsingular pairing $\langle d_i,v\rangle=v_i$ on $E$.
The right annihilator of $E_X$ is $E_{X^{-1}R}$. Indeed for
each consecutive pair $i<j$ in a block of the noncrossing
partition, $X$ takes $[i,j)$ onto $(i,j]$, since intermediate
blocks stay inside. Thus $X^{-1}R$ preserves $[i,j)$.
The pairing with $e_i-e_j$ sums the coordinates there.
These differences span $E_X$, and dimensions finish the proof.

For a variable $a$-dimensional space $D\subset E$, let $p_I$ be
the $a$-row minors of a basis matrix in the $d_i$ coordinates.
The first rank condition is nonvanishing of one linear form in
the $p_I$ by determinant expansion. So is the second on the
right annihilator of $D$. Indeed stack the $a$ pairing rows
with the $b$ rows of the second map and take the determinant.
Both are nonzero polynomials in the generic basis entries
since both maps are surjective and annihilator is a bijection
on complementary dimensions. Their product is nonzero as a
formal polynomial.

We show that any nonzero such quadratic in minors is nonzero
on some $D=E_X$. Sort each subset increasingly and compare
subsets of size $a$ coordinatewise. The products $p_I p_J$
with $I\le J$ span all quadratic expressions in minors. Here is
a direct straightening proof. Order the two subsets lexicographically,
$I$ first. If $i_r>j_r$, alternate over the $a+1$ distinct
rows $I_{\ge r}\cup J_{\le r}$. Keep the earlier rows of $I$
and later rows of $J$ fixed. Sum the signed products over all
choices of $a-r+1$ of the moving rows for the first determinant,
using the other $r$ for the second. The sum is zero because
it is alternating in $a+1$ vectors of dimension $a$. This
identity also holds with repeated rows among the fixed and
moving lists by substitution. The original term has coefficient
$\pm1$. Every other nonzero term puts a smaller entry into the
first subset. Sorting and reordering the two factors strictly
decreases the lexicographically first subset, so this terminates.

For each pair $I\le J$ form arcs starting at $i_s$ and ending
at the sites $j_s+1$, closing the most recently opened arc
first and closing before opening at the same site. The inequality
ensures this is possible. These are exactly the successive arcs
of a noncrossing partition. Conversely its starting sites and
ending sites recover the partition by this rule.
The differences for those arcs are a basis of $E_X$. In the
$d_i$ coordinates their columns are interval indicators with
distinct starts $I$ and distinct final positions $J$.
Thus $p_I,p_J$ are both units up to sign by triangularity.
Every nonzero $p_K$ has $I\le K\le J$ by matching columns
to distinct positions in their intervals. The evaluation matrix
on the spanning products is therefore triangular under an order
extending containment of the intervals $[I,J]$, with unit diagonal.
This proves the lemma, including over finite fields. The empty
minor convention covers $a=0$.

[Checks](verify_two_orders_one_matching.py) test the complementary
selection and the two product formulas.
