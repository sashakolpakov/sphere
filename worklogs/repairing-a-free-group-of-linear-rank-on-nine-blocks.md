# Repairing a free group of linear rank on nine blocks

Use the [three-block reduction of the mother group](a-twisted-square-in-the-three-block-mother-action.md)
and write $D=Y^{-1}=tZt^{-2}$, $W=ZD$, $A=Zt$. On $9m$ names
there are fixed transitive plane coefficients $Y,Z$ and exactly $m!$
solutions $t$ inducing the specified permutation on nine blocks.
Every unmodified return quotient is free of rank $m$.

Deleting the right sides of the same $m$ equations kills the whole
group for **every** solution. Exactly
$$
                     \mathrm{Cat}_m=\frac1{m+1}\binom{2m}{m}
$$
of the $m!$ solutions admit **some** choice of deletions making the
group trivial and satisfying the
[prefix test](restoring-deleted-targets-by-a-prefix-in-the-mother.md).
The fixed set already attains this maximum. Thus one can repair
linearly many independent generators on these cosets, with a sharp
count for all masks in this family.

## The prescribed coefficient action

Use names $j_i$ with block $0\le j\le8$ and index $i$ in a set of
$m\ge1$ letters with fixed full successor $\alpha$. The coefficient
$Z$ preserves the index and acts on blocks by
$$
                  (0\ 7\ 6\ 5\ 1)(2\ 3)(4)(8).
$$
The permutation $D$ acts by
$$
                  (0)(1\ 4\ 2)(3\ 6\ 8\ 7)(5),
$$
preserving indices except for $7_i\mapsto3_{\alpha^{-1}i}$.
Thus $W$ acts by
$$
                      (0\ 7\ 2)(1\ 4\ 3\ 5)(6\ 8),
$$
with just $7_i\mapsto2_{\alpha^{-1}i}$ changing the index.
The actions of $Z,D$ together are transitive, since the long
$D$ cycle visits every index and its orbit under both meets every
block at every index. Also $c(Z)=4m$, $c(D)=3m+1$, $c(W)=2m+1$.

Require $t$ to act on blocks by
$$
                   T=(0\ 4\ 6\ 3\ 2)(1\ 5)(7\ 8).
$$
Write $t(j_i)=(Tj)_{g_j i}$, where the nine $g_j$ are permutations.
All solutions and only the solutions are
$$
 (g_0,\ldots,g_8)=
       (\pi^{-1},\pi^{-1},\pi,1,\pi,1,1,1,\alpha),
                  \qquad\pi\in S_m.                              \tag{1}
$$
Indeed, writing $d_j$ for the index action of $D$ at $j$,
$Dt^2=tZ$ requires $d_{T^2 j}g_{Tj}g_j=g_{Zj}$, where $Zj$
denotes the block action. The rows $3,5,4,8$ force
$g_3=g_5=g_6=g_7=1$. Row 7 forces $g_8=\alpha$. Rows $2,1,0$
give $g_0=g_2^{-1}$, $g_1=g_0$, $g_4=g_0^{-1}$. Row 6 follows.
The index permutation is visible directly on block 2.
Simultaneous conjugation at fixed coefficients can cost at most
$9m$ readings since their joint action is transitive.

## Return words

Use $x_{j,i}$ for the letter at $j_i$. The ordinary rows are
$x_v x_{tv}=x_{Zv}$. Optionally replace the right side by one
at $3_i$ for $i$ in an arbitrary set $I$.

* Rows 4 and 5 force all $x_{6,i}$ and $x_{5,i}$ to be one.
  Row 6 now forces all $x_{3,i}=1$.
* Row 8 forces all $x_{7,i}=1$ and row 7 then gives $x_{8,i}=1$.
* Put $u_i=x_{0,i}$. Rows 1, 2 and 0 give, respectively,
  $$
       x_{1,i}=u_i,\qquad x_{2,i}=u_{\pi i}^{-1},
                     \qquad x_{4,i}=u_{\pi i}^{-1}.
  $$
* The unmodified row 3 is now an identity. Its modified version at
  $3_i$ kills exactly $u_{\pi i}$.

All eliminated values extend every solution uniquely. The group is
therefore free of rank $m-|I|$. In particular the fixed deletion
$I=[m]$ gives the trivial group, with no condition on $\pi$.

## All possible masks

Let $P$ be any deleted rows, and $B=Z(P)$. The prefix $J$ is
formed by closing the paths of the $A$ arrows starting at $B$.
If $J\le W$ every such arrow has both ends on the same $W$ cycle,
and the arrows cannot cross in that cyclic order.

Fix $i$ moved by $\pi$, and set $h=\pi i$. In the unmodified
free solution the letter $u_h$ occurs only at the four targets
$$
                      0_h,\quad 1_h,\quad 2_i,\quad 4_i .
$$
If none is in $B$, the assignment keeping just this one generator
arbitrary still satisfies every modified equation. This contradicts
triviality. The four $A$ arrows are
$$
          0_h\to4_i,\qquad 1_h\to1_i,\qquad
          2_i\to7_h,\qquad 4_i\to5_h .
$$
The first joins a long-cycle site to a short-cycle site. The
second and fourth join distinct short cycles since $i\ne h$.
Thus $J$ must include $2_i\to7_{\pi i}$ for every moved $i$.

On the long $W$ cycle the $2,7$ positions in order are
$$
                2_i,\ 7_i,\ 2_{\alpha^{-1}i},\
                           7_{\alpha^{-1}i},\ldots .
$$
Delete the other positions. Add $2_i$ paired to $7_i$ at all fixed
indices. These pairs are consecutive so they create no crossing.
Consequently **the entire perfect matching** $2_i$ to $7_{\pi i}$
must be noncrossing. Conversely if it is noncrossing, taking
exactly the rows in block 3 gives precisely this matching as $J$,
and the word calculation applies.

There are $\mathrm{Cat}_m$ noncrossing matchings of $2m$ cyclically
ordered positions, by splitting at the partner of the first one.
Each joins unlike types here, since it leaves an even number of
positions strictly between its ends. This proves the exact count.

The [two-name restoration](two-new-names-per-deleted-target.md)
now gives ordinary passing squares on $11m$ sites for these
matchings. In the nine-block construction a fixed common coefficient
pair on the initial $9m$ names retains factorially many choices
before the prefix test. It is the recoverability of the images
at the indispensable targets in the long cycle that restricts
the count to the Catalan number.

[Checks of the coset actions, the free groups and the forced arrows](verify_nine_block_repair.py).
