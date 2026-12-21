# Pinned targets in the order-three square

Keep $D^2=Y D Z$ and $D^3=1$ in the
[twisted square of the flag mother](order-three-solutions-of-the-universal-twisted-square.md).
Allow a mask on the right sides of the group equations,
$$
           x_i x_{Di}=x_{Zi}^{\epsilon_i},\qquad \epsilon_i\in\{0,1\}.
$$
We require unimodularity of the exponent matrix of these modified
equations. This is a relaxation of the test on the retained
coefficients in the sense that one may try any mask, including the
all-ones mask. A particular nonconstant mask changes the group.

Put $A=Z D$. Cut its arrow at each $i$ with $\epsilon_{Di}=0$.
Count isolated vertices as paths, measuring paths by their number
of sites. Let $b_0,b_1$ count the even and odd cycles of $A$ cut
at least once. Let $h$ count resulting paths with odd numbers of
sites. Then
$$
           c(Y^{-1}Z)-c(D)\ \le\ 2b_0+b_1-h.                    \tag{1}
$$
In particular $h\ge b_1$. The only positive contributions on
the right can come from even cycles cut entirely into paths of
even size. Write $b$ for the number of these cycles.

With transitive plane coefficients the number of simultaneous
classes with $b\le s$, including the mask and **all** choices
of coefficients, is at most
$$
                         K^n (2n)^{2s}.                         \tag{2}
$$
Thus an exponential bound holds when $s=O(n/\log(2n))$,
even with arbitrarily many pins on odd cycles. The same estimate
holds on named solutions at fixed transitive plane coefficients
after increasing $K$.

## The matrix on cycles and path ends

Keep $F,L$ and the pullback convention of the unpinned proof.
Use $S$ for the pullback on uncut arrows of $A$ with zero rows
elsewhere. Let $B$ be the inclusion of coordinates of path ends
(the cut sources) and $C$ the inclusion for path starts (the
missing targets). Use the same indexing by paths on both lists.
Write $J=I+S$ and $M=J-F L F^t$. As before this is the negative
exponent matrix at the rows $Di$.

For input $(x,v)$ indexed by $D$-cycles and paths, define
$$
       My=FLx+Bv,\qquad u=F^t y,\qquad
       R(x,v)=(2x+u,\ C^t y).
$$
This version of the
[integer isometry with deletions](integer-isometries-with-deletions-in-the-flag-mother.md)
is integral by unimodularity. It preserves the form $L\oplus I$.
Indeed $Jy=FL(x+u)+Bv$ and
$J^tJ=J+J^t-CC^t$. In computing $\|Jy\|^2$ the cross term
involving $v$ cancels because $B^t Jy=B^t y$. This leaves
$$
          3\|x+u\|_L^2=2\langle u,x+u\rangle_L
                           +\|v\|^2-\|C^t y\|^2 ,
$$
which gives the claim. The weight-one coordinates are permuted up to
sign and so are their orthogonal complements of weight three.
On input $(L^{-1}\mathbf1,\mathbf1)$ the solution is $y=-\mathbf1$,
since $M\mathbf1=-\mathbf1-B\mathbf1$. The output is the negative
of the input. Hence every sign is negative.

## Where the coordinates go

Write $q=c(D)$. A cycle of the signed permutation is internal if
all its coordinates lie among the first $q$. Over either the rationals
or the binary field, the fixed vectors supported on those coordinates
are exactly
$$
                    (-F^t y,0),\qquad Jy=0 .
$$
Indeed setting $2x+u=x$ and $v=0$ gives $Jy=0$.
Every such $y$ vanishes on paths, so $C^t y=0$ automatically.
The converse follows from the formula for $M$, and the displayed
parametrization is injective by invertibility.

Consequently the internal cycles have the same even and odd counts
$p,o$ as the intact cycles of $A$. This uses the rational dimension
for even cycles and the binary dimension for all cycles. They occupy
at least $2p+o$ of the first $q$ coordinates.

Every odd-sized path takes one additional coordinate. Give its
terminal input a unit and all other inputs zero. If the image were
on the path coordinates then $u=0$, so $Jy=Bv$. Along the specified
path the final value would be one, with preceding entries alternating
in sign, giving one at the start. This contradicts the negative sign
of every image. Hence its unit maps to a cycle coordinate external
to the internal cycles. These coordinates are distinct, proving
$$
                     2p+o+h\le q.
$$
Since $Y^{-1}Z$ is conjugate to $A^2$, this is (1). An odd cycle
cut into paths contributes at least one odd-sized path. A cut
even cycle either contributes at least two of them or belongs to
the $b$ counted above.

## Counting the resulting pairs

In the transitive plane case the cycle calculation gives
$2g(Z,D)=c(Y^{-1}Z)-q\le2b$. Here is a direct count. Use the
connected bipartite rotation graph of $Z,D$, with the second
bank reversed. Contract a spanning tree to one vertex. The rooted
plane tree and numbers of other ends at its corners cost $O(n)$
bits and identify the cyclic list remaining after contraction.
For a nonempty list, exchange the vertex and face rotations of
this one-vertex graph to give a one-face rotation graph. Its
excess over a spanning tree is exactly $2g$ by Euler's identity.
Record a rooted ordered spanning tree of that graph with slots
for the additional $4g$ ends. This again costs $O(n)$ bits, including
a root identifying the original cyclic list when dualizing back.
A one-vertex tree uses a single corner. The ends pair in at most
$(4g-1)!!\le(2n)^{2g}$ ways. Dualizing back and expanding the
first tree recovers the pair. The empty list needs no extra data.
The pair determines $Y$. The mask and, for fixed coefficients,
the at most $n$ readings per class fit in the exponential factor.

[Checks of path signs and the two fields](verify_order_three_pinned_targets.py).
