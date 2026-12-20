# A signed permutation from the Klein power returns

In the [two-square power comparison](two-squares-and-the-fourth-and-seventh-powers-in-the-klein-mother.md)
the number of paired $R$ cycles can be strictly smaller than the number
of pairs of $Y$ cycles, even for the full group test. The extra columns
then repeat a basis modulo two. Over the integers there is a more
precise restriction, obtained from a signed permutation on the column
indices.

## Hypotheses and group test

Take permutations $R,D,V$ on an even number $m$ of sites with $D,V$
fixed-point-free involutions, $R V=V R$, $Y=D V$ and $Y^r=1$,
where $r=2s-1$ is positive and odd. In the two-square application
$r=7$, $s=4$, $R=P D$, $X=Y^2$, and $P,D$ are prefixes of a
common full cycle. The calculation below only uses the stated
permutation identities. Permutations act rightmost first.

Consider labels in an arbitrary group satisfying
$$
 v_{Vi}=v_i^{-1},\qquad
 w_i=v_i v_{R i}^{-1},\qquad
 w_{Y i}=v_i^{-1} w_i v_i,\qquad
 \left(\prod_{b=0}^{l-1}v_{Y^b i}\right)^{r/l}=w_i^s,             \tag{1}
$$
with $l$ the length of the $Y$ cycle of $i$ and products ordered by
increasing $b$. A pass requires that these equations force triviality
in every group. These are the labels of $V^2=1$, $W=R^{-1} V R V$,
$Y W=W Y$ and $Y^r=W^s$, with $R,D$ bare and $W$ numerically
the identity.

Let $p$ count the pairs of $R$ cycles exchanged by $V$ and $a$ the
individual $R$ cycles preserved by $V$. On each preserved cycle $V$
is the half-turn. The $Y$ cycles occur in $q$ pairs exchanged by
$V$, since $V$ inverts $Y$ and on a single odd cycle a reversal
has a fixed site. Write $l_j$ for their lengths, one per pair, and
$L=\operatorname{diag}(r/l_j)$.

Use one coordinate per $V$ pair of sites, extending by negation
to the mate. Let $\mathcal R v$ have entries $v_{Ri}$ in this
convention. From each exchanged pair of $R$ cycles select one cycle.
Form the matrix $F$ with a column for each selection, taking value
$+1$ on the selected cycle, $-1$ on its mate and zero elsewhere,
in the retained coordinates. Do the same for $Y$ to obtain $E$.
Put
$$
 N=F^{\mathsf T} E,\qquad D_0=I-\mathcal R,\qquad
 \mathcal A=\begin{pmatrix}D_0&-E\\L E^{\mathsf T}&-sI\end{pmatrix}.
$$
The columns of $F$ span $\ker D_0=\ker D_0^{\mathsf T}$ over the
rationals, and $E^{\mathsf T} E=r L^{-1}$. The matrix $\mathcal A$
presents the abelianization of (1), with first variables $v$ and last
variables $b$ the $q$ values of $w$ on the selected $Y$ cycles.
Indeed in additive notation $w$ changes sign at $V$ mates and is
constant on $Y$ cycles. Put $\delta=|\det\mathcal A|$, the order
of this abelianization, zero when infinite.

## The inverse block and determinant

If $N$ has row rank less than $p$, then $\delta=0$ since a nonzero
combination of the columns of $F$ solves the homogeneous system
with $b=0$. Otherwise $\mathcal A$ is invertible. Define
$$
        O=I+(\mathcal A^{-1})_{bb}.
$$
Then
$$
 O^{\mathsf T}L^{-1}O=L^{-1},\qquad
 \ker(I-O)=L\,\mathrm{im}\,N^{\mathsf T},\qquad
 \delta\,\det{}'(I-O)=2^a\det(N L N^{\mathsf T}),                 \tag{2}
$$
where $\det{}'$ is the product of nonzero eigenvalues with
multiplicity, an empty product being one. In particular
$\delta\ge 2^{a-(q-p)}\det(N L N^{\mathsf T})$.

To prove this take any rational basis matrix $U$ for $\ker N$.
Solve $D_0 T=E U$, possible by $F^{\mathsf T} E U=0$. Define
$$
 Q=U^{\mathsf T}(s L^{-1}U-E^{\mathsf T}T).
$$
The choice of $T$ has no effect. Since
$D_0+D_0^{\mathsf T}=D_0^{\mathsf T} D_0$,
$$
 Q+Q^{\mathsf T}
 =2s U^{\mathsf T}L^{-1}U-T^{\mathsf T}D_0^{\mathsf T}D_0 T
 =U^{\mathsf T}L^{-1}U.
$$
Thus $Q$ is invertible. In $\mathcal A(v,b)^{\mathsf T}=(0,z)^{\mathsf T}$
the first row block forces $b=U c$ and $v=T c+F h$. Multiplying
the second block by $U^{\mathsf T}L^{-1}$ gives
$-Q c=U^{\mathsf T} L^{-1}z$. For $z=0$ this leaves $N^{\mathsf T}h=0$
and hence $h=0$, proving invertibility. For general $z$ the response is
$$
 b=(O-I)z,\qquad O=I-U Q^{-1} U^{\mathsf T}L^{-1}.
$$
The formula for $Q+Q^{\mathsf T}$ now gives the first identity
in (2) by expansion. The fixed space is the kernel of
$U^{\mathsf T} L^{-1}$ as asserted.

Replace $-sI$ in $\mathcal A$ by $(\mu-s)I$. Its new determinant
is $\det\mathcal A\det(I-\mu(I-O))$ by eliminating $\mathcal A$.
The leading coefficient has absolute value $\delta\det{}'(I-O)$
at degree $q-p$, since $O$ is similar to an orthogonal matrix.
Every nonzero factor in the product has modulus at most two.

For the same coefficient, split the first coordinates orthogonally
into the columns of $F G^{-1/2}$, $G=F^{\mathsf T}F$, and their
orthogonal complement. The determinant of $D_0$ on the complement
is $2^a\det G$. Indeed an ordinary cyclic shift of length $d$
contributes $d$ after removing its fixed line, and a shift with
a negative wrap on each preserved cycle contributes two. Eliminate
that invertible block. The remaining matrix is
$$
 \begin{pmatrix}
   0 & -G^{-1/2}N\\
   L N^{\mathsf T}G^{-1/2} & \mu I+\text{constant}
 \end{pmatrix}.
$$
Its determinant has leading coefficient $\det(N L N^{\mathsf T})/\det G$
at degree $q-p$ by taking the Schur complement for large $\mu$.
Multiplication gives (2). These calculations include $p=0$ and $q=p$.

## Consequences at $\delta=1$

Now $O$ is integral. Any integral isometry of a positive diagonal
form is a signed permutation preserving the diagonal weights.
Indeed the shortest nonzero integral vectors are precisely the signed
coordinate vectors of minimum weight. Remove their span and repeat
on the orthogonal complement. Thus $O$ preserves the lengths $l_j$.
Call a cycle positive or negative according to the product of its
signs.

* There are $p$ positive cycles. On each, the columns of $N$ are
  copies of one nonzero column up to sign, and all have length
  $l_j=r$ in the $Y$ action. Taking one per cycle gives a
  unimodular basis of $\mathbb Z^p$.
* There are $a$ negative cycles. Their indices are exactly the
  zero columns of $N$.
* Extend $N$ modulo two by one row for every preserved $R$ cycle.
  The extra entry counts, modulo two, the sites of the selected
  $Y$ cycle lying on that $R$ cycle. Then the columns are equal
  **exactly** within the cycles of $O$ after ignoring signs.
  Taking one per cycle gives a basis of $\mathbb F_2^{p+a}$.

For the first two statements, a positive cycle contributes one
fixed direction and a negative cycle none. By the fixed space in
(2) and the constant $L_j$ along each cycle, the zero and signed
copy descriptions follow. Representatives of the $p$ positive
cycles span $\mathbb Z^p$ since $N$ does. Indeed solve
$\mathcal A(v,b)^{\mathsf T}=(u,0)^{\mathsf T}$ integrally and
multiply the first block by $F^{\mathsf T}$ to get
$-N b=F^{\mathsf T}u$, whose right side is arbitrary by disjoint
supports. If the positive cycles have sizes $n_i$ and weights
$L_i$, and there are $z$ negative cycles, then
$$
 \det{}'(I-O)=2^z\prod_i n_i,\qquad
 \det(N L N^{\mathsf T})=\prod_i n_i L_i.
$$
By (2), $2^z=2^a\prod_i L_i$. Every $L_i$ is odd, so all are
one and $z=a$. Conversely for full row rank $N$, if $O$ is
integral, the positive representatives are unimodular, the
positive weights are one and $z=a$, the same calculation gives
$\delta=1$.

For the last statement, modulo two the signed permutation
$\mathcal R$ has $p+a$ cycles. The extended matrix $\bar N$
sums the rows of $E$ on each such cycle. As above, surjectivity
of $\mathcal A$ forces $\bar N$ to have full row rank. Solving
with right side $(0,z)$ gives $\bar N(O-I)z=0$ for every $z$.
Therefore the columns are constant along the $p+a$ cycles of $O$
and representatives are independent.

In particular, although each selected $Y$ cycle is odd, a column of
$N$ can vanish. It must then meet the preserved $R$ cycles in an odd
total number of sites. If $a=0$, there are no zero columns. At
length one a zero column occurs already for $R=D=V=(0\,1)$.
The power condition there reads $v_0^r=v_0^{2s}$ and kills $v_0$.

## Pruning repeated columns

At fixed $R,D$ and $\delta=1$, choose just one $Y$ cycle pair per
positive cycle of $O$. Mark their union by a bitmap. It has exactly
$2rp$ sites and is closed under $V$ and $D$. Each exchanged pair of
$R$ cycles meets it on both sides, by nonsingularity of the selected
columns of $N$. Restrict $R$ by first return to the marked sites.
It still commutes with the restricted $V$, and the signed incidence
is now square unimodular. Recovering $V$ on these sites suffices.
One arrow per exchanged pair extends to the whole pair by $RV=VR$,
and each preserved $R$ cycle uses its unique half-turn. This is a
recovery statement. No preservation of the nonabelian group by
deletion is required.

In particular there are at most $C^m p!$ choices for the original
$V$ at fixed $p$ and an absolute $C$. Mark preserved cycles and
choose one side of each remaining pair by a constant number of
bits per cycle. Supply the bijection of the two sides and the shift
of one marked site in each paired cycle. The product of the possible
shift counts is at most $2^{rp}$ since their lengths on one side
sum to at most $rp$. All other marks cost $O(m)$ bits.

## Two full passes with $p<q$ at the seventh power

In both examples take $P=R D$ and $X=Y^2$. We give a full order
$C$ with $P,D$ prefixes, so these are instances of the two-square
comparison. The calculations of (1) work in arbitrary groups.

1. On $\mathbb Z/14$ let $R=C$ add one, $V$ add seven, and $D$
   exchange $2i$ and $2i+1$. The cycles of $P$ consist of the
   even sites in order and odd singletons. The two $Y$ cycles step
   by six on even sites and eight on odd sites. Here $p=0$, $a=q=1$.
   For even $i$, $Yi=V(i-1)$, so the conjugation equation gives
   $v_{i-1}^{-1}v_i=v_{i+1}^{-1}v_i$. All odd values equal $b$,
   all even ones $b^{-1}$. On the odd cycle $b^7=b^8$ kills $b$.

2. On two copies $+j,-j$ of $\mathbb Z/14$ let $R$ increment $j$
   and $V$ exchange copies. For $b=0,7$ give $Y$ the cycle
   $((-1)^t(b+t))_{0\le t\le6}$, where the sign names the copy,
   and its reversed $V$ image. Set $D=Y V$. Encode $+j$ by $j$
   and $-j$ by $14+j$. Then $C$ lists
   $$
          0,\ 21,\ldots,27,\ 8,\ldots,13,\ 1,\ldots,7,\ 14,\ldots,20 .
   $$
   Here $D$ pairs $0$ with $20$, $27$ with $7$, and the remaining
   sites in consecutive pairs inside the displayed ranges.
   The nonsingleton $P$ cycles are
   $(0\,21\,23\,25\,27\,8\,10\,12)$ and
   $(1\,3\,5\,7\,14\,16\,18\,20)$. This verifies the prefixes.
   Now $p=1$, $a=0$, $q=2$.

   Write $x_j=v_{+j}$. At the first six steps of each displayed
   $Y$ cycle, with $j=b+t$ and $\epsilon=(-1)^t$, conjugation
   gives
   $$
       x_{j+1}^{-\epsilon} x_{j+2}^\epsilon
          =x_{j+1}^{-\epsilon} x_j^\epsilon .
   $$
   These identifications make all even $x_j$ equal to $u$ and
   all odd ones equal to $v$. At the closing step for $b=0$ the
   same equation of (1) now gives $u v^{-1}=v^{-1}u$. The two
   power equations become $u^4 v^{-3}=(u v^{-1})^4$ and
   $v^4 u^{-3}=(v u^{-1})^4$, killing both.

[Checks of the inverse block, determinant, column classes and examples](verify_signed_klein_response.py)
