# A boundary swap in the four-matching square system

For every odd $n\ge3$ there is a direct square system with four
matching types and trivial walk group. Its bulk relations are those
of the constant-offset [dihedral table](dihedral-tables-with-six-hamilton-families.md).
The construction uses the [single walk transfer](a-single-walk-group-in-the-three-layer-action.md)
directly. It does not impose the dihedral triangles. It gives one
passing system per size here, without a growth claim.

## Matchings and walks

Set $L=2n-1$ and use two copies of $0,\ldots,L$ as rows and columns
of a complete bipartite graph. The following pairs define four
matchings, with unmatched positions allowed in $R,S$.

| Type | Pairs | Range |
|---|---|---|
| $Q$ | $i,i+1$ | $0\le i<L$, $i$ even |
| $R$ | $i,i+1$ | $0\le i<L$, $i$ odd |
| $P$ | $\max(0,i-1),\min(L,i+2)$ | $0\le i<L$, $i$ even |
| $S$ | $i-1,i+2$ | $0\le i<L$, $i$ odd |

Use this table on the columns. On the rows, conjugate just $R,S$
by the transposition $(0,1)$. Thus $1,2$ becomes $0,2$ in $R$,
and $0,3$ becomes $1,3$ in $S$.

For each type take the rectangle walk on every combination of a row
pair and a column pair. There are $2n^2+2(n-1)^2$ walks. At edge
$(i,j)$ use the occurrence order $P,Q,S,R$, restricted to available
types, reversing it when $i=0$ or $1$. Use the same order at both
ends, as in the bipartite transfer.

For the constant-offset correspondence, write the original $AB$
indices as $p=2u-a$, $q=2v-b$ modulo $2n$ with $u=x,v=-y$. The
$K,M$ rectangles use respectively the pairings
$P(p)=p-(-1)^p$, $Q(p)=p+(-1)^p$. Take the reflected sums $a,b$ on
$u,v$ at the $K$ side, hence $3a-1,3b-1$ at the $M$ side. These give
$R(p)=-p$ and $S(p)=-p-2(-1)^p$, omitting fixed points, and likewise
on columns. Starting at zero and alternating $Q,R$ visits the indices
in the order $0,1,-1,-2,2,3,-3,-4,\ldots$ modulo $2n$.
The identities $P=RQR$ and $S=QRQ$ give the displayed matching
table in this order. The row transposition is an additional choice.

## Local tests

The full local graph at a row is the column table with rotation
$P,Q,S,R$, up to common reversal. The full one at a column is the
modified row table with this rotation reversed at positions $0,1$.
At some charts one type is missing. The $P,Q$ cycle visits all
positions in either graph, so these deletions retain connectivity
and planarity once the full checks hold.

Here is the full face count. Write $iP$ for the dart leaving $i$
on $P$, and apply the rotation after crossing each edge. For the
first graph the endpoint faces are
$$
\begin{array}{ll}
 0P,2Q,3S & 0Q,1R,2P \\
 (L-3)S,LP,(L-2)Q & (L-2)P,LQ,(L-1)R .
\end{array}
$$
For $0\le j\le L-4$ there is one further face
$$
\begin{cases}
 jS,(j+3)R,(j+4)P,(j+1)Q & j\text{ even},\\
 jP,(j+3)Q,(j+4)S,(j+1)R & j\text{ odd}.
\end{cases}
$$
In the second graph replace the two initial endpoint faces and the
faces for $j=0,1$ by
$$
\begin{array}{ll}
 0P,2Q,3S,1Q & 0Q,1P,4Q,5S,2R \\
 0R,2P & 1S,3R,4P .
\end{array}
$$
These lists follow by the displayed pairings and contain all darts
once. Both graphs have $2n$ vertices, $4n-2$ edges and $2n$ faces.

## Unmodified rectangles

Write $G_{ij}$ for the group label from row $i$ to column $j$.
A rectangle on rows $i,i'$ and columns $j,j'$ means
$$
            G_{ij}^{-1}G_{ij'}=G_{i'j}^{-1}G_{i'j'}.
$$
For now use identical matching tables on both sides. At every
$0\le i,j<L$ of equal parity impose the unit rectangle with opposite
corners $(i,j),(i+1,j+1)$ and the larger rectangle on the endpoints
of $I_i,I_j$, where
$$
                      I_i=[\max(0,i-1),\min(L,i+2)] .
$$
These are exactly the four unmodified types. Call $i$ the centre
row of both equations.

**Extension lemma.** Normalize row and column zero to one. The odd
entries of $X_{1,j}$, where $X_{ij}=G_{ij}^{-1}G_{i,j+1}$, can be
specified arbitrarily. There is a unique full solution. It satisfies
$G_{ij}=G_{ji}^{-1}$.

Indeed $X_{1,j}=1$ at even $j$ by unit rectangles. For $k=2,\ldots,L$
compute $X_{k,j}$ first at $j\equiv k-1\pmod2$ by copying from row
$k-1$ using the unit rectangles. At $j\equiv k\pmod2$ equate the
product on $I_j$ of successive $X$ entries in row $k$ to that in row
$\max(0,k-3)$, by the larger rectangle of centre $(k-2,j)$.
Only the factor at $j$ is unknown. This constructs all rows and
leaves just the large rectangles with centre row $L-1$ to check.

Inductively the leading square of indices $0,\ldots,k$ is inverse
symmetric. For the induction step the proposed prefix
$G_{k,j}=G_{j,k}^{-1}$ for $j<k$, $G_{k,k}=1$ satisfies the prefix
calculation. Every unit equation needed up to column $k$ is the
transpose with inversion of an earlier one or a diagonal square.
The same is true of the large equations used in this prefix, whose
column centres are at most $k-2$. On a diagonal rectangle inverse
symmetry and diagonal entries one give the identity directly. The
prefix is uniquely determined since all neighbouring factors used
in its calculation lie in the prefix. This proves the induction.
Transposing the final omitted equations now verifies them too.

Reversing both lists of positions preserves the unmodified equations.
Thus the construction can also start at the bottom. In particular
any table satisfying the unmodified equations at all centre rows
$i\ge2$ agrees on rows $2,\ldots,L$ with a full solution. Normalize
the last row and column first, run the recursion from the bottom,
then undo that gauge. Computing down to row 2 uses unit centres
at least 2 and large centres at least 3.

## The swap kills all labels

Return to the modified table, with row and column zero pinned.
For $j$ odd, the modified $R$ rectangles give $X_{2,j}=1$.
For $j$ even the clamped $P$ rectangle of centre $(0,j)$ therefore
gives $X_{2,j}=1$ too. Row 2 is one. Rows 1 and 3 now have
$X_{1,j}=X_{3,j}=1$ for even $j$ by $Q$. At odd $j$, the modified
$S$ rectangles compare these same rows on $I_j$, giving
$X_{1,j}=X_{3,j}$. In particular rows 1 and 3 coincide.

Complete from the bottom by the extension lemma, and write $H$ for
the full solution normalized at row and column zero. Since the rows
from 2 on already have column zero pinned and row 2 is one, we may
take
$$
                    G_{i,j}=H_{i,j}H_{2,j}^{-1}\quad(i\ge2).
$$
Indeed the column factors are forced by row 2, up to common
conjugation, which we absorb in $H$. Compare the $P$ equations
with centre $(2,j)$ for even $j$. Row 4 agrees in the two systems
before this column normalization, while row 1 of $G$ equals row 3.
Cancelling the common column factors gives
$$
              H_{1,l}^{-1}H_{1,r}=H_{3,l}^{-1}H_{3,r}
                    \qquad ([l,r]=I_j,\ j\text{ even}).          \tag{1}
$$

Put $a_j=H_{1,j}^{-1}H_{1,j+1}$ at odd indices and set out-of-range
$a_j$ to one. Write $B_j=H_{3,j}^{-1}H_{3,j+1}$. The unmodified
recursion gives
$$
 B_j=a_{j-1}^{-1}a_{j+1}^{-1}\quad(j\text{ even}),\qquad
 B_j=B_{j-1}^{-1}B_{j+1}^{-1}\quad(j\text{ odd}).
$$
Here the first formula uses the clamped top equations and then the
unit equations from row 2 to 3. At $j=0$, (1) reads
$a_1=B_0B_1=B_2^{-1}=a_3a_1$, so $a_3=1$. For even
$2\le j\le L-3$, (1) reads
$$
 a_{j-1}a_{j+1}
 = B_{j-2}^{-1}B_j^{-1}B_{j+2}^{-1}
 = a_{j-1}a_{j-3}a_{j+1}a_{j-1}a_{j+3}a_{j+1}.
$$
Equivalently $a_{j-3}a_{j+1}a_{j-1}a_{j+3}=1$. Successive equations
give $a_{4t+3}=1$ and $a_{4t+1}=a_1^{(-1)^t}$ throughout the range.
Finally (1) at $j=L-1$ reads
$a_{L-2}=B_{L-2}B_{L-1}=B_{L-3}^{-1}=a_{L-2}a_{L-4}$.
Since $L-4\equiv1\pmod4$, this kills $a_1$. The extension lemma
gives $H=1$ and every entry of $G$ is now one.

The [checker](verify_boundary_swap.py) tests the rotations, the
free-word recursion, and the group directly by eliminating letters
that occur once in a relation on small instances.
