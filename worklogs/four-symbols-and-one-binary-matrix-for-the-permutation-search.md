# Four symbols and one binary matrix for the permutation search

For a permutation $u_1,\ldots,u_n$ of $1,\ldots,n$, put a row
of four symbols at each position. Use the alphabet $0,1,\ldots,n$.
Allow just the following two shapes, with $a,b$ arbitrary and $x>0$:
$$
                    (a,x,0,b),\qquad (a,0,x,b).                 \tag{1}
$$
Make an $n$ by $n$ binary matrix $M$. Entry $M_{ij}$ counts
occurrences of $j$ in the row at spatial position $i$, modulo two,
for $1\le j\le n$. Ignore zero in this matrix. Keep it when
applying the next rule.

Insert the rows at their positions in the order $u$. Immediately
before inserting a row, concatenate all already present rows
strictly to its left in **spatial order**. Call this the prefix.
Repeatedly erase adjacent equal symbols from that string.
The two requirements are

* $M$ is invertible over $\mathbb F_2$.
* Every nonempty prefix reduces to $0,j$ for some $j>0$.

The reduction is unique. One can read the symbols in order,
popping an equal last symbol and appending otherwise. This is
the free product of $n+1$ groups of order two.

Let $A_n$ count **distinct permutations** admitting such rows.
An unbounded $\log A_n/n$ is equivalent to an unbounded rate
in the [optimized permutation test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md).
In particular, for an absolute $K$,
$$
                A_n\le K^n\sum_{j=7n-2}^{12n-4} S_{4j}.          \tag{2}
$$
The number of possible arrays on a single permutation is
irrelevant. The equivalence is for the permutation test, which
is a sufficient construction for the unrestricted question.

## Reading the free mother

Use a free alphabet $X_1,\ldots,X_n$, with $X_0=1$.
Read any even string $s_1,\ldots,s_{2k}$ as
$$
          X_{s_1}^{-1} X_{s_2}\cdots X_{s_{2k-1}}^{-1}X_{s_{2k}} .
$$
Deleting two adjacent equal symbols leaves the value unchanged,
including across a row boundary. In fact two even strings have
the same value exactly when their reductions agree. To see this,
embed $X_i$ as $g_0^{-1}g_i$ for $i>0$ in a free alphabet
$g_0,\ldots,g_n$. This is injective by setting $g_0=1$ on
return. Each pair reads $g_{s_{2l-1}}^{-1}g_{s_{2l}}$, even
at zero symbols. Free reduction in this alternating word is
exactly the stated erasure.

Thus the rows read $w_i=X_a^{-1} X_x^{\pm1} X_b$ of length
at most **three**. Their subgroup has rank $n$. It is generated
by $n$ words, and their binary images are independent by $M$.
Consequently these words are a basis of that subgroup by
Hopficity. Read them in the right coset graph of the subgroup
and erase a spanning tree. The non-tree edges give free
coordinates of rank $n$ and no based word gets longer.
Every prefix of the test is such a word, of length at most one.
This is why binary independence suffices despite the free reading.

Apply the [live list construction](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
in $F(t,p,q)$ with first returns $t,p,q,pt,qt,qp^{-1}$. Insert
the $n$ words in time order and delete them in spatial order
from the left. The factor inventory is at most $3n$. The first
insertion prefix and all deletion prefixes are empty, so the
total variation is at most $2(n-1)$. The matching of instants
recovers the permutation by the deletion partners. The degree
$7n-2$ plus the inventory and variation is therefore at most
$12n-4$. This proves (2).

## From an arbitrary optimized witness

Start with any insertion order on $m$ positions with free factors
of total length $W$ and prefix variation $R$. Set
$$
                          n=W+R+2m-1 .
$$
Use the [front insertion and splitting formulas](isolated-three-letter-words-in-the-permutation-test.md#splitting-a-free-generator).
Before the old insertion at time $i$ put the word
$$
                Q_i P_i^{-1}P_{i-1}Q_{i-1}^{-1}
$$
at the front. Here $P_i$ is the old prefix, the $Q_i$ are
new letters and $Q_0=P_0=1$. The new words together with the
old ones form a basis by solving for $Q_i$ successively.
Prefixes are alternately empty and the single positive letter
$Q_i$, and the total reduced word inventory is $n$.

For each factor with individual signed letters
$c_1,\ldots,c_s$, use $s$ consecutive positions in its place.
Introduce private new symbols $f_1,\ldots,f_{s-1}$, setting
$f_0=f_s=0$. At the $l$-th spatial position of this block put
$$
 \begin{cases}
 (f_{l-1},x,0,f_l)& c_l=X_x,\\
 (f_{l-1},0,x,f_l)& c_l=X_x^{-1}.
 \end{cases}
$$
Here the old and new letters together are numbered $1,\ldots,n$,
since splitting a word of length $s$ adds $s-1$ letters. Use
the positions in each block consecutively, **rightmost first**.
Each sees exactly the old preceding product because none of
the already inserted members of that block is to its left.
The entire block still reads the old word by telescoping.
The empty prefix gives the empty string after reduction.
A nonempty prefix has reading $Q_i$ and hence reduces to
$0,j$ with $X_j=Q_i$. In particular a prefix with empty
reading cannot contain an earlier complete block, by independence.

The row words form a basis. Their products on blocks recover
the old basis, then their partial products recover every $f_l$.
Thus $M$ is invertible. In fact the symbols $a,b$ in (1)
can be restricted to zero and a private alphabet disjoint
from the $x$ symbols. Each positive private symbol occurs
exactly twice, once at the end of a row and once at the start
of its right neighbour.

## Counts and a constraint on admissible orders

Mark starts of the expanded blocks in time. Taking the ranks of
the corresponding positions, retaining the even-numbered blocks
and ranking again recovers the original insertion order. Hence
if $H_B$ counts all insertion orders of price at most $B$,
$$
                     H_B\le\sum_{n\le3B}2^n A_n .
$$
The forward reading gave $A_n\le H_{5n}$. The
[four-position comparison](removing-the-endpoint-gauges-in-four-positions-per-site.md)
identifies unbounded logarithmic rates for $H_B$ and for the
optimized permutation search. The proof also works if one drops
the shape restriction (1) and allows arbitrary four-symbol rows,
changing $3n$ to $4n$ for the inventory.

There is a necessary test on the order alone. Form the binary
indicators of its distinct nonempty sets of earlier positions
to the left. These indicators must be **linearly independent**.
Indeed multiplication by $M$ takes each to a coordinate vector.
Distinct sets have different images since $M$ is invertible.
The output symbols can therefore be named by the first appearances
of these sets. This does not by itself give the required
cancellations in their prescribed orders.

[Checks of the two readings, the matrix, the prefixes and recovery](verify_four_symbol_matrix.py)
