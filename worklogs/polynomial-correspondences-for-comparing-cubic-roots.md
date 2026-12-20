# Polynomial correspondences for comparing cubic roots

Fix permutations $Y,Z$ of $n$ sites, with rightmost composition.
Let $\mathcal F$ be a nonempty family of roots $D^2=YDZ$.
The [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
requires the group $\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle$
to be trivial for a pass. On a pass $I+P_D-P_Z$ is unimodular, where
$(P_D x)_i=x_{Di}$.

The [scalar mixed determinant](group-increments-separating-two-roots-of-the-universal-square.md)
divides differences of labels. Here a polynomial relation gives
**two** coefficients of differences, including at a branch or
a repeated label. This permits the rank argument for
[affine maps](vector-differences-and-nilpotent-quotients-of-the-universal-square.md)
to use different algebraic correspondences at each input.

## A conditional count

Use one field throughout. For each reference $Q\in\mathcal F$ choose
scalar labels $s_j$, allowing repetitions. At each site $i$ choose
polynomials $F_i,G_i$ in two variables of total degrees at most
$d_i\ge1$ such that
$$
\begin{array}{ll}
 F_i(s_j,s_{Qj})=0 & (j\in\{Di:D\in\mathcal F\}),\\
 G_i(s_j,s_{Yj})=0 & (j\in\{DZi:D\in\mathcal F\}).
\end{array}                                                   \tag{1}
$$
All choices, including the degrees, may depend on $Q$. Evaluate
the partial derivatives $(R_i,S_i)=\nabla F_i$ at $(s_{Qi},s_{Q^2 i})$
and $(T_i,U_i)=\nabla G_i$ at $(s_{QZi},s_{YQZi})$.
Require the following $n$ rows to form a nonsingular matrix,
adding entries on repeated columns.
$$
                   S_iU_i x_{Qi}-R_iU_i x_i+S_iT_i x_{Zi}.      \tag{2}
$$
For a passing $Q$ this holds, for example, if each gradient
is proportional to $(-1,1)$ with nonzero factor. In characteristic
two this example needs only binary rank.

Put $L=\max_Q\sum_i\log_2 d_i$ and let $m_{Q,c}$ be the sizes of
the classes of the triple
$$
                         c_Q(j)=(s_j,s_{Qj},s_{Yj}).
$$
Then
$$
          |\mathcal F|\le 12^n\,2^{16L}
                           \max_Q\prod_c m_{Q,c}!.               \tag{3}
$$
Thus linear total log degree and bounded triple multiplicities
suffice. More generally the last factor can be replaced by the
maximum over $Q$ of the number of $D$ such that
$c_Q D=c_Q Q$. These alternatives might be much fewer than all
class permutations. If the labels are injective that number is one.

For example, for each $i$ one can take $F_i$ to be the product
of $y-x-a$ over the **distinct** increments $s_{Qj}-s_j$ in its
set in (1), and use $s_{Yj}-s_j$ in the same way for $G_i$.
Exactly one factor vanishes at the reference point in each product,
so the example after (2) applies. This charges the logarithm of
the number of different increments locally possible in each row.
It requires no common names for the increments of different roots.

## Comparing two roots

For a polynomial $F$ and two points $(x,y),(x_0,y_0)$ use the
polynomial differences
$$
 R=\frac{F(x,y)-F(x_0,y)}{x-x_0},\qquad
 S=\frac{F(x_0,y)-F(x_0,y_0)}{y-y_0}.
$$
Perform the exact polynomial divisions before evaluating. The
result agrees with the partial derivatives at equal points.
For row $i$ take these differences of $F_i$ between its $Di$
point and its $Qi$ point in (1). Use $T_i,U_i$ analogously for
$G_i$ at $DZi,QZi$. Let $M_{Q,D}$ be (2) with these coefficients
and $x_{Di}$ in place of $x_{Qi}$.

Write $w_i=s_{Di}-s_{Qi}$ and $t_i=s_{QDi}-s_{Q^2i}$.
The two identities from (1) are
$$
       R_i w_i+S_i t_i=0,\qquad T_i w_{Zi}+U_i(w_{Di}+t_i)=0.
$$
Indeed $w_{Di}+t_i=s_{D^2i}-s_{Q^2i}=s_{YDZi}-s_{YQZi}$.
Multiplying the second by $S_i$ and subtracting $U_i$ times
the first gives $M_{Q,D}w=0$.

Let $B_{Q,D}=\det M_{Q,D}$. A nonzero entry forces $w=0$.
It also forces $t=0$, since $t_i\ne0$ would give $S_i=U_i=0$
and a zero row. Hence $c_Q D=c_Q Q$, by the formula for
$w_{Di}+t_i$ and surjectivity of $Z$. This is where one scalar
comparison obtains the two extra labels even if $s$ has collisions.

The diagonal is nonzero by (2). The supports of any row basis
of $B$ cover its columns. Therefore $|\mathcal F|$ is at most
$\operatorname{rank} B$ times the largest allowed row support.
The latter is bounded by the factorial product in (3), since
$DQ^{-1}$ must preserve each class of $c_Q$.

## Separating the determinant

For each row choose one of its three terms. With these choices
$\sigma$ fixed the determinant of the selected coordinate rows
(with coefficients removed) depends only on $\sigma,D$. It can
vanish. By multilinearity it remains to separate the product of
the coefficients for this choice.

Each coefficient is a polynomial in $c_Q(Di)$ and $c_Q(DZi)$
of degree at most $d_i-1$ in each argument separately. This
follows from the two polynomial divisions, since a term uses
one coefficient from $F_i$ and one from $G_i$. Expand the product
as a polynomial of formal triples $v_j$ with $v_j=c_Q(Dj)$.
The coefficients of the expansion depend just on $Q,\sigma$.
Every exponent array $\alpha$ in it satisfies
$$
 |\alpha_j|_1\le d_j+d_{Z^{-1}j}-2,\qquad
 \sum_j\log_2(1+|\alpha_j|_1)\le 2L,                            \tag{4}
$$
using $a+b-1\le ab$ for $a,b\ge1$.

For such an array the remaining mixed monomial is
$$
 \prod_j c_Q(Dj)^{\alpha_j}
    =\sum_\beta {\bf1}_{\beta_{Dj}=\alpha_j\ \forall j}
                           \prod_k c_Q(k)^{\beta_k}.
$$
Here a triple raised to a triple of exponents denotes the product
of the three scalar powers. The arrays $\beta$ also obey the
log bound in (4). For fixed $\sigma,\alpha,\beta$ this contributes
a rank at most one matrix, with the expansion coefficient on the
$Q$ side and the coordinate determinant on the $D$ side.

The number of arrays obeying the log bound is at most $2^{n+8L}$.
Indeed assign each nonnegative triple $a$ weight
$1/(2(1+|a|_1)^4)$. There are $\binom{t+2}2\le(t+1)^2$ triples
of sum $t$, so the total weight is at most one by
$\sum_{i\ge1} i^{-2}\le2$. Each eligible array has product weight
at least $2^{-n-8L}$. There are $3^n$ choices of $\sigma$, giving
the claimed rank bound $3^n(2^{n+8L})^2$.

## What a random finite palette recovers

Assume every native matrix is nonsingular over $\mathbb F_q$.
Use labels in that field and set
$$
                   F_i(x,y)=G_i(x,y)=x^q-x-y^q+y.
$$
These polynomials vanish at every field point and have gradient
$(-1,1)$. Here the preceding support condition is exact. When the
triple labels agree, both pairs of points at every row coincide
and $M_{Q,D}=I+P_D-P_Z$. In fact
$$
       B_{Q,D}=\det(I+P_D-P_Z)\,
               {\bf1}_{s D=s Q,\ sYD=sYQ}.                    \tag{5}
$$
The displayed equalities imply $sQD=sD^2=sQ^2$, hence triple
agreement. With a common $s$, after column scaling the matrix
is the equality matrix of the signatures $(sD,sYD)$. Its rank
is exactly the number of these signatures, at most $q^{2n}$.
With $Q$-dependent $s$, the three arrays $s,sQ,sYQ$ specify
a row up to the same column scaling, giving rank at most $q^{3n}$.

For fixed $Q,D$ let $\mu=DQ^{-1}$ and let $o$ count the orbits
of $\langle\mu,Q\mu Q^{-1}\rangle$. The identity
$Y\mu Y^{-1}=\mu(Q\mu Q^{-1})$ follows from the two squares.
Consequently (5) asks precisely that $s$ be constant on those
orbits. For independent uniform site labels the probability is
$q^{o-n}$. In particular if $Q,D$ differ at $h$ sites it is at
most $q^{-h/2}$, since a nontrivial cycle of $\mu$ of size $r$
costs $r-1\ge r/2$ in $n-o$.

This gives a finite palette test on a separated subfamily. For
each reference one may choose its own colouring with row support
at most $1+\sum_{D\ne Q} q^{o(Q,D)-n}$ by averaging. If every
sum is below one the matrix can be made diagonal. But even for
a transitive comparison the summand is at least $q^{1-n}$. Thus
this union bound alone only separates a family already of at
most exponential size. A linear number of different images per
pair does not by itself control the remaining ambiguity by this
estimate.

In particular, if one uses just Hamming distance and ignores the
permutation equations, there are sets of permutations with
pairwise distance at least $\lceil n/2\rceil$ of size
$\exp(\frac12 n\log n-O(n))$. Greedily retain one permutation
and discard its ball of smaller radius. Each ball has size at
most $\sum_{0\le j<\lceil n/2\rceil}\binom nj j!\le n^{n/2+1}$.
For any fixed $Y$ the row encoding by three finite arrays cannot
separate such a set by signatures, even with a different colouring
per reference. This example concerns the distance argument alone.
An unrestricted bound for the mother would require additional
structure, for example witnesses for (1)–(3) with linear total
cost.

[Checks of the mixed kernels, exponent expansion and palette counts](verify_cubic_polynomial_correspondences.py)
