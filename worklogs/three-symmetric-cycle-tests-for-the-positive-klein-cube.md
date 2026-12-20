# Three symmetric cycle tests for the positive Klein cube

In the [positive cube equation](a-positive-cube-equation-in-the-klein-mother.md)
take permutations on $n$ names, acting rightmost first. Write $c$ for
the number of cycles and require
$$
 D=W^2 C W,\qquad \langle C,D\rangle\text{ transitive},\qquad
 c(C)+c(D)+c(CD)=n+2.
$$
The label group has one generator $z_i$ per name and row
$$
                   r_i=z_{C^{-1}i}z_{W i}z_{W^2 i}=1.
$$
Put $X=W$, $Y=WC$ and $Z=(XY)^{-1}$. Then $XYZ=1$, and the row at
$C i$ reads $z_i z_{Y i}z_{Z^{-1}i}=1$. The three cycle counts of
the coefficients can be indexed by the opposite permutation.

| Index $J$ | $f_J$ | Equivalent count | $b_J$ |
|---|---:|---:|---:|
| $X$ | $c(CD)$ | $c(Y^{-1} Z)$ | $c(X)$ |
| $Y$ | $c(D)$ | $c(X^{-1} Z)$ | $c(Y)$ |
| $Z$ | $c(C)$ | $c(X^{-1} Y)$ | $c(Z)$ |

Indeed $C=X^{-1}Y$, $D=Z^{-1}X$ and $CD=X^{-1}Y Z^{-1}X$.

## The action on simultaneous conjugacy classes

Two changes of data preserve the full label group. Primes on
generators denote generators of the new presentation. The last
column gives the map back to the old one.

| Change | $(C',D',W')$ | $z'_i$ |
|---|---|---|
| $a$ | $(D,C,W^{-1})$ | $z_{W i}^{-1}$ |
| $b$ | $(C,C^{-1}D^{-1},(WC)^{-1})$ | $z_{WC i}^{-1}$ |

The new cube equation follows by multiplication, and both new
coefficient pairs generate the same transitive subgroup as before.
The changes exchange indices $(Y,Z)$ and $(X,Y)$ respectively in
both columns $f,b$ of the first table. For example under $b$ the
new $X$ is $Y^{-1}$ and the new $Y$ is conjugate to $X^{-1}$.
The new $XY$ is $Y^{-2}C$, conjugate to $(XY)^{-1}$.

Under $a$ the new row at $i$ becomes
$$
 z_{C^{-1}W^{-2}i}^{-1}z_i^{-1}z_{W^{-1}i}^{-1},
$$
a cyclic shift of $r_{W^{-2}i}^{-1}$. Under $b$ it becomes
$$
                  z_{W i}^{-1}z_i^{-1}z_{Y^{-1}i}^{-1}
                  =r_{W^{-1}i}^{-1}.
$$
These substitutions invert and permute the letters bijectively
and carry all rows back bijectively up to cyclic shift and inversion.
Thus they give isomorphisms over arbitrary groups.

Both changes commute with simultaneous relabelling. On named triples
$a^2=1$, $b^2$ is simultaneous conjugation by $C^{-1}$, and
$$
          a b(C,D,W)=(C^{-1}D^{-1},C,W C),\qquad (a b)^3=1.
$$
This gives the $S_3$ action on simultaneous conjugacy classes.

## Consequences for finite groups

**If any $f_J=1$, finiteness is equivalent to $b_J=1$ and
$3\nmid n$. The group is then cyclic of order three.**
Indeed move $J$ to the first row and apply the
[full product calculation](a-positive-cube-equation-in-the-klein-mother.md#exact-group-when-the-coefficient-product-is-full).
In particular a full $C$ tests $W^2 C$, and a full $D$ tests $WC$.

More generally $f_J-b_J$ is nonnegative and even at all three
indices for a finite group, by the
[affine image test](a-positive-cube-equation-in-the-klein-mother.md#a-restriction-from-a-nonabelian-image)
after the same changes. The total of the three differences is
$n+2-c(X)-c(Y)-c(Z)$, the cycle deficit of the transitive pair
$X,Y$. These tests use the same group at each index.

## Counting near a full coefficient

For $f=\min_J f_J$ the number of triples up to simultaneous
conjugation with this minimum is at most
$$
                        e^{O(n)} n^{f-1}                         \tag{1}
$$
when the label group is finite. Hence any stock of fixed profiles
whose log count per name tends to infinity must have **all three**
$f_J$ growing faster than $n/\log n$.

Use a symmetry to put the minimum at $X$ and fix $W$ up to naming.
There are at most exponentially many cycle types. Consider the
bipartite multigraph with vertices the cycles of $C,D$ and one
edge $i$ joining the $C$ cycle through $i$ to the $D$ cycle through
$W^{-1}i$. Its components are the joint orbits of $C$ and
$W D W^{-1}=W^3 C$. Let their number be $o$. The affine image
test gives $o\le 1+c(W)$.

Given the name $i$, the two arrows at this edge are
$$
             i\longmapsto j\quad\text{in }C,\qquad
             W^{-1}i\longmapsto W^2 j\quad\text{in }D.
$$
Choose a rooted spanning forest. Mark the nonforest edges and give
$j$ on each, at a cost of $n-c(C)-c(D)+o=f-2+o$ names. All further
information needed to reconstruct both permutations costs $O(n)$
bits. Here are details to avoid a cost for giving the forest order.

For each forest edge specify which side is the child. Store this
bit both at the tail index $i$ and at the head index $j$. These
are two bit arrays, with no matching between them supplied. Either
a forward query at a tail or an inverse query at a head can now be
turned into a query on the child side with the same direction,
using the displayed correspondence.

To answer a forward query follow predecessors from the given tail
around the child cycle. When a predecessor is unavailable, one bit
says whether the current site is the head of the queried edge.
If so, close the cycle by installing the queried edge on both sides.
Otherwise the missing arrow is another forest edge of this cycle.
It leads to a child of the current vertex, since the queried edge
is its unique edge to its parent. Request that missing predecessor
recursively, then continue. For inverse queries exchange forward
and backward. Recursion descends strictly and each return installs
one new pair of arrows. Start new queries at the least unfilled
$C$ tail until none remains. One bit per descent and one per
closure suffice.

Finally, for a fixed named $W$ divide the count by the size of its
centralizer up to a factor $n$. The common stabilizer of the triple
has size at most $n$ by transitivity. If $W$ has $m_j$ cycles of
length $j$, its centralizer has size at least
$\prod_j m_j!\ge e^{-O(n)}n^{c(W)}$. For the latter inequality
the multinomial $c(W)!/\prod_j m_j!$ is at most $2^{n-1}$ by
ordering the cycle lengths as a composition of $n$, and
$n^{c(W)}/c(W)!\le e^n$. Thus the exponent is at most
$f-2+o-c(W)\le f-1$, giving (1).

The [verifier](verify_symmetric_klein_cube.py) checks the word
maps, simultaneous conjugation, all three cycle tests and the
forest decoder on data with several different component counts.
