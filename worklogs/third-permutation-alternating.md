# An integral alternating matrix for the third permutation in the mother

Fix permutations $A,B$ on $n\ge1$ named sites. Products act rightmost
first, and a permutation acts on vectors by $P e_i=e_{P i}$. Put
$D=A^{-1}B$. Assume $\langle A,B\rangle$ is transitive and
$$
                       c(A)+c(B)+c(D)=n+2,                       \tag{1}
$$
where $c$ counts cycles including singletons. Call such a pair
connected plane. We count third permutations $C$ satisfying

* $A,C$ and $B,C$ are connected plane.
* $c(A)+c(B)+c(C)=n+2$.
* The columns of cycle indicators of $A,B,C$ form a unimodular
  matrix after one column in each of two different banks is deleted.

These are the integral tests on the
[triangle presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md)
with two pins. The last condition is equivalent to triviality of
its abelianization. For a group pass we must still require the
triangle group itself to be trivial. The
[cyclic version of the mother](a-three-cycle-on-the-generators-of-the-free-mother.md)
gives the three tests in particular, with all three cycle counts
equal and an extra simultaneous conjugacy condition.

Write $m=n-1$. We construct two integral matrices $U,V$ of order
$m$ from $A,B$ alone. Divide the coordinates into three blocks of
sizes $c(D)-1,c(B)-1,c(A)-1$ in that order. Then the third
permutations passing all three tests are in **bijection** with the
integer matrices $K$ satisfying
$$
       K^t=-K,\qquad K_{00}=K_{11}=K_{22}=0,\qquad
                         |\det(V+UK)|=1.                         \tag{2}
$$
The submatrices $K_{ii}$ are whole diagonal blocks. Every integer
matrix satisfying the first two conditions has
$|\det(V+UK)|\ge1$. The construction also specifies how to recover
the permutation. The empty matrix has determinant one.

## Two projections and six cycle spaces

Let $\Lambda=\mathbb Z^n/\mathbb Z\mathbf1$ with the basis given by
the first $m$ site vectors. For a permutation $R$ let $T_R\subset
\Lambda$ be the lattice of cycle-constant vectors, with basis the
indicators of all but one cycle. The omitted cycle is arbitrary.
The last two tests on $C$ together mean
$$
                          \Lambda=T_A\oplus T_B\oplus T_C.         \tag{3}
$$
Indeed in the square matrix after two pins one entire bank remains.
Replace one column of that bank by its sum, the all-ones vector,
and take the quotient. This also shows that the choice of pins
does not matter for the integral test.

Use the lattice
$$
 H=\{(u,v)\in\mathbb Z^n\oplus\mathbb Z^n:\ \sum u_i=\sum v_i\}
                        /\mathbb Z(\mathbf1,\mathbf1),
 \qquad
 \langle(u,v),(u',v')\rangle=u^t u'-v^t v'.
$$
The pairing is well defined. Its restriction to the graph
$L(P)=\{(u,Pu)\}$ of any permutation vanishes. Each such graph
has rank $m$ and first projection to $\Lambda$ an isomorphism.
Over $\mathbb R$ we represent both projections by subtracting
their common mean, so the form is the difference of two Euclidean
inner products. On any isotropic subspace the first projection is
injective, since a vector $(0,v)$ of norm zero must have $v=0$.

Take $P_0=1,P_1=A,P_2=B$ and $L_i=L(P_i)$. Set
$$
                   M_i=L_j\cap L_k,\qquad \{i,j,k\}=\{0,1,2\}.
$$
First projection sends $M_0,M_1,M_2$ to $T_D,T_B,T_A$
respectively. Use their indicated bases, denoting the matrix of
first projections of the combined list by $U$. The $M_i$ pair
to zero with one another since each two lie in a common graph.

For each $i$ the pairing gives a surjection
$$
                            L_i\longrightarrow M_i^*.            \tag{4}
$$
For $i=0$ the matrix of the pairing uses the columns
$(1-A)\chi$ for the chosen indicators $\chi$ of $D$ cycles.
These are the incidence columns of the directed graph with an edge
from $[A^{-1}t]_D$ to $[t]_D$ for each site $t$, omitting one vertex
column. This graph is connected by transitivity of $A,D$, so a tree
minor has determinant $\pm1$. For $i=1$ the columns are
$(1-A^{-1})\chi$ for $B$ cycles, and for $i=2$ they are
$(1-B^{-1})\chi$ for $A$ cycles. The same tree argument uses
transitivity of $A,B$. All columns sum to zero in their site
coordinates, so the pairings descend to $\Lambda$.

Lift the dual basis of $M_i$ to a list $N_i$ inside $L_i$ using
(4). It already pairs to zero with $M_j$ for $j\ne i$. Make
the lists mutually orthogonal as follows. In increasing order
$i=0,1,2$, subtract from each vector of a later $N_j$ its pairings
with the vectors of $N_i$ times the corresponding basis vectors
of $M_i$. This is allowed since $M_i\subset L_j$. It changes none
of the required pairings with the $M_k$ and preserves all previous
orthogonalities. Each list remains isotropic inside its own graph.

Thus the combined lists $M,N$ have Gram matrix
$\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$
and total length $2m$ by (1). They are an integral basis of $H$.
Indeed the form is integral and the inverse Gram matrix is integral,
so the coefficients of every element of $H$ in this basis are
integers. Write $M,N$ also for the resulting summands, using
subscripts for their three blocks. In particular
$$
                      L_i=M_j\oplus M_k\oplus N_i.                \tag{5}
$$
The right hand side is a primitive summand of rank $m$ in $L_i$.
Take $V$ to be the matrix of first projections of the chosen
basis of $N$. Neither a third permutation nor a search for an
initial solution was needed.

## Passage in both directions

Suppose $C$ passes. Put $E=A^{-1}C,F=B^{-1}C$ and
$L_3=L(C)$. We have
$$
                 c(C)=c(D),\quad c(E)=c(B),\quad c(F)=c(A).
$$
Each $I_i=L_i\cap L_3$ projects isomorphically to the block $N_i$
along $M$. The target block is immediate from (5). To see
unimodularity, use the following fact for any connected plane
pair $P,Q$:
$$
       (1-P)T_{P^{-1}Q}
           =\operatorname{Ann}(T_P+T_Q)\ \subset\Lambda^*.        \tag{6}
$$
Here the left side acts by the ordinary dot product with integer
zero-sum representatives. It annihilates both lattices since
$P w=Q w$ on these cycle indicators. It is primitive by the tree
minor in (4), and its rank is the full rank of the annihilator by
the plane equality and transitivity. This proves (6).

For $I_0$ the pairing with $M_0$ is that of $T_C$ with
$(1-A)T_D$, which is perfect by (3) and (6). For $I_1$ it is
the pairing of $(1-A)T_E$ with $T_B$, and for $I_2$ the pairing
of $(1-B)T_F$ with $T_A$. These are perfect for the same reason.
Hence $I_0,I_1,I_2$ together project isomorphically onto $N$ and
span $L_3$ integrally. In fact the projection of $L_3$ is onto
and its kernel has rank zero.

With $M,N$ now denoting the column lists, the basis of $L_3$
over the specified basis of $N$ therefore has the form
$$
                                  N+MK.                          \tag{7}
$$
The Gram matrix on (7) is $K+K^t$. Membership of the $i$th block
in $L_i$ gives $K_{ii}=0$ by (5). First projection of (7) gives
the determinant test in (2).

Conversely take $K$ as in (2). The span of (7) is isotropic and
projects isomorphically onto $\Lambda$. It is the graph of a
permutation. To see this explicitly, for $u\in\mathbb Z^n$ take
the unique element of (7)'s span with first coordinate $[u]$.
There is exactly one representative $(u,v)$ with that actual first
coordinate. The map $u\mapsto v$ is integral linear, fixes
$\mathbf1$, and preserves all dot products by isotropy. An integral
orthogonal matrix has one $\pm1$ in each row and column. Fixing
$\mathbf1$ forces all signs positive. This recovers $C$.

By (5) its graph meets $L_i$ in precisely the $i$th block of (7).
Thus the cycle counts have the stated values. The sum of $M_1,M_2$
and the zeroth block of (7) is $L_0$ integrally, proving (3).
In particular $A,C$ and $B,C$ are each transitive together, since
a common invariant indicator modulo constants must vanish. The
cycle counts give both plane equalities. This proves the bijection.
The same graph-intersection argument shows that $A^{-1}B,A^{-1}C$
are also transitive together and connected plane.

For every real skew $K$ the projected basis $V+UK$ is nonsingular
by isotropy and injectivity of the real first projection. Hence the
determinant has constant sign. Its absolute value on integer $K$ is
at least one, whether or not the diagonal blocks vanish.

## A sum of squares with an exponential budget

Set $d=|\det U|$, positive by injectivity on $M$, and let
$G$ be the ordinary Gram matrix of the first projections of the
$M$ basis after subtracting means. Then $\det G=d^2/n$ since
the projected standard basis of $\Lambda$ has Gram matrix
$I_m-\mathbf1\mathbf1^t/n$. Put
$$
 T=U^{-1}V,\qquad W_K=2G^{1/2}\left((T-T^t)/2+K\right)G^{1/2}.
$$
We have $T+T^t=G^{-1}$. Indeed in mean-zero coordinates the
first projections of $N$ have coefficient matrix $T$ in the
first projections of $M$. The second projections of $M$ have
the same Gram matrix $G$. The second projections of $N$ in that
basis have coefficient matrix $T-G^{-1}$ by the dual pairings.
Thus $T^t G T=(T-G^{-1})^t G(T-G^{-1})$, as claimed.

Consequently
$$
 |\det(V+UK)|=\frac{n}{2^m d}\det(I_m+W_K).
$$
The determinant on the right is a sum of squares of Pfaffians
of the even principal submatrices of $W_K$, including the empty
one. Equivalently, if the nonzero real skew blocks have parameters
$\sigma_j>0$, the exact test is
$$
                     \prod_j (1+\sigma_j^2)=\frac{2^m d}{n}.       \tag{8}
$$
The right hand side is at most exponential. Hadamard's inequality
gives $d^2/n\le\prod_\chi |\operatorname{supp}\chi|$ over the
$m$ chosen cycle indicators of $D,B,A$. Their lengths sum to at
most $3n-3=3m$, so $d\le\sqrt n\,3^{m/2}$.

Equation (8) bounds the product of the skew singular factors.
Counting the integral points at equality still requires control
of their directions.


[Exact checks of the lattice lifts, determinant identity, and both
directions of the permutation test](verify_third_permutation_alternating.py)

The checks take one $A$ per cycle type through degree five and
all connected plane partners $B$. They test 454 pairs, recover
the matrices for 4,076 integral passes, and check 11,331 matrices
including signed perturbations and non-minima.
