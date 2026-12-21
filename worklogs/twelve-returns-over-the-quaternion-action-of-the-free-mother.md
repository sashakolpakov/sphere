# Two complementary square arrays and a twisted cycle of four comparisons

Act on the left, with the rightmost letter acting first. For five
permutations $X,U_0,U_1,U_2,U_3$ of $n$ names, put
$U_4=X U_0 X^{-1}$. Use just twelve return words
$$
               U_i,\qquad X U_i^{-1},\qquad U_{i+1} U_i^{-1}
                                  \qquad(0\le i<4).             \tag{1}
$$
In particular there is no return on $X$ itself. As usual, in the
free group on the five letters require transitivity and normal
generation of the stabilizer by all based first returns. Denote the
number of simultaneous-conjugacy classes passing by $C_n$. Then
$$
                C_n\le 24 M_{24n}\le 24^3 n S_{24n} .           \tag{2}
$$
Here $M$ has the meaning in [two cyclic returns and eight blocks](two-cyclic-returns-and-eight-blocks-in-the-free-mother.md).
No conditions on cycle or orbit counts have to be checked in (1).
The last inequality in (2) uses that note's degree-preserving transfer.

We use the following conventions throughout the reduction. In a
transitive action mapping onto a fixed transitive block action,
work in the stabilizer of one block using the words obtained on
returning to that block, with access paths to the other blocks.
In particular for a word on the original generators we use one
based word per cycle on blocks. Its returns on a fibre are the
original returns. This holds also for the normal closures, since
all possible access words differ from the chosen one by a word in
the block stabilizer. When a word acts trivially on the fibre we
may impose it as an ordinary relator before continuing, since its
first returns include all conjugates. Contracting a tree in a
Schreier graph gives a free basis. Cyclic shifts, conjugations,
inversions and changes of free basis do not affect this test.

## The three layers

In the two-cyclic-return statement the words in left actions are
$V$ and $H=T^2V^{-1}T^{-1}V^{-1}$. On three layers indexed
modulo three, $V$ decreases and $T$ increases the index. Impose
trivial return of $V$, so the same names are used throughout and
$V$ does not change names. Write $s_i$ for the permutation induced
by the step $T$ from layer $i$. These are free letters, with the
$V$ edges already normalized and filled. The three $H$ returns are
$$
                    s_{i+2}s_{i+1}s_i^{-1}.
$$
Impose the first, giving $a=s_0,b=s_1,s_2=a b^{-1}$.
The two remaining classes are
$$
                         a^2 b^{-2},\qquad b a b a^{-1}.        \tag{3}
$$

## Eight blocks

Use the following permutations on eight blocks, in image notation
from block zero,
$$
 a=(2,3,4,5,6,7,0,1),\qquad b=(1,4,7,2,5,0,3,6).
$$
They act regularly as the left quaternion units $i,j$, in order
$1,j,i,ij,-1,-j,-i,-ij$. Both words (3) act trivially. The
sixteen arrows of the block graph are one copy of each edge of
$K_{4,4}$. Use the following row and column orders
$$
                    (3,0,4,7),\qquad(1,2,6,5).
$$
Let $P_{ij}$ be the transport from column $j$ to row $i$,
inverting the arrow if necessary, where now $i,j=0,1,2,3$ refer
to positions in these orders. Use the spanning tree in row zero
and column zero, so $P_{0j}=P_{i0}=1$ and the other nine $P_{ij}$
are free letters.

The sixteen returns (3) read the rectangles
$$
                 P_{it}P_{ht}^{-1}P_{hs}P_{is}^{-1}
                                  \qquad(h<i,\ s<t).            \tag{4}
$$
Here are all their positions. Identify a row pair $(h,i)$ with
the closed integer interval $[h+1,i]$ and similarly for columns.
Write a string for an interval, e.g. $23=[2,3]$.
The two lists of rectangles consist of
$$
 \{1,2,3\}^2\setminus\{(2,2)\},\qquad
 \{12,123,23\}^2\setminus\{(123,123)\}.                         \tag{5}
$$
For direct verification, from each initial block, the two words
give these pairs in order
$$
\begin{array}{c|cc}
  &a^2b^{-2}&bab a^{-1}\\\hline
0&(2,3)&(1,3)\\
1&(23,123)&(23,12)\\
2&(1,2)&(1,1)\\
3&(123,12)&(12,12)\\
4&(2,1)&(3,1)\\
5&(12,123)&(12,23)\\
6&(3,2)&(3,3)\\
7&(123,23)&(23,23)
\end{array}
$$
Thus every return has four distinct vertices and four distinct
edge positions.

## Eliminating four more returns

Set $Q_{ij}=P_{ij}P_{i-1,j}^{-1}$ and $Y_{ij}=Q_{ij}Q_{i,j-1}^{-1}$
for $1\le i,j\le3$. These are successive invertible changes of
basis by cumulative products. Name this last array
$$
                 (Y_{ij})=\begin{pmatrix}
                            a&b&c\\d&e&f\\g&h&i
                          \end{pmatrix},
$$
using fresh letters, unrelated to (3). The first eight returns
in (5) are all letters except $e$. The remaining eight are read
by taking the descending product of $Q$'s on the specified row
interval in column $t$ and the inverse of the same product in
column $s$. With rows and columns in order $12,123,23$ they are
$$
 \begin{pmatrix}
 e d b a& f e d c b a& f e d c b d^{-1}\\
 h g e d b a& - & i h g f e d c b d^{-1}g^{-1}\\
 h g e d & i h g f e d & i h g f e g^{-1}
 \end{pmatrix}.
$$

Impose the four side entries of this last array as relators.
Write $G=g d$, $R=b a$, $x=G a$, $t=e d R$. Then the side
equations give
$$
        c b=G,\quad h g=t^{-1},\quad
        f=x^{-1}R t^{-1},\quad i=x t .
$$
Indeed dividing the right equation by the bottom one gives
the first assertion, and the left, top and bottom equations
give the other three. These substitutions are reversible.
The four corner words become $t,a^{-1}d^{-1},R^{-1},G^{-1}$.
There are five free letters. Use the basis
$$
 X=x,\quad U_0=g,\quad U_1=G,\quad U_2=xR^{-1},
                                 \quad U_3=x t^{-1}x^{-1}.
$$
Recover $d=g^{-1}G$, $a=G^{-1}x$, $b=R a^{-1}$ and
$e=t R^{-1}d^{-1}$, as well as the four letters just determined.
The twelve remaining words now read exactly (1) up to cyclic
shift and inversion. In particular $h=t^{-1} g^{-1}$ conjugates
to $U_3 U_4^{-1}$, and $f$ conjugates to $U_2^{-1}U_3$.

Each passing action of (1) lifts back uniquely with these choices,
up to simultaneous renaming in the fibres. Its action on $24n$
names projects to the fixed 24-name action on the three layers
of the eight blocks. Conversely specifying this projection
recovers the original action class by the free basis formulas.
The projection is determined by the image of one name, with
at most 24 choices. This proves (2).

[Free word checks](verify_oct8.py) verify the rectangular returns and their eliminations.
