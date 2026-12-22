# A three-cycle on the generators of the free mother

Use rightmost-first permutations. For $q\ge1$ put $h=3q-2$.
On the $h$ sites take $a$ with $q$ cycles and $W$ of type
$3^{q-1}1$. Define
$$
                A=a,\qquad B=W^{-1}aW,\qquad C=WaW^{-1}.
$$
Thus conjugation by $W$ cyclically shifts the generator
images in this action of the free mother $F_3$. Require just the two tests

1. $A,B$ are transitive together with
   $c(A)+c(B)+c(AB^{-1})=h+2$.
2. Give each site a letter and impose all the positive cycle
   products of $A,B,C$. The resulting group is trivial.

Let $R_q$ count simultaneous classes of $a,W$ passing these
tests. There is an absolute constant $K$ such that
$$
       S_N\le K^N\max_{1\le q\le12N+1} R_q,\qquad
       R_q\le 48 h S_{2h}.                                      \tag{1}
$$
In particular $W$ may be fixed to the standard permutation
of this type, provided the count of $a$ is taken up to the
centralizer of $W$.

One can equivalently fix **one** connected plane pair $A,B$
with $q$ cycles each and count the named solutions $W$ of
$W^3=1$, $WB=AW$ with one fixed site passing test 2. If
$M_q$ is the maximum such count, then
$$
                     M_q\le h R_q,\qquad R_q\le16^h M_q .         \tag{2}
$$
Thus an unbounded logarithmic rate at one pair per size
would suffice and is necessary for unrestricted unbounded
logarithmic rate.

## Two presentations

Test 1 also holds for the other two pairs by conjugating by
$W$. In the
[triangle presentation of the six returns](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md)
write $[i]$ for the $a$ cycle at $i$, $o$ for the fixed site,
and $O=[o]$. The three banks of letters are indexed by the
same $q$ names. The words are
$$
               X_{[i]}Y_{[Wi]} Z_{[W^2 i]}=1,\qquad
                         X_O=Y_O=1.                             \tag{3}
$$
In particular $Z_O=1$ as well.

Under test 1 the positive list in test 2 and (3) have
equivalent triviality tests. The fourth triple of the four arrows
$I,A,B,C$ has permutations $A^{-1}B,A^{-1}C$ with relative
cycle count $c(B^{-1}C)$. All three difference counts are
$q$, so the sum is $3q=h+2$. This fourth triple is transitive if **either** test of
triviality holds. Indeed, take a binary function $f$ constant
on orbits of $A^{-1}B,A^{-1}C$. Then
$f(A^{-1}i)=f(B^{-1}i)=f(C^{-1}i)$. The site values
$f(i)-f(A^{-1}i)$ sum to zero on the cycles of $A,B,C$.
They vanish under test 2. They also vanish under triviality
of (3) since they would give a dependence among its $h$
triangle rows after the two pins, a square matrix necessarily
invertible over the binary field. Thus $f$ is also invariant under
$A$ and hence under $B$. This proves transitivity.

Consequently this fourth triple is connected plane. Taking
$I$ as the moving arrow in the
[positive presentation on the other three](a-single-strict-matching-in-the-free-mother.md#two-choices-of-the-moving-matching)
gives test 2 for the same six returns as (3). In particular
the triviality tests agree, without any extra transitivity
hypothesis. The unpinned incidence matrix of (3) has $h$
rows and $3q$ columns and on a pass is unimodular after
deleting one column from each of any two distinct banks.
Indeed those two columns can be used for the two tree pins.

The [six-return comparison](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
gives at most $48 S_{2h}$ classes of $A,B,C$ by the four vertex colour names
and the two possible shores. This upper count only uses
transitivity and the group test. On a fixed
triple any $W$ under consideration is determined by one
site image since its conjugation takes $B,A$ to $A,C$ and
$B,A$ are transitive together. This proves the second bound
of (1). The same argument bounds the centralizer of $A,B$
by $h$, giving the first part of (2). Every connected plane
pair has a common
[full order above both](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Naming that order by the standard cycle and using the two
noncrossing partitions bounds the pair classes by $16^h$,
giving the other part.

## A free product in the reverse comparison

Identifying $X_D,Y_D,Z_D$ for every name $D$ in (3) gives
the [pinned triple presentation](an-exact-basis-of-pinned-triples-in-the-flag-mother.md).
We need the implication in the other direction only on the
following subclass, where it is exact.

Allow $q=1$ separately with the trivial permutations. Suppose
each $a$ cycle except $O$ has one of three types $0,1,2$
and the individual slots of $O$ except $o$ can also be typed.
Require that on every triple of $W$ the types advance modulo
three. Then the group (3) is **the free product of three
copies of the pinned triple group**.

Indeed the anchor letters in (3) are all the identity. For
each remaining letter in bank $j$, numbering $X,Y,Z$ by
$0,1,2$, subtract $j$ from its type. Every letter of a
triangle that remains after the anchor substitution has
the same resulting residue. For any one residue exactly
one of the three readings of each $W$ triple contributes,
using its original cyclic order. Each nonanchor name occurs
in exactly one bank at that residue. This gives the asserted
free product, also when a row becomes empty. Thus on this
subclass either group is trivial if and only if the other is.

In the [original flag construction](a-universal-order-three-conjugator-with-one-fixed-site.md#combining-two-tree-letters-into-a-single-fixed-point)
the three copies of the sites are exactly these three types.
Only the anchor joins cycles of different types. The
[basis reduction](an-exact-basis-of-pinned-triples-in-the-flag-mother.md#counting-in-both-directions)
keeps whole triples and the pin by first return. Thus the
type condition persists, with no cost for finding or recording
the types. Every retained pinned solution in that reverse
comparison therefore satisfies both tests here, giving the
first bound of (1). Even there one may require all cycles
of type 2 off the anchor to have length at most two, by using
the unchanged matching of the original construction on that
copy and then taking first returns.

## A rank consequence even without the types

Suppose the square pinned presentation has full exponent rank
modulo three. Then the three full cycle incidence partitions
of $A,B,C$ give a matrix of row rank $h$ over $\mathbb F_3$,
even without the type condition. Indeed their common left
kernel is invariant under $W$. If nonzero it has a nonzero
$W$-fixed vector, since $(W-I)^3=0$ over this field. Such
a vector is constant on every triangle and at the pin, and
the zero sum on every $a$ cycle gives a kernel vector for
the square pinned matrix. This is impossible. The transitivity
argument for the fourth triple therefore applies over this
field as well. This rank observation alone does not give
triviality in (3).

[Checks of the rotated partitions, full rank, cyclic words, and
noncommuting assignments](verify_three_rotated.py)
