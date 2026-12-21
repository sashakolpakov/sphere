# The exact number of independent parallel insertions

The [common partition test](two-chains-and-five-optional-relations-in-the-four-return-mother.md)
can always be shortened to at most $t$ insertions on its $4t$ original
letters. In fact the two numbers of insertions needed are determined
**before** any additional equations are chosen. This gives the
sharper count
$$
                  B_t\le K^t \sum_{8t-2\le m\le20t-4} S_m .       \tag{1}
$$
The same requirement holds for all five rules. Write $o$ for
joint orbit count. With the notation of that test define
$$
 \begin{split}
 a &= o(EL,CX,CF,FE^{-1}),\qquad
 b = o(p,D,XO^{-1}),\\
 s &= (|EL|+|CX|)/2, \qquad |J|=t-c(J).
 \end{split}
$$
On a pass the group of (1) of that test **before** the added
equations has abelianization $\mathbb Z^{a+b-1}$. The additional
equations can be reduced to
$$
    \boxed{\quad a+s\ \text{from }\pi,V\pi,\qquad
                  b-1-s\ \text{from }U\pi,T\pi.\quad}            \tag{2}
$$
In particular, for simultaneous rules 1, 2 and 3 the first number
counts independent pins and the second counts independent
identifications. A reduced choice still kills the **nonabelian**
group. One can select independent equations over $\mathbb F_2$.

## The rank calculation on a general ternary tree

Use $r$ letters and put $j=|U|=|VT^{-1}|$. Suppose the two pairs
$\pi,U\pi$ and $T\pi,V\pi$ are connected and plane, as in the
[four-list calculation](series-and-parallel-substitutions-in-the-ternary-returns.md).
For a pair $P,Q$ use the nonnegative integer
$$
          d(P,Q)=\frac{|QP^{-1}|+2o(P,Q)-c(P)-c(Q)}2 .
$$
Let $g_1=d(\pi,V\pi)$ and $g_2=d(U\pi,T\pi)$, and put $g=g_1+g_2$.
The bit counts give relative lengths $r-1-j$ for these two pairs.
There are $2j+4$ positive words. Write $k$ for the dimension of
the abelianization over any field. Then
$$
     k\ \ge\ r-(2j+4)+1+o(\pi,V\pi)+o(U\pi,T\pi)=g.                \tag{3}
$$
Indeed each joint orbit of any of the four cross pairs gives
a row dependency by subtracting the two lists on that orbit.
There is just one dependency among these dependencies. Orient
the comparisons cyclically around the four lists. At any position
the coefficients on the four incident comparisons must coincide
for the combination to vanish. The common value is constant along
every cycle and hence globally constant.

## What a single insertion can do

Use either type of parallel insertion. It equates two even values
$E_x=h_xg_x^{-1},E_y=h_yg_y^{-1}$ on a common cycle of each
of the two selected permutations $P,Q$. Use $E_i$ for an even
value in this section only. In the selected lists the old positions
acquire the two permutations $P(x\,y),Q(x\,y)$, with one new
position inserted next to the same old position in both. In the
other pair there is just a simultaneous insertion, using the
representatives in the common partition test. These descriptions
follow by skipping the new position after the conjugation there.
Both original connected plane pairs remain connected and plane.
For connectivity, the expanded square equations imply the old
ones on exactly the same vertex set. If a pair disconnected,
setting the other kind of variable to one would give nonconstant
one-sided orbit values satisfying the old equations, impossible.
The relative lengths for the selected and unselected comparisons
remain $r-1-j$, since $r$ and $j$ both increase by one.

In the selected comparison an old orbit stays connected or splits
into two. In fact every new part of the affected orbit must meet
$x$ or $y$, since only their successors have changed on the old
positions. The selected $g_i$ therefore drops by one or stays the
same, respectively. The other $g_i$ stays fixed.

**A separating step adds no abelian relation.** For $P$ use the
member of $\{\pi,U\pi\}$, and for $Q$ the other member of the
comparison. In additive notation the old letters are
$$
                 z_i=h_{Pi}-h_i=g_{Qi}-g_i .
$$
When the orbit splits, the new part containing $y$ consists in
the $P$ list of the old interval from $Px$ through $y$ and whole
unaffected cycles. The same holds for $Q$. Sum the $z_i$ there
in the two ways. The result is
$h_{Py}-h_{Px}=g_{Qy}-g_{Qx}$. Subtract $z_y-z_x$ to conclude
$E_x=E_y$ on abelianization, integrally.

Thus $k-g$ never decreases. On a pass it ends at zero by (3),
so it must start at zero. The number of nonseparating steps is
exactly $g$, with $g_i$ on each side. All their added relations
must be independent over the field, since they take dimension
$g$ to zero. On the integral abelianization these $g$ relations
generate, because every separating equation follows integrally
from earlier equations. The rational rank is $g$, so the integral
group is free abelian.

## Dropping all other equations over groups

For a fixed common partition take its two transposition lists.
Work over $\mathbb F_2$ and select $g$ independent equations
from the two lists combined. Any chosen subset can be moved
first within its own list. Move a selected transposition $v$
past an unselected $u$ by
$$
                   (u,v)\longmapsto (v,v^{-1}uv).
$$
The selected transpositions are unchanged and both products
are preserved. The transpositions still give the same equality
blocks, since their generated subgroup is preserved. Each new
list still splits the prescribed cycles at every step, by the
total cycle gain. Use the embedded original slots as in the
common partition construction. The two lists can be interleaved
in any order keeping their respective internal orders, since
each leaves the other pair's first returns unchanged. Thus the
selected equations can all be imposed first. Their independence
forces each to lower $g$, giving both plane equalities after
these $g$ steps.

Now every remaining step is redundant even over noncommutative
groups. In a plane comparison $P,Q$ the two positive lists give
potentials $v_i$ with
$$
 h_i^{-1}h_{Pi}=g_i^{-1}g_{Qi}=v_i^{-1}v_{Pi}=v_i^{-1}v_{Qi}
$$
by [plane integration](series-and-parallel-substitutions-in-the-ternary-returns.md#integrating-both-pairs-of-lists).
Consequently $h_i v_i^{-1}$ is constant on $P$ cycles and
$g_i v_i^{-1}$ on $Q$ cycles. Slots on a common cycle of both
already have equal $h_i g_i^{-1}$. All later comparisons remain
plane because their defects cannot increase. Applying the
argument inside the presented group proves the assertion about
normal closures.

## Reading the two counts on the $t$ names

The table in the common partition test shows that $\pi,U\pi$
are connected through the $c$ positions, which $U$ cycles.
For $T\pi,V\pi$, the relative permutation $VT^{-1}$ cycles
the $a$ positions and exchanges $b_i,c_i$. The $T\pi$ arrows
then connect all four types. Both pairs are plane by the chain
equalities.

In the comparison $\pi,V\pi$ all four capital slots of an
index lie together. The index moves are
$$
                   p^{-1}X,\ EW,\ CF,\ F^{-1}X.
$$
Their orbits are exactly those counted by $a$. Indeed
$EWp^{-1}X=EL$, $CF F^{-1}X=CX$ and
$p^{-1}X(F^{-1}X)^{-1}=FE^{-1}$, with the changes reversible.
For $U\pi,T\pi$ the slots $B_i,H_i,G_i,A_{F^{-1}i}$ lie
together. On these indices the moves generate $p,W,XO^{-1}$
by the table, giving $b$ because $W=Dp$.

Here $r=4t$, $j=2t-1$, and the two cycle counts in the first
comparison sum to $c(EL)+c(CX)=2t-2s$. Thus $g_1=a+s$ and
$g_2=b-1-s$ as asserted. Since the reduced presentation has
only $t$ generators, $g=k\le t$ on a pass. Keeping only the
selected insertions leaves at most $5t$ pair names. The same
recovery of the original permutation proves (1).

There is a further immediate restriction. Put $q=o(p,D)$. The
rows of the original $t$-letter system abelianize to
$u_i-u_{Ei}+u_{Fi}-u_{WFi}$. Summing over $Fi$ in any one
orbit of $p,W$ is zero by $FE=pF$. These $q$ dependencies are
independent. Thus
$$
               b\le q\le k=a+b-1
$$
on a pass. For instance if $a=1$, every orbit of $p,D$ must
already be invariant under $XO^{-1}$.

[Verification of the two orbit counts, integral and binary ranks,
and early stopping of the insertions](verify_independent_parallel_insertions.py)
