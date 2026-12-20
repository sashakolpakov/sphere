# Two permutation tests on order-three cosets

Use the [positive three-letter returns](disjoint-supports-and-a-positive-three-letter-return.md).
On $n\ge1$ names choose $A,H$ with $H^3=1$. Set
$$
   P=AH,\quad Q=HAH,\quad C=HAH^{-1}.
$$
Thus $P^2Q^{-1}=A$ and $Q^2P^{-1}=C$. Use rightmost-first
composition and read words in traversal order. The whole return group is
$$
  G=\langle y_i\mid y_{Ai} y_{H^2i} y_{Hi}=1\quad(i=1,\ldots,n)\rangle .
                                                               \tag{1}
$$
Indeed put $y_i=X_{P^{-1}i}$ and take the positive word based at
$H^2i$. For fixed transitive $A,C$ satisfying
$c(A)+c(C)+c(AC)=n+2$, the number of such $H$ with $G=C_3$
is at most $48n S_{6n}$ by the regular three-sheet action. Here $c$
counts cycles including singletons.

Write $[i]$ for the $A$-cycle at $i$, and $a=c(A)$. Write a triple of
$H$ as the cyclic word $([i],[Hi],[H^2 i])$, allowing repeated letters.

**Theorem.** If $G=C_3$, the following hold.

* There are one or two fixed names of $H$, all in the same $A$-cycle.
* There are exactly $a-1$ different triple words. Equal multisets of
  letters give the same cyclic word, even with three distinct letters.
* Retain one row of ordinary letter counts per different triple and a
  unit row for the fixed name. This $a$ by $a$ matrix is unimodular.
  Instead give the three positions in a triple weights $1,\omega^2,\omega$
  with $\omega$ a primitive cube root of unity. Delete the unit row
  and its column. The new determinant is a unit in $\mathbb Z[\omega]$.
* With the transitivity and cycle equality above, **every triple word
  has multiplicity at most two**. In particular $3(a-1)+1\le n\le
  6(a-1)+2$.

The first test below characterizes $|G_{\rm ab}|=3$ exactly.
The second uses the three-sheet kernel. We also keep a noncommutative
quotient. Setting $y_i=y_{Ai}$ gives one generator $z_U$ per
$A$-cycle with $z_{[i]}z_{[H^2 i]}z_{[Hi]}=1$ once per triple and
$z_{[o]}^3=1$ at a fixed name $o$. Equal cyclic words contribute
exactly the same relation. This quotient must itself be $C_3$.


## Integer calculation

Let $D y$ have entries $y_i-y_{Ai}$, now in additive coordinates.
Let $E$ be the zero-one matrix with one column for each of the $h$
orbits of $H$, and $U$ the analogous matrix for $A$. Let $W$ be
diagonal with entries one on triples and three on fixed names. Thus
$E^tE=3W^{-1}$. Put
$$
       M=D-EWE^t,\qquad B=E^t U .
$$
The rows of $M$ are the negatives of the abelianized relations.
For any real $y$, $\|Dy\|^2=2\langle y,Dy\rangle$.
For $My=0$, these two sides are respectively three and two times
$\|W^{1/2}E^ty\|^2$. Hence $\ker M=U\ker B$.

When $M$ is nonsingular form
$$
                 R=2I+WE^t M^{-1}E.                             \tag{2}
$$
Use the norm with weight $W^{-1}$ on orbit coordinates. If $My=Ex$,
put $u=x+WE^ty$, so $Dy=Eu$. The same identity now gives
$3\|u\|^2=2\langle u-x,u\rangle$ in this weighted norm. Thus
$\|Rx\|=\|x+u\|=\|x\|$. Also
$$
             \ker(R-I)=\operatorname{im}(WB).
$$
Indeed $u=0$ means $y$ is constant on the $A$-cycles and
$x=-WE^ty$, and conversely. In particular $R$ fixes the vector of
ones since $WB$ has row sums three.

Suppose $|\det M|=3$. The image of $M$ on the integer lattice is
exactly the vectors of sum divisible by three, by its index and
column sums. Thus $M^{-1}e_j$ for a coordinate vector has fractional
part constant across all sites since $\ker(M\bmod 3)$ is spanned by
the constants. This fractional part is $b/3$ with $b\ne0\bmod3$
and $bn=-1\bmod3$ by summing the entries. In particular $3\nmid n$.
This also proves that $R$ is integral, since each row of $WE^t$
has sum three. A lattice isometry for the given norm permutes the
shortest vectors, the signed coordinate vectors on fixed names when
present. Their orthogonal complement consists of the triple coordinates.
On it the same argument applies. Since $R$ fixes the ones vector,
all signs are positive.

On the fixed names the entries of $R$ are
$2\delta_{ij}+b\bmod3$. With at least two fixed names every
off-diagonal entry of this permutation block has to be one.
There are therefore at most two such names. There is at least one
as $3\nmid n$, and the block is a single cycle. On all coordinates
two rows of $WB$ coincide exactly when they are in one $R$-cycle,
by the fixed space identity. There are $a$ cycles. In particular the
fixed names use one letter and the triples use $a-1$ distinct multisets.


For the determinant let $\bar B$ retain one row of $B$ per $R$-cycle
when $R$ is a permutation. The identity
$$
 \det M\det(R-I+sI)
   =(1+s)^h\det\left(D-\frac{s}{1+s}EWE^t\right)
$$
follows by eliminating either block in the matrix with block rows
$(M,E)$ and $(-WE^t,(1+s)I)$. The absolute leading coefficient
at $s^a$ on the right is $\det(B^t W B)$. Indeed on the orthogonal
complement of the $A$-constants the determinant of $D$ is the
product of the $A$-cycle lengths, cancelling the squared normalization
of the columns of $U$ in the constant subspace. Equivalently use
$\prod_{j=1}^{l-1}(1-\exp(2\pi i j/l))=l$ on each cycle.
On the left the corresponding factor after $|\det M|$ is the
product of the $R$-cycle lengths. Grouping equal rows gives
$$
              |\det M|=3^f(\det\bar B)^2                         \tag{3}
$$
where $f$ counts cycles of $R$ on fixed names. Consequently
$|G_{\rm ab}|=3$ is equivalent to nonsingularity, $R$ a permutation,
one cycle on fixed names and $|\det\bar B|=1$.

## The kernel of the map to three sheets

Now assume $G=C_3$. Let $J$ have one column per triple, with entries
$1,\omega,\omega^2$ along the triple, zero elsewhere. There is no
column for a fixed name. Use conjugate transpose $*$ and set
$$
             N=D-JJ^* .
$$
The negative of its $i$-th row puts weights $1,\omega,\omega^2$ on
$Ai,H^2 i,Hi$ in that order, adding when indices coincide. On a
fixed name the two final weights sum to $-1$. Both row and column
sums of $N$ vanish.

The rows of $N$ span the entire sum-zero module over $\mathbb Z[\omega]$.
To see this, read $y_j$ from sheet $r$ to $r+1$ as $\omega^r e_j$,
with the negative on the reverse step. Free cancellation gives zero
and the value of any conjugated relator is a unit multiple of a row.
For every $i,j$ the word $y_i y_j^{-1}$ is trivial by hypothesis
and has value $e_i-e_j$. This proves the spanning assertion.
In particular every cofactor has absolute value one, since any
one row is redundant and any one coordinate may be dropped on
sum-zero vectors.


Solve $Ny=Jx$ and set
$$
                    T x=2x+J^*y .
$$
Solutions are unique modulo constants. The cofactor statement gives
integral solutions over $\mathbb Z[\omega]$ for integral $x$.
Repeating the norm argument with real parts shows $T$ is unitary,
since $J^*J=3I$. Hence every column contains just one nonzero
entry, an Eisenstein unit. As before
$$
                   \ker(T-I)=\operatorname{im}(J^*U).
$$
This space has dimension $a-1$, since $J^*U z=0$ implies $NUz=0$.

Reduction modulo $1-\omega$ identifies $N$ with $M$ over
$\mathbb F_3$. A column of $J$ reduces to the corresponding
triple column of $E$. For a triple input, $M^{-1}Ex$ is integral
when $x$ is an integer basis vector, and the two solutions agree
modulo constants after reduction. The constants vanish under the
triple sums in characteristic three. Thus $T$ reduces to the triple
block of $R$. Its only unit entries are powers of $\omega$ and their
positions are the same as the ones of that block.

There are $a-1$ permutation cycles in this block. Since the fixed
space has dimension $a-1$, the product of the units around each
cycle is one. Consequently the rows of $J^*U$ on a cycle are
proportional by powers of $\omega$. For three distinct letters this
identifies the cyclic order. For repeated letters the multiset alone
does so. Choosing the starting point of each triple separately
makes the rows equal within each cycle, and $T$ becomes the
permutation itself in these coordinates.

To check the determinant assertion, remove any common row and
column $o$ of $N$ and use the same deletion in $D$ and the row
deletion in $J$. This gives the same $T$, since one may set
$y_o=0$ and omit the dependent equation. On the cycle containing
$o$ the remaining block of $D$ is triangular in path order with
diagonal one. On the other cycles the previous determinant proof
applies, with conjugate transpose in place of transpose. Hence the
absolute cofactor of $N$ is the squared modulus of the determinant
obtained from $J^* U$ by taking one row per cycle of $T$ and omitting
the column for $[o]$. Take $o$ fixed by $H$.

## Multiplicities and the reduced action

Use the connected rotation pair $A,C$ with its cycle equality.
For $d$ copies of a cyclic word align the three positions of all
copies. At each position their $d$ names are in one $A$-cycle.
They are also in one $C$-cycle since $C=HAH^{-1}$ and the previous
positions are in one $A$-cycle. On this parallel set the two cyclic
orders are opposite. Indeed delete all other edges of the plane
rotation pair, discarding unused vertices. On the $d$ parallel
edges the two full cycles must have product with $d$ cycles.
Transport by $H$ therefore reverses the order of the copies at
each of the three steps. After three steps the same order must
agree with its reverse since $H^3=1$. This forces $d\le2$.

Delete all but one copy per word and all but one fixed name.
Use first returns of $A$ on the retained names and restrict $H$.
Every deleted edge has a retained parallel edge, including the
extra fixed name when present. Thus the reduced pair is connected,
satisfies the same Euler equality at its new size, and has the
same $A$-cycle letters. It has $3a-2$ names. The ordinary and
weighted matrices on one row per word are unchanged, up to
permutations and units. On this smaller action $B$ is square
unimodular, giving $|\det M|=3$ by the fixed space calculation
and (3). Similarly the weighted matrix with one column omitted
is square unimodular over $\mathbb Z[\omega]$, so $N$ has kernel
the constants by the norm identity and $T=I$. The cofactor
calculation gives absolute cofactor one. The quotient on the
$z_U$ is unchanged over groups. These statements concern the
two matrix tests and the quotient. A full test of (1) still
applies to any proposed construction.

## Counting the missing images

Let $D_a$ be the maximum over fixed connected pairs on $3a-2$ names
with the stated Euler equality of the number of order-dividing-three
conjugators satisfying the following tests. Require one fixed name,
$a-1$ distinct triples as cyclic words, both determinant tests on the
letter matrices and the quotient on the $z_U$ equal to $C_3$.
For the original pair on $n$ names,
$$
 \#\{H:H^3=1,\ HAH^{-1}=C,\ G=C_3\}
            \ \le\ \binom{n}{3a-2}D_a .
$$
Indeed specify the retained subset. First returns of both $A$ and
$C$ there are known, and the latter is the conjugate of the former
by the retained $H$. Each $A$-cycle meets that subset. Knowing one
image $Hi$ on it recovers all images by $H A^j i=C^j Hi$.
This bound does not assume that the two matrix tests imply a
trivial kernel for the map in (1) to three sheets.

[Exact checks with both sets of coefficients](verify_order_three_responses.py)
