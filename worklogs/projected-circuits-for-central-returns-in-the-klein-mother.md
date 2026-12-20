# Projecting circuits at a central return in the Klein mother

Use either the [eleven-square](a-noncrossing-matching-from-one-moving-return-in-the-klein-mother.md)
or [thirteen-square](the-fifth-power-with-one-moving-return-in-the-klein-mother.md)
action of $(C_2\times C_2)*\mathbb Z$. For $a=4$ or $6$ on $m$
names write
$$
 S=T F\ \text{full},\qquad c(T)+c(F)=m+1,\qquad
 L=T M^{-1},\qquad Q=M F,\qquad L Q=S.
$$
Here $T,F$ are bare. The equation with labels is $L^2M^a=Q^3$.
Consider the numerical choices with
$$
                       M^a=1,\qquad L^2=Q^3=Z.                 \tag{1}
$$
In particular $Z$ commutes with $L,Q$, hence with $S$. It is a
power of $S$ of some order $d$ dividing $m$. Write $b=m/d$,
and put bars on the permutations induced on the $b$ orbits of $Z$
when defined. Then
$$
 \bar L^2=\bar Q^3=1,\qquad \bar L\bar Q=\bar S\ \text{full},\qquad
 \chi=b+1-c(L)-c(Q)\ge0.
$$
Indeed $c(L)=c(\bar L)$ and $c(Q)=c(\bar Q)$ as every cycle
contains the whole $Z$ orbit of each of its names. The bipartite
graph with vertex sets the cycles of $\bar L,\bar Q$ and one edge
per orbit of $Z$ is connected. Its circuit rank is $\chi$.

## Which permutations must mix the blocks

**If $M$ preserves the partition into $Z$ orbits, a pass requires
$\chi=0$.** This also applies if $F$ or $T$ preserves the partition.
The number of such passes for fixed $T,F$ is at most $C^m$ with
an absolute $C$.

Give the arrow of $M$ ending at $i$ an additive label $x_i$.
The rows of the equation, up to a common minus sign, are
$$
 x_i+x_{L i}+x_{Q i}+x_{Q^2 i}+x_{Z i}
                       -\sum_{h=1}^a x_{M^h i}=0 .              \tag{2}
$$
This follows by traversal, since the inverse $M$ in $L$ starts
at the output of $M^a$. Thus taking $x$ constant on $Z$ orbits
and requiring its sums zero on all cycles of $\bar L,\bar Q,\bar M$
is sufficient to give a solution. A pass requires the only such
rational assignment to be zero.

Let $p_1,p_2$ be the orbit counts of $(\bar L,\bar M)$ and
$(\bar Q,\bar M)$. The three lists of sums have at least $p_1+p_2$
independent dependencies. In each joint orbit subtract the total
on its $\bar M$ cycles from the total on cycles of the other
generator. These are independent by the disjoint supports on the
two lists other than $\bar M$. Thus
$$
            c(L)+c(Q)+c(\bar M)-b\ge p_1+p_2 .                  \tag{3}
$$

The two projected coefficient permutations have total cycle
count at least $\lceil(m+1)/d\rceil=b+1$ and at most $b+1$
by their full product. The two cycle inequalities on the joint
orbits, using $\bar T=\bar L\bar M$ and $\bar F=\bar M^{-1}\bar Q$,
therefore give
$$
         c(L)+c(Q)+2c(\bar M)-b+1\le 2(p_1+p_2).
$$
On subtracting (3) this implies $c(\bar M)+1\le p_1+p_2$.
The reverse inequality holds since the two sets of joint orbits
are connected by the $\bar M$ cycles, by transitivity of
$\bar L,\bar Q$. Equality now forces $\chi=0$.

Consequently $\bar L$ is a prefix of $\bar S$ and determines
$\bar Q$. There are at most $4^b$ choices. To lift $L$ there
are at most $d^b$ shifts because $L$ commutes with $Z$.
This determines $M$ from $T$. Even allowing all powers of $S$
for $Z$ gives the exponential estimate.

## A projected determinant without assuming descent of $M$

Use pullbacks $\ell x=(x_{L i})_i$, $q x=(x_{Q i})_i$,
$z x=(x_{Z i})_i$ and put
$$
        A=I+\ell+q+q^2+z,\qquad E=A-U W U^{\mathsf T},
$$
where $U$ has one indicator column per $M$ cycle and $W$ has
diagonal entries $a/|C|$ for those cycles. Thus $E$ is (2).
Choose a spanning tree in the bipartite graph above. Use the
$\chi$ fundamental circuits with alternating signs on each, and
repeat their edge entries on every site of the corresponding
$Z$ orbit. Write $X$ for this $m$ by $\chi$ matrix.
Put $B=U^{\mathsf T} X$. Define $A^+$ to invert $A$ on the
orthogonal complement of the columns of $X$ and vanish on their
span. Finally let
$$
     \lambda=\prod_{C\ \mathrm{of}\ \bar L} 2/|C|,\qquad
     \eta=\prod_{C\ \mathrm{of}\ \bar Q} 3/|C|.
$$
Then
$$
 |\det E|=
  \frac{5b}{6}\lambda\eta\det W\,
 \left|\det\begin{pmatrix}
   0&B^{\mathsf T}\\
   B&W^{-1}-U^{\mathsf T} A^+ U
 \end{pmatrix}\right|.                                         \tag{4}
$$
The full label test requires $|\det E|=1$.
In particular the columns of $W B$ must be independent modulo
every prime. A dependence gives a solution $Xv$ of (2) over
that prime field, nonzero by the circuit entries on nontree edges.

### Proof

On the constant functions along $Z$ orbits, identify each
normalized orbit vector with the corresponding edge of the graph.
Here $A=N J N^{\mathsf T}$, where $N$ is the edge by vertex
incidence matrix (both entries positive) and $J$ has the vertex
weights from $\lambda,\eta$. Its kernel is the circuit space.
Let $\tau$ count spanning trees. The product of its nonzero
eigenvalues is
$$
          \tau \det J \sum_v J_{vv}^{-1}
              =\tau\lambda\eta\,5b/6.
$$
Indeed the maximal minors of $N$ using all but one vertex have
absolute value one for a tree and zero otherwise, by leaf removal
and dependence along circuits. Expand the principal minors of
$N J N^{\mathsf T}$ by Cauchy–Binet. Also
$\det(X^{\mathsf T}X)=d^\chi\tau$. Before repetition the nonzero
maximal minors of the fundamental circuit columns are exactly
those complementary to a tree, each of absolute value one.
A circuit supported outside the chosen rows gives dependence,
and for a complementary tree the new fundamental circuits form
another integral basis, using their distinct nontree coordinates.

On every nontrivial eigenspace of $z$ with eigenvalue $\omega$ use
$$
          (I-q)A=(I-q\ell)(I+\ell),\qquad
                      (I+\ell)(I-\ell)=I-z .
$$
The determinant of $I-q\ell$ there is $1-\omega^t$,
where $S^b=Z^t$ and $\gcd(t,d)=1$. To compute the determinants
of $I-\ell$ and $I-q$, each cycle
of length $h$ of the projected permutation gives a weighted
shift with return a power of $\omega$. For $h=2$ on $\bar L$
and $h=3$ on $\bar Q$ that return is $\omega$. At a fixed
point the return is $\omega^u$ with respectively $2u$ or $3u$
congruent to one modulo $d$. Thus at those fixed points one
must replace $1-\omega$ by $1-\omega^u$ in the determinant
expressions. In every case the product of the factors over
$\omega\ne1$ is $d$, as powering by a unit permutes the roots.
The product of the determinants of $A$ on these eigenspaces
is therefore $d^{b+1-c(L)-c(Q)}=d^\chi$.
In particular $X$ spans the entire kernel on both sides.

Take the determinant of
$$
                \begin{pmatrix}A&U\\U^{\mathsf T}&W^{-1}\end{pmatrix}
$$
first by eliminating $W^{-1}$, giving $\det E/\det W$.
Alternatively eliminate $A$ on the orthogonal complement of
its kernel and use the orthonormal columns of
$X(X^{\mathsf T}X)^{-1/2}$ in the remaining block. The factor
$d^\chi\tau$ cancels from the determinant on the complement
and the two basis normalizations. This proves (4).

### A symmetry on the remaining coordinates

On $\ker B^{\mathsf T}$ the form $U^{\mathsf T}A^+U$ is symmetric.
In fact put $y=U h$ for $B^{\mathsf T}h=0$, so $A x=y$ has a
solution. Then
$$
              U^{\mathsf T}(I-z)x=0.                            \tag{5}
$$
To see this, write $y=v+w$ with $v$ constant on $T$ cycles
and $w$ constant on $F$ cycles. This is possible since the two
spaces intersect in constants and their dimensions sum to $m+1$.
As $y$ is constant on $M$ cycles, $q y=F^* y$. Hence
$$
    (I-S^*)(I+\ell)x=(I-q)y=(I-F^*)v=(I-S^*)v.
$$
So $(I+\ell)x$ differs from $v$ by a constant. Applying
$I-\ell$ now gives $(I-z)x$ with entries $v_i-v_{M^{-1}i}$,
proving (5). Since $A^{\mathsf T}=z^{-1} A$, the same identity
with $x=A^+y$ gives $U^{\mathsf T} A^+ y=U^{\mathsf T}(A^+)^{\mathsf T}y$.
For $d=2$ the entire contribution from the $-1$ eigenspace
therefore vanishes on these coordinates.

### A smaller formula at the half-turn

When $d=2$ put $H_{ij}$ equal to the number of sites of the
$j$th $M$ cycle in the $i$th pair of $Z$. With $N,J$ as in
the proof of (4),
$$
                 |\det E|=2^\chi
                  |\det(N J N^{\mathsf T}-H W H^{\mathsf T}/2)|. \tag{6}
$$
Indeed the matrix in (4) is singular if $B$ does not have full
column rank. Otherwise its determinant depends on the lower
right block only through the form on $\ker B^{\mathsf T}$.
This follows by choosing a basis adapted to the kernel and
expanding on the first $\chi$ rows and columns. By (5) we
may thus discard the inverse on the $-1$ eigenspace, or
equivalently project all columns of $U$ to the $+1$ eigenspace
in the bordered determinant before elimination. They become
$H/\sqrt 2$ in normalized coordinates. The discarded space
contributes $2^\chi$, giving (6). In particular, if $Z$ even
just permutes the $M$ cycles as sets, $H W H^{\mathsf T}/2$
is integral. Two exchanged cycles have identical columns and
weights, and a preserved cycle has even entries. A pass again
requires $\chi=0$.

## A mixed example

The rank conditions allow genuine passes with $\chi>0$.
Take $a=4$ and $S$ adding one modulo 36. Write
$$
\begin{aligned}
 Q={}&(0,16,8,18,34,26)(1,5,15,19,23,33)\\
     &(2,12,4,20,30,22)(3,31,11,21,13,29)\\
     &(6,10,14,24,28,32)(7,35,9,25,17,27),\\
 F={}&(4,5)(6,7)(12,15)(16,17,18)(20,22,23)\\
     &(24,25,27)(29,30,31)(32,35).
\end{aligned}
$$
Set $L=S Q^{-1},M=Q F^{-1},T=S F^{-1}$. Then $L^2=Q^3=S^{18}$,
$M$ has eight four-cycles and two transpositions, and
$c(F)+c(T)=24+13$. Here $b=18$, $c(L)=9,c(Q)=6$, so $\chi=4$.
The $M$ image of a $Z$ pair need not be a pair.
The full group reduces to zero generators by successive substitutions.
With $x_i$ on the arrow of $M$ ending at $i$, the word at $i$
after one adjacent cancellation is
$$
 x_{M i} x_{M^2 i} x_{M^3 i}
          x_{L i}^{-1} x_{Q^3 i}^{-1}x_{Q^2 i}^{-1}x_{Q i}^{-1}.
$$
The [exact verifier](verify_klein_central_circuits.py) performs
the substitutions in free words and checks the two determinant
formulas. This example tests passage through a mixed block
assignment. It gives no count as the number of blocks grows.

## A nonabelian reduction to the orbit representatives

There is also a reduction of the **full** label equations for
(1). Keep $x_i$ on the $M$ arrow ending at $i$ and write $p_i,r_i$
for the labels of the $L^2,Q^3$ arrows starting at $i$.
Define $y_i$ to be the label of $M^a$ from $i$.
These are products in traversal order. Then
$$
  r_i=y_i p_i,\qquad p_{Ti}=p_i,\qquad r_{Fi}=r_i,\qquad
  x_{Zi}=p_{M^{-1}i}^{-1} x_i p_i=r_{M^{-1}i}^{-1} x_i r_i.       \tag{7}
$$
For the proof, commutation of each power with its own base gives
$$
 p_{L i}=x_i p_i x_{Zi}^{-1},\qquad
 r_{Q i}=x_{Q i}^{-1}r_i x_{Z Q i},\qquad
 y_{M i}=x_{M i}^{-1}y_i x_{M i}.
$$
Hence
$$
 p_{S i}=x_{Q i} y_{Q i}^{-1} r_{Q i} x_{Z Q i}^{-1}
              =y_{F i}^{-1} y_i p_i.
$$
The incidence graph of $T,F$ cycles with one edge per name
is a tree by connectedness and the cycle equality.
Factor $y_i=w_i v_i^{-1}$ with $w$ constant on $F$ cycles and
$v$ constant on $T$ cycles. Start from any value on one vertex
and solve along the tree. Then $p_{S i}=v_{S i}v_i^{-1}p_i$.
Since $S$ is full, $p_i=v_i h$ for one common right factor $h$,
so $r_i=w_i h$. Now the first two commutations give (7) using
$L=T M^{-1}$ and $Q^{-1}=F^{-1} M^{-1}$.

Consequently use only one $x$ per orbit of $Z$, one $p$ per
$T$ cycle and one $r$ per $F$ cycle. Require both recursions
for $x_{Zi}$ including closure. Impose the following products
at **one** start per indicated cycle.
$$
 \begin{array}{c|l}
 L & p_i=x_i^{-1}x_{L i}^{-1}\\
 Q & r_i=x_{Q i}x_{Q^2 i}x_{Z i}\\
 M & r_i p_i^{-1}=x_{M i}x_{M^2 i}\cdots x_{M^a i}.
 \end{array}
$$
These recover all original equations. Indeed the two recursions
give the first two commutations and imply the third for
$y_i=r_i p_i^{-1}$. The actual products satisfy those same
commutations identically. Thus equality propagates from each
chosen start around its cycle.
