# An orthogonal matrix on two cubic permutations

The [common-prefix construction](two-cubic-permutations-and-common-prefixes-in-the-klein-mother.md)
uses two permutations $A,B$ of $n\ge1$ sites with $A^3=B^3=1$.
Products act rightmost first. Set $Q=B^{-1}A$, $P_0=A^{-1}Q^{-1}A$,
$J=A^{-1}K A$. The permutation test asks for transitivity of
$\langle P_0,J,A^{-1}J A\rangle$ and
$c(P_0 J)+c(Q J)+2c(J)=2n+2$. When $Q$ is full, these conditions
say that $K$ is a common prefix of $Q$ and $BA^{-1}$.
Here prefix means $|K|+|K^{-1}Q|=|Q|$ for transposition length
$|X|=n-c(X)$, and likewise for the other order.
The labels require
$$
             r_i=s_{Bi}s_{B^{-1}i},\qquad
             s_{Ki}=r_{A^{-1}i}r_{Ai}.                          \tag{1}
$$
In fact the statements below apply to **every** $K$, independently
of the permutation test. They concern the abelianization.
Every group in (1) maps onto the order-three cyclic group by
$r_i\mapsto 1$, $s_i\mapsto -1$ additively.

## The matrices

Write $x=(r,s)$ as a column on the two copies of the sites. Define
$$
 P x=((s_{Ki})_i,(r_i)_i),\qquad D=I+P.
$$
There are $q=c(A)+c(B)$ columns in $E$, the indicators of the $A$
cycles on the first copy and the $B$ cycles on the second. Put
$L=\operatorname{diag}(3/\text{cycle length})$ on the columns.
Thus $E^\top E=3L^{-1}$. With
$$
               M=D-E L E^\top,\qquad h=|\det M|,
$$
$M$ presents the abelianization of (1). The top block brings
the second equations to the left side and the bottom block does
the same for the first. At a fixed site the factor three gives
the correct repeated letter. If $h>0$, it is the order of the
abelianization. Otherwise that group is infinite.

For each of the $p=c(K)$ cycles put a column in $F$ supported on
its two copies, with entries $+1$ in the first copy and $-1$ in the
second. Let $N=F^\top E$. Hence $N$ counts the intersections of $K$
cycles with $A$ cycles and the negatives of the intersections with
$B$ cycles. The columns of $F$ span $\ker D=\ker D^\top$ since $P$
has one even cycle above each cycle of $K$.

## Orthogonality and the determinant

One has $h>0$ exactly when $N$ has full row rank. In this case put
$$
                 O=2I+E^\top M^{-1}E L.
$$
Then
$$
\begin{aligned}
 O^\top L O&=L, &\ker(I-O)&=\operatorname{im} N^\top,\\
 O^\top\mathbf 1&=-\mathbf 1, & O^\top\epsilon&=\epsilon,
\end{aligned}                                                     \tag{2}
$$
where $\epsilon$ is $+1$ on $A$ columns and $-1$ on $B$ columns.
Furthermore
$$
 h\,\det{}'(I-O)=\det(N L N^\top),                                 \tag{3}
$$
where the prime denotes the product of the nonzero eigenvalues with
multiplicity. In particular $2^{q-p}h\ge\det(N L N^\top)$.

To prove this, take any $M y=E L x$ and put $u=E^\top y$. Then
$D y=E L(x+u)$, so $D^\top D=D+D^\top$ gives
$$
       3\|x+u\|_L^2=\|D y\|^2=2\langle y,D y\rangle
                   =2\langle u,x+u\rangle_L .
$$
Here $\langle v,w\rangle_L=v^\top L w$. Equivalently,
$\|2x+u\|_L=\|x\|_L$. Taking $x=0$ shows
$\ker M=\ker D\cap\ker E^\top=F\ker N^\top$, which gives the rank
test. For invertible $M$ the same identity gives orthogonality.
Also $O x=x$ exactly when $u=-x$, or $D y=0$. All $y$ in $\ker D$
occur by taking $x=-E^\top y$. This proves the fixed-space formula.
For $\mathbf 1$ and $E\epsilon$ on the two copies, the left
eigenvalues of $M$ are respectively $-1,-3$. Since
$E^\top E L=3I$, these identities give the two left eigenvectors
in (2).

Compare the coefficient of $t^p$ in $\det(D-t E L E^\top)$ in two
ways, taking absolute values. Updating from $M$ gives the polynomial
$$
 \det M\,\det\big(tI+(1-t)(O-I)\big).
$$
The $p$ fixed directions give $t^p$. All remaining eigenvalues of
$O$ lie on the unit circle and differ from one, since $O$ is similar
to a real orthogonal matrix. This gives the left side of (3).

For the other computation take orthonormal coordinates starting with
the columns of $F G^{-1/2}$ for $G=F^\top F$. On these coordinates
$D$ vanishes on both sides. On the complement its determinant is
$\det G$, since an even cycle of length $2d$ in $P$ contributes
$2d$ to the product of the nonzero eigenvalues of $I+P$. In the
coefficient of $t^p$ the first $p$ rows must all use the update,
so all remaining rows use the complementary block of $D$. Thus the
coefficient has absolute value
$$
 \det G\,\det(G^{-1/2}N L N^\top G^{-1/2})=\det(N L N^\top).
$$
This proves (3). The estimate follows since $|1-\lambda|\le2$
for every eigenvalue $\lambda$ of $O$.

## At order three

Suppose $h=3$. The columns of $E L$ belong to $M\mathbb Z^{2n}$.
Indeed left multiplication by $(E\epsilon)^\top$ modulo three
annihilates that lattice and has kernel of index three, so its
kernel is exactly the lattice. The columns in question have signed
sums $\pm3$. Thus $O$ is integral.

An integral isometry of the diagonal weights $1,3$ is a signed
permutation preserving the weights. Its weight-one columns must be
distinct signed unit vectors at weight-one sites, leaving the
weight-three columns in the orthogonal complement. The two left
eigenvectors in (2) imply that all signs are negative and every
step exchanges an $A$ column with a $B$ column.

Consequently $O$ has $p$ cycles of even length. On each the columns
of $N$ alternate between a vector and its negative by (2). Taking
one representative per cycle gives an invertible $p$ by $p$ matrix
$N_0$, as $N$ has rank $p$. For cycle lengths $m_j$ and corresponding
weights $L_j$ we have
$$
 \det{}'(I-O)=\prod_j m_j,\qquad
 \det(N L N^\top)=(\det N_0)^2\prod_j m_j L_j .
$$
Thus $3=(\det N_0)^2\prod_j L_j$. In particular the representatives
are unimodular, and exactly one cycle of $O$ collects all fixed
sites of $A$ and $B$. Each permutation has the same positive number
of fixed sites and they all belong to a single $K$ cycle, since
their columns of $N$ agree up to sign. These restrictions are
necessary for the order-three group test.

[Exact checks of the labels, rank, fixed space and determinant](verify_two_cubic_orthogonality.py)
