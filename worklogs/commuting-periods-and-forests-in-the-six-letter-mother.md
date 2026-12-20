# Commuting periods and forests in the six-letter mother

In the [eight-return free mother](eight-returns-without-full-cycles-in-the-free-mother.md)
write products rightmost first and take a transitive action on
$n\ge1$ names. The defining relation and return words are
$$
 a=e c^{-1} f b^{-1}d,\qquad
             a,\ c,\ ba,\ bc,\ d,\ f,\ fe,\ ed.
$$
Let $G$ be a point stabilizer modulo the normal closure of all
based first returns. In this note
$$
            s=cba=1,\qquad t=fed=1                               \tag{1}
$$
as permutations. Neither triple needs to be transitive. The number
of simultaneous conjugacy classes with $G=1$ in this sector is
**at most exponential in $n$**. The proof gives the entire group
whenever its rational character dimension is zero.

## The test

Put $W=fa$, $V=cd$. These commute under (1). Write $\nu$ for
cycle count and $o(x,y)$ for the number of joint orbits. Use the
following three sets of blocks:
$$
 \mathcal A=\operatorname{Orb}(a,f),\qquad
 \mathcal B=\operatorname{Orb}(c,d),\qquad
 \mathcal O=\operatorname{Orb}(W,V).
$$
Form a graph $L$ on their disjoint union. Each $W$ cycle joins its
$\mathcal A$ block to its $\mathcal O$ block and each $V$ cycle joins
its $\mathcal B$ block to its $\mathcal O$ block. It is connected
by transitivity, since $b,e$ are words in the other letters.
Write $\theta=|\mathcal O|$.

Call a pair $(x,y)$ a forest pair when its incidence graph on the
two sets of cycles with one edge per name is a forest. Write
$$
 \begin{aligned}
  b(x,y)&=n+o(x,y)-\nu(x)-\nu(y),\\
  \delta(x,y)&=n+2o(x,y)-\nu(x)-\nu(y)-\nu(yx).
 \end{aligned}
$$
The first is the incidence cycle rank and the second the plane
defect. Both are nonnegative. A plane pair has zero defect on
each joint orbit.

The following four conditions are equivalent **together** to
$\operatorname{Hom}(G,\mathbb Q)=0$.

1. $L$ is a tree.
2. $(a,f)$ and $(d,c)$ are plane pairs.
3. The $\mathcal A$ edges of $L$ admit a matching covering
   $\mathcal O$, and so do the $\mathcal B$ edges separately.
4. $(a,c)$ and $(f,d)$ are forest pairs.

On $O\in\mathcal O$ the lengths of $W$ and $V$ cycles are constant,
say $m_O$ and $k_O$. Under the four conditions,
$$
                  G\cong\mathop{*}_{O\in\mathcal O}
                    C_{m_O k_O/|O|}.                              \tag{2}
$$
Thus triviality requires in addition that every orbit be a
rectangle. This means $(W,V)$ acts by the two coordinate shifts
on $\mathbb Z/m_O\times\mathbb Z/k_O$. The [connected two-tree
case](two-pairs-of-incidence-trees-in-the-six-letter-mother.md)
is recovered when both shifts are full on the same orbit.

## Reading the labels

Give each arrow a group label, reading products in traversal order.
Impose the defining relation at every name and every first-return
product. Gauge changes act by multiplying the label of an arrow
$i\to j$ on the left by $h_i^{-1}$ and on the right by $h_j$.
Fix the gauge at one base name. Equivalently one can use these
changes to pin any spanning tree. This is the Schreier presentation
of $G$.

As a labelled identity the defining relation becomes
$$
                t V^{-1} W = W V^{-1} s .                        \tag{3}
$$
Indeed the two sides simplify to $fe c^{-1} f a$ and $fa d^{-1}ba$.
We may use $s,t$ in place of $b,e$ since $b=c^{-1}s a^{-1}$,
$e=f^{-1}t d^{-1}$. In particular the four other returns besides
$a,c,f,d$ are
$$
                c^{-1}s,\quad c^{-1}s a^{-1}c,\quad
                t d^{-1},\quad f^{-1}t.
$$
With (1) and rational additive labels, write $S_i,T_i$ for the
labels on $s,t$. Given the pure returns of $a,c,f,d$, the four
other returns require exactly that $S$ sum to zero on each $a$
and $c$ cycle, and $T$ sum to zero on each $f$ and $d$ cycle.
These are the two incidence circulation spaces of dimensions
$b(a,c)$ and $b(f,d)$. The labels are gauge invariant because
$s,t$ fix every name. Over every group, if both incidence graphs
are forests then all $S,T$ labels are identity. Indeed each cycle
equation with all but one such label equal to one kills that last
label by the pure returns. Peel the two forests at leaves.

## Counting rational characters

First set $S=T=0$ in additive notation. Then $W,V$ commute also
on labels. Let $w_i,v_i$ denote their outgoing labels. The exact
condition for $w$ to come from labels on $a,f$ with their pure
returns zero is zero sum on each $\mathcal A$ block. Indeed $w_i$
is the $a$ label at $i$ plus the $f$ label at $ai$. The two
zero-sum spaces are spanned by differences of names on individual
cycles of $a$ and $a^{-1}fa$. Their sum is spanned by differences
on each joint orbit, giving the assertion. The dimension of the
kernel is $b(a,f)$ by subtraction. The corresponding assertion
for $v$ has kernel dimension $b(d,c)$.

First impose zero periods for both commuting shifts. They are then
gradients on each $O$ whenever their two periods generate the
stabilizer lattice up to finite index. This always holds over
$\mathbb Q$, since $(m_O,0),(0,k_O)$ span a finite-index subgroup
of that lattice. Indeed a closed product is a homomorphism from
the stabilizer lattice by commutation. Thus a gauge makes $w,v$
zero. The remaining gauge freedom has dimension $\theta-1$,
constant on each $O$ with the base value fixed. It acts freely
by transitivity. This part of the character dimension is
$$
 b(a,f)+b(d,c)-\theta+1
      = b_1(L)+\delta(a,f)+\delta(d,c).                          \tag{4}
$$

For nonzero periods, each $W$ cycle in $O$ has the same sum
$P_O$ by commutation and transitivity there, and likewise all
$V$ cycles have sum $R_O$. The exact constraints are
$$
                    E_{\mathcal A} P=0,\qquad E_{\mathcal B} R=0 ,
$$
where $E_{\mathcal A}$ counts the edges of $L$ by $\mathcal A$
row and $\mathcal O$ column, and similarly for $\mathcal B$.
Sufficiency follows by taking constant values $P_O/m_O,R_O/k_O$
on each orbit and using the zero-sum description above.

In particular a pass requires $L$ to be a tree by (4). In that
case each matrix has rank equal to the largest matching size
on the corresponding forest. A nonzero minor requires a matching.
Conversely the two endpoint sets of a matching give a minor
with exactly one permutation term, since two perfect matchings
would give an alternating cycle. Let $h_{\mathcal A}$ and
$h_{\mathcal B}$ count the uncovered $\mathcal O$ vertices in
the two maximum matchings.

With $L$ a tree, **every** pair of admissible circulations $S,T$
also lifts to a rational character. To see this for $S$, put
its $W$ cycle sums on the edges from $\mathcal A$ to $\mathcal O$
and its $V$ cycle sums on the edges from $\mathcal O$ to
$\mathcal B$. This is a circulation by the zero sums on $a,c$
and the two counts of each total on $O$. Thus every edge sum
is zero. The same argument uses $f,d$ for $T$.
In (3) take $v=0$. We need
$$
              w_j-w_{V^{-1}j}=S_j-T_{V^{-1}Wj}.
$$
The right side sums to zero around each $V$ cycle, so a solution
exists. It also sums to zero around each $W$ cycle, so the $W$
cycle sums of $w$ agree within each $O$. Subtract a constant on
each $O$ to make them all zero. The resulting $w$ lifts to $a,f$
by the zero-sum condition.

Consequently the exact rational dimension for a tree $L$ is
$$
  \delta(a,f)+\delta(d,c)+h_{\mathcal A}+h_{\mathcal B}
                                 +b(a,c)+b(f,d).                   \tag{5}
$$
This proves the four tests.

## Recovering the full quotient

Assume the four tests. We have already seen that the $s,t$ labels
are identities in every group. Thus it suffices to label $a,f,d,c$
with trivial pure returns and commuting labelled $W,V$.

We use the following plane pair fact. For a transitive plane pair
$x,y$ with all pure returns trivial, triviality of all but one
$yx$ cycle product implies triviality of the last and a common
potential for $x,y$. Integrate the two sets of pure returns separately
as $p_i^{-1}p_{xi}$ and $q_i^{-1}q_{yi}$. On the incidence graph
orient each edge $i$ from its $y$ cycle to its $x$ cycle with
label $q_i p_i^{-1}$. With rotations $x,y$ the circuit products
are conjugates of the $yx$ cycle products. Indeed after crossing
$i$ to $x$, cross $xi$ backwards, then $yxi$ forwards. Pin a tree
of this graph. Its complement connects the circuits, since a cut
of circuits supported on tree edges would give a nonempty even
subgraph of the tree. Plane equality makes the complement a tree
on the circuits. Peeling toward the unchecked circuit kills all
its edges. Thus all incidence labels are gradients. Adjusting the
two initial potentials by left constants per cycle gives a single
potential, as asserted.

On each $O$ all $W$ cycle products are conjugate by the commuting
labels, so killing one kills all. Apply the plane fact to each
$\mathcal A$ block, using the matching covering $\mathcal O$.
Among the still needed $\mathcal O$ vertices there is a matched
$\mathcal A$ vertex with just one such neighbour. Otherwise follow
from a matched vertex to a different still needed neighbour and
then to its match. This would give a cycle in the forest. The plane
fact kills the last $W$ cycle at that vertex. Continue until every
$W$ cycle product is one. Apply the same proof to $V$ at
$\mathcal B$. Thus every $\mathcal A$ block has common potentials
for $a,f$, and every $\mathcal B$ block for $d,c$.

It remains to describe the freedom in these labels up to gauge.
Choose an origin in each $O$ and a spanning tree of its $W,V$
arrows. With these arrows normalized on the tree, the labelled
commutation and the pure period relations on $O$ give exactly
a homomorphism from
$$
 \Lambda_O/\langle(m_O,0),(0,k_O)\rangle,\qquad
 \Lambda_O=\{(i,j)\in\mathbb Z^2:W^iV^j\text{ fixes the origin}\}.
$$
Indeed any based walk has the same label as the word with the
same coordinate sums, by commutation. Conversely read each arrow
on the loop obtained using the chosen tree paths and evaluate its
coordinate sums by the homomorphism. This recovers the normalized
arrows. The quotient is cyclic of order $m_O k_O/|O|$. It is
the kernel of the orbit map from $\mathbb Z/m_O\times\mathbb Z/k_O$
to the translations of $O$, and it injects into each cyclic
factor by minimality of the other period.

There are no further relations between these orbit groups. Given
the normalized $W,V$ labels, integrate $W$ separately on every
$W$ cycle and $V$ on every $V$ cycle. This leaves one initial value
per edge of $L$. The resulting potentials on the $\mathcal A$ and
$\mathcal B$ blocks give exactly the required labels by taking
differences on $a,f$ and $d,c$. Their products telescope to the
prescribed $W,V$ labels. Conversely all solutions arise this way
by the plane fact. The potentials on each block admit one common
left multiplier, and the remaining gauge is one right multiplier
per $O$, conjugating that orbit's normalized labels. Pin the
multiplier at the orbit of the base name. Setting the initial
value on every edge of $L$ to the identity determines all the
other multipliers uniquely by traversal of the tree. This gives
independent homomorphisms from the displayed cyclic groups, with
no residual conjugation. These changes of generators and gauges
are reversible over every target group and prove (2).

## The exponential count

Root $L$ and put an order on its incident edges at each vertex.
At an $\mathcal A$ or $\mathcal B$ vertex use any rooted traversal
of the plane pair to order its product cycles by first visit.
At $O$ use the coordinate order of the rectangular grid from a
chosen origin. Store the ordered rooted tree, marking the port
to the parent among the local orders, and the three vertex types.
This costs exponentially many choices because $L$ has at most
$2n$ edges. The sizes of the blocks cost the same by compositions
of totals $n$ on each of the three sets.

Each rooted plane pair has exponentially many possibilities in
its number of names. For example use the two noncrossing prefixes
of a common full cycle for the pair with one factor inverted, as
in the [prefix construction](two-plane-matchings-on-one-slot-rotation.md#how-much-information-is-lost-by-forgetting-two-orders).
The grid parameters are just two integers bounded by its size.
The incident orders already specify which product cycle is
identified with which coordinate cycle. On each tree edge one
cyclic offset specifies the whole identification. The sum of
their lengths is $2n$, so their product is at most $2^{2n}$.
The recovered identifications give $a,f,c,d$ on common names,
and (1) gives the other permutations. This proves the exponential
bound without imposing transitivity on either triple or on $W,V$.

[Checks directly on all eight return words, including split rectangular orbits, a matching defect and torsion](verify_commuting_six_letter_forests.py)
