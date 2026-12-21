# The joint cycle event for a fixed Schreier pair

Use the free mother $F_3$ on $n$ names with three retained matching
arrows $E_0=I,E_1=A,E_2=B$ and one variable matching $C$.
Assume $\langle A,B\rangle$ transitive, put $D=A^{-1}B$ and impose
$c(A)+c(B)+c(D)=n+2$. Write $P_T f(i)=f(Ti)$.
Use the [two fixed arrays](three-disjoint-forests-and-an-orthogonal-determinant-in-the-free-mother.md#the-fixed-orthogonal-matrix)
$L,R$ on the cycles of $A,B,D$. Thus $U=RL^{-1}$ is orthogonal
and fixes the constant vector. Let $l=|\det L|$ and use the
[determinant probability law](a-determinant-weight-for-the-three-cycle-maxima.md)
$$
                 \Pr(C)=\frac{\det((I-P_C U)|_{\mathbf1^\perp})}{n!}.
$$

For $E=I,A,B$ respectively designate one of the three cycle lists
as the variable list and keep the other two.

| Offset $E$ | Variable list | Kept lists |
|---|---|---|
| $I$ | $D$ | $A,B$ |
| $A$ | $B$ | $A,D$ |
| $B$ | $A$ | $B,D$ |

Let $k_E$ count cycles of the variable list, and $\tau_E$ count
spanning trees in the bipartite graph of the two kept lists,
with one edge per name. Write $\mathcal E_E$ for the event
$c(E^{-1}C)=k_E$.

* On the support of the law, each of these three counts is at
  most $k_E$ and
  $$
                  \Pr(\mathcal E_E)=\frac{\tau_E}{l\,k_E!}.      \tag{1}
  $$
* On this maximum, replace the variable list in $L$ by the cycles
  of $E^{-1}C$, dropping one column in each of the two kept lists.
  If the new absolute determinant is $q_E$, the point mass is
  $$
                      \Pr(C)=\frac{n q_E^2}{l\,n!}.              \tag{2}
  $$
  The point mass is unchanged by reordering those cycles arbitrarily.
* The joint event on the support consists **exactly** of the
  contracted tables with full rational return rank. Here contracted
  means all four three-colour restrictions are connected plane.
  At such a table all three values of $q_E$ equal the absolute
  reduced return determinant $m_C$.

Consequently the joint probability divided by the product in (1)
is exactly
$$
       \frac{n l^2\,\prod_E k_E!}{n!\prod_E\tau_E}
             \sum_{C\text{ contracted}} m_C^2 .                  \tag{3}
$$
If we impose the full return group test inside the joint event,
the sum becomes the number of contracted sphere partners. The
prefactor lies between $K^{-n}$ and $K^n$ for an absolute $K$.
Indeed $1\le l\le3^{n/2}$ by row norms, each tree count is
between one and $2^n$, and the three $k_E$ sum to $n+2$.
Use the multinomial bounds $1$ and $3^{n+2}$.
Thus an exponential bound for (3) suffices for the unrestricted
sphere upper bound. With the group test it is equivalent by the
[contracted reduction](one-colour-sphere-switch-action.md).
No factor involving the number of ways of naming the $n$ letters
remains.

## Computing a single maximum

Allow a change in which two lists lose one column each. The
all-ones column is the sum of any one whole list, so the change is
unimodular and simultaneous for $L,R$. Work with the omissions in
the kept lists. In $L-P_E R$ only the variable list changes,
and there it is the difference of two indicators. Drop one column
from that difference to get $J$. It is a reduced incidence matrix
on the $k_E$ variable cycles. Its edges run from the cycles of
$i$ to those of $A^{-1}i,Ai,Bi$ respectively in the three cases.
All three graphs are connected by the transitivity of $A,B$.

Let $H$ be the $n$ by $n-k_E+1$ matrix of the kept indicators,
including one all-ones column along with the two shortened lists.
It is an integral incidence basis for their graph, by flipping
one bank's signs and restoring one omitted vertex column.
That graph is connected by transitivity as well. Thus
$\det(H^{\mathsf t}H)=\tau_E$ by the tree minors.
Now $I-P_E U$ annihilates $H$, and has image spanned by the
columns of $J$. By orthogonality its image is precisely $H^\perp$,
of dimension $k_E-1$. Both $H$ and $J$ are primitive integral
bases of their spaces, each having a unit tree minor. Their
complementary maximal minors agree in absolute value, since
the vectors of signed complementary minors span the same line
by orthogonality and both have content one. Hence
$|\det[H\ J]|=\tau_E$.

Replacing the last $k_E-1$ columns of $L$ in the basis with
$H$ first by their images under $I-P_E U$ gives $[H\ J]$ up
to order. This multiplies absolute volume by the determinant on
$H^\perp$. Thus that determinant is $\tau_E/l$. The marginal
calculation of the determinant law proves (1).

On the maximum let $V$ be the space of cycle functions for
$E^{-1}C$ orthogonal to constants, and let $p$ be the absolute
determinant of projection from $V$ to $H^\perp$. Project the
indicators of all but one cycle off the constants. Their squared
volume is the product of the cycle lengths divided by $n$,
since adjoining $\mathbf1$ gives a basis equivalent to the
complete list of indicators. Hence
$$
             q_E^2=\tau_E\,p^2\,
                      \frac{\prod_{\text{cycles }Z}|Z|}{n}.
$$
The fixed-cycle formula (2) of the determinant law gives (2) here.

## Joint equality

The nonzero determinant on $\mathbf1^\perp$ means $L-P_C R$
has rank $n-1$. Its columns, before the two omissions, are
three families of differences on the cycles of $A,B,D$.
The first two are the differences from $i$ to $Ci$ on the
respective cycle sets. The third is from $i$ to $A^{-1}Ci$ on
$D$ cycles. Each family must have rank its number of cycles
minus one since these three upper bounds sum to $n-1$.
Thus $A,C$ and $B,C$ are transitive pairs, as is
$D,A^{-1}C$, equivalently $A^{-1}C,B^{-1}C$. Joint equality
now gives all three plane equalities by substitution. Conversely
contracted tables attain all three counts. The
[cofactor formula](three-disjoint-forests-and-an-orthogonal-determinant-in-the-free-mother.md#the-square-in-1)
gives the mass and the assertion about full rank in both directions.

## What happens at coincident images

Use the successive image disclosures of the determinant law.
The new offsets bypass exactly the removed names in each relative
permutation $E^{-1}C$. For a full-rank completion, the binary or
rational cycle matrix retains full column rank after any disclosures.
Indeed the residual matrix is obtained by restricting to surviving
columns and discarding empty rows.

On reaching a state where at every input at least two of the
three offset images coincide, the number of residual completions
of full rank on $r$ remaining names is at most $4^r$.
To see this, use one offset to normalize the names on both sides.
Every function $f$ constant on components of the known offset
graph gives a kernel vector $(f(i)-f(Ci))_i$, where $C$ now
denotes the residual matching. This follows by telescoping on
each relative cycle. Thus $C$ preserves the components. In a
nonsingleton component every input has a double edge and one
other edge. The double edges fill all the outputs once each.
The label of the single edge is the same at the two ends of
each double edge and propagates throughout the component.
Normalize the two equal offsets to identity. The third is a
full cycle $P$. The two distinct banks of return rows are
now the cycles of $C,P^{-1}C$. Their incidence graph is
connected and its incidence columns are independent. Hence it
is a tree, or equivalently $C$ is a prefix of $P$.
Use the Catalan bound on each component.

### A factorial conditional ratio on a genuine pass

There is nevertheless a factorial obstruction to bounding the
joint conditional probability by an exponential times the product
of the three final conditional probabilities.

Use $2m+1$ names $0,\ldots,2m$, $m\ge3$. Give the offsets in an
unnormalized output numbering, with the passing matching equal
to identity. Take offsets $X^{-1},Y^{-1},Z^{-1}$ where
$$
 X=(0\,1)(2\,3)\cdots(2m-2\,\,2m-1),\quad
 Y=(1\,2)(3\,4)\cdots(2m-1\,\,2m),\quad
 Z=(0\,2\,\ldots\,2m\,\,2m-1\,\,2m-3\,\ldots\,1).
$$
Both $X,Y$ are nested matchings in the $Z$ order, and their
incidence graph is a path. All three pair maps are therefore
connected plane. Normalizing by $X^{-1}$ gives retained pair
$X Y^{-1}, X Z^{-1}$. The first is a full cycle, and the three
cycle counts of the retained pair and its difference are
$1,m+1,m+1$. The singleton at the end of the path and the
two-letter words kill all letters. Thus this is a contracted
pass.

Expose the identity images at
$$
                   1,3,\ldots,2m-3,\qquad 2m,\quad 2m-2.
$$
At each indicated odd input the three offset images are the
preceding and following even neighbors and the next odd input.
At $2m$ they are $2m,2m-1,2m-2$. At $2m-2$ they are
$2m-1,2m-2,2m-4$. In particular no disclosure has coincident
offset images.

Now $m$ names remain. Both $X,Y$ have first return identity,
and the third offset is a full cycle $P$. The third maximum is
one, still attainable since the path was followed on a positive
mass completion. Its rank parameter was zero from the start.
Thus $P_P U'=I$ for the residual matrix $U'$ by the conditioning
formula. The residual law is uniform on the $(m-1)!$ bijections
$g$ with $P^{-1}g$ full, by the nontrivial roots of unity on
a full cycle. The two other maxima both require $g=I$.
The joint conditional probability divided by the product is
therefore $(m-1)!$. This loss occurs even with exactly one
admissible completion at this state. Any use of the marginal
estimate for an unrestricted bound needs to control the cost of
reaching such states or change the exposure rule.

[Checks of the spanning tree factors and the collision family](verify_joint_cycle_event.py).
