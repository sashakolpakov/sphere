# The free quotient of four aligned Latin swaps

In the [twisted Latin construction](a-fixed-odd-layer-quotient-with-many-latin-tables.md),
use the slope $d=1$ of the
[reflected completion](arbitrary-primitive-slopes-in-a-reflected-layer.md)
in both sectors of all four odd layers. Here the slope letter is
distinct from the permutation $d$. The actual pinned return quotient
is **free of rank $(n-1)^2/2$**. The proof supplies coordinates for
computing other words in this quotient. A change of slope replaces a
relation, so merely imposing another word on this free group would
require a separate justification.

## The signed names

Use the original $C_0,C_1$ names, and give $A_i,B_i$ the new names
$(-1)^i$ times their old ones. Write $P_{ij}(x,y)$ for the oriented
edge from $A_i(x)$ to $B_j(y)$. At $s=(u,v)$ put
$$
 (p,q)=ds,\quad z=Z(s),\quad w=W(s),\quad w'=W(rs).
$$
We use $S(u,v)=(v,u)$ and $N=-S$. In addition to the identities in
the twisted construction,
$$
 Z(Ss)=-z,\qquad W(Ns)=-w,\qquad W(rNd s)=-w'.
$$
The first two follow from the antisymmetry of $\lambda$ under $S$
and the antisymmetry of $\mu$ under $N$. For the third use
$rNd=Nr$. Both $S$ and $Nd$ are involutions and they commute.

In each odd layer the given reflection exchanges the two signed names
and fixes the $C$ index. The [swap calculation](arbitrary-primitive-slopes-in-a-reflected-layer.md#the-two-swaps)
therefore identifies the two edges to each $C$ at equal signed names
once that pair's diagonal $AB$ edges are pinned. Conversely such an
identification, together with the old triangles, gives the full
$d=1$ calculation. Indeed the potentials of every $K$ triangle and
its reflected mate can be chosen to agree after the swap, by setting
the $C$ potential to one. This gives $\epsilon=1$, $\gamma=1$
and $v_{Ei}=u_i$ in the [one-layer notation](free-group-of-one-reflected-dihedral-layer.md),
hence $e=1$ too. The argument includes the alternating paths, on
which the fixed-end rule already forces the slope letter to one.

Pin equal-name edges of $00,01,10$, a tree per name. This gives
$P_{ij}(x,y)=P_{ij}(y,x)^{-1}$ for these types. Write $a(x,z)$ for
the common edge to $C_0(z)$ from $A_0(x),B_1(x)$ and $b(x,z)$ for
the one from $A_1(x),B_0(x)$. The $K$ triangles give
$$
 P_{11}(-u,-v)=b(-u,z)a(-v,z)^{-1}
                =P_{00}(-v,-u)^{-1}=P_{00}(-u,-v)
$$
by using $Ns$. Thus the fourth diagonal is already one. Write
$c(x,w),h(x,w)$ for the edges to $C_1(w)$ from the equal-name
pairs $00,11$. Using $Ss$ in the same way gives
$P_{10}(-u,v)=P_{01}(v,-u)^{-1}=P_{01}(-u,v)$.

For fixed $z$, the equality $P_{10}=P_{01}$ evaluated through $C_0$
in $K_s,K_{-s}$ gives equality of $a(x,-z)^{-1}b(x,z)$ at
$x=-u,v$. The $M_s,M_{-ds}$ comparison gives it at $x=-p,v$,
since $d(-ds)=-s$. These pairs connect the names by the full $d$
cycle on $Z=z$. Similarly $P_{11}=P_{00}$ through $C_1$ gives
equality of $c(x,-w)^{-1}h(x,w)$ on $(-u,-v)$ in $K_s$ and
$(-p,-q)$ in $M_s$ with $w'=w$. Here the full cycle is $cr^{-1}$
on $W=w$. Consequently
$$
 b(x,z)=a(x,-z)D_z,\qquad h(x,w)=c(x,-w)E_w.
$$
The inverse rule for $P_{00}$ through $C_0$ gives
$D_{-z}=D_z^{-1}$ and its diagonal gives $D_0=1$.
The corresponding rule for $P_{01}$ through $C_1$ gives the same
identities for $E$. Choose the coordinates at one vertex of each
nonzero opposite pair of $C$ names to set all $D,E$ to one.
There remains one coordinate per sign class in each $C$ part.

## A graph on the two sets of sign classes

Write $[z]=\{z,-z\}$. Take edges from $[Z(s)]$ in part zero to
$[W(s)]$ or $[W(rs)]$ respectively in part one, with labels
$$
 m(s)=a(u,z)^{-1}c(u,w),\qquad m'(s)=a(u,z)^{-1}c(u,w').
$$
There is one $m$ edge per orbit of $S,N$ and one $m'$ edge per
orbit of $S,Nd$. Indeed the four paths $C_0\to C_1$ via
$A_0,B_0,A_1,B_1$ in a block have labels
$$
\begin{array}{c|cccc}
 & A_0 & B_0 & A_1 & B_1\\\hline
 K_s & m(s)&m(Ss)&m(-s)&m(Ns)\\
 M_s & m'(s)&m'(Ss)&m'(-ds)&m'(Nd s).
\end{array}
$$
Their equality is exactly the condition that all block triangles
hold after assigning every $AB$ edge through one of the $C$ vertices.
In the reverse direction those assignments coincide between blocks.
The $M_s$ edges of types $00,01,10,11$ use the $K$ addresses
$s,rs,cs,ds$ respectively through $C_0,C_1,C_1,C_0$ respectively.
The diagonal pins and swaps then hold by the equal-name edge formulas.

For each $u$ the only further equation is the cyclic word
$$
          \prod_{s\ \mathrm{in\ one}\ r\ \mathrm{row\ at}\ u}
                         m'(s)m(rs)^{-1}=1.                       \tag{1}
$$
In fact the factors are $a(u,Z(s))^{-1}a(u,Z(rs))$. Starting at
one $a$ per row restores all $a$ by (1) and all $c$ using $m$.
Both tables are Latin, so this is exhaustive. The initial choices
are exactly the remaining coordinate changes at the signed names.
These constructions work in every group, with one root coordinate
fixed, and give mutually inverse assignments modulo the other
vertex coordinates. Thus the graph with (1) presents the pinned
group.

## Elimination

Only diagonal addresses have $Z=0$. On them write $ds=(t u,t u)$
for $s=(u,u)$. Then $t$ is a full cycle and $u\mapsto -t u$ an
involution. The two sets of diagonal edges correspond to pairs or
singletons of
$$
                  u\longmapsto -u,\qquad u\longmapsto -t u .
$$
Each has one fixed point since both reverse the odd cycle $t$.
Their nonfixed pairs form a tree on the rows, since the product is
$t$ and there are $n-1$ edges. A diagonal edge appears exactly once
in each incident row and nowhere else. Root the tree at zero.
Eliminate each nonroot row from the leaves up by solving for its
parent edge, substituting into the parent. At the root solve for
$m(0,0)$, which occurs there only once. This uses all the relations.
The graph is connected initially since any one row visits every
vertex. Each deleted edge has a detour along the rest of its
current relation, so connectivity persists.

Both orbit sets have size $(n+1)^2/4$. For $S,N$ this follows by
counting fixed points. For $S,Nd$, the fixed sets of $S,Nd$ have
$n$ elements each, the latter because $rNd=Nr$. Their product
$-d$ fixes only the singleton on the diagonal, since $Z$ changes
sign. The graph has $n+1$ vertices. After elimination, pinning a
tree therefore leaves
$$
               2(n+1)^2/4-n-(n+1)+1=(n-1)^2/2
$$
independent free letters.

The [checker](verify_four_aligned_latin_swaps.py) performs the
elimination on the twisted tables, assigns noncommuting labels,
reconstructs the original edges and checks the pins, all block
triangles and both reflection sectors.

## Leaving two completions open

There is a second description that allows arbitrary changes to the
$00,11$ completions. Use the two aligned swaps on $01,10$ only. In
the $00$ layer take the old $K,M$ triangles and any added $00$
words. Also impose the added $11$ words on this same layer, with
$A_1(x),B_1(x),C_1(w)$ read as $B_0(x),A_0(x),C_1(-w)$
respectively. Let $G$ be the pinned group of that single layer.
Then the full pinned group is
$$
                           G * F_{(n-1)/2}.
$$
Thus changes restricted to this pair of layers cannot suffice.

Pin the equal-name $01,10$ edges, retaining the labels $a,b$ as
above. Now $P=P_{00}$ need not be skew, and the $K$ comparison
gives $P_{11}(x,y)=P(y,x)^{-1}$. Denote the $00$ edges to $C_1(w)$
from $A_0(x),B_0(x)$ by $c(x,w),f(x,w)$ respectively. Comparing
$P_{11}$ with $P$ through $C_1$ as above, the edges there from
$A_1(x),B_1(x)$ are $f(x,-w)E_w,c(x,-w)E_w$ respectively. The
inverse and diagonal rules for $P_{01}$ again normalize $E$ to
one by $C_1$ coordinate changes. This proves the stated reading
of all $11$ words. The other two $AB$ types now have to be
$$
 P_{01}(u,-v)=c(u,w)c(-v,-w)^{-1},\qquad
 P_{10}(-u,v)=f(-u,-w)f(v,w)^{-1}.
$$
They satisfy the inverse and diagonal rules by the $N$ symmetry
of the arguments with the sign reversal of $W$.

Conversely fix the $00$ solution. On each $Z=z$ line solve
$$
 a(u,z)a(-v,z)^{-1}=P_{01}(u,-v),\qquad
 a(u,z)a(-q,z)^{-1}=P_{01}(u,-q).
$$
These are the pairs of $N,Nd$ acting on that line, with the first
coordinate as index. Their product is the full cycle $d$, hence
the nonfixed pairs form a tree. Opposite readings agree and the
fixed-point equations hold. Choose one initial value by the $C_0(z)$
coordinate. Set $b(v,z)=P(u,v)^{-1}a(u,z)$ using the unique $u$
with $Z(u,v)=z$. The $K$ check at $10$ is
$$
 b(-u,z)b(v,z)^{-1}
   =P(-v,-u)^{-1}P_{01}(u,-v)^{-1}P(u,v)
   =f(-u,-w)f(v,w)^{-1}.
$$
For $M$ replace $(-v,-u)$ by $(-q,-p)$, $P_{01}(u,-v)$ by
$P_{01}(u,-q)$ and $w$ by $w'$, giving $b(-p,z)b(v,z)^{-1}$.
Both last equalities use just the respective $00$ triangles
through $C_1$. The $00,11$ equations through $C_0$ hold by the
definition of $b$ and $Z(Ns)=Z(s)=Z(ds)$. This restores all the
labels and supplies the two required swaps.

The name gauges left by the pins are independent at $A_0(x)$ and
$B_0(x)$, exactly as on the $00$ layer. At $C_1$ the gauges are
common on opposite pairs. To see the free factor explicitly, use a
root in $A_0$ and first normalize a tree of the isolated $00$
graph using separate $C_1$ gauges. Restoring arbitrary coordinates
modulo the common gauges leaves one independent group element per
nonzero opposite pair. All closed words of either remaining layer
are unchanged up to conjugation. The $C_0$ gauges were already used
in restoring $a$. This gives the claimed free product.

In particular in the four-swap case $P$ is an arbitrary skew
labelling of the complete graph on the signed names, pinned on
a tree. Indeed for each $w$ the equations
$c(u,w)c(v,w)^{-1}=P(u,v)$ on the $K,M$ pairs in that line
again use a tree. On $K$ addresses these involutions are
$S,rSr^{-1}$, with product in one order $cr^{-1}$ (here $c$
denotes the column movement). This leaves $(n-1)(n-2)/2$ free
$P$ letters and the $(n-1)/2$ opposite-pair letters. If all
$P$ letters are set to one, $P_{01}(u,-v)$ is just a free
letter indexed by $W(u,v)$ with inverse at the opposite value
and identity at zero.
