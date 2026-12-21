# An integral form and a flow bound in the flag mother

Use the [universal matching action](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
of the flag mother $\Gamma=A_4*_{C_3} S_3$.
Fix $Y,Z$ on $n$ cosets of the block action, with $Y^2=1$ and
all $Z$ cycles of size at most three. Use left permutation matrices
$P e_i=e_{Pi}$ and rightmost-first products. Count the involutions
$B$ with
$$
                BYB=ZBZ^{-1},\qquad Q=BZ .
$$
The stabilizer test requires that
$\langle x_i\mid x_i x_{Qi}=x_{Zi}\rangle$ be trivial.
Here it suffices to impose unimodularity of its exponent matrix.

There is a fixed symmetric matrix and a fixed list of named columns.
Both are determined by $Y,Z$.
$$
             K=3I-2(Z+Z^t+Y),\qquad
             E=(e_i-e_j)_{\{i,j\}\text{ a pair of } Y}.
$$
Choose the orientation of each column once. Put $R=I-Y=EE^t$.
Associate to a passing matching the integral matrix
$$
                         W_B=(Q+R)^{-1}E .
$$
It satisfies
$$
       W_B^t K W_B=2I,\qquad
       W_B E^t f=(I-B)f\quad\text{whenever } Z f=f.             \tag{1}
$$
Its column lattice is precisely the lattice of all vectors
antisymmetric on the pairs of $B$ and zero on the fixed sites.
In particular the restriction of $K/2$ to this lattice is a
positive definite integral form isometric to the ordinary
sum of squares. The ambient form need not be positive.

**Counting bound.** Fix a reference matching $B_0$ with invertible
native matrix over every field, at the same $Y,Z$. We also allow
a zero reference record. Assume over some field, which may depend
on $B$, that
$$
             W_B-W_{B_0}=S+L,\qquad
        \#\operatorname{supp} S\le s,\qquad \operatorname{rank} L\le r .
                                                               \tag{2}
$$
For each integer $a\ge1$ the number of such $B$ is at most
$$
                 C^{n+s}\min(n,\lfloor 3s/a+2r(3a+2)\rfloor)! . \tag{3}
$$
Thus the number is exponential for $s=O(n)$ and
$r=O(n/\log^2(2n))$. With row weights of $S$ bounded one may
use $r=O(n/\log(2n))$. Both individual inverses can be dense.
No description of the locations of the errors, of their values
or of the low-rank space is supplied.

## The fixed form

Put $N=Z^t B E$. These are the oriented pair differences of $B$
because $Z^t BYBZ=B$, so $NN^t=I-B$ and $N^tN=2I$.
We have $E=B Z N$. Thus
$$
          M=I-N^t Z N=I+N^t E,\qquad
          (Q+R)N=E M^t .
$$
Here $N^t B=-N^t$. The native exponent matrix in column convention
is $I+Q-Z=I-NN^t Z$, with determinant $\det M$ by rectangular
determinant interchange. Also $Q^t E=N$, so
$\det(Q+R)=\det Q\det(I+E^tN)=\pm1$. Consequently
$W_B=N M^{-t}$ and its column lattice is as asserted.

Multiplying out and using $EE^t=I-Y$ gives
$$
 M M^t=I-N^t(Z+Z^t)N+N^t(I-Y)N=N^t(K/2)N.
$$
This proves the first identity. For $Z f=f$ one has
$$
 M^t N^t f=N^t f-N^t Z^t(I-B)f=N^t Z^t B f=E^t f ,
$$
giving the second identity. The name of each column of $W_B$
is fixed by a pair of $Y$ even though the corresponding pair of
$B$ varies with the solution.

## Comparing two different matchings

Let $V$ have the indicator columns of the $Z$ cycles. Use subscripts
zero for the reference quantities. For the zero reference simply
set $N_0=0,W_{B_0}=0$. Put
$$
         U_0=I+N_0 E^t,\qquad S'=U_0 S .
$$
This known operator $U_0$ is invertible by
$\det U_0=\det(I+E^t N_0)=\pm1$. It has at most three
nonzeros per row and per column. In particular $S'$ has at most
$3s$ nonzeros. We have
$$
      U_0 (W_B-W_{B_0}) M^t=N-N_0 .
$$
Indeed $W_B M^t=N$, $U_0 W_{B_0}=N_0$ and the terms $N_0 E^t N$
cancel. Consequently
$$
    H=N^t-N_0^t-M(S')^t=M L^t U_0^t
$$
has rank at most $r$. Its column $i$ has support at most $2+3s_i$,
where $s_i$ counts nonzeros in row $i$ of $S'$. Each column of $M$
has at most three nonzeros by $M=I-N^t Z N$.

A row is light if $s_i\le a$. Among columns of $H$ indexed by
light rows take a basis of their span. They touch at most $r(2+3a)$
pair coordinates. Pin both sites of the corresponding pairs of $B$,
using the correspondence given by $N$. Every column of $H$ indexed
by a light row is supported only on these pairs.

Now $M^t N^t V=E^t V$, while $N^t V=E^t Q V=E^t B V$. Thus
$$
 \begin{split}
 V-U_0 B V &=(N-N_0)N^t V\\
           &=S'E^t V+H^t N^t V .                               \tag{4}
 \end{split}
$$
The coefficient on the unknown $BV$ is **known**. Only the already
pinned pairs of $B$ are used on the right in light rows.

## Recovering all images from the light rows

Use as vertices the $Z$ cycles. Give the graph one edge per pair
of $Y$ and one per pinned pair of $B$, with endpoints the cycles
of the two sites. The degree is at most six. The $i$th row of (4)
has one known terminal at the vertex of $i$, of coefficient one.
It has at most three further terminals, with coefficients
$-(U_0)_{ij}$ and positions at the vertices of $Bj$. Refer to the
latter by formal indices $j$, even before their positions are known.

For each light row consider only the edges in the support on the
right of (4). There are at most $2+4s_i$. Include isolated terminals.
In each component the sum of the terminal coefficients is zero,
by summing (4) over that component. Give paths connecting its
terminals by a tree on the terminal occurrences, allowing paths
of length zero. For instance connect every occurrence to the
first one using simple paths. The sum of the lengths in a row
is at most $3(2+4s_i)$. Record the terminal indices within
the row for each path at bounded cost. Supply the path instructions
by local edge numbers in both directions. This needs $O(n+s)$ bits
over all rows, including a bitmap for the light rows.
One can retain all formal slots in $U_0$ from its integer expression,
even for a field in which some coefficient vanishes.

Identify all occurrences of each formal index $j$ across the
rows, including an isolated vertex for each unused index.
The paths now give a graph with known terminals and formal vertices.
Call a component free if it contains no known terminal. For each
free component the indicator of its formal indices is in the
kernel of $U_0$ restricted to light rows. Indeed for any such row
these indices comprise whole groups of terminals connected in
that row, each having zero coefficient sum. These nonzero
indicators have disjoint supports. Invertibility of $U_0$ therefore
bounds the number of free components by the number of heavy rows,
at most $3s/a$.

Give the image under $B$ of one formal index per free component.
Together with the earlier pins there are at most $2r(2+3a)+3s/a$
sites to supply. Use subsets for the domains and images and a
bijection between them. Mark which pins are used as graph edges.
The decoder can now start at a known vertex of every component
and read the paths, recovering the $Z$ cycle of each $Bj$. At
most three choices per site give the actual images. This proves
(3). For bounded support per row of $S$, take $a$ to be three
times the bound, or one if necessary, and omit the heavy term.

## Consequence for the lower bound

Take fixed positive constants $c_1,c_2$. At exponential cost
one may require that for **every pair** of distinct surviving
matchings and over **every field**, changing any at most $c_1 n$
entries of their matrix difference still leaves rank greater
than $c_2 n/\log^2(2n)$. Indeed, choose a matching and remove
its entire neighbourhood from (2). Apply (3) with
$a=\lceil\log(2n)\rceil$ at each choice. Repeat until exhausted.
The [two directions of the universal count](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
therefore retain the same unbounded-rate question under this
additional condition. The identity (1) puts all records inside
a single integral quadratic form for the fixed coefficient pair.
The argument neither constructs a superexponential packing nor
bounds the total number of such separated records.

[Checks](verify_matching_form.py) verify the fixed integral form and
the comparison identity, including two distinct unimodular matchings
over the same coefficients. They also check the bound on unanchored
components after the basis selection over fields of orders 2 and 101.
