# Full first generator and full commutator with two changing turns

The [two-turn reduction](two-turns-of-the-commutator-for-all-positive-systems.md)
can make the original $x$ permutation $U$ full as well as the
original commutator. The pure $x$ change need no longer be a
matching. Its inverse is a common noncrossing prefix of $U$
and the full cycle $D$ in (2). All changes split.

Use the same connected plane positive input $(X,V)$ on $n$
occurrences as in that note. In this note require
$$
                    c(X)=c(V)=g
$$
and full rank modulo two of the $X$-cycle by $V$-cycle incidence
matrix (entry equal to the number of common sites). The latter
holds for every passing balanced system by abelianizing the positive
words. Write
$$
         C=XVX^{-1},\qquad F=V^{-1}C,\qquad r=n+1-2g.
$$
Thus $c(F)=r+1$. Products act rightmost first. We use $|p|=d-c(p)$
on $d$ sites.

The output has $q=n+r+6(g-1)$ sites, with one bitmap for recovering
the input. A second version takes $q=n+r+6n$ and needs no bitmap.
In both, putting $j=(q-1)/2$, the ordinary stabilizer quotient is
free of rank $j$. The changes supply exactly $j$ extra relations
by the [excess test](excess-sheet-changes-and-the-first-return-group.md),
giving precisely the initial group, without abelianizing that group.

## Choosing which sites to expand

The pair $X,F$ is transitive. Indeed a binary vector $w$ constant
on their orbits is fixed by $X$ and $F X=V^{-1} X V$ in permutation
matrix notation. Both $w$ and $Vw$ are therefore constant on
$X$-cycles. Their sums agree on every $V$-cycle. The incidence
rank gives $w=Vw$, so $w$ is also fixed by $C$. Connectivity of
$V,C$ makes $w$ constant.

Take a spanning tree in the incidence graph of $X,F$, with sites
as edges. At every $F$-vertex list its incident tree sites in
$F$ order, starting with any one, called its anchor. There are
$g-1$ nonanchor sites altogether, by the edge count of the tree.

Let $I$ be the set of these nonanchor sites. Alternatively take
all $n$ sites as $I$. Put $m=|I|$. The constructions below work for
any superset of the nonanchor sites.

## Positive expansion at a site

At each $i\in I$, independently, with initial letter $z$ there,
replace its occurrence by $z y_i z$ using a fresh letter $y_i$
and add the word $z y_i$. This leaves the group unchanged by
eliminating $y_i=z^{-1}$. Use these names for the occurrences.
$$
             (i,u_i,k_i)\ \text{in the old word},
             \qquad (l_i,v_i)\ \text{in the new word}.
$$
Let $X_1$ be the resulting word order. For $V_1$ replace $i$
in its old rotation by $i,l_i,k_i$, and use $(u_i\ v_i)$ on the
fresh letter. Put $C_1=X_1 V_1 X_1^{-1}$, $F_1=V_1^{-1}C_1$.
The new numbers of sites, letters and excess edges are
$$
              n_1=n+4m,\qquad g_1=g+m,\qquad r_1=r+2m .
$$

In $C_1$ each old $X i$ for $i\in I$ is replaced in its rotation
by $u_i,v_i,X i$ and there is a separate transposition
$(k_i\ l_i)$. This follows by applying $X_1$ to the rotations
of $V_1$. Thus in the new incidence graph each $k_i,l_i$ is a
parallel pair from the old source star of $i$ to a fresh target
star. Each $u_i,v_i$ is a parallel pair from a fresh source star
to the old target star of $X i$.

For any old arrow $t\to Ft$, set $i=X^{-1} C t$. Its replacement
in $F_1$ is
$$
                t \longrightarrow v_i \longrightarrow
                       k_{Ft} \longrightarrow Ft,              \tag{1}
$$
omitting each new site whose subscript is outside $I$.
Indeed $C_1$ goes from $t$ to $u_i$ if present and otherwise to
$Ct$. The inverse $V_1$ sends $u_i$ to $v_i$, and sends $Ct$
to $k_{Ft}$ if present and otherwise to $Ft$. Also $C_1 v_i=Ct$
and $V_1^{-1} C_1 k_{Ft}=Ft$ whenever those new sites occur.
The $u_i,l_i$ are fixed by $F_1$. Hence
$c(F_1)=r_1+1$ and the expanded positive rotation is connected
and plane.

## Joining the words without disconnecting the turns

First use the product $h$ of the disjoint swaps $(t\ v_i)$ in
(1), one for each $i\in I$. In $F_1h^{-1}$ this cuts off every
$v_i$ as a fixed point. The old $F$-cycles are now just expanded
by inserting $k_s$ immediately before each $s\in I$. In $hX_1$
each swap joins a fresh word to one old word, leaving $g$ cycles.
The site $k_s$ still belongs to the old word containing $s$.
Also $h$ preserves every $C_1$-star as a set, since $t$ and $v_i$
both belong to the old target star of $C t=X i$.

For each list of tree sites at an $F$-vertex use the cycle on
the same list with each $s\in I$ replaced by $k_s$. Let $b$ be
the product. These cycles are disjoint and $|b|=g-1$. They are
subcycles in order on distinct cycles of $F_1 h^{-1}$. Consequently
multiplication on the right by $b^{-1}$ increases the cycle count
by $g-1$. For a selected list this cuts the containing cycle into
the intervals between successive selected sites.

On the other hand $b h X_1$ is full. After $h$ its $g$ word
classes are joined by the chosen tree. More explicitly, replace
each $F$-vertex of the tree by a star of transpositions from its
anchor to its other incident sites, ordered to give its cycle of
$b$. On the $g$ word classes these edges form a tree. Each such
multiplication joins two different current cycles.

We also need the incidence graph of $V_1$ and
$$
                     B_0=b h C_1 h^{-1} b^{-1}
$$
to stay connected. Regard a site as an edge from its $V_1$-star
to its $C_1$-star. The first swaps preserve these endpoints.
Conjugating the target rotation by $b$ transfers the target of
each selected edge to the source of the next edge of its list.
Every $k_s$ has the untouched parallel edge $l_s$. Thus the
old endpoints of each such edge stay connected. The only other
possible selected edge of a list is its anchor $t$, if unexpanded.
For a list $(t,k_{s_1},\ldots,k_{s_d})$ the old target of $t$
is now joined to the source of $k_{s_1}$. Follow $l_{s_1}$ to
its target and the transferred edge to the source of $k_{s_2}$,
and continue, finally reaching the old source of $t$. For a list
of length one there is no change. This recovers paths between
both old endpoints of every edge, proving connectivity.

## The two changes

Take any spanning tree of the last connected graph. For each
of its $r_1$ other edges $s$ add a site $s'$ fixed by $X_1,V_1$
and all existing permutations. Set
$$
 \begin{split}
           e&=\prod_s(s\ s'), & a&=e b h,\\
           U&=a X_1, & B&=U V_1 U^{-1}=e B_0 e^{-1},\\
           D&=B V_1^{-1}, & q&=n_1+r_1.
 \end{split}                                                   \tag{2}
$$
The permutation $U$ is full by inserting these new sites into
the full cycle $b h X_1$. The $V_1,B$ graph is a tree as in the
two-turn reduction. Thus $D$ is full too, and
$c(V_1)=g_1+r_1=(q+1)/2$. On these $q$ sites,
$$
                 |a|=m+(g-1)+r_1=(q-1)/2=j.                   \tag{3}
$$
Indeed the factorizations give this upper bound and $U=a X_1$
full gives the lower bound since $c(X_1)=g_1+r_1$.

Finally
$$
 \begin{split}
       c(a^{-1}D)
          &=c(V_1^{-1} C_1 h^{-1} b^{-1} e^{-1})\\
          &=r_1+1+m+(g-1)=j+1 .
 \end{split}                                                   \tag{4}
$$
The initial $r_1+1$ counts cycles on $n_1$ sites. The increases
come from the splits just proved, and the last swaps simply insert
the $r_1$ new sites. Thus $a$ is a prefix of both $D$ and $U$.

Apply the two-turn construction with generator permutations $U,V_1$
and changes $a^{-1}$ at the pure $x$ turn and $D$ after the positive
$y$ in $xyx^{-1}y^{-1}$. The plane proof there uses only
$|a|+|a^{-1}D|=q-1$ with $D$ full. The pure $x$ return splits $j$
times since $a^{-1}U=X_1$ has $j+1$ cycles. The commutator splits
$q-1$ times. The same tree elimination of the $y$ labels identifies
the modified group with the positive one on $X_1,V_1$, which reduces
to the input by the fresh relations. This proof does not require
$a$ to be an involution.

## The ordinary group before the changes

Pin a spanning path of $U$. The pure $x$ return kills its remaining
label. Write $v_i$ on $y$ arrows. There are pure products on $V_1$
and just one commutator return. Set
$$
             K=U^{-1}V_1U,\qquad W=V_1^{-1}K .
$$
Since $W$ is conjugate to $D^{-1}$ it is full. Thus the incidence
graph of $V_1,K$ is connected and its two star counts give $q+1$
vertices on $q$ edges, so it is a tree.

One step of the ordinary commutator reads $v_{U i}v_{W i}^{-1}$,
moving first by $K$, then by $V_1^{-1}$. Assign these two factors
as labels to their respective steps. The $K$-cycle products are
the $V_1$ products transported by $U$, and the $V_1^{-1}$ products
are the inverse readings of the pure products. Therefore both
systems of labels are differences of site potentials. They may
use the same potentials by propagating along the incidence tree,
starting with the potentials on one star and matching each new
star at its single site with its parent. The commutator return
thus cancels identically. Each pure $V_1$ product eliminates one
of its own letters, leaving the ordinary free group of rank
$q-c(V_1)=j$.

## Recovery

The two-turn inverse recovers $X_1,V_1$ and deletes the final
$r_1$ added sites. The expanded pair has connected incidence graph
for $V_1,C_1$, so a common fixed point is impossible except in the
one-site input, handled separately. If just the $g-1$ sites were
expanded, mark the old sites by a bitmap. The first returns of
$X_1,V_1$ to those sites recover $X,V$.

For uniform expansion, fresh letters have degree two and old
letters have degree divisible by three. Fresh words have length
two and old words have length divisible by three. Within each
expanded old word the sites immediately before fresh letters are
precisely its old sites $i$. Thus there is no bitmap cost. In
particular for fixed $q$ the number of uniformly expanded passing
input classes is at most $576q S_{24q}$ as in the two-turn
reduction, and the same bound times $2^q$ suffices in the shorter
version. Both recoveries retain the exponential-growth equivalence
for the balanced positive input family.

[Permutation, ordinary word and recovery checks](verify_full_first_commutator.py)
