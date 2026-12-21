# Completing partial permutations in the higher-root test

Use the [higher-root action](higher-permutation-roots-in-the-commuting-mother.md)
in $\Gamma=\mathbf Z^2*\mathbf Z^2$. Keep $X$, the divisors $d_C$
and $W=X^d$. Keep only a permutation $Y_A$ of a subset $A$,
and the powers on its cycles. On $I$, the complement of $A$,
leave $Y$ unspecified. Use the same group test, imposing $r_i=1$
on $I$ and just the active equations on $A$. Every completion of
$Y$ on $I$ has **the same presentation**, since the remaining
transport equations on $I$ follow from $r_i=1$.

Here is an exact test for some completion to satisfy the numerical
conditions. Give each $W$ cycle the rotation of its slots, writing
an incoming then an outgoing end at each slot. For each $i\in A$
pair the outgoing end at $X^{-1}i$ with the incoming end at $Y_A i$.
Thus these are precisely the specified $Q=YX$ arrows, and the
graph on $W$ cycles is $\Delta_A$ of the
[reconstruction test](the-number-of-unmatched-arrows-in-a-higher-root.md).
Let $\rho$ be the rotation on **all** $2n$ ends. Let $\tau$ exchange
paired ends and fix all remaining ends. With $c$ components on the
$W$ cycles, including isolated vertices, and $a=|A|$, the test is
$$
          c(W)-a+c(\rho\tau)=2c,                                \tag{1}
$$
together with the condition that if $c>1$ every component has an
unpaired end. Here $c(S)$ counts cycles as usual.

## Proof and construction

At completion the circuits of $\rho\tau$ on outgoing and incoming
ends have permutations $Q$ and $WQ^{-1}=P$, respectively.
Connectivity is transitivity of $P,Q$. Pairing two remaining
ends multiplies the circuit permutation by their transposition.
Joining components therefore merges circuits, preserving (1)'s
deficit. Within a component one either splits a circuit or
merges two, keeping the deficit or increasing it by two.
Starting with no edges gives equality, so the deficit is always
nonnegative. Necessity follows.

For sufficiency, the unpaired ends on each circuit alternate
between incoming and outgoing. In fact $\rho\tau$ preserves the
type of the starting end if paired and changes it if unpaired.
Whenever there is more than one component choose an outgoing end
from one and an incoming end from another and pair them.
The merged component still has at least two unpaired ends.
After connectivity, in each circuit pair consecutive unpaired
ends until none remain. Each step splits a circuit and retains
(1). The new arrows map $X^{-1}I$ bijectively to $I$, so they
specify exactly a permutation on $I$ for the remaining part of
$Y$. This proves the test, including $A=\varnothing$.

## The count reduces to connected partial actions

For size measured by $n+\sum|t_J|$, exponential growth of passing
full records up to simultaneous conjugacy is equivalent to
exponential growth of passing partial records with **connected**
$\Delta_A$ satisfying (1). The mask and exponents may be
forgotten at exponential cost by the original higher-root theorem.

For the lower direction use the completion just given. Keeping
the active subset recovers the input from the completed action.
For the upper direction start with any full pass. By the
component argument of the reconstruction test, $X$ preserves
each component of $\Delta_A$. Also $Y_A$ preserves it on $A$
by the edge rule. Thus the group is the free product of the
component presentations and each passes. Condition (1) holds
on each component by nonnegativity of the deficits.

It remains to bound the cost of assembling such anonymous records.
Choose a spanning tree on these components using added arrows.
Root the tree and mark the ends of these arrows by the roles
towards the parent or towards a child. In an anonymous component
choose a representative and order its children by the marked
slots, using the local order of ends at a slot. Send the records
in the resulting recursive order, including the unique parent mark
in each nonroot record. This recovers the tree arrows with a bounded
alphabet of marks per slot. Compositions of the total size and
the ordered tree cost exponentially many choices. Insert the
tree arrows first. Every other added arrow splits a circuit by
the deficit argument, so the remaining pairs in the resulting
circuits are noncrossing. Record them by parentheses at exponential
cost. This proves the equivalence even for unboundedly many
isomorphic components. No independent factorial arises from
assigning names to the components.

[Checks of the partial permutation criterion and completion](verify_partial_higher_roots.py).
