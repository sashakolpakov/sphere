# One middle letter and a partition of the Schreier path

Use the [insertion criterion](removing-the-endpoint-gauges-in-four-positions-per-site.md#the-auxiliary-order)
in the free mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$.
Each position carries a single signed letter or a blank. Letters
may occur at many positions. One subgroup test on a quotient of
a path suffices.

## Data

Take a permutation $u$ of $1,\ldots,n$ in time order. Number the
**spatial** gaps by $0,\ldots,n$. Partition them into $n+1-c$
classes, writing $v(j)$ for the class of gap $j$. In a free group
$F_c$ with a specified alphabet of size $c$, write $x_i$ on the
step from gap $i-1$ to gap $i$. Each $x_i$ is a single signed
letter or $1$. Put
$$
                         U_i=x_1\cdots x_i,\quad U_0=1.
$$
Join the members of each class by any tree and orient its edges
arbitrarily. Require that the $c$ words
$$
                U_b U_a^{-1}\quad(a\to b\text{ a tree edge})     \tag{1}
$$
generate $F_c$. Fold the word loops at one vertex to test this,
or give an explicit inverse. The condition is independent of
the chosen trees, by multiplication along paths with the last
edge on the left. It says that the loops in the path with equal
gaps identified read the whole group. Indeed, the two prefixes
to a common endpoint give (1). Conversely, keep one access
prefix per vertex. Any edge with access and return reads a
product of such differences since $U_{i-1}x_i=U_i$.

## Charge

At instant $k<n$ take, in increasing spatial order, the positions
already inserted through instant $k$ in
$$
 [\min(u_k,u_{k+1}),\max(u_k,u_{k+1})).
$$
In this list put a break between successive positions $i,j$
if $v(i)\ne v(j-1)$. Count all breaks with multiplicity in $D$.
Within each piece read the $x_i$ in order and freely reduce.
Let $L$ be the sum of their reduced lengths over all pieces
and all instants. The price is
$$
                             b=n+D+L.                            \tag{2}
$$
The partition, alphabet and letters may depend on the permutation.
Count only distinct $u$ admitting a witness. An unbounded logarithm
of this count per unit of (2) suffices for the sphere lower bound.

## Exact generation and the upper cost

Use an extra independent letter $p_v$ for each class other than
$v(0)$ and put $p_{v(0)}=1$. Label the factor at position $i$ by
$$
                    w_i=p_{v(i-1)}^{-1} x_i p_{v(i)}.            \tag{3}
$$
These $n$ words form a free basis **if and only if** (1) holds.
Their successive products are $U_i p_{v(i)}$. Taking the product
at $b$ times the inverse product at $a$ recovers (1), so the
middle letters and then all $p_v$ can be read. There are exactly
$n$ letters in the alphabet and finite rank free groups are Hopfian.
Conversely choose one representative $a(v)$ per class, taking zero
in its own class. Send $p_v$ to $U_{a(v)}^{-1}$ and keep $F_c$
fixed. If the $w_i$ generate, the images of their successive
products generate $F_c$. Those images are the differences of
prefixes in (1) relative to these representatives.

The time list at step $k$ reads exactly the change of the
insertion prefix, inverted on a move to the left. Each unbroken
piece costs its middle word and at most two end letters. There
are at most $n-1+D$ nonempty pieces and the factor inventory
is at most $3n$. Thus
$$
                     I(u)\le 5n-2+2D+L\le 5b.                  \tag{4}
$$
In particular the middle letters may cancel through arbitrarily
many different positions within a piece.

## Reverse transfer with no breaks

Suppose an insertion order has a witness of total factor length
$W$ and prefix variation $R$. Replace each factor by a spatial block
spelling its reduced word, using one signed $x_i$ per letter.
Use the [right-to-left order](isolated-three-letter-words-in-the-permutation-test.md#splitting-a-free-generator)
within each block, keeping blocks consecutive in time. Take **all**
block boundary gaps in one class and leave every other gap alone.
Here $n=W$ and $c$ equals the old number of factors.

For consecutive boundaries $a,b$ the word $U_b U_a^{-1}$ is
the old factor conjugated by the product of spatially earlier
factors. These words generate by induction in spatial order.
During a block every insertion has the same prefix. The last
insertion in the block is its leftmost member, so the transition
to the next block uses whole completed blocks and nothing else.
All their boundary gaps agree. Hence
$$
                       D=0,\qquad L=R,\qquad b=W+R.
$$
Mark the block starts in time by a subset of the $W$ instants
and rank their positions to recover the input. If $H_B$ counts
all insertion orders with $I\le B$ and $M_B$ counts all
permutations with (2) at most $B$, this proves
$$
                   M_B\le H_{5B},\qquad H_B\le 2^B M_B.         \tag{5}
$$
Even imposing $D=0$ and a single nonsingleton class in the
second inequality suffices. The [four-position comparison](removing-the-endpoint-gauges-in-four-positions-per-site.md)
and the [direct count transfer](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
therefore apply. No converse from arbitrary sphere actions is used.

## Choosing classes from the insertion tree

There is another way to ensure many equalities of gaps without
having to insert whole blocks at a time. Form the min Cartesian
tree on the spatial positions, with priority equal to insertion
time. Choose any subset of its vertices. For each chosen vertex
whose subtree is the interval $[l,r]$ identify gaps $l-1,r$.
These identifications form a forest. In fact taking every vertex
gives a tree, since at each split the two child trees occupy the
two disjoint gap intervals and the new edge joins them. Thus
$c$ is exactly the number of chosen vertices, and it suffices to
test (1) on the indicated subtree intervals.

A nonempty interval strictly between consecutive already inserted
positions is a whole subtree, whose root is the next insertion
there. This follows by processing the Cartesian splits in time
order. Such a gap causes a break precisely when that root is
unchosen, since no missing edge of the gap tree has connected
endpoints in a subforest. Consequently the break charge is the
sum, over unchosen vertices, of the numbers of times their open
intervals are crossed between their creation and their split.
A crossing here requires both bounding positions in the list
defining (2).

The tree construction allows a generator to be carried by several
steps in different subtrees. Its nonabelian check is still exactly
(1). For example, choose two subtree intervals $[1,5],[2,3]$,
as for the order $(1,4,2,3,5)$. Write
$$
                  (x_1,x_2,x_3,x_4,x_5)=(a,b,1,b^{-1},1).
$$
The tests give $a$ and $aba^{-1}$, which recover $a,b$.
The two $b$ occurrences cancel in the complete product and
supply the second generator on the smaller interval.

[Checks of the quotient, fold test, prices and recovery](verify_middle_letter_path.py)
