# Grids of common cuts in one Schreier order

Use the [four-return mother](two-hamilton-cycles-in-the-four-return-mother.md)
with the hypotheses of the [splice theorem](splicing-common-first-returns-in-the-mother.md).
Products act rightmost first. For every $h\ge1$ there is a passing
action on $8h^2$ sites with $X,Y$ transitive together, a tree choice
$B=X_0A$, and $h^2$ marked sites in a single common cycle intersection
of $D=AY$ and $DX$. In common cyclic order the marks run by rows of
an $h\times h$ array. In the order of the actual cuts in $B$ they
run by columns. Thus every permutation of $h$ occurs by selecting
one mark per row and column. The result also holds for the left
product convention $D,XD$.

## A construction with two colours

Take full cycles $r,\pi$ on $m$ indices. In the circular list
$$
                \ldots,d_i,c_i,d_{ri},c_{ri},\ldots
$$
colour the pairs $(c_i,d_{\pi i})$ with two colours so that each
colour separately is noncrossing. Let $I_b$ consist of the indices
$j$ for which the pair ending at $d_j$ has colour $b$. Write
$T_S=\prod_{j\in S}(c_j\ d_j)$, fixing all other sites. Put
$$
 X=T_{I_0\cup I_1},\qquad Y=\prod_i(c_i\ d_{\pi i}),\qquad
 D=T_{I_0}R,\qquad A=DY,
$$
where $R$ acts by $r$ on the $c$ sites and fixes the $d$ sites.
Thus $D$ inserts $d_j$ just before $c_j$ for $j\in I_0$, and
$F=XD=T_{I_1}R$ does the same for $I_1$. The two main cycles
intersect exactly on the $c$ sites in order $r$.

These data pass. For $D,Y$, each separate $d$ singleton is paired to the
main cycle. These pairs join the singletons to it. The other $Y$
pairs have both ends in the main cycle and are noncrossing in its
order, so their successive right multiplications each split a
cycle. Hence $c(D)=1+|I_1|$ and $c(A)=1+|I_0|$. The same argument
for $F,Y$ gives $c(DX)=c(F)=1+|I_0|$ and
$c(AX)=c(FY)=1+|I_1|$. Both pairs act transitively, giving
transitivity for $(A,D)$ and $(AX,DX)$ by conjugation where needed.
The pair $D,X$ is transitive by construction, as is $A,X$ by the
full order below.

Assign a group letter $z_i$ to both $c_i,d_i$. In the square row
for $s=c_i$ the four factors are
$$
      z_s z_{As}^{-1} z_{Ys} z_{Ds}^{-1}
         =z_i z_{\pi i}^{-1} z_{\pi i} z_{ri}^{-1}.
$$
Indeed $D d_j$ belongs to the $j$th $X$ pair. Pinning one letter
kills them all since $r$ is full. The matching pair $X,Y$ is
transitive since $\pi$ is full. The optional second polygon
$(X,AYA^{-1})$ has as many orbits as $r\pi^{-1}$ has cycles,
since its edges after identifying $X$ mates run from $\pi i$ to $ri$.

## The full order and both conventions for cuts

Choose one representative per cycle of $\sigma=r\pi^{-1}$ and
write $S$ for their set. With $P=XR$ put
$$
               X_0=T_S T_{I_1},\qquad B=X_0 A=T_S P Y.
$$
Here $PY$ acts as $\pi$ on the $c$ sites and $\sigma$ on the $d$
sites. Left multiplying by $(c_j\ d_j)$ for $j\in S$ inserts
the whole $d$ cycle starting at $d_j$ immediately before $c_j$.
Consequently $B$ is full and induces $\pi$ on the $c$ sites.
The pairs of $X_0$ form a spanning tree on $A$ cycles. Indeed
$X_0$ needs at least $c(A)-1$ pairs, and its complement needs
at least $c(XA)-1$ to make $B$ from $XA$. These bounds sum to $m$.

For the splice $A\mapsto W A$ one needs the common order of
$D,DX$. Conjugating $D,XD$ by $D$ gives $D,DX$, so its corresponding
intersection in order $r$ consists of
$$
   h_j=D c_{r^{-1}j}=X F c_{r^{-1}j}
        =\begin{cases}d_j&j\in I_0,\\ c_j&j\in I_1.\end{cases}
$$
Thus the $X$ switch applies to the $F$ **successor** of the old
site. Applying $X$ directly to every old site need not give an
intersection. In $B$ the splice acts by left multiplication by
$X_0 W X_0$, so the corresponding cuts are just before
$$
            X_0 h_j=\begin{cases}c_j&j\in S,\\ d_j&j\notin S.\end{cases}
$$
In particular on any subset of $S$ the two orders are exactly
$r$ and $\pi$ restricted to that subset. For the full list of
cuts, read the representatives in $\pi$ order and expand each $j$
of cycle length $q$ to
$\sigma j,\ldots,\sigma^{q-1}j,j$, using just $j$ if $q=1$.

## A simultaneous grid

Put $k=2h$, $m=k^2$ and index by $(u,v)$ in $\{0,\ldots,k-1\}^2$.
Let $r$ read rows in increasing row index, with the column index
increasing in even rows and decreasing in odd rows. Let $\pi$ read
columns in increasing column index, with the row index increasing
in even columns and decreasing in odd columns. Close both lists
cyclically.

Colour each $\pi$ step between rows $u,u+1$ by $u\bmod 2$.
Colour all steps within one row by $1$, including the closing step.
For one colour the row pairs are disjoint, and the two rows of
each pair have opposite orders. Thus their connecting pairs are
nested. The extra colour-$1$ steps are confined to the two unused
rows $0,k-1$. On row $k-1$ they join successive disjoint pairs of
columns. On row $0$ they do the same with the closing pair around
the others. Within each colour every cell occurs just once, so
replacing each cell by its two consecutive slots $d_i,c_i$ preserves
noncrossing.

Mark the cells $j=(u,v)$ with $u$ odd and $v$ even. Each is in
$I_0$, and
$$
         \sigma(u,v)=(u-1,v+1),\qquad
         \sigma(u-1,v+1)=(u,v).
$$
These are distinct two-cycles as $j$ varies. Choose $S$ to contain
all the marks. On these cells $h_j=d_j=Xc_j$ and $X_0 h_j=c_j$.
Hence the same marked array works in both conventions. In common
order the marked rows occur successively, and in the full order
the marked columns occur successively. Every row interval meets
every column interval in precisely one mark.

For an explicit splice take a second copy with $A'=D$, so its
$A',A'X$ cuts can be the same $h_j$ in row order. Choose
$X'_0=T_{I_1}$ there, giving $B'=P$ and $X'_0 h_j=d_j$.
The second intervals run from $d_j$ up to the next marked $d$ site,
excluding that endpoint. The splice inserts these whole intervals
before the corresponding first-copy $c_j$ in column order.

Selecting marks exhibits many suborders within one action. The
construction itself supplies at most exponentially many actions
at fixed $m$. After fixing $r$, colour the $2m$ slots and give a
noncrossing matching in each colour. Recording opening and closing
bits in each colour determines both matchings, hence $\pi$.
The tree choice also costs at most $m$ bits.

[Independent checks of the permutations, group rows and actual splices](verify_common_cut_grids.py)
