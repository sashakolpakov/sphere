# Signed fourth and third powers in the mother

Here is a sector of the [three-slot test](three-occurrences-per-variable-in-the-free-mother.md)
with one arbitrary permutation, two noncrossing permutations and
one row type. Permutations act rightmost first. Group words below
read in traversal order.

On $m\ge1$ names let $L=(0,\ldots,m-1)$. Call $A$ a prefix if
$c(A)+c(A^{-1}L)=m+1$, where $c$ counts cycles including fixed
points. Equivalently its cycles are noncrossing in $L$ and read
in the order of $L$. Choose prefixes $A,B$, choose $fg=L$, and require
$$
                        f^4 g A^{-1}g^2=B.                       \tag{1}
$$
At this stage neither factor has a prescribed order. On one
variable $u_i$ per name impose
$$
 u_i u_{g i}= u_{f^{-1}j}u_{f^{-2}j}u_{f^{-3}j},
 \qquad j=B g^{-1}i.                                             \tag{2}
$$
Equivalently in the wreath product, replace $f,g$ by labelled lifts,
require their product to equal pure $L$, and require (1) to hold
with pure $A,B$. Take the label at $i$ on the $f$ arrow to be
$u_i^{-1}$, so the label on the $g$ arrow at $i$ is $u_{gi}$.
In the equivalent equation $f (LA^{-1})^{-1} f^{-3}(BL^{-1}) f=L$
the product of the labels is exactly
$u_i^{-1}u_{f^{-1}j}u_{f^{-2}j}u_{f^{-3}j}u_{gi}^{-1}$.

**Lower test.** Let $D_m$ count the numbered choices $(A,B,f)$
satisfying (1) for which (2) presents the trivial group. Then
$$
                     D_m\le 48(56m)\,S_{112m}.                   \tag{3}
$$
Thus an unbounded logarithmic rate per index in this test suffices.
For fixed $A,B$ even the two noncrossing matchings will be fixed
before choosing $f$. The count (3) also retains the choices of
$A,B$.

## From the equation to signed triples

Use $2m$ indices $t=(e,i)$, $e=0,1$. Write $J(h)$ for the
involution exchanging $(0,i)$ with $(1,hi)$. Set
$$
 \begin{aligned}
  q_0&=L A^{-1},& q_1&=B L^{-1},&
  q&=q_0\oplus q_1,\\
  p&=J(L),& M&=J(1),& \beta&=J(f),& \alpha&=M\beta q\beta .
 \end{aligned}
$$
Here $q_0$ is a prefix of $L$ and $q_1$ of $L^{-1}$ by cycle
counts. Both $\alpha$ and $\beta$ exchange the two halves. We have
$$
                 M\alpha\beta=\beta q,\qquad \beta\alpha=\alpha p .
                                                                    \tag{4}
$$
Indeed $\beta q\beta=(f^{-1}q_1 f)\oplus(fq_0 f^{-1})$, so
$\alpha^{-1}\beta\alpha=J(fq_0^{-1}f^{-3}q_1 f)$.
Equation (1) says $f^3 q_0 g^2=q_1 L$, equivalently
$q_0g=f^{-3}q_1 f$, giving (4).

Use $4m$ variables $a_t,b_t$ and the following $4m$ rows:
$$
        a_{p t}\,b_{\alpha t}\,a_t^{-1},\qquad
        a_{\beta t}\,b_{q t}\,b_t^{-1}.                          \tag{5}
$$
For each $p$ pair the two first rows are equivalent to one of
them together with $b_{\beta\alpha t}=b_{\alpha t}^{-1}$ by (4).
Thus set $b_{0,i}=u_i$, $b_{1,f i}=u_i^{-1}$. The second rows give
$$
      a_{1,f i}=u_i u_{q_0 i}^{-1},\qquad
      a_{0,i}=u_i^{-1}u_{f^{-1}q_1 f i}.
$$
The first row at $(0,i)$ now reads
$u_i^{-1}u_{f^{-1}j}=u_{g i}u_{f^{-3}j}^{-1}u_{f^{-2}j}^{-1}$
since $j=q_1 f i=B g^{-1}i$. This is (2). The substitutions are
reversible over every group.

## Fixed three-port turns

A positive letter crosses from its source to its target.
For $a_t$ name these ends $S(t),U(\alpha t)$ and for $b_t$
name them $V(\beta t),R(t)$. Use port 0 for the negative
occurrence, 1 for the positive occurrence in the first family
of (5) and 2 for the positive occurrence in the second.
The links joining consecutive letters, written as pairs of
ports, are exactly
$$
 \begin{array}{ll}
 S(t)_0\,S(pt)_1,&S(t)_2\,V(t)_0,\\
 U(t)_0\,R(t)_1,&R(t)_0\,R(qt)_2,\\
 U(t)_1\,V(t)_1,&U(t)_2\,V(Mt)_2 .
 \end{array}                                                       \tag{6}
$$
For instance, in the first family the turn from $a_{pt}$ to
$b_{\alpha t}$ uses the common index $\alpha pt=\beta\alpha t$.
In the second family the turn from $a_{\beta t}$ to $b_{qt}$
uses indices $\alpha\beta t,\beta qt=M\alpha\beta t$. These
are the only turns needing (4). In particular (6) is independent
of $f$. The graph is connected since each square on the $V,U$
vertices links through the $S$ pairs to the next square in $L$,
and every $R$ has a link to a $U$.

At each $i$ in increasing order use the eight positions in the
table, where a superscript gives the half of the index. The two
middle columns list the ports in the two copies of this order.
A dash means an empty list.

| End | First | Second | Moves | Final list |
|---|---|---|---|---|
| $S^1$ | 012 | – | – | 012 |
| $V^1$ | 012 | – | – | 012 |
| $R^0$ | 1 | 20 | front, back, front | 012 |
| $U^0$ | 02 | 1 | front, back | 012 |
| $U^1$ | 1 | 20 | back | 201 |
| $R^1$ | 02 | 1 | back, back | 120 |
| $V^0$ | 0 | 21 | front, front | 120 |
| $S^0$ | 201 | – | – | 201 |

The links are noncrossing in each copy. In the first, the
$R^1$ cycles have consecutive port pairs 02 and run in reverse
cyclic order. In the second, the $R^0$ cycles have consecutive
pairs 20 and run forward. These give noncrossing links even for
fixed points. In the first copy the two links from $V^1$ to
$U^1,U^0$ are nested around the link $R^0 U^0$. In the second
the two links from $U^0,U^1$ to $V^0$ are nested around $U^1R^1$.
The remaining links join neighbours or give the nested pair from
$S^0$ to $S^1$ of the next index. This also checks that no local
link crosses a cycle link.

Use the [neutral moves](three-occurrences-per-variable-in-the-free-mother.md#putting-all-three-slots-in-the-required-copy)
in the fourth column to collect the source lists in the first
copy and the target lists in the second. A front move transfers
the first port to the front of the other list, with the shared
neutral slot immediately before the two lists. A back move uses
the last port and inserts the neutral immediately after them.
The donor is the copy opposite the desired final copy, except
that the middle move at $R^0$ goes back to the first copy.
In the donor copy the neutral takes the old partner, and in the
receiver it pairs with the moved port. Thus these moves preserve
noncrossing and just subdivide old links when read through the
shared neutral slots. The final lists agree at the two ends of
every variable since $\alpha,\beta$ exchange halves. The signed
words therefore read exactly (5) up to cyclic shifts and inversion.

## Transfer and recovery

The gaps immediately before $R^0,U^0,U^1,R^1,V^0$ have respectively
$2,2,1,1,4$ neutral slots and the other gaps are empty. Start
the numerical order at the first of these nonempty gaps at
$i=0$. Omit empty gaps, retaining the order of the variable lists.
In the [signed word transfer](signed-words-between-two-orders-with-neutral-letters.md)
this gives $5m$ neutral symbols, $4m$ variables and
$10m+12m=22m$ occurrences. The list sizes are fixed, repeating
$(0,0,0,0,4)$ on the source side and $(1,1,1,1,0)$ on the target
side. The degree in $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$
is $2(5m)+6(4m)+22m=56m$.

The two orders recover the end pairing on the eight positions
per index. The $V,R$ pairing recovers $\beta$ and hence $f$.
The two matchings recover (6) by undoing the prescribed neutral
moves. The $R$ links then recover $q_0,q_1$, hence $A,B$.
The reading bound of that transfer gives (3) with no factor for
naming or choosing the prefixes.

## The specialization to fourth and third powers equal to one

Assume now $f^4=g^3=1$ as permutations, allowing shorter cycles.
Equation (1) becomes $B=g A^{-1}g^{-1}$. At $i=gk$, (2) reads
$$
          u_{g k} u_{g^2 k}
             =u_{f^3 Bk}u_{f^2 Bk}u_{f Bk}.                    \tag{7}
$$
Let $E,F$ be the zero-one incidence matrices, with rows the $m$
sites and columns the cycles of $g,f$ respectively. A column of
$E$ for length $l$ has weight $l/3$ and a column of $F$ for
length $l$ has weight $l/4$. Give each column-coordinate space
the corresponding weighted inner product and the site space
its ordinary one. Thus $E^*$ is $E^\top$ with each row multiplied
by $3/l$ and similarly $F^*$ uses $4/l$. These maps are integral,
and $E^*E=3I,\ F^*F=4I$. Write $(Ty)_i=y_{Bi}$. Up to negating
all rows, the exponent matrix in (7) is
$$
                H=(I-EE^*)-T(I-FF^*).
$$
In particular $H$ is unimodular on a pass.

**Integral isometry.** When $H$ is unimodular, solve
$Hy=Ex-2TFw$ and put
$$
          \Psi(x,w)=(2x+E^*y,\ 3w+F^*y).
$$
This is an integral automorphism preserving
$\|x\|_E^2-2\|w\|_F^2$. Indeed
$$
           y-E(E^*y+x)=T\big(y-F(F^*y+2w)\big).
$$
The squared norms of the two sides are respectively
$\|y\|^2+\|E^*y+2x\|_E^2-\|x\|_E^2$ and
$\|y\|^2+2\|F^*y+3w\|_F^2-2\|w\|_F^2$.
Equality proves the claim, including determinant $\pm1$ by
nondegeneracy.

Over the rationals the fixed space consists exactly of
$$
                (E^*y,F^*y/2),\qquad Ty=y.
$$
Indeed the fixed equations give $x=-E^*y,\ w=-F^*y/2$, and the
equation for $y$ then says $Ty=y$. Negating $y$ gives the
displayed parametrization. The parameter map is injective since
a zero image gives $Hy=0$. The fixed dimension is therefore
$c(B)$. The vector $v=(\mathbf1,\mathbf1)$ is negated by $\Psi$:
the solution for it is $y=-\mathbf1$. Its squared value in the
form is $m/3-m/2=-m/6$. Hence the fixed space lies in $v^\perp$.

If the fixed space is the whole of $v^\perp$, the isometry
must be the reflection in this hyperplane. Its effect on a
basis vector in an $E$ coordinate of length $l$ adds $(4l/m)v$.
Integrality forces $m\le 4l\le12$. Thus in this specialization
a pass requires
$$
  c(B)\le c(g)+c(f)-1,\qquad
  c(B)\le c(g)+c(f)-2\quad\text{if }m>12 .
$$
The indefinite form permits more integral transformations than a
positive definite norm. The calculation is a necessary test and
does not imply the nonabelian triviality in (7).

[Direct matching, word, recovery and isometry checks](verify_signed_fourth_and_third_powers.py)
