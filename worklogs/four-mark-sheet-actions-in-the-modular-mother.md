# Interleaving the sheets of a four-mark action in the modular mother

In the [modular mother](one-return-in-the-modular-mother.md)
$\mathcal M=C_2*C_3$ take the [paired orders](two-systems-of-interval-words-in-the-modular-mother.md)
over the base
$$
                   P_*=(x,r,y,v),\qquad Q_*=(x,y,r,v).
$$
Red exchanges $x,y$ and blue exchanges $r,v$. Lift each of the four
marks to a block of $d$ sheets. The two successor permutations and
both pairings preserve this system of blocks, with the prescribed
action on the blocks. Every pairing can move between copies.
Both successors must be full. Count simultaneous classes with the
four roles specified.

There is an exact description of all passing lifts by subgroups of
a free mother of rank five. Permutations act rightmost first.
Take
$$
  F=\langle c,h,D,L,f\rangle,\quad u=Lf,\quad
  M=h u^{-1}c D^{-1}u,\qquad s=ch,\qquad t=DM.
$$
Take index-$d$ subgroups $H$ up to conjugacy in $F$. Require $s,t$ to
act by full cycles and require
$$
 H=\big\langle H\cap a\langle w\rangle a^{-1}:
                     a\in F,\ w\in\mathcal W\big\rangle ,
 \qquad
 \mathcal W=(c,h,f,f^{-1}s,\ D,M,L,L^{-1}t).                  \tag{1}
$$
Thus the test uses eight fixed words on the Schreier graph.
Write $I_d$ for this count. Then $I_d$ is exactly the number of
passing lifts with roles. In particular
$$
                   I_d\le 4 E_d .
$$
Indeed one choice of phase in $P$ recovers the roles, and $E_d$
counts the unlabelled paired orders. The [gap compression](removing-unmarked-gaps-from-two-full-orders.md)
and [three-involution realization](two-full-orders-and-three-involutions-in-the-modular-mother.md)
give $E_d\le 2^{16d}\,96\cdot24(768d) S_{768d}$.
Unbounded $\log(1+I_d)/d$ therefore suffices for the sphere bound.
The [three-factor formula](the-product-of-three-rotations-on-four-mark-sheets.md)
separates the registration of the cycles and gives two positive
word tests in a special case.

## Reading the permutations

Use $i$ to label an $x$ mark. Write the successive quadruples in $P$
as $x_i,r_i,y_i,v_i$ with next quadruple indexed by $si$. Define
$h i$ by the partner $x_{h i}$ of $y_i$, and $f i$ by the $x_{f i}$
immediately after the partner of $r_i$ in $P$.
Put $c=sh^{-1}$. The relative permutation $\gamma=P^{-1}Q$ induces
$(x,r,y)(v)$ on the four blocks. Having $2d$ cycles requires every
return to be identity. Thus $Qv_i=Pv_i=x_{si}$.

Write $t$ for the fourth power of $Q$ on $x$ marks, let $x_{M i}$
be the partner of $Qx_i$, and put $Q^2 r_i=x_{u i}$. Then
$D=t M^{-1}, L=u f^{-1}$ and the quadruples in the two orders are
$$
\begin{array}{c|cccc|c}
 &1&2&3&4&\text{next index}\\\hline
 P & x_i&r_i&y_i&v_i&si\\
 Q & x_i&y_{h^{-1} M i}&r_{u^{-1}t i}&v_{s^{-1}t i}&ti.
\end{array}
$$
Following $\gamma$ from $x_i$ gives
$$
 x_i\longmapsto r_j\longmapsto y_k
        \longmapsto x_{u^{-1}D h k},
 \qquad j=h^{-1}M i,\quad k=s^{-1}u j .
$$
The return is identity precisely for $M=h u^{-1}c D^{-1}u$.
This proves the inverse formulas in both directions. Naming the $x$
marks is the only freedom and amounts to simultaneous conjugation.

## Why the four cycle equalities follow

Write $\nu$ for cycle count. For the four pairs
$$
        (c,h),\quad(f,f^{-1}s),\quad(D,M),\quad(L,L^{-1}t)       \tag{2}
$$
each sum of cycle counts is at most $d+1$ since the product is full.
Equality in each is precisely the four noncrossing requirements.
For instance on alternating ends $a_i,b_i$ in a full order $S$ of
indices, with $b_i$ paired to $a_{J i}$, the two return permutations
after exchanging partners and advancing are $J$ and $SJ^{-1}$.
Their cycle sum is $d+1$ exactly for noncrossing. In the table, the
four $J$'s are $h,f^{-1}s,M,t^{-1}Lt$ in the order of (2).

The free stabilizer has rank $4d+1$. The number of return rows is at
most $4d+4$. Over the binary field the rows have at least three
independent dependencies. Summing all returns for a word gives its
letter counts modulo two on every sheet. The first two pairs in (2)
have the same sum, as do the last two. Also the first and third
have the same sum since $DM$ and $ch$ agree in abelianization.
The three comparisons are independent as row dependencies since
the four sets of rows are nonempty and disjoint as lists. Thus (1)
forces all four equalities.


## The residual group in $d$ letters

Assume the four equalities. Make $M$ an independent arrow and
impose its defining word on every sheet. A labelling of the
Schreier arrows by any group is read in traversal order, reversing
a label on a reverse traversal. Normalize on a spanning tree.
Killing all first returns of a pair in (2) makes its arrow labels
differences of site potentials. Indeed the two families of cycles
have incidence graph a tree with $d$ edges and $d+1$ vertices by
transitivity and equality. Integrate around each cycle separately
and match the initial values along that tree. Two pairs with the
same full product have the same potentials up to a common left
factor since the product visits all sites.

Consequently one may set all labels on the first two pairs to 1,
and use labels $z_i^{-1}z_{a i}$ for arrows of the last two pairs
$a$, with one $z$ pinned to 1. This gives the whole group
presentation, since the integration is reversible. Reading first
$M$ and then the inverse of its defining path gives one row per site
$$
        z_i^{-1}z_{M i}\, z_{f j}^{-1}z_{u j}\,
          z_{D^{-1}u i}^{-1} z_{f i}=1,\qquad j=h^{-1}M i .      \tag{3}
$$

Now use the [relative-cycle equations](two-systems-of-interval-words-in-the-modular-mother.md#from-gaps-to-marks)
on the two lists. Write $z_i$ at $x_i$. Pair equality and the fixed
returns at $v_i$ put $z_{h i}$ at $y_i$, $z_{s i}$ at $v_i$, and
$z_{f i}$ at $r_i$. Around $(x_i,r_j,y_k)$ the three ratios are
exactly (3), using $h k=D^{-1}u i$. This proves equality of the
residual groups including the order of all factors. In particular a
pass of either test gives a pass of the other.

## A smaller equation inside (1)

For $h=D=1$ one has $s=c,\ t=u^{-1}s u$. Set
$\tau=uLu^{-1}$. The variable $u$ must satisfy
$$
                         u^2=\tau u f .
$$
The two remaining noncrossing tests are that $f,\tau$ each lie on
a shortest transposition path from the identity to $s$. The red
letter at $x_i$ occurs inverted at $y_i$. For the blue interval
starting at $r_i$ the first product is $p_i^{-1}$, where $p_i$
is that red letter. In the second order it is $p_{u i}p_{f i}^{-1}$
after cancellation. Thus the presentation is
$$
                    p_i p_{u i}=p_{f i} .
$$
This recovers the connected [moving braid comparison](two-permutations-and-the-moving-braid-relator.md).
Indeed in the free group on $f,u$ put $a=f,b=u f^{-1}$. Then
$\tau=(ba)b(ba)^{-1}$ and $a\tau^{-1}=aba(bab)^{-1}$.
The signed rows can also be used when $f,u$ have several joint
orbits, independently on each orbit.

Even the binary test requires $\langle f,\tau\rangle$ to have
the same orbits as $\langle f,u\rangle$. Given any binary function
$w$ invariant under $f,\tau$, put $p_i=w_i+w_{u i}$ in additive
notation. The permutation equation gives $p_i+p_{u i}=p_{f i}$.
Triviality forces $w$ invariant under $u$. This prevents combining
independent solutions by freely exchanging their orbits.

On six sites in numerical order one can fix
$f=(0\,5)(1\,4)(2\,3)$ and $\tau=(0\,1\,3\,4)$.
Both $u=(1\,2\,3\,5\,4)$ and $u=(0\,2\,1\,4\,5)$ solve the same
equation and pass by single-letter eliminations. This is a local
ambiguity. Its iteration on separate copies alone gives at most
two choices per copy.

[Checks of the eight words, signed rows and inverse](verify_four_mark_sheet_actions.py)
