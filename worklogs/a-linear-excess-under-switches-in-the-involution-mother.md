# A linear deficit after all the two-matching switches, with trivial group

Use the convention of
[the universal matching equation](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
Write $V=Y$, $S=Z^{-1}$, $M=BVB$. The numerical condition is
$$
                      S M S^{-1}=B .
$$
A label on each $B$ arrow is inverse at its paired arrow and is one
at fixed points. In arbitrary groups impose the displayed identity
with labels, taking $S,V$ bare. This is the full signed group test.
Indeed at $i$ it says $x_i x_{VBi}=x_{Si}$, or equivalently from
$B S^{-1} B=V B S^{-1}$ that $x_i x_{S^{-1}Bi}=x_{S^{-1}i}$.

For every $d\ge1$ with $3\nmid d+1$ we construct a connected plane
example with trivial group on $m=12d+12$ names. At **every** choice
of submatchings $h\le M$, $g\le V$ it has
$$
                  m+1-cV-c(S h g)\ge 2d.                     \tag{1}
$$
The same holds under arbitrary left and right multiplication of $S$
by permutations internal to the $\langle B,V\rangle$ orbits. Thus a
local reordering of this kind cannot suffice for a general reduction
to the zero-defect case, even allowing $O(m/\log m)$ defects.

## The three layers

The common site set of size $n=4d+4$ consists of squares
$0_i,1_i,2_i,3_i$ for $1\le i\le d$ and two end pairs
$0_0,2_0$ and $0_{d+1},2_{d+1}$. Use three layers numbered modulo
three. Let $S$ shift layers by one preserving the site.
Define $B$ by the following three matchings, fixing unpaired sites.

* $B_0$ pairs $(1_i,3_i)$ for all squares and $(0_i,2_{i+1})$
  for $0\le i\le d$.
* $B_1$ pairs $(0_i,3_i),(1_i,2_i)$ on all squares and swaps
  the first end pair.
* $B_2$ pairs $(0_i,1_i),(2_i,3_i)$ on all squares and swaps
  the last end pair.

Put $V_j=B_j B_{j+1} B_j$ on each layer. Then $M_j=B_{j+1}$,
giving the numerical equation. Since $B_1$ and $B_2$ commute,
$V_1=B_2$, $V_2=B_2 B_0 B_2$ and $V_0=B_0 B_1 B_0$ generate all
three matchings on sites. These act transitively by the path of
squares. Hence $S,V$ act transitively.

Each $B_j$ fixes two sites, so $cV=6d+9$. Put $K=B_2 B_1$.
The return of $SV$ to layer 0 is
$$
                 V_2 V_1 V_0=K B_0 .
$$
Here $K$ pairs each $0_i,2_i$ and each $1_i,3_i$.
The common $1_i,3_i$ pairs give $2d$ fixed points of $K B_0$,
and the remaining alternating path gives one full cycle.
Consequently $cS+cV+c(SV)=4d+4+6d+9+2d+1=m+2$, as required.
In (1) the permutation $S h g$ shifts layers so has at most $4d+4$
cycles. This proves the asserted deficit, including the extension to
arbitrary layer-preserving permutations on either side.

## Exact group

Write $x_{j,p}$ for the label at site $p$ on layer $j$. The label
condition becomes
$$
           x_{j+1,p}=x_{j,p}\,x_{j,B_{j+1}p}^{-1}.             \tag{2}
$$
The output of each update automatically has inverse labels on the
new matching and is one on its fixed sites. On both end pairs the
layer 2 values are identity, since one of the preceding updates
uses the identity matching there.

On a square write the four layer 2 labels in order
$w_i,w_i^{-1},z_i,z_i^{-1}$. Set $w_0=z_{d+1}=1$.
By (2) the layer 0 labels there are
$$
 a_i=w_i z_{i+1}^{-1},\qquad b_i=w_i^{-1}z_i,\qquad
 a_{i-1}^{-1}=z_i w_{i-1}^{-1},\qquad b_i^{-1}.
$$
Thus $a_0=z_1^{-1}$, and the end labels on layer 0 are determined
by these same update rules. On layer 1 the labels are
$u_i,v_i,v_i^{-1},u_i^{-1}$ where
$$
                    u_i=a_i b_i,\qquad v_i=b_i a_{i-1}.
$$
The last update on each square requires
$w_i=u_i v_i^{-1}$ and $z_i=v_i^{-1} u_i$. Equivalently
$$
       w_i v_i=u_i=v_i z_i,\qquad
       v_i=w_i^{-1}z_i w_{i-1} z_i^{-1}.
$$
Comparing the two expressions for $u_i$ gives
$$
               w_i=z_i w_{i-1}z_i w_{i-1}^{-1}z_i^{-1}.
$$
Starting from $w_0=1$, assume $w_{i-1},z_i$ are powers of $z_1$.
Then $w_i=z_i$, $b_i=1$, $u_i=w_i z_{i+1}^{-1}$ and
$v_i=w_{i-1} z_i^{-1}$. Thus $u_i=w_i v_i$ gives
$z_{i+1}=z_i w_{i-1}^{-1}$. This proves the induction.
Conversely these powers satisfy all three updates, with no further
constraint from either end. The exponent sequence starting at
$z_0=1,z_1$ is $0,1,1,0,-1,-1$ repeated. The final condition
$z_{d+1}=1$ therefore gives the trivial group if $3\nmid d+1$ and
the infinite cyclic group otherwise.

The surviving deficit here does not indicate a superexponential
family. For any three-layer example of the same form with $S$ the
bare shift and $B_1,B_2$ commuting, the plane test forces a tree.
Indeed $K=B_2 B_1$ is an involution. Partition the sites by
$B_1,B_2$ orbits, by $K,B_0$ orbits, and by $K$ orbits. The
incidence graph between the first two partitions with one edge per
$K$ orbit is connected by transitivity. Write $r,p,q_1,q_2,s$
for the numbers of $B_1,B_2$ orbits of the following types
$$
 \text{four sites},\quad
 \text{common pair},\quad
 \text{only }B_1\text{ a pair},\quad
 \text{only }B_2\text{ a pair},\quad
 \text{common singleton}.
$$
Let $f_j=|\operatorname{Fix}(B_j)|$.
Then $n=4r+2p+2q_1+2q_2+s$, $f_1+f_2=2(q_1+q_2+s)$,
$f_K=2p+s$ and
$c(K B_0)=2o(K,B_0)-(f_K+f_0)/2$.
The plane test
$n+(3n+f_0+f_1+f_2)/2+c(K B_0)=3n+2$
reduces to $o(K,B_0)=r+p+1$. Since
$cK=2r+2p+q_1+q_2+s$, the graph is a tree.
All pieces are bounded-size or alternating polygons and paths.
Using parent ports and intrinsic child orders therefore gives an
exponential code, including the choice of endpoint identification
at each $K$ pair. The obstruction is to the switch argument itself.

[Checks](verify_switch_obstruction.py).
