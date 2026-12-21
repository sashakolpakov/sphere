# Forcing double merges in every order of the four arrows

Start with **any** contracted passing action of the free mother
on $m$ names. One can encode it by a contracted passing action on
$n=12m$ names in which **every** reduced word, in **every** one
of the 24 orders of the four arrows, requires at least
$\lceil m/2\rceil$ [double merges](sorting-double-merges-in-the-free-mother.md).
A subset of the new names recovers the input up to simultaneous
conjugacy. Thus even the restriction to $h\ge n/24$ in all orders
retains the unrestricted growth question.

In contrast the construction only adds jumps of length at most
eight in the [tight prefix bound](jumps-between-tight-prefixes-in-the-free-mother.md).
Applied to a simple cyclic action it gives an explicit separation
of those two bounds for the full group test.

## A local action

Number twelve names by the letters $a,b,\ldots,l$ in order.
Use four local permutations $F_0=I,F_1,F_2,F_3$ given by the
following cycle rows, with $F_0$ omitted.
```text
abc  def   gh  ij  kl
adg  bei   ch  fk  jl
ah   blfg  cdi ekj
```
For any distinct $p,q,r$ the two permutations
$F_p^{-1}F_q,F_p^{-1}F_r$ are transitive together, and the
intersection of any cycle of one with any cycle of the other
has size at most one. The cycle counts of $F_p^{-1}F_q$ in
the six positions $01,02,03,12,13,23$ are $5,5,4,4,5,5$.
These statements follow by multiplying the displayed rows.
For example the three remaining products in order $12,13,23$
have cycles
```text
afli bdh cg  ejk
ag   bki cfh dj  el
ac   bj  def gih kl
```
In particular all four required cycle sums equal $12+2$.

Use one letter per name in the [positive return test](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)
with moving matching $I$ and retained matchings $F_1,F_2,F_3$.
It gives the positive cycle words displayed first. The convention
using their inverse permutations gives an equivalent presentation
by inverting every generator and relator.

The eleven words avoiding $a$ already kill the other eleven
letters. Indeed $gh,ch$ give $g=c$. From $ij,kl,fk,jl$ one
gets $i=f=l$ and $j=k=f^{-1}$. Now $ekj$ gives $e=f^2$,
then $def,bei$ give $d=b=f^{-3}$, and $cdi$ gives $c=f^2$.
The last word $blfg$ reduces to $f$. These are free group
substitutions.

## Multiplying the actions

Normalize the original arrows to $E_0=I,E_1,E_2,E_3$ on a set
$X$ of $m$ names. For each $x\in X$, attach eleven private names
and identify the local $a$ with $x$. Write $L_p$ for the product
of all $m$ disjoint copies of $F_p$. Extend $E_p$ by the identity
on the private names. Take the four new arrows
$$
                          G_p=E_p L_p .
$$
The positive words for $G_1,G_2,G_3$ retain every private word
above. Upon eliminating the private letters one recovers the
old positive presentation, including its word orders. Thus the
groups are isomorphic. Taking first returns on the marked subset
$X$ recovers all $E_p$.

For an arbitrary choice of reference $p$ conjugate the normalized
arrows by $L_p$. Each becomes
$$
            L_p(G_p^{-1}G_q)L_p^{-1}
              =(E_p^{-1}E_q)(L_q L_p^{-1}).                  \tag{1}
$$
The right factor on each copy is conjugate via $F_p$ to
$F_p^{-1}F_q$, simultaneously for all $q$. In a product in (1)
the local cycle through $x$ is inserted just before $x$ in the
old cycle. Every other local cycle stays intact. Taking joint
orbits of any two arrows therefore recovers the old connections
and joins each local copy to its $x$. This proves transitivity
of every required pair. Each cycle count increases by $m$ times
the corresponding local count minus $m$. Each three-count sum
therefore increases by $m(14-3)=11m$, proving all four plane
equalities.

## A forced cost in every order

Call the three products in (1) $A,B,C$ in any order. Take a
reduced word for $C^{-1}$. Every transposition has both endpoints
in one original $C$-cycle, and each private name is used since
the local permutations have no fixed point.

Consider the first step touching a given private set. If both
ends are in that set they are in distinct local $A$-cycles and
distinct local $B$-cycles by the intersection test. On either
side at most one of these cycles goes through the common name
$x$. The others are still untouched. If only one end is private
to this copy it lies on the local $C$-cycle through $x$, since
that is the only one meeting the outside. Its $A$- and $B$-cycles
both avoid $x$ by the same intersection test, and both are still
untouched. In either case the first step merges twice. Each step
can serve at most two copies, giving the claimed lower bound.

## The tight jumps

In (1) write $C=C_0 R$, with $C_0$ the old permutation.
Factor $C^{-1}=R^{-1} C_0^{-1}$ by taking the inverse local
factors successively, followed by the old word. The cycle count
calculation makes this length additive. On a local copy let
$u,v,w$ be the three local cycle counts. Adding all transpositions
of that local inverse joins the $u$ cycles on the first side
and the $v$ on the second, by joint transitivity. Before that
copy only its one cycle through $x$ on each side could have
been used. Thus the two coarse ranks rise by
$(u-1)+(v-1)=12-w$, exactly the length of the jump.
Every endpoint is tight. No two old cycles on either side
have been joined to one another. From now on the coarse ranks
change just as in the original word, so every old tight jump
can be appended without changing its length.

For example take $E_0=E_1=I$ and $E_2=E_3$ equal to a full
cycle. These pass by the singleton words and the cycle counts.
Choose $C_0=I$. Then all jumps have length at most eight,
even though $h$ is linear in every order.

The construction preserves the growth question because forgetting
$X$ costs at most $2^{12m}$ and specifying any one of the 24
orders costs a constant. Apply the [contracted reduction](the-joint-cycle-event-for-a-fixed-schreier-pair.md)
to pass between these conjugacy classes and the unrestricted
count. The number of forced steps alone gives no lower bound
on their independent choices.

[Checks of the word eliminations, all orders, first contacts and tight jumps](verify_forced_double_merges.py).
