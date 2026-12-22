# A positive permutation sum for the three generators of the mother

Use a fixed connected plane pair $A,B$ on $n\ge1$ named sites.
Write
$$
                   D=A^{-1}B,\qquad a=c(A),\ b=c(B),\ d=c(D).
$$
Thus $a+b+d=n+2$. For each permutation $C$ set
$E=A^{-1}C$, $F=B^{-1}C$. As in the
[alternating matrix test](third-permutation-alternating.md), a
plane triple here means that the other two pairs are also connected
plane and $c(A)+c(B)+c(C)=n+2$. Whenever $c(C)=d$, even without
pair planarity involving $C$, let $t(C)$ be the absolute
determinant of the corresponding triangle incidence matrix after
two pins in distinct banks. It can vanish.

Work in the lattice $H$ with split pairing from that test. Recall
that $L(P)$ is the graph of $P$, and $M$ has its three ordered
basis lists in
$$
 M_0=L(A)\cap L(B),\quad
 M_1=L(1)\cap L(B),\quad
 M_2=L(1)\cap L(A).
$$
Use cycle indicators in the first coordinates, omitting one per
list. Form the $(n-1)$-square matrix $W(C)$ by pairing the basis
of $M$ against $(e_i,Ce_i)$ for $1\le i<n$. Equivalently, before
omitting the last site column, its three rows of blocks act on a
site $i$ by
$$
 \begin{pmatrix}
       [i]_D-[A^{-1}Ci]_D\\
       [i]_B-[Ci]_B\\
       [i]_A-[Ci]_A
 \end{pmatrix}.
$$
Here each bracket is the unit vector of the indicated cycle, or
zero for the omitted cycle. Write $U$ for the first projection of
the $M$ basis to $\Lambda=\mathbb Z^n/\mathbb Z\mathbf1$, and put
$\epsilon=\operatorname{sign}\det U$.

Consider the polynomial in three formal variables
$$
  \mathcal P_{A,B}(x,y,z)=
   \epsilon\sum_{C\in S_n}\det W(C)\ x^{c(C)}y^{c(E)}z^{c(F)}.     \tag{1}
$$
It has the following properties.

1. Every summand has nonnegative coefficient.
2. Each contributing permutation has
   $c(C)\le d,c(E)\le b,c(F)\le a$. The only possible monomial of degree
   $n+2$ is $x^d y^b z^a$.
3. The coefficient of that monomial is exactly
   $$
                 \sum_{C\ {\rm plane\ triple}} t(C)^2.            \tag{2}
   $$

Thus every third permutation giving a trivial pinned triangle
group contributes one to (2). The coefficient also counts other
full-rank triples with a positive weight. A uniform exponential
bound on (2) would suffice for the sphere upper bound by the
[rotated three-generator comparison](a-three-cycle-on-the-generators-of-the-free-mother.md).
This implication does not require an equivalence between
unimodularity and the group test.

## Positivity for arbitrary third permutations

Represent the two projections of $H$ by real mean-zero vectors.
In the basis of $\Lambda$ given by the first $n-1$ site vectors,
the metric is $J=I-\mathbf1\mathbf1^t/n$ with determinant $1/n$.
Let $U'$ be the second projection of the $M$ basis and put
$R=U'U^{-1}$. This is an isometry for $J$ since $M$ is isotropic.
If $\bar C$ denotes the action of $C$ on this quotient then
$$
 W(C)=U^tJ-(U')^tJ\bar C
     =U^tJ(I-R^{-1}\bar C).
$$
Consequently
$$
     \epsilon\det W(C)=\frac{|\det U|}{n}\det(I-R^{-1}\bar C)
                           \ \ge\ 0.                            \tag{3}
$$
Indeed the real eigenvalues of the isometry $R^{-1}\bar C$ are
$\pm1$ and all others occur in complex conjugate pairs.

## The degree restriction

Nonzero determinant says $L(C)\cap M=0$ over the reals.
It gives transitivity of each of $A,C$ and $B,C$. Otherwise
a nonconstant common orbit indicator would give a nonzero
intersection with $M_2$ or $M_1$ respectively. It also gives
transitivity of $D,E$, since a nonconstant indicator $u$ fixed by
both gives $(u,Cu)=(u,Au)=(u,Bu)$ in $M_0$.

Each intersection $L(C)\cap L(P_i)$ projects injectively
along $M$ to the block $N_i$ by
[the decomposition (5)](third-permutation-alternating.md#two-projections-and-six-cycle-spaces).
Here $(P_0,P_1,P_2)=(1,A,B)$. Comparing dimensions gives
$$
                         c(C)\le d,\quad c(E)\le b,\quad c(F)\le a.
$$
If all three are equalities, transitivity gives both plane
equalities. Conversely a plane triple always has these counts.

## The square weight holds on an entire face

Suppose just $c(C)=d$. Use cycle lattices $T_P$ as in the
alternating matrix test. Then $t(C)$ is the absolute determinant
in $\Lambda$ of the combined bases of $T_A,T_B,T_C$.
In the site domain of $W(C)$ start a basis of $\Lambda$ with
the chosen basis of $T_C$, extending it integrally. The first
$d-1$ columns vanish on the $M_1,M_2$ rows. On $M_0$ they pair
$T_C$ against $(1-A)T_D$, the full annihilator of $T_A+T_B$ by
[the incidence duality (6)](third-permutation-alternating.md#passage-in-both-directions).
The bases of $T_A,T_B$ together span a primitive summand by the
spanning tree minor of their incidence graph. Thus the first
diagonal block has absolute determinant $t(C)$.

On the remaining rows and columns evaluate the bilinear form
$$
                       (u,v)\mapsto u^t(1-C)v
$$
on the lists $T_B,T_A$ against the chosen quotient basis of
$\Lambda/T_C$. The form is unimodular on this quotient. Indeed
cyclic differences identify it with the lattice of integer vectors
whose sum on each $C$ cycle is zero, precisely its dual.
The image of the combined lists of $T_B,T_A$ in the quotient
has absolute determinant $t(C)$. Thus the second diagonal block
also gives $t(C)$ in absolute value. The result is
$$
                   \epsilon\det W(C)=t(C)^2
                       \qquad\text{whenever }c(C)=d.             \tag{4}
$$
This includes the singular case. Restricting to the top monomial
gives (2).

## Total mass and the leading marginal

Let $\tau(P,Q)$ denote the number of spanning trees of the
incidence graph with the cycles of $P,Q$ as vertices and one
edge per site. Then
$$
 \begin{aligned}
 \mathcal P_{A,B}(1,1,1)&=(n-1)!\,|\det U|,\\
 [x^d]\mathcal P_{A,B}(x,1,1)&=\frac{(n-1)!}{d!}\tau(A,B),\\
 [y^b]\mathcal P_{A,B}(1,y,1)&=\frac{(n-1)!}{b!}\tau(A,D),\\
 [z^a]\mathcal P_{A,B}(1,1,z)&=\frac{(n-1)!}{a!}\tau(B,D).
 \end{aligned}                                                    \tag{5}
$$

For the total, expand (3) in traces on exterior powers and average
over $C$. On the real mean-zero site space every positive exterior
power has zero invariant space. In degree one this is immediate.
In higher degrees even in the full site space each basic wedge has
a sign-reversing transposition. Thus the average of the determinant
in (3) is one.

For the first leading marginal write $Z$ for the list of the chosen
$T_A,T_B$ indicators, projected to the mean-zero space. The squared
norm of their exterior product is $\tau(A,B)/n$. Indeed the columns
before projection, together with $\mathbf1$, are an integral change
of basis of the incidence columns with one vertex omitted and one
bank negated. By the tree minors and Cauchy–Binet their Gram
determinant is $\tau(A,B)$. Projecting away the ones column removes
a factor $n$.

For each $C$ of cycle count $d$, take the exterior product $w_C$
of its $d-1$ chosen cycle indicators projected to the same space.
It is defined up to sign and has squared norm
$\prod_{\gamma}|\gamma|/n$, where $\gamma$ runs through its cycles.
Indeed adjoining $\mathbf1$ restores all disjoint cycle indicators
up to a determinant of absolute value one. On the $(d-1)$st
exterior power we claim
$$
                    \sum_{C:c(C)=d} w_C w_C^t
                          =\frac{(n-1)!}{d!}I.                   \tag{6}
$$
The sum commutes with relabelling, so it is scalar. To verify this
directly, take a $d$-element subset of the sites and wedge the
$d-1$ differences from one of its sites to the others. The span
of this wedge is the entire subspace transforming by sign under
permutations of that subset. In the full exterior space a basic
wedge missing two of the $d$ sites is fixed by their transposition,
so it cannot occur in a sign vector. The remaining basic wedges
are transitive up to signs and the displayed wedge is nonzero.
Hence each such line is preserved, and the eigenvalues agree
by relabelling. These wedges span, including in degree zero.
For the trace of (6) use
$$
        \sum_{C:c(C)=d}\prod_{\gamma}|\gamma|
                     =\frac{n!}{d!}\binom{n-1}{d-1}.
$$
The left side marks one start in every cycle. Ordering these cycles
as well gives a linear permutation cut into $d$ nonempty intervals.

The squared determinant $t(C)^2$ is $n$ times the squared volume
of the mean-zero projected columns of $Z$ together with those of
$w_C$. Apply (6) to the exterior vector dual by volume to the
wedge of $Z$ and use (4). This proves the first marginal.
For the others replace the four arrows $1,A,B,C$ by their common
left translates by $A^{-1}$ or $B^{-1}$ and reorder the first
three. These operations preserve the absolute pairing determinant
since the translation permutes the second coordinates in $H$.
The new fixed pair has cycles of $A^{-1},D$ or $B^{-1},D^{-1}$,
respectively, giving (5).

[Finite checks of positivity, the degree box, the square weights
and the marginals](verify_positive_third_permutation.py)
