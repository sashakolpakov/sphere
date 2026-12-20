# Matching cycles of the braid word in the free mother

Use the two-generator free mother
$$
       F=F(U,V),\qquad W=U V U (V U V)^{-1}
$$
with first returns of $U,V,W$. Compose permutations rightmost
first, but multiply arrow labels in traversal order. Call a pair
of permutations $(g,h)$ admissible here when it is transitive
and $c(g)+c(h)+c(gh)=n+2$, with $c$ counting cycles.

Fix two admissible pairs
$$
                 (U,W^{-1}),\qquad (V_0,W_0)
$$
on separate sets of $n$ names, with $W,W_0$ of the same cycle
type. A matching is an equivariant bijection $\sigma$ from the
second set to the first, $\sigma W_0=W\sigma$. Set
$V=\sigma V_0\sigma^{-1}$. Keep the matching exactly when
$$
                 U V U=W V U V                                  \tag{1}
$$
and the group below is trivial. Give each $W$ cycle a letter
$p_i=p_{W i}$ and pin one of them to one. The only relations are
$$
       q_i=q_{U i},\qquad q_i=p_i^{-1}p_{V i}p_{U V i}^{-1}.       \tag{2}
$$
In particular the number of unpinned letters is $c(W)-1$ even
if the two tables contain long cycles. The group in (2) is the
point stabilizer in $F$ modulo all based first returns.

Let $M_n$ maximize the number of kept matchings for two fixed
pairs. This is a universal growth test. For an absolute $L$
and $n\ge3$,
$$
      M_n\le48n^2 S_{6n},\qquad
      S_N\le L^N\max_{360N\le n<420N} M_n.                        \tag{3}
$$
One may require all $U$ cycles to have length at most four and
all $V_0$ cycles length at most three. The only choices before
testing are permutations of equal-length cycles and a rotation
on each matched pair. For $m_j$ cycles of length $j$ there
are exactly $\prod_j j^{m_j}m_j!$ candidate matchings. Hence
only the permutations of cycles can give an unbounded log count
per site.

## Derivation of the two tables

Put $K=VU,\ Z=U,\ Y=K V K^{-1}$. Then
$$
        K^2=Y K Z,\qquad W=Z Y^{-1},\qquad
        V W=K Y^{-1}=K^2 U K^{-2}.                              \tag{4}
$$
These are free identities using the definition of $W$.
Conversely a numerical twisted square gives these identities on
taking $U=Z,V=K Z^{-1}$. Its transitive pair of common prefixes
$Y,Z$ gives the first admissible pair since $W^{-1}U=Y$.
Conversely an admissible first pair gives transitive $Y,Z$
with $c(Y)+c(Z)+c(Y^{-1} Z)=n+2$, so they have a
[common full extension](realizing-selected-permutation-cycles-in-the-six-word-action.md).

Suppose the first pair is admissible. In the Schreier calculation
impose purity on $U,V,W$, meaning product one around each cycle.
Since $Y$ is conjugate to $V$, $Y$ is pure as well. The
[product equality argument](two-factorizations-on-the-diagonal-of-the-free-mother.md#why-equality-gives-potentials-over-every-group)
applied to $W^{-1} U Y^{-1}=1$ makes $U,W$ simultaneously bare.
In these coordinates the defining identity of $W$ is (1) on
labels. Conversely that identity with $W,U$ bare implies purity
of $V$ by conjugacy to the bare $Y$. Writing $v_i$ for the $V$
labels gives just
$$
                    v_i v_{U V i}=v_{U i}.                       \tag{5}
$$
Equivalently the label $x_i=v_{U i}$ of $K$ satisfies
$x_i x_{K i}=x_{Z i}$ by (4), the
[universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md).

### Why the second pair must be transitive

Equation (4) already gives the second cycle equality, since
$c(V)=c(Y)$ and $c(VW)=c(U)$. Take any field and any function
$h$ constant on the orbits of $V,W$. Then
$$
        h_{K i}=h_{Z i}=h_{Y i},\qquad h_{K^2 i}=h_{K^2 Z i}.
$$
The first assertion uses $K Z^{-1}=V$ and $K Y^{-1}=V W$.
For the second, use $K^2=Y K Z$ and replace $Y$ by $K$ in
the subscript of $h$. Put $\ell_i=h_{K i}-h_{K^2 i}$.
This gives a left kernel vector of the square matrix of
$x_i+x_{K i}-x_{Z i}$ because
$$
      \ell_j+\ell_{K^{-1}j}=h_j-h_{K^2j}=\ell_{Z^{-1}j}.
$$
If $\ell=0$, then $h$ is constant along $K$, hence along both
$Y,Z$. Thus the character dimension is at least the number of
second-pair orbits minus one. A trivial group forces transitivity.

Now $V,W,VW$ are pure by (4). Since the second pair is
admissible, the product equality argument gives a common
potential $p$ for $V,W$, with one value normalized to one.
The $W$ labels are bare, so $p$ is constant on $W$ cycles.
Substitute $v_i=p_i^{-1}p_{V i}$ in (5). Use
$p_{V U V i}=p_{U V U i}$ by (1), and multiply on the right
by $p_{U V U i}^{-1}$. This gives (2). The substitutions are
reversible, with $p$ recovered by multiplying along paths in
the second pair. All steps hold over arbitrary groups.


## Counting matches rather than relabelled actions

For a fixed pair of tables, two matching permutations give
isomorphic actions exactly when they belong to the same orbit under
left multiplication by $\operatorname{Aut}(U,W)$ and right
multiplication by $\operatorname{Aut}(V_0,W_0)$. Indeed any
isomorphism intertwines $W$ as well as $U,V$ by the word defining
$W$. Both automorphism groups have size at most $n$ since the
image of one point determines an automorphism of a transitive
pair.

For the first bound in (3), fix a full extension of the first
table's $Y,Z$. Each distinct $K$ has at most $n$ matching
permutations since these differ on the right by automorphisms of
the second pair. The [three-block count](a-twisted-square-in-the-three-block-mother-action.md)
for that one full extension allows at most $48n S_{6n}$ distinct
$K$.

For the second bound take any fixed universal $Y,Z$ and vary
only the passing root $K$. The first table is fixed. The second
is admissible by the left kernel argument. There are only
exponentially many simultaneous classes of admissible pairs,
by the [rooted spanning tree count](pinned-twisted-squares-with-equal-coefficients.md#counting-rooted-registrations).
For each class fix a representative. Each root of this class has
at least one matching by the definition of simultaneous conjugacy,
and each matching determines the root $K=VU$. This proves (3)
using universality and the stated restrictions on cycle lengths
there.

In particular, if one can prescribe the matching on cycles
outside a family of $k$ cycles at exponential cost, the remaining
cost is at most exponential times $k!$. This follows by listing
the $k$ unmatched cycles in each table as subsets and then an
arbitrary bijection, with the product of the rotation counts
bounded by $2^n$. The group test (2) is needed when many
short cycles exchange places.


## Independent cycle permutations on one fixed pair of tables

Here is a concrete supply of nonisomorphic actions, allowing
unrestricted lengths in the tables. For every $r\ge1$ the same
two tables on $11r$ points admit at least $2^r$ kept matchings,
giving at least $2^r/(4r)$ simultaneous classes.

Use $r$ copies indexed by $j$ modulo $r$, with roles $0,\dots,8$,
and two extra roles $h_j,l_j$ per copy. In each copy take
$$
  U_0=(0\,8)(1\,2)(3\,4\,5\,6\,7),\qquad
  V_0=(0\,1\,3\,5\,7\,6\,4\,2)
$$
or conjugate the latter by $(5\,6\,7)$. Choose independently.
Include in $U_0$ the single cycle with $h_j\mapsto l_j\mapsto
h_{j+1}$. Let $V_0$ fix all $h_j,l_j$. Define
$$
        \lambda=\prod_j(1_j\, h_j),\qquad
        U=\lambda U_0,\quad V=V_0\lambda .
$$
Thus $K=VU=V_0U_0$ is unchanged by the join. On each copy the
braid word before joining is $(1\,2\,8\,4)$ for both choices,
and on the extra roles it is the long $U_0$ cycle. Call this
old permutation $W_b$. By (4) the joined word is
$$
          W=\lambda (U_0 K)\lambda (U_0 K)^{-1} W_b .
$$
Since $U_0 K$ sends $1_j$ to $8_j$ and $h_j$ to $h_{j+1}$,
the resulting $W$ consists of one cycle running
$1_j\mapsto 2_j\mapsto 1_{j+1}$, the cycles
$(4_j\,h_j\,l_j\,8_j)$, and fixed points. In particular the
permutations $(5_j\,6_j\,7_j)$ commute with $W$ and $\lambda$.
They give the independent matchings of the same second table.

The long $U$ cycle runs $1_j\mapsto 2_j\mapsto h_j\mapsto
l_j\mapsto 1_{j+1}$. The $W$ cycles join it to both remaining
$U$ cycles in each copy, proving transitivity. The respective
cycle counts of $U,V,W$ are $2r+1,3r,6r+1$. This verifies
the first pair equality.

For the full test use $x_i x_{K i}=x_{U i}$. Rows $h_j$ kill
$x_{h_j}$. Suppressing $j$, row 0 kills $x_0$, rows 1 and 2
give $x_1=x_2=x_3^{-1}$, and row 3 kills $x_4$. Row 4 gives
$x_7=x_5$. In the first choice rows 5 and 6 read
$x_5=x_6,\ x_6^2=x_7$. In the second they read
$x_5^2=x_6,\ x_6=x_7$. Either way all three vanish. Row 7 now
kills $x_3$, and row 8 kills $x_8$. Finally rows $l_j$ kill
$x_{l_j}$ since their other input and output are $h_{j+1}$
and $1_{j+1}$. This proves the test over every group and also
forces the second pair transitive. The $2^r$ resulting $V$
are distinct. Any renaming preserves the unique $U$ cycle of
length $4r$ and is determined by one site image there, giving
the asserted class count.


[Verification of the return words, potentials, joins and matchings](verify_braid_cycle_matching.py)
