# Three differences and one orthogonal determinant

Use the [simultaneous forest](a-spanning-forest-for-all-orders-of-the-third-permutation.md)
with a transitive retained $A,B$. Set
$$
   D=A^{-1}B,\qquad X=A^{-1}C,\qquad Y=B^{-1}C,
$$
so $XY^{-1}=D$. Products are rightmost first. Write $\partial_T$
for the cycle indicators of $T$ as rows, and $P_T$ for pullback on
column vectors, $(P_Tf)_i=f_{Ti}$. In this chart the positive
cycle words are those of $X,Y,C$. Indeed the three retained colours
have connected plane pair $A,B$, so one can set all their arrows
to the identity by the [plane integration](three-positive-cycle-systems-from-complementary-packet-transports.md)
and read the remaining edges in their original directions. We use
their exponent matrix
$$
                M=\begin{pmatrix}\partial_X\\ \partial_Y\\
                                   \partial_C\end{pmatrix}.
$$

## Simultaneous disjoint cuts

Suppose $M$ has full column rank over a field. Let
$K_C=\ker(\partial_X,\partial_Y)$ denote the common kernel of the
other two banks, and define $K_X,K_Y$ likewise. These spaces form
a direct sum: applying $\partial_X$ to $x+y+z=0$, with summands
from $K_X,K_Y,K_C$, gives $\partial_X x=0$, so $Mx=0$.
Use the other banks in turn.

Consequently there are three **pairwise disjoint** sets of names
$L_X,L_Y,L_C$ such that each $L_T$ is complementary to a spanning
forest of the bipartite incidence graph of the other two banks.
Indeed take row bases of the three kernels and extend their union
to a square invertible matrix. Expanding by the three row blocks
selects disjoint nonsingular column minors. A kernel has an
invertible restriction on its chosen set precisely when the
complement forms such a forest.

Every one of the three sets of images $C(L_T)$, supplied as a
partial function, suffices singly to recover all three permutations
at exponential multiplicity: the difference of the two relevant
permutations is fixed, and their values on $L_T$ are known. Use
the suppression and prefix argument of the simultaneous forest.

The three cuts need not also have distinct colours within each
deleted set. For example take a name $h$ and $k$ triples
$(a_i,b_i,c_i)$ and use these cycles:
$$
 \begin{array}{l|ll}
 X &(a_i\,b_i)\text{ for all }i &(h\,c_1\cdots c_k)\\
 Y &(a_i\,b_i\,c_i)\text{ for all }i &(h)\\
 C &(b_i\,c_i)\text{ for all }i &(h\,a_1\cdots a_k).
 \end{array}
$$
The three positive word systems kill every letter by the two doublets
and the triple on each index, then the singleton. All three pair graphs
are connected and plane: two are doublets with pendant edges, and
the third is a subdivided parallel bundle with equal orders in the difference convention.
In the $X,Y$ graph a complementary cut $L_C$ takes one of $a_i,b_i$
for every $i$, and can take at most one $a_i$ if required to meet
each $C$-cycle at most once. Likewise $L_X$ takes one of $b_i,c_i$
and can take at most one $c_i$ under the corresponding requirement.
Such cuts have at least $k-2$ names in common. Defining
$A=C X^{-1}$, $B=C Y^{-1}$ gives the required transitive plane
retained pair. Indeed a nonconstant function fixed by both would
give a nonzero kernel vector $f_i-f_{Ci}$ of $M$, and the three
cycle counts of $A,B,D$ are each $k+1$.

## The fixed orthogonal matrix

For the determinant take all four three-colour restrictions connected
and plane. Explicitly these are the pairs $A,B$, $A,C$, $B,C$ and
$X,Y$, using the difference convention. Their four Euler equalities
give
$$
    c(C)=c(D),\quad c(X)=c(B),\quad c(Y)=c(A),\qquad
    c(X)+c(Y)+c(C)=n+2.
$$
Let $m$ be the absolute determinant of the $n$ by $n$ matrix made
from $M$ by dropping one row per bank and adjoining the all-ones
row. The deleted rows are restored by subtracting the retained rows
in their banks from this last row. Thus $m$ is independent of the
omissions and for a pass it equals 1.

On the $n+2$ cycles of $A,B,D$ use two arrays with one row per name.
In that row take ones at these three cycles, zeros elsewhere:
$$
   L_i=([i]_A,[i]_B,[i]_D),\qquad
   R_i=([i]_A,[i]_B,[A^{-1}i]_D).
$$
Drop the same one column each of $A,B$ from both arrays, still
calling the resulting square arrays $L,R$. These depend solely on
the retained pair. They have equal Gram matrices. The $A,D$
counts agree by changing $i$ to $A^{-1}i$, and the $B,D$ counts
by changing to $B^{-1}i$, since $[B^{-1}i]_D=[A^{-1}i]_D$.
Within banks the assertion also follows by counting visits.

Both arrays are invertible over $\mathbb R$. A kernel assignment
for $L$ is one for $R$ by equality of Gram matrices. Subtraction
forces the values on the $D$ cycles to be invariant under $A$,
therefore constant since $A,D$ are transitive. The $A,B$ incidence
graph is connected, so each of their two banks must be constant
too. The omitted columns have value zero, forcing all three values
to vanish.

Put $U=RL^{-1}$. It is orthogonal and fixes the constant vector by
the sum of the $D$ columns. Then
$$
    \left|\det\left((I-P_C U)|_{\mathbf1^\perp}\right)\right|
                     =\frac{n\, m^2}{|\det L|}.                 \tag{1}
$$
Thus at a single fixed orthogonal matrix every passing $C$ attains
the smallest possible positive value allowed by this integral square.

## The square in (1)

Drop one $D$ column from $L-P_C R$ and transpose to obtain $K$.
Its $A$ rows have entries $f(i)-f(Ci)$ on $A$-constant indicator
functions $f$, and make an integral basis of $K_Y$. Indeed they
sum to zero around $X$ and $C$ because $f(Xi)=f(Ci)$. Their rank
$c(A)-1$ is exactly $\dim K_Y$ by the plane equality. The incidence
graph on $A$ cycles with steps $i\to Ci$ is connected, so a tree
minor has determinant $\pm1$. This proves integral saturation.
The $B$ rows likewise give a basis of $K_X$. The $D$ rows have
entries $f(i)-f(Xi)$, with $f(Xi)=f(Yi)$ on $D$-constant functions,
and give a basis of $K_C$ in the very same way.

Write $H_T$ for the rows of $\partial_T$ except the one omitted,
and $K_T^*$ for the corresponding row basis of $K_T$ just found.
For each $T$,
$$
                    |\det(H_T(K_T^*)^{\mathsf t})|=m .         \tag{2}
$$
Indeed in the reduced matrix for $m$ the other two banks and the
ones row together form an integral row basis of their graph
incidence matrix. A spanning tree gives a unit minor. Reduce that
basis by integral column changes to $[I\ 0]$. In those coordinates
the last columns are an integral kernel basis, differing from
$(K_T^*)^{\mathsf t}$ only by a unimodular change. Expanding the
full determinant proves (2).

If $m=0$, the combined $K$ has deficient row rank: a nonzero vector
in $\ker M$ lies in all three kernels, so they do not form a direct
sum. Hence (1) vanishes. Otherwise adjoin to $K$ any single unit
row at $j$. Multiply the reduced matrix for $m$ by the transpose
of this augmented $K$, aligning the three banks. The product has
the three blocks in (2) on its diagonal, zeros between them and
a final row $(0,\ldots,0,1)$. Taking determinants shows that every
minor deleting one row $j$ and one $D$ column from $L-P_C R$
has absolute value $m^2$.

Finally $L-P_C R=(I-P_C U)L$. Since $P_C U$ is orthogonal and
fixes $\mathbf1$, the adjugate of $I-P_C U$ is
$\mathbf1\mathbf1^{\mathsf t}/n$ multiplied by its determinant on
$\mathbf1^\perp$, even if the latter is zero. Also $L^{-1}\mathbf1$
is one on the $D$ columns and zero elsewhere. Taking the adjugate
of the product proves (1).

[Checks of all three kernels, cofactor squares and incompatible rainbow cuts](verify_three_forests.py).
