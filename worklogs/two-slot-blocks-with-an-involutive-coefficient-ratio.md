# Two-slot blocks with an involutive coefficient ratio

Use the [commuting equation](permuting-all-slots-in-the-two-block-involution-action.md#an-alternative-plane-tuple-and-a-commuting-equation)
on $m$ slots. Products act rightmost first. The recorded permutations
satisfy
$$
     TVU=Z_0,\qquad
     c(T)+c(V)+c(U)+c(Z_0)=2m+2 ,
$$
where $Z_0$ cycles the marked set $O$ and fixes the other slots.
The tuple is transitive. Seek $J,\Sigma$ with
$$
              T=\Sigma U J,\qquad [J,\Sigma]=1,
       \qquad \Sigma O=O,
$$
where $O$ has exactly one representative per $J$ cycle. Assume
$$
                       J^2=1,\qquad P^2=1,\qquad P=TU^{-1}.
$$
Thus the blocks have widths one or two. We do not assume
$\Sigma$ involutive. Require the binary pass in the
[one-copy test](permuting-all-slots-in-the-two-block-involution-action.md#group-test-on-one-copy).

**Claim.** Both unknown permutations preserve every $T,U$ component.
On each component $\Sigma$ is the identity, a swap of two width-one
blocks, or a fixed-point-free involution on six slots. In particular
the possible solutions cost only exponentially many choices. This
bound applies to the full group test as well.

## Two kernel arguments

Write $C=\operatorname{Fix}J$, $A=O\setminus C$ and $B=O^c$.
Then $J$ interchanges $A,B$, and $\Sigma$ preserves each of
$A,B,C$. Give $B$ the variables $x_i$, setting $x_i=1$ on $O$.
For $p_i=x_i^{-1}x_{Ji}$ the one-copy test says
$$
                p_{U^{-1}i}\,p_{\Sigma i}
                       =p_i\,p_{U^{-1}Ji}.                       \tag{1}
$$
Indeed the quantity required to be constant on each $J$ cycle is
$x_i p_{U^{-1}i} x_{\Sigma i}^{-1}$, since $T^{-1}\Sigma=J U^{-1}$.
Each assignment $p_{Ji}=p_i^{-1}$ with $p$ trivial on $C$ comes
from exactly one assignment of the $x$.

First take arbitrary binary $f$ constant on $T,U$ components.
Then $p_i=f_i+f_{Ji}$ satisfies (1), since
$p_{U^{-1}i}=f_i+f_{\Sigma i}$ by $\Sigma=T J U^{-1}$.
A binary pass forces $J$ to preserve these components and hence
also $\Sigma$. This step works without $P^2=1$.

Second, put $M=U J U^{-1}=\Sigma^{-1}P$. Every orbit of
$\langle J,\Sigma,M\rangle$ meets $C$. Indeed the square binary
matrix has one variable per site of $B$ and one row per $J$ pair.
The row on $i,Ji$ sums the two expressions
$$
           x_s+x_{\Sigma s}+x_{U^{-1}s}+x_{J U^{-1}s}
                     \qquad (s=i,Ji).
$$
On an orbit missing $C$, sum all its rows. The first two terms
cancel by $\Sigma$ invariance and the last two by $J$ invariance
of the inverse image under $U$. This would be a nonempty row
dependence.

## Paths forced by the fixed sites

Since $P=\Sigma M$ and $P,M$ are involutions, $P$ inverts
$\Sigma$. Both $J$ and $P$ therefore induce involutions on the
set of $\Sigma$ cycles. Each joint orbit has a common cycle
length $d$. Its alternating diagram is a path with one end fixed
by $J$, by the second kernel argument. This includes a one-vertex
path with two fixed ends. A $J$-fixed cycle consists wholly of
$C$ sites, since $J$ interchanges the other two types.

Thus this path contributes at least $d$ fixed sites of $J$.
Fixed sites of $M$ can occur only at a $P$-fixed cycle at the
other end. There $M=\Sigma^{-1}P$ inverts the cyclic shift and
has at most $\gcd(d,2)$ fixed sites, by the equation $2i=b$
modulo $d$. The total fixed-site counts of $J,M$ agree by
conjugacy. Hence every path has exactly one end of each type,
$d\le2$, and the entire final cycle is fixed by $M$.

For $d=1$ the path on slots has $2r+1$ sites, one $J$ fixed point
and one $P$ fixed point. For $d=2$ the two copies of the path join
by a $P$ edge at the final cycle, where $P=\Sigma$. There are
$4r+2$ sites, $J$ fixes the two ends, $P$ is free, and $\Sigma$
reverses the path. In either case the number of marked sites is
one more than the number of $P$ transpositions.

## How the plane tuple restricts the paths

Let $h$ count $T,U$ components, and $t$ count $TU$ cycles meeting
$O$. Then $t\ge h$ by transitivity. If $F$ is the return of $TU$
on $O$, then
$$
 c(V)=c(Z_0(TU)^{-1})=c(TU)-t+c((Z_0|_O)F^{-1})
                   \le c(TU)+|O|+1-2t .
$$
Use $c(T)+c(U)+c(TU)\le m+2h$ in the tuple equality. This forces
$t=h$ and equality in the cycle inequality on every component.

Restrict to a component of size $n$, with $k$ marked sites.
There is just one $TU$ cycle meeting the marks. The cycle
inequality with $U$ inverted gives
$$
       c(P)\le c(TU)=n+2-c(T)-c(U)\le n-k+1.
$$
Thus $k$ is at most one more than the number of $P$ transpositions.
The path counts force exactly one path, with equality throughout.
In particular $TU$ cycles the marked sites and fixes every site of
$B$ in the component.

## The six-site restriction

Take the case $d=2$ with $r\ge1$, so $n=4r+2$ and $k=2r+2$.
In the bipartite incidence graph of the cycles of $U,T$ group the
edges into lists of consecutive $B$ sites in $U$ order followed
by the next marked site. No $U$ cycle consists entirely of $B$,
since $TU$ fixes $B$ and this would isolate that cycle. Each
list $x_1,\ldots,x_l$ has $U x_j=x_{j+1}$ and
$T x_{j+1}=x_j$ for $j<l$, so all its sites have the same
two endpoints. Replacing each list by one edge gives a connected
graph with $k$ edges and $c(T)+c(U)=k+1$ vertices, hence a tree.

No list has length at least three. Otherwise $P x_3=x_1$,
so $U^{-1}x_1=T^{-1}x_3$. This common site belongs to the same
list, as the tree has no parallel edges. It must be $x_l$, and
$T x_l=x_3$ forces $l=4$. But $P x_4=x_2$ then gives
$T x_1=x_4$, isolating the four sites as a component.

Exactly two lists are singletons, since $2k-n=2$. For a doubled
edge write $(b,o)$ with $Ub=o$, $To=b$. A leaf on either side
of a doubled edge would give $P b=b$ or $P o=o$. Hence the tree
is a path with the two singleton edges at its ends. Its length
is even, so the two leaves are on the same side.

* If $T$ fixes the two end sites, the $o$ sites pair among
  themselves under $P$, since $P o=T b$ at a vertex with two
  doubled edges. Each end site pairs under $P$ to the adjacent
  $b$. Thus $\Sigma$, which commutes with $P$ and preserves $O$,
  preserves the set of $o$ sites. Now $Jb=U^{-1}P\Sigma Ub$
  belongs to $B$, impossible.
* If $U$ fixes the two end sites, $P$ preserves $O$, since
  $P o=T b$ is marked and $P$ sends an end to the adjacent $o$.
  The permutation $U$ interchanges the double-edge $o$ sites
  with $B$. Thus $J o=U^{-1}P\Sigma Uo$ is marked. Each such
  $o$ belongs to $C$, of size two. There are $2r$ such sites,
  forcing $r=1$.

The remaining case $d=2,r=0$ is just two width-one sites.
For $d=1$ the identity $\Sigma=1$ determines $J$ from $T,U$.
This proves the claim.

The six-site case occurs even for the full group. Take
$U=(b_0\ o_0\ b_1\ o_1)$ fixing $s_0,s_1$,
$T=\prod_{i=0,1}(b_i\ s_i\ o_i)$, and $\Sigma$ interchanging
the indices on all three types. Take $O=\{s_0,s_1,o_0,o_1\}$,
$Z_0=TU$, $V=1$ and $J$ pairing $s_i$ to $b_{1-i}$, fixing
$o_i$. The two quantities compared in (1) before cancellation,
at $s_i,b_{1-i}$, are $x_{b_{1-i}}$ and
$x_{b_{1-i}}x_{b_i}^{-1}$. Thus every letter is one.

[Checks of the path restriction and six-site exception](verify_two_slot_ratio.py)
