# Two free involutions and one shift in the mother

Use the mother and the four words
$$
     \Pi=\langle x,t,y\mid x^2=y^2=1\rangle,\qquad
             t,\quad xt,\quad ty,\quad xty.                         \tag{1}
$$
Take actions on $2r$ cosets where both involutions are fixed-point-free.
Require the first returns of (1), at all sites with access paths, to
normally generate the point stabilizer. Here we count only actions
where both pairs $(x,t)$ and $(x,ty)$ act transitively and are plane.
These restrictions retain the unrestricted growth question.

Write the permutations of $x,t,y$ as $a,u,D$. Group words run left
to right and permutation products act rightmost first. For each
fixed named plane pair $a,u$ on $2r$ names, with $a$ a perfect
matching, count passing $D$ on those same names subject to these
restrictions. Write $M_r$ for
the maximum. This leaves one free perfect matching among
$(2r-1)!!$ choices. Then for absolute constants $C,c$,
$$
                M_r\le 96r S_{4r},\qquad
                S_N\le e^{cN}\sum_{1\le r\le CN} M_r.             \tag{2}
$$

## Direct proof

Set $v=Du$. In the free mother of the four-matching table
$1,a,u,v$, change generators from $a,u,v$ to $x,t,y$ by using
$x,t,ty$ for the old ones. Pure $a$ returns and returns comparing
$u,v$ are exactly the ambient relations $x^2,y^2$ with all basings,
since there are no fixed points. The remaining four comparisons
are (1), up to inversion and cyclic permutation. This proves
equality of the stabilizer quotients, also for failures.

Every passing table gives at most 48 colour and shore readings per
[unmarked output](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost)
at $4r$ tetrahedra. Each simultaneous conjugacy class gives at most
$2r$ named $D$ for a fixed $a,u$, since the centralizer of a
transitive pair acts freely. This proves the first inequality.

For the converse use the [common singleton normalization](one-common-fixed-site-in-the-double-star-test.md).
Remove the common fixed site $o$ of the two involutions. It cannot
be fixed by $u$ or $v$ by transitivity of the plane pairs on more
than one site. Moreover $u^{-1}o=v^{-1}o$. Suppress $o$ in $u,v$,
joining the arrows through it, and restrict $a,D$. This exactly
undoes the first dummy insertion in the normalization, keeping all
four plane pairs and the full group. The single predecessor of $o$
suffices to reinsert it. The normalization gives at least two sites
left even on its smallest input.

The induced plane pair $a,u$ is a connected rotation system with
a perfect matching on its darts. Its anonymous record costs $O(r)$
bits by a rooted ordered spanning tree and noncrossing pairing of
the remaining slots. Fixing a numbering of each record leaves at
most $M_r$ possibilities. All earlier inverse marks, including the
reinsertion position, cost $O(N)$ bits at $r=O(N)$. This proves (2).

## A single numerical equality and an inverse pairing

For each $a$ pair introduce a letter $z_i=z_{ai}$ and pin one letter
to one. Write $g_i=z_{u^{-1} i}^{-1}z_i$. The exact test for $D$ is
$$
   c(Du)+c(Dua)=r+2,\qquad
   \langle z\mid g_i g_{Di}=1\text{ for all }i\rangle=1 .         \tag{3}
$$
Each pair uses one four-letter equation. No extra connectivity
test is needed in (3). If $(a,v)$ has multiple orbits, use a
different value of $z$ on each orbit, respecting the pin. Since
$u^{-1}=v^{-1}D$, the two factors in $g_i g_{Di}$ cancel. This
contradicts the group test. Hence $(a,v)$ is transitive and the
numerical equality makes it plane. For two transitive plane pairs
the [exact four-letter calculation](a-double-star-of-four-element-orbits-in-the-free-mother.md#recovering-the-unrestricted-count)
applies. A cyclic shift of each row there gives $g_i g_{Di}$.
This proves both directions under the stated restrictions.

In particular choose the pair first and form its fixed list of
directed differences. The construction now asks which partitions
of this list into inverse pairs leave only the constant assignment
in every group, subject to the one cycle count. A family with
$\log M_r/r$ unbounded is sufficient even if it occupies a
vanishing fraction of the perfect matchings.

[Checks of suppression, signed returns and the inverse equations](verify_two_free_involutions.py)
