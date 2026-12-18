# Interpolating two conjugate row permutations for a free matching

There is a lower-bound test involving only a shortest transposition
path between two prescribed conjugate permutations. It dispenses
with the choice of inserted words and with their number. One may
use all the cycles of a single intermediate permutation for normal
generation. A spanning tree then selects precisely the required
number of words.

First here is a direct consequence of the [matching insertion
test](a-free-matching-and-simultaneous-word-insertions-in-the-flag-mother.md)
that motivated the use of more general words.

## Repairing an arbitrary number of pairwise crossing chords

Write $L$ for the full numerical cycle, $B$ for the free matching,
$I$ for a transversal, and $z_{Bi}=z_i^{-1}$ in the free group on
the selected $z_i$. With $i,Li\in I$ the letter at the gap
$$
                            X_{u_{x_{Bi}}}
$$
is $z_{Li}z_i^{-1}$, since $S^{-1}=LB$. Inserting a one-letter
word there identifies the two generators. The endpoints on the
common commutator cycle lie in the two intervals labelled by $i,Li$
in the [potential calculation](reading-the-free-matching-group-on-one-return-cycle.md).
More precisely the two positions follow $a_{x_{Bi}}$ and
$g_{u_{y_{Bi}}}$, the latter in $D_{B Li}$ since $S Li=Bi$.
Within each visited interval the incoming end precedes the outgoing
end. From $e_i$ the cycle reaches $g_{u_{y_{Si}}}$ before
$a_{x_{Bi}}$.

Suppose now the matching is pairwise crossing, that is,
$B=L^n$ on $2n$ names. Take $I$ to be the first $n$ consecutive
names starting at $i_0$. The selected intervals occur in the same
order in the second half of the common cycle. Insert the $n-1$
successive identifications above. Insert one unit $z_{i_0}=1$
at $b_{y_{i_0}}$.
The identification chords are disjoint and noncrossing by the
endpoint order. The unit chord ends immediately after the first
private site, before the first outgoing end, and crosses none of
them. The words generate the free group and the positive
commutator count is exact. This gives $30\cdot38n$ tetrahedra
with the original crossing order recoverable with the site marks.
This particular form supplies one input per size.

More generally, partition $I$ into runs consecutive in $L$,
put one unit at the start of each run, and put these differences
on the steps within runs. The displayed endpoints and the two
unit endpoints in the insertion test give a sufficient
noncrossing test on the entire family, with no group calculation
left.

## A test on the whole interval of permutations

For an arbitrary $B,I$ take the cut data $T,V$ on $m=37n$ sites.
Write $\ell(i)$ for the value of site $i$ in the free group $F_n$
as in the potential calculation. Set
$$
                 U=VTV^{-1},\qquad C=T^{-1}U .
$$
For a permutation $W$ on the same sites let $\mathcal R(W)$
consist of the cyclic words in the $\ell(i)$ around all its
cycles in forward order.

Choose $W$ satisfying
$$
               |T^{-1}W|+|W^{-1}U|=|T^{-1}U|,                  \tag{1}
$$
where $|P|=m-c(P)$. Then the **only further test** for this
sufficient criterion is
$$
                     F_n/\langle\!\langle\mathcal R(W)
                              \rangle\!\rangle=1 .             \tag{2}
$$
In particular no length or cycle profile of $W$ needs to be
imposed. Each $B$ passing for some $I,W$ gives a sphere with
at most $30\cdot74n$ tetrahedra and the same exponential
reading bound as in the matching insertion test.

## The two splittings along the path

Let $D=T^{-1}W$ and $P=W^{-1}U$. Thus $DP=C$. Both
permutations preserve every cycle of $C$ and restrict to
noncrossing prefixes there by (1). Draw one bipartite graph
with the orbits of $T,D$ on the left and of $W,P$ on the right,
one edge per cycle of $W$ between its containing orbits.
It is connected. Indeed $T,C$ are transitive already before
the insertions of private sites. In the notation of the
potential calculation the $t$ triples at $x_i$ connect $D_i$
to the common circuit through the $b_{x_j}$. The triples at
$y_i$ connect those same $D_i$ to the other common circuit.
The $X_{u_{x_i}},Z_{u_{x_i}}$ pairs connect the latter to $R_i$.
Inserting a private site only merges commutator cycles and
extends a row.

Let $l,r$ be the numbers of vertices on the two sides and
$k=c(W)-l-r+1$ the cycle rank. For permutations $A,B$ write
$2g(A,B)=m+2o(A,B)-c(A)-c(B)-c(AB)$ with $o$ counting orbits.
The cycle inequality gives nonnegative $g$. Since
$c(T)=c(U)=16n$, $c(C)=3n+2$ and $c(D)+c(P)=m+c(C)$,
$$
                         g(T,D)+g(W,P)+k=n .                  \tag{3}
$$
On each vertex the sum of incident edge words is zero in
abelianization. Indeed both $\mathcal R(T)$ and $\mathcal R(U)$
are trivial even before abelianizing, by the old relations and
$\ell(Vi)=\ell(i)$. The respective sums use each site of that
vertex once. With opposite signs for the two sides these
dependencies have rank $l+r-1$ by connectedness. Thus (2)
requires $k\ge n$, and (3) forces equality and both permutation
pairs planar on every orbit.


At each vertex the incident edge words multiply to one in some
order after conjugation, using inverses if necessary. To check this
nonabelian statement on the left give each $T$ arrow the letter of
its **arrival** site and each $D$ arrow the identity. Then the
$TD$ circuits have exactly the $W$ words. On the right give each
$W$ arrow the arrival letter and $P$ arrows the identity. Now
$WP$ circuits give the trivial $U$ words. In a planar permutation
pair the based product of the three families of circuits is one
up to orientations and order. This follows by cutting the rotation
map along a tree of access paths and cancelling each internal
arrow with its reverse. This is the [two-splitting argument](two-cyclic-splittings-of-the-square-return-group.md)
with specified letters on the arrows.

Take any spanning tree in the bipartite graph. In the quotient by
the $n$ words off the tree, each leaf identity kills its remaining
edge word. Prune until the tree is exhausted. Thus those $n$
words alone normally generate under (2).

## Realizing the selected words

Temporarily use one new site per gap of $V$, identified with that
gap's site $j$, and set $\lambda=V^{-1}WV$. Its words are
$\mathcal R(W)$. On a $C$ cycle each old site $i$ is followed
by the two positions $B_{V^{-1}i}, A_{TV^{-1}i}$ in this order.
The join out of the first position at $i$ goes to the second
position at
$$
                VT^{-1}\lambda V^{-1}i=U^{-1}Wi=P^{-1}i .
$$
These joins are noncrossing because $P$ is a prefix of $C$.
Inside each part of that noncrossing partition they connect
to the preceding member. Erase all the new sites on the tree
cycles of $\lambda$ along with both positions of each erased
site. This erases entire joins and preserves noncrossing.
The $n$ words off the tree now give the claimed result by
the insertion test.

## Converse for distinct gaps

In fact (1)–(2) are equivalent to a successful insertion using
each gap at most once. Start with that insertion, restore one
position of each kind for every missing gap and retain all
existing joins. At each $C$ cycle the full order alternates the
two kinds. Every retained join has opposite kinds at its ends.
They extend to a complete noncrossing matching. To see this,
cut recursively at a retained join. Each of the two remaining
intervals has an even alternating list, and an interval with no
retained joins can pair consecutive positions.

The new joins permute the missing gaps among themselves and leave
every supplied word intact. With the expanded matching write $R$
for the permutation sending the site with the first position to
the site with the paired second position. Then $R^{-1}$ is a
prefix of $C$. For example, after multiplication by all the joins
the expanded return has $c(R)+c(CR)$ circuits, since visits of
each kind return to their own kind. Its maximal count is
$m+c(C)$, giving the prefix equality. Now $W=UR$ satisfies
(1), and its words include the supplied normal generators.
This proves (2).

[Direct verifier for the difference chains and both directions of the interpolation](verify_matching_row_interpolation.py)
