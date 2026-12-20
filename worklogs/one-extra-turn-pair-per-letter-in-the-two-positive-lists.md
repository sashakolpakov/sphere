# One extra pair of turns per letter in the two positive lists

Use the [two active roles](two-active-roles-and-two-positive-word-lists-in-the-modular-mother.md)
with full $Y$, noncrossing $Q,R$ in $Y$, and $P R=Q P$.
Permutations compose rightmost first. Write $W=Y Q^{-1}$ and
$T=W P$. Let $D_n^*$ be the maximum number of passing $P$ at
fixed $Q,R$ with the following additional conditions.

* The cycles of $Q,R$ have lengths at most three.
* Both $W,T$ are fixed-point-free involutions.

**Theorem.** For $g=N+1$ and $n=10g-4$,
$$
                  S_N^{(1)}\le 16^n D_n^* .                       \tag{1}
$$
Here $S_N^{(1)}$ counts unmarked one-vertex spheres. In fact the
cycle profile of $Q$ and $R$ can be fixed to $g+2$ singletons,
$3(g-1)$ pairs and $g$ triples. Together with the bound from the
linked note this reduces the growth question at one vertex to
two positive lists with these lengths. The proof preserves the
presented group before testing triviality.

## A tree with prescribed detached incidences

Start with a plane cubic graph on $2g$ vertices, three-edge-connected,
with the vertices paired arbitrarily into $g$ pairs. Call each
vertex a pole and each pair a letter. Choose a root letter and
one of its poles $v$.

There is a spanning tree such that the other $g+1$ edges can be
assigned one endpoint each, two at $v$ and one at either pole of
each nonroot letter. Detach each assigned endpoint to its own
new leaf, keeping that edge at its other end. The resulting
graph is a tree. Indeed the original tree is unchanged, and
each additional edge is now pendant.

Here is a direct proof of the assignment. Offer one place at
each nonroot letter to the edges incident with either of its
poles, and two places at $v$ to edges incident with $v$.
For every edge set $E$ the number of places $b(E)$ it can use
satisfies
$$
                       |E|-r(E)\le b(E),                         \tag{2}
$$
where $r(E)$ is the size of a maximal forest in $E$. If $E$
touches $v$, it meets at most $2(b(E)-2)+2$ vertices. The
cycle rank of a connected cubic subgraph on $s$ vertices is at
most $s/2+1$. More generally a component on a proper subset
of the vertices has at most $(3s-3)/2$ edges by the cut bound,
so has cycle rank at most $(s-1)/2$. These bounds imply (2)
when $v$ is touched. If it is missed, all components are proper,
and there are at most $2b(E)+1$ incident vertices, including
the other root pole. Summing the proper bounds again gives (2),
also immediate for the empty set.

For completeness, partition the edges into a forest and edges
assigned to distinct places by the following augmentations.
From an unassigned edge search for a way to insert it. At a
reached edge allow a step to the occupant of any available
incident place, or stop if a place is vacant. Also stop if the
edge can be added to the forest. Otherwise allow steps to the
edges of its forest path. For an edge itself in the forest
this just gives itself. If no stop is possible, the reached
set $E$ contains the occupants of all $b(E)$ places and its
forest edges span $E$. It also contains the initial unassigned
edge, contradicting (2).

Use a shortest successful path and make all indicated exchanges,
inserting its last edge as specified by the stop. The place
assignments are distinct since no occupant can repeat. To check
the forest, use the binary incidence vectors of the original
forest edges as an independent set. Each proposed exchange into
the forest has coefficient one at the edge it displaces and
zero at every subsequently displaced forest edge, since otherwise
the path would have a shortcut. This triangular matrix preserves
independence. An insertion at a free forest stop is independent
even of the old forest span. This proves the augmentation. In the
final partition the forest has at most $2g-1$ edges and there
are $g+1$ places, so both bounds are attained.

## A rotation on the enlarged set

Use the signed system on this graph. Its $6g$ slots are the
incidences at the poles. Write $p$ for the involution pairing
ends of each graph edge, $\lambda$ for the rotations at poles,
and $\mu$ for the matching of occurrences at opposite poles.
Thus $\mu\lambda\mu=\lambda^{-1}$ and $c(\lambda p)=g+2$.
Following $p\mu$ reads the signed words, each in both directions.
The letter read at a slot is the generator for the pole or its
inverse at the opposite pole.

We construct a permutation $q$. At $v$ split the three slots
into singletons for $q$. At the opposite pole use its old
rotation as $q$. For each nonroot letter, consider first
the pole of the detached endpoint. Write its old slots in
rotation order as $(r,s,t)$, with $t$ detached. Add two
slots $u,v'$ there and their mates $\bar u,\bar v'$ at
the opposite pole, writing $\bar i=\mu i$ throughout.
Extend $p$ by $(u\ v')(\bar u\ \bar v')$ and extend $\mu$
by the indicated mate pairs. Use these cycles of $q$:
$$
  (r\ u)(s\ v')(t),\qquad
            (\bar r\ \bar t\ \bar v')(\bar s\ \bar u).          \tag{3}
$$
The first three cycles lie at the detached pole and the last
two at its opposite. The new degree is $n=6g+4(g-1)=10g-4$,
and $q$ has the claimed profile.

The graph with vertices the $q$ cycles and edges the $p$ pairs
is a tree. Indeed, contracting each added edge of $p$ joins two
distinct vertices. At the detached pole it connects $r,s$,
leaving $t$ separate. At the other pole it joins all three old
slots. What remains is exactly the preceding tree with detached
endpoints. In particular $Y=q p$ is full, since the transpositions
of $p$ merge the rotation cycles along a tree.

## The two orders and the word group

Set
$$
             Q=p q p,\qquad R=\mu q\mu,\qquad P=p\mu.
$$
Then $P R=Q P$, $W=p$ and $T=\mu$. We have
$c(Q)=c(R)=n/2+1$, so $Q$ is noncrossing. The key identity is
$$
                     R^{-1} q=\lambda\ \sqcup\ p_{\rm new},    \tag{4}
$$
where the two permutations on the right act on the old and
added slots respectively. At the root it follows from opposite
rotations. On the first side of (3) substitute
$R=(r\ t\ v')(s\ u)$, obtaining
$R^{-1}q=(r\ s\ t)(u\ v')$.
On the opposite side $\mu$ conjugates $R^{-1}q$ to its inverse.
Therefore
$$
          c(YR^{-1})=c(R^{-1}q p)=g+2+4(g-1)=n/2,
$$
so $R$ too is noncrossing in $Y$.

In the two-list presentation the variables $z_i$ are constant
on $R$ cycles. The $T$ equations impose
$z_{\mu i}=z_i^{-1}$, so the variables are constant on $q$
cycles as well. Conversely these two constancies with the mate
rule impose exactly the same equations. The joint orbits of
$q,R$ are the enlarged poles, directly by (3) and (4).
This gives one free generator per letter before the $P$ rows,
with the required signs even when the detached pole is negative.
On old slots $P$ gives precisely the two readings of the original
words. On new slots it gives two opposite-sign digons per
nonroot letter, trivial under the mate rule. Thus the isomorphism
holds over arbitrary groups.

## Recovery

From $Y,Q,R,P$ recover $p=W$, $\mu=T$ and $q=p Q p$.
In (4) keep just the triples. This gives the old rotations and
the old slots, with $p,\mu$ restricted to them. Thus the inverse
needs neither the tree nor a choice of detached endpoints.
In particular it recovers the signed list up to inversion and
rotation of the words and signed permutation of the letters.

For (1) choose any one
[native signed list](../sphere-whitehead-presentations.md)
for each sphere. Its pole graph has all the stated hypotheses,
its group is trivial and its list determines the input. Rename
the full $Y$ to the standard cycle. There are at most $4^n$
noncrossing choices for each of $Q,R$ by the Catalan bound,
and the inverse works for every choice of the renaming. This
proves (1).

[Checks of the forest exchanges, cycle counts, signed readings and inverse](verify_extra_turn_pairs.py)
