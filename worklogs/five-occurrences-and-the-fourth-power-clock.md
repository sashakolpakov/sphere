# A five-occurrence extension and the fourth-power clock

Use rightmost-first permutations on $k$ names. Write $c$ for cycle count.
Fix $\sigma,Z,Y$ generating a transitive action with
$$
             c(\sigma)+c(Z)+c(Y)+c(YZ^{-1}\sigma^{-1})=2k+2 .       \tag{1}
$$
Count permutations $a$ with
$$
 a^2=Y a^2 Z a \sigma,\qquad
 \langle X_i\mid X_i X_{Za i} X_{aZa i}
                      = X_{\sigma^{-1}i} X_{a\sigma^{-1}i}\rangle=1 .   \tag{2}
$$
Let $F^{(5)}_k$ be the maximum count on one fixed triple satisfying (1).
Then
$$
                  F^{(5)}_k\le 576k\,S_{24k}.
$$
Also $S_N\le C^N\max_{360N+4\le k\le420N+5}F^{(5)}_k$ for an absolute
constant $C$. Thus an unbounded log count per name in (2) suffices
and is necessary.

For the second inequality set $\sigma=1$. The equation reduces to
$a^2=Y^{-1}aZ^{-1}$. Cancel $X_i$ and put $j=Za i$ to get exactly
$X_j X_{a j}=X_{Z^{-1}j}$. The coefficient triple left in (1) is
the one for $Y^{-1}, Z^{-1}$. Now use the
[universal symmetric extension](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
This specialization allows arbitrary coefficients from that theorem.

Equation (2) has five occurrences of its unknown. The fourth power
arises after imposing two conditions on the coefficients below.
The [two-rail quartic](a-quartic-permutation-equation-from-the-two-rails.md)
uses four occurrences of its unknown and deletes one factor in one
group row. Here each row already has exponent sum one.

## From the extension to the cubic mother

Use the [fixed-rotation test](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
with $4k$ stars of degree three, hence $t=r=2k$. The following table
gives the three ports at each star in cyclic order. Each entry
identifies the star and port at the other end of its $V$ link.
The last column gives the head ports.

| Star | 1 | 2 | 3 | Heads |
|---|---|---|---|---|
| $E_i$ | $O_{\sigma^{-1} i}[2]$ | $O_i[1]$ | $U_i[1]$ | 1,2,3 |
| $O_i$ | $E_i[2]$ | $E_{\sigma i}[1]$ | $U_{Z^{-1}i}[2]$ | 3 |
| $U_i$ | $E_i[3]$ | $O_{Zi}[3]$ | $W_i[1]$ | none |
| $W_i$ | $U_i[3]$ | $W_{Yi}[3]$ | $W_{Y^{-1}i}[2]$ | 1,3 |

Write $\rho$ for rotation by one port. Contract the links
$E_i O_i,E_i U_i,U_i W_i$ at every $i$, using $E_i[2]$ for the
first. The resulting cyclic list of neighbors is
$$
               [\,\sigma^{-1},\sigma,Z^{-1},Z,Y,Y^{-1}\,].
$$
In the face permutation given by a link then rotation the even
positions form three systems with permutations $\sigma,Z,Y^{-1}$.
Position 1 returns after three steps with $YZ^{-1}\sigma^{-1}$.
Contraction preserves the face count and joint component count.
This proves the required transitivity and cycle equality by (1).

Pair $E_i$ with $U_{a i}$ in port order $[2,1,3]$, and $O_i$ with
$W_{a^2 i}$ in order $[1,3,2]$. These are reversals exchanging
heads and tails. Denote this involution by $T$. Thus both
$\langle T,\rho\rangle$ and $\langle T,V\rangle$ act in regular
six-site packets when the hexagon test holds. The action factors
through $S_3*_{C_2}S_3$.

Read $X_i$ from $E_i$ to $U_{a i}$, and $D_i$ from $W_{a^2 i}$
to $O_i$. The $VT$ traversals on heads are
$$
\begin{aligned}
 E_i[3]&\ \to W_{ai}[1]\to E_{a^{-1}i}[2]\to E_i[3],\\
 E_i[1]&\ \to O_{Za i}[3]\to W_{Ya^2Za i}[3]
                         \to E_{\sigma a^{-2}Ya^2Za i}[1].
\end{aligned}
$$
These lists cover the six head types. The second closes exactly at
equation (2). The first words give
$D_i=X_{ai}^{-1}X_i^{-1}$. Substituting in the second words
$X_iD_{Za i}^{-1}D_{\sigma^{-1}i}$ gives precisely (2).
Different $a$ give different $T$ on these fixed data. The denominator
$288t$ of the fixed-rotation test gives the first inequality above.

## A free mother on two generators

Set $Y=q^{-1}$, $Z=\sigma^{-1}q^{-1}$ for an arbitrary permutation
$q$. The fourth permutation in (1) is then the identity. Fix the pair
$q,\sigma$ subject to
$$
    \langle q,\sigma\rangle\text{ transitive},\qquad
           c(q)+c(\sigma)+c(q\sigma)=k+2 .
$$
Put $p=q^{-1}a$, $A=qp=a$, $K=\sigma^{-1}p\sigma$. The numerical
equation is
$$
             K=A^{-2}q A^2=(pqp)^{-1}q(pqp).
$$
Hence $w=\sigma(pqp)^{-1}$ satisfies
$$
             p=w q w^{-1},\qquad
             \sigma=w p q p=w^2 q w^{-1} q w q w^{-1}.
$$
Conversely any such $w$ gives the numerical solution $a=qp$.
These correspondences are inverse on the fixed names. If $p$
commutes with $\sigma$, the numerical relation reduces to
$p q p=q p q$ by canceling the last $p$ in $(pqp)p=q(pqp)$.

Use the free group on $q,w$ as mother. In its transitive action
the group in (2) is the point stabilizer modulo the normal closure
of the based first returns of $q,\sigma,q\sigma$. In particular
this specialization counts exactly the passing $w$ on the fixed
pair, with the same bound $576k\,S_{24k}$.

Here are details of the return calculation. Adjoin $\sigma$ with
its defining relation and take the Schreier generators from arrows.
Read labels in traversal order and label a reverse traversal by
the inverse. Choose a spanning tree on the $q,\sigma$ arrows.
Killing the three sets of returns makes all $q,\sigma$ arrows
bare after setting the tree labels to one. To see this, use the
graph on the three sets of cycles with one edge for each arrow,
joining its two containing cycles. The $q\sigma$ cycles each
traverse alternately a $\sigma$ and a $q$ arrow. They use every
arrow once in total. The graph is connected since at each name
the incoming $q$ and outgoing $\sigma$ arrows lie in a common
alternating cycle, and the pair is transitive. Removing edges
corresponding to the spanning tree preserves connectivity.
Otherwise the cut between parts would give a nonempty even
subgraph of that tree, by summing the closed traversals on one
side modulo two. There are $k+2$ cycle vertices and $k+1$
remaining edges. Successively eliminating a leaf kills every
remaining label.

Write $h_j$ for the label on the $w^{-1}$ traversal from $j$.
Then $p$ reads $X_j=h_jh_{p j}^{-1}$, so $\sigma=w p q p$
imposes $h_{\sigma j}=U_j$ with $U_j=X_jX_{A j}$. Eliminating
$h$ gives precisely $X_{\sigma j}=U_j U_{Kj}^{-1}$, the rows in
(2). This also proves equivalence at the level of groups.

There is a direct comparison with the
[one-tetrahedron returns](the-overlap-presentation-for-the-one-tetrahedron-return-pair.md).
In the free basis $w,u=wq$ the words are
$$
            q=w^{-1}u,\qquad \sigma=(wu)w^{-2}u^3(wu)^{-1}
              =w(uqu^{-1}qu)w^{-1}.
$$
The first two systems are exactly the one-tetrahedron pair up to
individual basing, with its $a=q$ and $t=u$. In the square/cube
coordinates $X=w$, $B=u$ they use
[$B^{-1}X$ and $X^2B^{-3}$](common-power-cycles-at-a-sparse-square-cube-defect.md)
up to inversion and conjugation. The third system
$q\sigma$ uses the displayed conjugation. Dropping it would change
the stabilizer test.

## One plane pair and a fourth power

Specialize the free-mother case by taking $q=Y=Q$ an
involution, $Z=\sigma^{-1}Q$. The conditions on the input are
$$
  \langle\sigma,Q\rangle\text{ transitive},\qquad
                c(\sigma)+c(Q)+c(\sigma Q)=k+2 .
$$
Indeed the fourth permutation in (1) is the identity and
$c(\sigma^{-1} Q)=c(\sigma Q)$. Set $P=Qa$, $A=QP=a$,
$K=\sigma^{-1}P\sigma$. The permutation test becomes
$$
                       P^2=1,\qquad K=QA^4=P A^3 .                    \tag{3}
$$
In fact $K=a^{-2}Qa^2$ forces $P$ to be an involution. Then
$QAQ=A^{-1}$ gives (3) and the argument reverses.
With $U_j=X_j X_{A j}$ the group rows in (2) read
$$
                       X_{\sigma j}=U_j U_{Kj}^{-1}.
$$
Consequently $X_{P i}=X_i^{-1}$, and $X_i=1$ if $Pi=i$.
Use $K=P A^3$ and $A K=P A^2$ to get the equivalent presentation
$$
 X_{P i}=X_i^{-1},\qquad X_i=1\ (Pi=i),\qquad
 X_{\sigma j}=X_j X_{Aj} X_{A^2j} X_{A^3j}.                        \tag{4}
$$
After retaining one signed letter per nonfixed $P$ pair, keep one
last row per nonfixed $K$ pair. Indeed the two right sides in the
$U$ formulation are inverse, and the fixed rows are identities
after pinning. This is square.

In the [full cubic clock](one-perfect-matching-on-the-full-cubic-clock.md)
the unknown matching is coupled to a prescribed full cycle by the
twisted square. Here $\sigma$ can have arbitrary period data and the
clock $A$ lives on the components of two involutions. On an alternating
circuit there are two $A$ cycles of length $m$ exchanged by $P$.
On a path there is one $A$ cycle of length $m$, the number of names
in the path. These statements follow by stepping two links at a
time and reflecting at a fixed end. On a circuit indexed by $j$
in one $A$ cycle, $K$ pairs $j$ to $P A^3j$, with a shift of three
from the old partner. If every period divides four, (3) determines
$P=\sigma Q\sigma^{-1}$ immediately. The necessity of an unbounded
log count above concerns the full equation (2). We have no such necessity
for specialization (3).

## A determinant test on the periods three and five

Suppose each period is three or five. Put $\tau=\sigma$ on
three-period packets and $\tau=\sigma Q$ on five-period packets.
This defines a permutation since $Q$ preserves every packet.
On the first packets $K=P$, and on the second $K=QPQ$. Thus
$\tau P=P\tau$. Write
$$
                 d_j=X_j X_{Aj}\cdots X_{A^{m-1}j}.
$$
Equation (4) reads $X_{\tau j}=d_j X_j$ for $m=3$ and
$X_{\tau j}=d_j^{-1}X_j$ for $m=5$. For the latter use
$A^q Q=P A^{-1-q}$ at $Qj$ in (4).

Choose one representative of each nonfixed $P$ pair and extend
its coordinate by a minus sign on its mate and zero on fixed
names. Let $S$ be the signed permutation sending this vector $x$
to the coordinates $x_{\tau j}$ on representatives. Call its
cycles positive or negative by the product of their signs.
Write $h,f$ for their respective counts.

Let $b$ count alternating circuits, excluding paths. Form a matrix
$L$ with $b$ columns. A column is the signed incidence vector of
one $A$ cycle of its circuit on the chosen representatives of the
$P$ pairs. Thus $L^tL$ is diagonal with entries $m$. Let $B$ be
the $h$ by $b$ matrix obtained by multiplying $L$ on the left by
the rows of signed fixed vectors of the positive cycles, one row
per cycle with entries $\pm1$ there and zero elsewhere.

**Claim.** If the determinant $\Delta$ of the reduced abelian
presentation is nonzero, then $B$ has row rank $h\le b$, and
$$
           |\Delta|\ \ge\ 2^f\det(BB^t)(3/2)^{b-h}.                 \tag{5}
$$
In particular a pass requires $f=0$, $h=b$ and $B$ unimodular.
When $h=b$ the bound is exact. For only three-period circuits,
the factor $3/2$ in (5) improves to $5/2$. If the full group is trivial,
so is the quotient obtained by identifying the signed letters
around $\tau$ and imposing one cycle word $d_j$ per circuit.
On a path the word is already trivial by reversal about the fixed
$P$ site. On a circuit the other choices of $d_j$ are cyclic
shifts or inverses up to cyclic shift.

**Proof.** Put $E=\operatorname{diag}(+1\text{ for }3,-1\text{
 for }5)$ on the circuits. A path contributes zero to the linear
form from $d_j$, since the signed coordinates cancel. On a circuit
either $A$ cycle gives the negative of the other. Thus
$$
                |\Delta|=|\det(R+L E L^t)|,\qquad R=I-S .
$$
Let $W$ have orthonormal columns given by the normalized signed
fixed vectors. Nonzero determinant forces $D=W^tL$ to have row
rank $h$, since a fixed vector orthogonal to $L$ is in the kernel.
Let $R^+$ be zero on the fixed space and the inverse of $R$
on its orthogonal complement. On that complement
$R+R^t=R^t R$ implies $R^++(R^+)^t=I$.

Take the determinant of
$$
             \begin{pmatrix}R&L\\-L^t&E\end{pmatrix}.
$$
Eliminating $E$ gives absolute value $|\Delta|$. Eliminating
instead the invertible part of $R$ gives that part's absolute
determinant times the absolute determinant of
$$
                \begin{pmatrix}0&D\\-D^t&E+L^tR^+L\end{pmatrix}.
$$
In orthonormal coordinates splitting $\ker D$ off the last
$b$ positions, expansion along the first $h$ rows and columns
gives a factor $\det(DD^t)$ and the determinant of the compression
of $E+L^tR^+L$ to $\ker D$. There $L$ maps into the orthogonal
complement of the fixed space, so the symmetric part is the
compression of $E+L^tL/2$.
Its diagonal before compression is $5/2$ for three-period circuits
and $3/2$ for five-period circuits. Every singular value of the
compressed operator is at least the smaller bound by Cauchy-Schwarz.

A signed cycle of length $\ell$ has characteristic polynomial
$z^\ell\mp1$. Hence the invertible part of $R$ contributes
$2^f$ times the product of positive cycle lengths. Those lengths
cancel the normalization in $\det(DD^t)$, proving (5).
All empty determinants are one.

## A passing packet with no fixed names

Use $L_i,R_i$ modulo three with $P L_i=R_i$ and $Q R_i=L_{i+1}$.
Let $\sigma$ have cycles $(L_0,R_1,L_2)$ and $(R_0,L_1,R_2)$.
Then $A=QP$ has period three, $\sigma$ commutes with $P$, and
$\langle \sigma,Q\rangle$ is transitive. The cycle counts in the
plane-pair test are $2,3,3$.

Writing $x_i=X_{L_i}$, equation (4) gives
$$
 x_1^{-1}=x_0x_1x_2x_0,\qquad x_2^{-1}=x_1x_2x_0x_1,\qquad
 x_0=x_2x_0x_1x_2 .
$$
Set $d=x_0x_1x_2$. The first relation implies $x_0x_1=d^{-1}$
and $x_2=d^2$. The second gives $x_1=d^{-3}$, hence $x_0=d^2$.
The third gives $d^2=d^3$. Thus the full group vanishes.

[Port traces, presentation and determinant checks](verify_quartic_clock.py)
