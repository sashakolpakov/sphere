# Flows on the gaps of three-site runs in the mother

Work over $\mathbb F_2$. In the [ordinary cubic list](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md#length-three-already-carries-the-entire-count)
suppose that the moved sites of $H$ form $m$ runs
$(A_i,B_i,C_i)$ of length three, separated by fixed sites.
Put $L=\prod_i(A_i\,B_i\,C_i)$ and let $r=L^{-1}H$ on the moved
sites. Cut the cycles of $r$ immediately before the $C$ letters,
closing each piece at its own $C$. Denote the resulting permutation
by $U$. A cycle of $U$ is a gap. Thus there are $m$ rooted gaps,
each with one $C$, and $g$ internal gaps without a $C$.

The graph $\Gamma$ has these $m+g$ gaps as vertices. Each of the
$m$ indices $i$ gives an edge from the gap containing $A_i$ to
the gap containing $B_i$. Loops and isolated vertices are allowed.
Let $K$ be the number of components. Write $U_A,U_B$ for $U$
restricted by first return to the $A,C$ and $B,C$ sites
respectively, extended by fixing the omitted sites. Put
$$
           J=\prod_i(A_i\,B_i),\qquad
           D=U^{-1}J U_A J U_B J .
$$

**Flow inequality.** Binary triviality alone implies
$$
                     c(D)\le 2K-g .                              \tag{1}
$$
More precisely, in any component with $e$ edges and $v$ gaps,
$D$ has at most $e-v+2$ cycles. The deficit there is the codimension
of an explicit subspace of binary flows. In equality every flow has
exactly two lifts to cycle labels on that component.

## The binary matrix

Take variables $z_{A_i},z_{B_i}$ and set $z_C=0$ at all $C$ sites.
The required matrix $M$ has the following rows.
$$
           z_{U A_i}+z_{A_i}=0,\qquad
           z_{U B_i}+z_{B_i}+z_{A_i}=0.                          \tag{2}
$$
Indeed the ordinary equations $a_i+a_{t^{-1}i}=a_{t^{-1}Hi}$
kill $a$ on fixed sites. A target $Hi$ at the start of a run
uses such a fixed predecessor. The other two targets use the
preceding active letter. Thus for sources $A_i,B_i$ the result is
(2), taking $z=a$ there. The row for each $C_i$ merely recovers its
own variable. Replacing the destination $C$ of a cut by a different
$C$ has no effect. The matrix is square and nonsingular. In
particular each internal gap contains both kinds of letters. An
all-$A$ gap gives dependent rows and an all-$B$ gap admits a
nonzero constant on its $B$ variables with all other variables zero.

## Two orders of the gaps

Use the original order $U$. In a rooted gap form a second order
$V$ by putting the $B$ letters first after $C$, then the $A$
letters, preserving the order within each kind. In an internal gap
use **two separate cycles** in $V$, one for each kind in its
induced cyclic order.

Label the intervals before and after the letters as follows.
Adjacent labels at the same interval must coincide. In a rooted
gap the two starts after $C$ must agree and the two ends before
$C$ must agree. For an empty rooted gap use one common bit.
$$
\begin{array}{c|cc}
          & U\ (\mathrm{before},\mathrm{after})
          & V\ (\mathrm{before},\mathrm{after})\\ \hline
 A_i      &(a_i,b_i)&(c_i,d_i)\\
 B_i      &(c_i,a_i)&(d_i,b_i)
\end{array}                                                       \tag{3}
$$
These labels are in bijection with functions $f$ constant on
$D$-cycles. To check this let $f$ be the after-labels in $U$.
Write compositions on the right of $f$, so the condition is
$$
                 f U^{-1}=f J U_B^{-1} J U_A^{-1} J .
$$
At $A_i$ the right side gives $f(B_i)=a_i$. The after-label
of $B_i$ in $V$ is $f(A_i)=b_i$, so its before-label is
$d_i=f J U_B^{-1}(B_i)$. At $B_i$ the displayed identity
identifies $c_i$ with the label just before $A_i$ in $V$,
using the preceding $A$ if present, otherwise the end of
the $B$ list. At a $C$ it equates the ends in the two
orders. This also constructs the inverse.

## Kernel of the flow map

Assign to edge $i$ the value
$$
                       \eta_i=a_i+b_i+c_i+d_i.
$$
This is the sum of the changes in the two orders at $A_i$, and
likewise at $B_i$. Summing at any gap gives zero. In a rooted
gap this uses the matching start and end labels. In an internal
gap both orders telescope around cycles. Hence $\eta$ is a flow.

Suppose $\eta=0$. Put $x_i=a_i+b_i$ and $y_i=c_i+a_i$.
The changes along $A_i,B_i$ are now $x_i,y_i$ respectively in
**both** orders. Compare the before-labels at $A_i$. Their
difference is $y_i$. At $B_i$ the difference is $x_i$.

In a rooted gap this gives
$$
 y_i=\sum_{B_j\text{ after }A_i}y_j,\qquad
 x_i=\sum_{A_j\text{ before }B_i}x_j
$$
in the original gap order. In an internal gap, between consecutive
$A$ letters the difference of the two $y$ values is the sum of the
intervening $B$ changes. The analogous statement holds for $x$
between consecutive $B$ letters. This follows by comparing the two
traversals, since only the opposite letters are skipped. In particular
the $y$ changes sum to zero on each internal gap, and so do the $x$
changes.

These are two homogeneous systems.

* For $y$, run a value along each original gap, adding $y_i$ when
  passing $B_i$ and adding zero at $A_i$. End with zero at the
  terminal $C$ of a rooted gap. On an internal gap choose the
  additive constant so that the value at one $A_i$ is $y_i$.
  The preceding comparisons make the value at every $A_i$ equal
  to $y_i$. Thus the before-values solve (2). Invertibility
  forces every $y_i=0$.
* For $x$, add $x_i$ at $A_i$ and zero at $B_i$, now starting at
  zero after a rooted $C$. In an internal gap choose the constant
  at one $B_i$. The after-values $\lambda$ at all $B_i$ are $x_i$.
  Set $\lambda_C=0$. Thus
  $$
    \lambda_{A_i}+\lambda_{U^{-1} A_i}=\lambda_{B_i},\qquad
    \lambda_{B_i}+\lambda_{U^{-1} B_i}=0.
  $$
  These are exactly the equations of $M^\top$, so every $x_i=0$.

It follows that $a_i=b_i=c_i=d_i$ on every edge. The interval
labels therefore give one constant per connected component, and
every such choice works. On a component the domain dimension is
its number of $D$ cycles, the kernel has dimension one, and the
flow space has dimension $e-v+1$. This proves (1), including the
assertion on equality.

[Interval, permutation, rank and flow checks](verify_gap_flow.py)
