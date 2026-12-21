# Normal generation on orbit graphs of competing flag actions

Take transitive degree $12N$ actions of
$\Gamma=A_4*_{C_3}S_3$ free on both factors. Write
$u=ab$, $v=at$, $\sigma=uv$, $\kappa=av$. A pass means that
the first returns of $\sigma$ normally generate the flag
stabilizer. We use the [amalgam basis](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
In the packet graph $Q$ a vertex is an $A_4$ orbit, an edge
is an $S_3$ orbit (a row) and a directed edge is an $a$-cycle.

Supply $\sigma,\kappa$ and a spanning tree of letters joining their
joint orbits, including the $v$ matches on this tree. These data
have [linear cost](counting-the-slots-of-independent-flag-packet-relations.md#permutations-at-the-original-index).
A letter is one alternating $u,v$ circuit. Each letter joins the
orbits of its two $\sigma$ cycles. Supply the
[local frames](four-permutations-of-packet-names-for-a-relative-flag-matching.md)
and also mark an arbitrary direction on each row on its six flags.
All these marks still cost $O(N)$ bits. Consider a family giving
identical data, with reference $v$ and competitors $v'$.
The extra direction mark ensures that directed rows cannot merge
with their inverses.

## A presentation on the individual flags

For any group $K$, in a passing action the only assignment
$w:\Omega\to K$ satisfying
$$
 w(ux)=w(vx)=w(x)^{-1},\qquad
 w(x)w(ax)w(a^2x)=1,\qquad w=1\ \text{on the tree}              \tag{1}
$$
is the identity assignment. In fact in one packet $s$ use the
twelve roles $(i,j,k,l)$ in the frame. The $u$ equations and
the four triangles say precisely that
$w(x)=h_{s,i}^{-1}h_{s,j}$. Fix one of the four values arbitrarily,
then read the other three along the incident pairs.

Across a directed row $s\to t$ with role map $\phi$,
the equality for $v$ says that
$h_{t,\phi i}h_{s,i}^{-1}$ is the same for all three indices
of the row. Call this common left multiplier the step of the row.
The opposite step is its inverse. The steps around each $\sigma$
cycle have product one, multiplying the latest step on the left.
Indeed $v$ transfers the two indices in reverse order and $u$
reverses them back, so one can track the first index throughout.
In the free group on the cotree rows these walks are the first
returns. The pass implies trivial product around every closed walk.
Consequently the steps have the form $k_t k_s^{-1}$ by integrating
along a tree in $Q$. Replace $h_{s,i}$ by $k_s^{-1}h_{s,i}$.

Now the value at the first index is preserved by $\sigma$ and
$\kappa$. The $u$ reversal exchanges the two indices, so the last
condition of (1) makes the values on all joint orbits equal. This
proves (1). For the additive group of a field, full return rank
over that field suffices throughout the proof.

## Differences across rows

For one competitor put $\mu=v'v$. We have
$$
 u'=u\mu^{-1},\qquad v'=v\mu^{-1},\qquad a'=a\mu^{-1},
 \qquad \mu^{-1}u'=u,\quad \mu^{-1}v'=v .
$$
Regard a packet label $f:V(Q)\to K$ as a function on flags.
Across a row its left increment is $d(x)=f(vx)f(x)^{-1}$.

**Propagation.** If $d\mu=d$, then $f\mu=f$.

Put $w(x)=f(x)^{-1}f(\mu^{-1}x)$. It is one on the common tree.
As $f$ is constant under $u,a$, it also equals
$f(x)^{-1}f(u'x)=f(x)^{-1}f(a'x)$. Thus it inverts under $u'$
and telescopes around $a'$. Moreover
$$
 w(v'x)=f(v\mu^{-1}x)^{-1}f(vx)
       =f(\mu^{-1}x)^{-1}f(x).
$$
Equation (1) for the **competitor** proves the assertion.
Only the competitor needs to pass for this implication.
This is an argument at the original index, for arbitrary
noncommuting labels. Compare the
[group increments for the cubic equation](group-increments-separating-two-roots-of-the-universal-square.md).

## The orbit graph

For all the competitors together take the following quotient $R$
of $Q$. Identify the packets of $x,\mu x$ for every $x,\mu$,
and likewise their directed rows. In the notation of the frame
calculation these are the orbits of all $P_i$ on packets and of
the three $M_{ij}$ in each row type on directed rows. Since $v$
inverts $\mu$, reversal descends and the target packets are
identified as required. The direction marks exclude edge inversions.
Write $q:Q\to R$ for the quotient.

**The image of the free group of closed walks of $Q$ normally
generates the free group of closed walks of $R$.** This also
holds with a single competitor. Choose compatible roots and
divide the latter group by the normal closure of the image.
Label the steps of $R$ by elements of this quotient, using a
spanning tree and taking the images of the free generators on
the other edges. Read products with the latest step on the left.
Pulled back to $Q$, these labels integrate to a packet function
$f$ since all closed products there are one. Its increments are
invariant under every $\mu$. By propagation $f$ descends to $R$,
so the steps have trivial product around every closed walk of
$R$ as well. This kills the quotient.

In particular the map of integral cycle groups is onto. For the
version with full rank over a field one obtains surjectivity on
cycles over that field by the same argument with additive labels,
dualizing the map on cycles. If $R$ has $b$ packet vertices and
$r$ unoriented rows, the projected first returns span dimension
$r-b+1$ over the field. Any two directed $\sigma$ cycles exchanged
by a comparison $\mu$ give the same projected walk, since $\mu$
commutes with $\sigma$. If there are $l$ classes of letters under
these comparisons (forget directions), then
$$
                         r-b+1\le l.                             \tag{2}
$$
In fact one can subtract the number of common tree letters on
the right, since after deleting them the remaining return
columns still span. They are singleton classes.

There is a second restriction independent of the return rank.
Over $\mathbb R$ take the common invariant packet space $H$ and
the four spaces $H_i$ for the directed rows with missing index $i$.
The [direct sum proof](four-permutations-of-packet-names-for-a-relative-flag-matching.md#amplification-of-functions)
applies to all the competitors at once by applying it to each
separately. Thus
$$
             2r=\sum_i\dim H_i \le N+3b.                        \tag{3}
$$
It applies on each packet orbit separately too. For example
at a vertex of $R$ with $k$ preimages, at most $k+3$ directed
row ends start there, counting loops twice.


## A stronger statement over the reals on all the flags

Take $F$ to consist of functions fixed by every $\mu$ on the
flags. Put $P f=(f+fa+fa^2)/3$. Then
$$
          f,P f\in F\quad\Longrightarrow\quad fa,fa^2\in F.      \tag{4}
$$
For each comparison, averaging on the $a'$ triples gives an
orthogonal projection $P'$. As $a'^{-1}=\mu a^{-1}$, we have
$f a'^{-1}=f a^{-1}$. Hence
$\|P'f\|^2=\langle f,P'f\rangle=\langle f,Pf\rangle=\|Pf\|^2$
by symmetry of the real inner product. Also $Pf$ is fixed by $a'$
since it is fixed by $a$ and $\mu$. Thus
$\langle P'f,Pf\rangle=\|Pf\|^2$, giving $P'f=Pf$ and $fa'=fa$.
This proves $fa\in F$ and subtraction gives the other assertion.

For a real function $f$ on individual flags assume
$$
                    fa-f,\quad fu-f,\quad fv-f \quad\in F .
$$
Then **$f\in F$**. Indeed, for $h=fa-f$ we have $P h=0$, so
$ha'=ha$ and $h a'^{-1}=h a^{-1}$ by (4) and the preceding
calculation. Now $w(x)=f(\mu^{-1}x)-f(x)$ inverts under both
$u'$ and $v'$ by the two corresponding difference assumptions.
It equals $f(a'x)-f(x)-h(x)$, so it has zero sum around each
$a'$-cycle. Apply the additive form of (1). The same proof for
group-valued flags works with increments $d_s(x)=f(sx)f(x)^{-1}$
for $s=a,u,v$ provided both $d_a$ and $d_a a$ are invariant
in addition to $d_u,d_v$. The three consecutive left multipliers
around $a'$ then agree in order with those around $a$ and cancel.

## Counting and imprimitive actions

For any reference, begin with a finite coloring of the flags,
recording it and its pullback by $v$. Include in this coloring
a mark selecting exactly one positive pole per letter, constant
on each pole. The coloring belongs to $F$ for
any family agreeing on these records. The same holds for the
role and direction marks. Refine the coloring by the following
rules applied to functions constant on its cells.

* Pull back by $u,v,\sigma$. They normalize the group generated
  by the comparisons.
* Use (4), the flag difference rule, or the group increment
  rule on packets. A new function is available whenever all
  its required inputs are constant on cells. Include joint
  values of functions already obtained.

In particular one may repeat the difference rule at finer and
finer scales, even varying the target group. No candidate has
to send its choice of functions or the new partitions. Indeed
the proof shows inductively that its own refinements are preserved
by every comparison with the same record. For a reference $v$
let $m_C$ count the flags in each final cell. One bound on the
number of matchings sharing the record is $\prod_C m_C!$, by
applying the constraint to $\mu=v'v$. After exhausting the pullback rule a sharper bound is
$$
              \prod_{A\in \Omega/\langle u,v\rangle}
                            \min_{x\in A} m_{C(x)} .              \tag{5}
$$
Indeed the cell sizes are constant on $A$ since $v$ and $u$
permute the final cells. Select $x$ on the positive pole of $A$.
There are at most $m_{C(x)}$ choices for $v'x=v\mu^{-1}x$.
Since $v'$ inverts $\sigma$, this fixes $v'$ on that entire pole.
These selections cover the positive poles, and each is paired
with a negative pole, so they determine $v'$ everywhere.

Thus the exponential bound holds for any class admitting a choice
of initial records with total bit cost plus the logarithm of
(5) uniformly $O(N)$. As one sufficient condition, consider
packet labels given by finite strings of binary digits, padded
to a common length. Suppose a constant alphabet on directed
rows can be chosen such that the following holds at every depth.
The next-bit XOR across an arrow is determined by the alphabet
symbol and the two endpoint prefixes so far. Record the symbol
on each flag and its $v$ pullback once. Starting from the empty
prefix, the two prefixes are in $F$ by induction and $v$ stability.
The XOR is therefore in $F$ and additive propagation over
$\mathbb F_2$ gives the next bit. If the final strings distinguish
the packets, their roles distinguish the flags, giving uniqueness.
This includes transitions given on unbounded binary trees by
a fixed number of partial isometries preserving prefix lengths.
The criterion allows arbitrary dependence on both earlier labels.

Another consequence is that $Q\to R$ cannot factor through a
nontrivial connected regular covering of $R$. If $r=2b$,
then each packet orbit has exactly one outgoing row class at
each missing index. In this case $Q\to R$ is itself a covering.
Its transitive group on a fibre is normally generated by a point
stabilizer, by mapping the normal generation statement into the
monodromy group. In particular a transitive $p$-group on a
nonsingleton fibre is impossible. A proper subgroup of a finite
$p$-group is contained in a normal subgroup of index $p$.
The analogous exclusion for $p$-groups needs just the rank
hypothesis in characteristic $p$.

These restrictions leave open whether a linear total cost can be
obtained for all passing actions.

## Why the characteristic matters

The [six-packet check](verify_orbit_graphs.py) has two packet
orbits, each of size three. Label the sheets by $\mathbb F_3$
and use $P_i(s)=s+c_i$ with $c=(0,0,1,2)$ on both orbits.
The four row types act by translations, giving a regular cyclic
three-sheeted projection. Both actions have return index $27$
and ranks $7,7,5,7$ over $\mathbb Q,\mathbb F_2,\mathbb F_3,
\mathbb F_5$ respectively. The sheet coordinate itself has
constant increments by row type, yet changes under comparison.
It gives a nonzero ternary solution of (1). This is an explicit
reason that full binary rank cannot replace the pass in the
normal generation statement.

Conversely [proper orbit subgroups](proper-orbit-subgroups-of-passing-flag-comparisons.md)
give a pair passing the full group test with a nonregular
three-sheeted projection and a second pair whose projected
walk subgroup has infinite index. Thus normal generation here
cannot be strengthened to surjectivity of free groups.
