# Three layers of bounded pieces already carry every matching extension

Permutations act rightmost first. Start with any $k$ names and fixed
$Y,Z$, where $Y$ is an involution, acting transitively together.
The matching equation and its group are
$$
 X Y X= Z X Z^{-1},\qquad
 a_i a_{ZXi}=a_{Zi}.                                             \tag{1}
$$
Here $X$ is an involution, $a_{Xi}=a_i^{-1}$ on pairs and $a_i=1$
on fixed points. Let $c$ count cycles, $o$ joint orbits, and put
$j=k-cY=k-cX$. Assume $cY+cZ+c(YZ^{-1})=k+2$.

There is a matching problem on $m=6k$ names with **fixed**
coefficients independent of $X$ and the same group, with injective
readback at fixed names. In this new problem any of the proposed
matching switches, even combined with arbitrary internal reorderings,
has incidence excess at least $j+1$. Even the sum of the two losses
in the doubled-rotation code is always at least $j+1-c(XZ)$.
On the universal instances from
[the single matching theorem](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
this last lower bound is greater than $145N$ with $m<2520N$,
and each internal piece has at most 42 names.

## The substitution

Each of three layers indexed by $r$ modulo three has sites
$+i,-i$. Let $S$ send layer $r$ to layer $r+1$ preserving the site.
Use the following matchings, fixing every unmentioned name.
$$
\begin{array}{c|c|c}
 r& V_r & B_r\\ \hline
 0& +i\leftrightarrow-i & +i\mapsto+Xi\\
 1& +i\leftrightarrow-Z^{-1}i & +i\leftrightarrow-Xi\\
 2& -i\mapsto-Yi & +i\leftrightarrow-XZXi.
\end{array}
$$
Write $V,B$ for their layerwise unions. The new equation is
$$
                     S B V B S^{-1}=B .                         \tag{2}
$$
Indeed $B_0 V_0 B_0=B_1$, $B_1 V_1 B_1=B_2$, and
$B_2 B_0 B_2$ acts trivially on plus sites and by $XZXZ^{-1}X$
on minus sites. Thus $B_2 V_2 B_2=B_0$ is exactly (1).
Conversely, among solutions of (2) with $B_0$ acting on the plus
sites alone and with $B$ preserving layers, the whole construction
is forced. No inverse naming choices are needed.

The coefficient action $S,V$ is transitive. Along $S$ one can
use all $V_r$ on the site set, where $V_0 V_1$ induces $Z$ on
minus sites, $V_2$ induces $Y$ there, and $V_0$ joins both signs.
The return of $SV$ to layer zero is $V_2 V_1 V_0$, acting by
$Z$ on plus sites and by $YZ^{-1}$ on minus sites. Consequently
$$
 cS=2k,\qquad cV=4k-j,\qquad c(SV)=cZ+c(YZ^{-1})=j+2.
$$
This is the required equality $cS+cV+c(SV)=m+2$.

## Group calculation

In (2), put labels $x_{r,p}$ on $B$ arrows, inverse on pairs
and one on fixed sites, keeping $S,V$ bare. Read labels in traversal
order. The resulting relations at all sites $p$ are
$$
 x_{r+1,p}= x_{r,p} x_{r,B_{r+1}p}^{-1}.                         \tag{3}
$$
Indeed $V_r B_r=B_r B_{r+1}$. This is the usual matching test
with $Z_{\rm new}=S^{-1}$, since (2) is
$B V B=Z_{\rm new} B Z_{\rm new}^{-1}$ on both numerical
and labelled permutations. Equivalently multiply by $B$ on the left and by
$Z_{\rm new}$ on the right to obtain
$V B Z_{\rm new}= B Z_{\rm new} B$, giving (1) with the new names.

Every update in (3) automatically has inverse values on the new
pairs and unit value on fixed points. Start with $x_{0,+i}=a_i$
and $x_{0,-i}=1$. Layer one has $x_{1,+i}=x_{1,-i}=a_i$.
Layer two therefore has
$$
                   x_{2,+i}=a_i a_{ZXi}.
$$
Closing on plus sites requires
$$
       a_i=(a_i a_{ZXi})(a_{Xi}a_{Zi})^{-1},
$$
which, using $a_{Xi}=a_i^{-1}$, is just (1). Minus sites close
automatically. Eliminating the two layers is reversible over
every group and preserves the whole presentation.

## Quantitative obstruction

Write $M=BVB$, so $M_r=B_{r+1}$. All pieces, the orbits of
$B,V$, lie in single layers. Their sizes and counts are explicit,
since their partitions are also the orbits of $B_r,B_{r+1}$.

* On layer zero, $B_1$ matches each plus site to a private minus
  site. Thus there are $k-j$ pieces of size two or four.
* On layer one both matchings exchange signs, and $B_1B_2$
  acts on plus sites by $ZX$, giving one piece of twice the size
  of each $XZ$ cycle.
* On layer two the first argument applies with $B_2$ and $B_0$,
  giving $k-j$ more pieces of size two or four.

In particular the piece count is $a=2k-2j+c(XZ)$.
For any permutations $u,v$ preserving layers,
$S'=u S v$ still advances the layer, so $cS'\le 2k$. Hence
$$
                  e'=m+1-cV-cS'\ge j+1.                         \tag{4}
$$
This includes $S'=S h g$ with $h,g$ any submatchings of $M,V$.

There is also an obstruction independent of how sharply $e'$
controls the doubled-rotation argument. For any local involutions
$M',N'$ preserving all the pieces, with $S'M'(S')^{-1}=N'$
and $cM'=4k-j$, put $t=o(M',N')$, $b=o(S',M')$.
Assume the original piece partition and the $S'$ arrows connect
the names. This holds for reorderings within pieces on either
side of $S$. The incidence graph between the $a$ pieces and the
$b$ orbits has one edge per $t$-orbit and excess
$h_0=t-a-b+1$. In the doubled rotation
$R=(S',(S')^{-1})$, $E(+p)=-M'p$ and $E(-p)=+M'p$, let
$d=o(R,E)\ge b$ and define $g_0$ by
$$
             cR+cE+c(RE)=2m+2d-2g_0.
$$
Here $c(RE)=c(N'M')=2t-|\operatorname{Fix}(M')|$ by alternating
paths and circuits. Thus $g_0=d-cS'+cM'-t$, and
$$
               h_0+g_0\ge 1-a-cS'+cM'\ge 1+j-c(XZ).             \tag{5}
$$
In particular (5) applies after the proposed switches with
$M'=g M g$, $N'=B$. At the original $S$ it is an equality, since
$\langle S,M\rangle$ is transitive (it contains all three site
matchings on identifying layers), and $M$ has fixed points.
This also gives $h_0=0$ initially.

The cited universal construction has exactly $j=180N$ pairs,
$360N\le k<420N$, and all $XZ$ cycles have length between 12
and 21. Thus (5) is greater than $145N$. Since the substitution
is injective for each fixed $Y,Z$, the restricted family at linear
deficit still suffices for the full exponential upper question.
This statement concerns an obstruction to a particular code and
implies no superexponential lower bound.

## The one-factorial budget is also minimized at the original order

Consider now specifically $H\le M$, $G\le V$ submatchings and put
$S'=SHG$, $M'=GMG$, $N'=B$. Use the
[leaf refinement](counting-dihedral-conjugators-by-one-factorial.md)
of the code. It adjoins to every $M'$ singleton $p$ a new site,
fixed under the extended $S'$, paired to $p$ under the extended
$M'$, and paired to $S'p$ under the extended $N'$. Write $q$ for
the number of alternating circuits obtained from alternating paths
under this closure. The new budget is
$$
 h_0+\gamma = 1-a-cS'+cM'+b-q .
$$
In fact the minimum over **all** switches is exactly
$$
        2+j-c(XZ)-q_*,\qquad
 q_*=\#\text{components of the graph of }X,Y
       \text{ with extra links }i\ --\ XZi\ \ (Xi=i).            \tag{6}
$$
The graph has one vertex per old site and an edge for each
nontrivial pair of either matching, as well as the displayed links.
Isolated vertices count. In particular for perfect $X$ one has
$q_*=o(X,Y)$.

To prove this, set $P=XZX$. All alternating paths have both ends
on one of layers zero and two, since both matchings on layer one
are perfect. On each of zero and two the set of endpoints is
$$
           \mathcal F=\{-i:1\le i\le k\}\cup\{+i:Xi=i\}.
$$
Here use indices $1,\ldots,k$ for the old names. Suppressing the
interiors of the paths gives one matching of $\mathcal F$ on each
layer.

* On layer zero, $N'=B_0$ and $M'=G_0 B_1 G_0$. The latter
  initially pairs $+i,-Xi$. On the four sites over a nontrivial
  $X$ pair $i,l$, independently swapping the signs by $G_0$
  gives either the original crossing or the two same-sign pairs.
  In the latter case it creates one separate alternating circuit
  on the plus sites. In both cases the path pairs $-i,-l$.
  Over an $X$ fixed point $i$ the path pairs $-i,+i$.
* On layer two, $G_2$ is supported on minus sites, so $M'=B_0$
  and $N'=B_2$. The endpoint pairing uses $-Pi,-PXi$ for every
  $X$ pair, and $+i,-Pi$ for each fixed $i$ of $X$. Since
  $PXP^{-1}=Y$, the matching on negative endpoints alone is
  precisely $Y$.
* Each new leaf links the layer-two endpoint $p$ to the layer-zero
  endpoint $S'p$. On site indices this correspondence is $G_2$,
  since $G_2$ preserves $\mathcal F$ and $H_2\le B_0$ fixes it.
  It preserves the layer-two endpoint matching, being any
  submatching of $Y$ on the negative sites.

Thus the closed paths are counted by superposing the two endpoint
matchings using the identity correspondence. Suppressing the
extra positive vertices replaces each path $-i,+i,-Pi$ by a link
$i,Pi$ on negative indices, and $Pi=XZi$ there. This proves
$q=q_*$, independent of both switches. Now $b\ge1$ and $cS'\le2k$,
both sharp simultaneously for the original order. This proves (6).
It also shows that further applications of the same switches do
not change the answer. Indeed $G_1',G_2'$ submatchings of $V$
multiply to a submatching of $V$, and if $H'\le GMG$ then
$GH'G\le M$, so any iteration is still of the form $SHG$.

## Exact effect of insertion I

Suppose the old data $X,Y,Z$ were themselves made by insertion I
from a matching $X_0$ **without fixed points** on the original
names, using distinct insertion arrows of $Z_0$. Put
$Y_0=X_0 Z_0 X_0 Z_0^{-1} X_0$. For each chosen arrow
$l\mapsto Z_0l$ insert $i$ between those two sites under $Z$ and
make it a fixed point of $X$. Then
$$
                      q_*=o(X_0,Y_0).                           \tag{7}
$$
Indeed the old $Y_0$ edge for $l,X_0l$ has endpoints
$X_0 Z_0l,X_0 Z_0X_0l$. In $Y$, the first endpoint is replaced
by $i$ if that insertion was made, and the second endpoint
independently undergoes the same rule. The old endpoint becomes
a fixed point of $Y$. The extra link in (6) joins $i$ to $XZi=X_0Z_0l$.
Thus the modified graph just subdivides the matched edges.
This proves (7) even when both ends of a given edge are changed.
Also $XZ$ subdivides $X_0Z_0$ on those same insertion arrows,
so $c(XZ)=c(X_0Z_0)$.

For the directly universal matching construction cited above,
before insertion there are $12N$ copies of thirty roles.
The [alternating circuit table](short-alternating-paths-in-the-universal-matching.md#reading-the-alternating-circuits)
has two $X_0,Y_0$ circuits on the base, the one with seven
two-step positions in each direction and the one with eight.
Each base circuit lifts to at most $12N$ circuits, since every
lift meets the fibre of any one of its sites. This count needs
no extra colouring or lengthening of the construction. Therefore
$q_*\le24N$ and the optimum in (6) is greater than $121N$
by $j=180N$ and $c(XZ)<35N$. Using also the four role counts
in the matching theorem gives the sharper $c(XZ)=22N$.
Indeed on the $12N$ chamber indices their returns have constant
lengths $2,2,2,3$, hence $6N+6N+6N+4N$ cycles. Thus (6) is at
least $134N+2$ on this subclass.

## Making the input matching perfect

There is a separate local conversion at any old $X$ fixed point
$h$. It preserves the entire group, connected coefficient test,
and cycle equality. Introduce three names $u,v,w$. Let $X'$
agree with $X$ on the other old sites and pair
$$
                     (u,h),\qquad(v,w).
$$
Insert $u,w$ in that order immediately **before** $h$ in $Z$
and make $v$ a new singleton of $Z'$. Put $Q=XZ$,
$Q'=X'Z'$, $Y'=Q'X'(Q')^{-1}$. Then $Q'$ agrees with $Q$
on every old site and has the extra cycle $(u,v,w)$.
Consequently $Y'$ retains all old pairs and all old singletons
except $Qh$, adding
$$
                       (Qh,v),\qquad(w,u).
$$
Since $Q=XZ$ and $QXQ^{-1}=Y$, $Qh$ was indeed fixed in $Y$.
These changes to $Z,Y$ require knowing $h,Qh$ at a single
replacement. The simultaneous operation below needs only the
set of fixed points.

In the new presentation the row at $v$ is
$a_v a_h=a_v$, forcing $a_h=a_u=1$. The row at $u$ gives
$a_w=a_{Z'h}$, which determines $a_w$ and $a_v$ uniquely.
All old pair equations hold exactly as before since the only
altered incoming arrow of $Z$ changes its target from $h$ to $u$,
both labelled one. This includes the case $Zh=h$.

The inserted $u,w$ are in the $Z'$ cycle of $h$, and $v$ attaches
via $Y'$ to the old site $Qh$. Hence transitivity is unchanged.
Both $cZ$ and $cY$ increase by one. The product $Y'(Z')^{-1}$
is obtained from $YZ^{-1}$ by inserting $u$ immediately after $h$,
then $v$ immediately before $Qh$, and adding the singleton $w$.
To see this, $h$ goes to $u$, then $u$ goes to the old image
of $h$ except that any old target $Qh$ is replaced by $v$,
and $v$ goes to $Qh$. This order applies even when the two
insertions hit the same arrow. Thus the third count also
increases by one, as required.

In (6), deleting the extra link $h,Qh$ and replacing it with
the path $h,u,w,v,Qh$ leaves the number of components unchanged.
All other extra links are unchanged since $Q'$ agrees with $Q$
on old sites. The parameters $j,c(XZ)$ increase by two and one
respectively. Hence the minimum budget in (6) increases by one.

Apply this at every fixed point. All replacements commute as
modifications on the old arrows, with disjoint new triples.
The output has a perfect matching, $Y'$ perfect, and
$k'=k+3(k-2j)$ names. Marking the three types of new names suffices
for readback without recording any site image. Remove all new sites
from $Z'$ by bypassing them, and restore each old site paired to
a new site under $X'$ or $Y'$ as fixed. Thus the simultaneous-class
cost is at most $4^{k'}$. More strongly at fixed old coefficients and prescribed
$\operatorname{Fix}(X)$ the new coefficients can also be fixed.
Use $u_h,w_h$ indexed by $h\in\operatorname{Fix}(X)$ and
$v_l$ indexed by $l\in\operatorname{Fix}(Y)$. The map $h\mapsto Qh$
is a bijection of these two index sets. The new $Y'$ pairs $l$
with $v_l$ and $w_h$ with $u_h$, and $Z'$ uses $u_h,w_h$ locally
and fixes all $v_l$. Only $X'$ has to know the bijection for its
pairs $w_h,v_{Qh}$. Thus there are at most $2^k$ input support
choices and the rate comparison also holds directly on named
extensions. For the direct
flag inputs above, $k'<600N$, $X'Z'$ still has cycle lengths at
most 21, and the minimum after the three-layer conversion remains
at least $134N+2$.

## Removing fixed points without adding $XZ$ cycles

Here is a stronger alternative preserving the count of $Q$ cycles.
At a fixed point $h$ of $X$, introduce $u,v,w$ and pair
$$
                       (h,w),\qquad(u,v)
$$
under $X'$. Insert $u,v,w$ immediately **after** $h$ in $Q=XZ$.
Call the resulting permutation $Q'$ and set $Z'=X'Q'$,
$Y'=Q'X'(Q')^{-1}$. Equivalently,

* in $Z$ replace $h$ by $w$ in its old cycle, then add $(h,v)$
  and the singleton $u$,
* in $Y$ retain the old pairs, adding $(u,Qh)$ and $(v,w)$.

These identities follow by following the four arrows
$h,u,v,w$ in $Q'$ and the arrow formerly targeting $h$.
For the old singleton case $Qh=h$ the new $Q'$ cycle
is $(h,u,v,w)$ and the same formulas hold. They also apply
simultaneously at all fixed points. In particular take
$u=u_{Qh}$ indexed by old $Y$ fixed points and $v=v_h,w=w_h$
indexed by old $X$ fixed points. Thus at prescribed
$\operatorname{Fix}(X)$ and old coefficients, both new coefficients
are fixed independently of the solution.

For the group write the pair equation in (1) as
$$
                        a_{QXi}=a_{Qi}a_i.
$$
This follows by using $a_{Zi}=a_{Qi}^{-1}$. Now the row at $u$
gives $a_w=a_v a_u=1$, hence $a_h=1$. The row at $h$ then gives
$a_{Qh}=a_u$. This eliminates the new variables uniquely over
every group. Old pair equations are unchanged since $Q'$ agrees
with $Q$ on all old nonsingleton sources of $X$.

The product $Y'(Z')^{-1}$ is obtained by inserting $w$ immediately
after $h$, then $v$ immediately before $Yh$, then $u$ immediately
before $Qh$ in $YZ^{-1}$. Indeed $h$ now maps to $w$, the old arrow
from $Zh$ instead leads to $v$ and then $Yh$, and the old destination
$Qh$ is replaced by $u$ followed by $Qh$. If $Zh=h$, apply the
indicated insertions successively in that order. For transitivity
the old site $h$ is connected to its replacement $w$ via $v$
and the new $u$ connects to $Qh$. The changes to
$cZ,cY,c(YZ^{-1})$ are $2,1,0$, giving cycle equality again.

In the graph of (6) the link $h,Qh$ becomes the path
$h,w,v,u,Qh$. Hence $q_*$ is unchanged, and the optimum in
(6) increases by **two** per fixed point. Keeping $h$ marked
and marking $u,v,w$ by types recovers the input using first
return of $Q'$ and deleting the new names from $X'$.

For the direct flag inputs this gives perfect matchings on
$k'=k+3(k-2j)<600N$ sites. The old $Q$ cycles had length at most
21 and the fixed points of $X$ there were exactly the insertion
sites in the matching construction. There were at most four
of them on any cycle, by the four per-traversal bounds
$1,2,1,1$ on circuits with respectively $2,2,2,3$ traversals.
Thus $Q'$ cycles have length at most 33. The optimum in (6)
after the three-layer construction is still at least $134N+2$.

[Focused checks](verify_universal_switch_obstruction.py). From the
repository root use
`PYTHONPATH=worklogs python3 -B worklogs/verify_universal_switch_obstruction.py`.
To add the actual universal matching inputs use
`PYTHONPATH=worklogs uv run --offline --no-project --with regina python3 -B worklogs/verify_universal_switch_obstruction.py --flags`.
