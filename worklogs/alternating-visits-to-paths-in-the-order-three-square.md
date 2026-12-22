# Alternating visits to paths in the order-three square

Use the [pinned order-three square](pinned-targets-in-the-order-three-square.md).
Only the permutation $t$ with $t^3=1$, the permutation $A=Zt$, the cut
sources on $A$, and unimodularity are needed here. A cut at $i$
removes the term at $Ai$ in the row read at $ti$. The surviving arrows
of $A$ form directed paths (including isolated sites) and intact cycles.
For a path $s=(v_0,\ldots,v_{k-1})$ and a $t$ cycle $a$ put
$$
                    n_s(a)=\sum_{j:\ v_j\in a}(-1)^j .
$$

**When every cycle of $A$ has a cut**, every $t$ cycle is a triple.
Every triple has $n_s(a)=\pm1$ on exactly one path, and zero on the others.
In particular two of its positions occur on one path at opposite parities.
More precisely, the triples assigned to a given path form a linearly ordered
list, possibly empty, with alternating signs. The matrix below recovers
that order. The mixed case has a corresponding assertion for the external
chains of the signed response. Even internal cycles need separate treatment.

## Response and the all-path inverse

Write $U$ for the indicator columns of $t$ cycles, $W$ diagonal with entries
$3/|a|$, $J=I+S$ with $S$ the pullback on uncut arrows (zero rows at cuts),
and $M=J-U W U^t$. The matrix $M$ is the negative exponent matrix with the
rows read at $ti$. Let $C$ and $B$ be the inclusions at starts and ends
of paths respectively, indexed by the same paths. By the
[signed response](pinned-targets-in-the-order-three-square.md#the-matrix-on-cycles-and-path-ends),
the map
$$
  (x,v)\mapsto (2x+U^t y,C^t y),\qquad My=UW x+Bv,
$$
is the negative of a permutation preserving weights $W\oplus I$.
Put $X=-M^{-1}U W$ and use the **column** convention for the arrows
of this permutation. Let $P$ be its upper left block after removing
the negative sign, $Q$ its lower left block. Thus
$$
 U^t X=2I+P,\qquad JX=U W(I+P),\qquad C^t X=Q.                 \tag{1}
$$
The arrows of $P$ form cycles and chains. Every chain ends by mapping
under $Q$ to a path coordinate. Weight three can occur only on cycles.

If no intact cycle remains, $S$ is nilpotent. Set
$$
                       L=I-U^t J^{-1} U W.
$$
This is integral unimodular by $\det L=\det M/\det J$.
From (1),
$$
 L(I+P)=I+P-U^tX=-I,\qquad
 2I+U^t M^{-1}UW=I+L^{-1}=-P.
$$
A cycle of $P$ would contribute either zero or two to the determinant
of $I+P$. Thus $P$ has only chains, $W=I$, and
$$
               L=-I+P-P^2+P^3-\cdots .                         \tag{2}
$$
In particular the nonzero entries off the diagonal give the strict
order on each chain, in the direction from column to row.
Since $J^t J=J+J^t-CC^t$ and $U^tU=3I$,
$$
 L+L^t=-I-N^tN,\qquad N=C^tJ^{-1}U=(n_s(a))_{s,a}.
$$
The diagonal of (2) is $-1$. Hence each column of $N$ has squared
norm one. In fact $N=Q(I+P)^{-1}$ by (1), giving alternating signs
along each chain, and different paths for different chains.

## Intact cycles alongside the paths

The columns of $P$ off its cycles will be called external.
For each such $a$ set $h=(I-P+P^2-\cdots)e_a$, a finite sum along
the chain. Then $JXh=U e_a$ and $C^t Xh=Qh$. The vector $Xh$ is integral.
On each path its value at the start is $n_s(a)$, hence only the
path at the end of that chain has nonzero alternating sum, of absolute
value one. On a closed even cycle, taking an alternating sum of the
equations gives zero alternating visits. On a closed odd cycle the
number of visits is even by summing the equations modulo two.
Consequently every external triple has two positions on one piece,
either at opposite parities on a path or at odd directed distance in
one direction on an intact cycle.

For an internal arrow $a\to b$ on a cycle of $P$, (1) gives
$JX e_a=W_{aa}U(e_a+e_b)$ and $C^t X e_a=0$. Therefore
$$
                       n_s(a)+n_s(b)=0                         \tag{3}
$$
for every path $s$. On odd internal cycles these numbers vanish.
On even internal cycles they may alternate without vanishing.

Here is a complementary exact assertion about the closed pieces.
Form the matrix of visit counts of $t$ cycles to intact cycles, modulo
two. Its columns are zero on external coordinates and constant on
each internal cycle of $P$. Keeping one row per internal cycle gives
an invertible square binary matrix. Indeed the vectors $z$ constant
on one intact cycle and zero elsewhere give the standard basis of
$\ker J$ modulo two. Then $X U^t z=z$ by the definition of $M$.
The map $z\mapsto U^t z$ is injective and has image exactly
$\ker(I+P)$ by (1), since for any $x$ there with $(I+P)x=0$,
$JXx=0$ and $U^t Xx=x$. The kernel of $I+P$ modulo two has one
basis vector per internal cycle, constant there and zero elsewhere.
The same argument over the rationals uses alternating vectors on the
even intact cycles and on the even internal cycles. It gives the
corresponding square invertible matrix of alternating visits there.

For example, with zero-based names take
$$
 t=(0\ 1\ 2)(3\ 4\ 5),\quad A=(0\ 4)(1\ 5)(2\ 3),
 \quad\text{cuts }2,4.
$$
Here $Z=At^{-1}$ and $Y=(tA)^{-1}$ coincide and are full. The matrix
$M$ is unimodular and $P$ interchanges the two triples. Each triple
meets both paths and the intact cycle once. Thus the all-path
conclusion does not apply to every triple in the mixed case, even
with transitive plane coefficients.

[Verification](verify_alternating_path_visits.py) checks the inverse
sign, alternating columns, both closed-piece projections and the
six-site example.
