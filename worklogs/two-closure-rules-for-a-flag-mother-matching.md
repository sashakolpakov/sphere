# Two closure rules for a flag mother matching

Here is a direct count in the [three-layer flag action](pure-triple-origamis-encode-sphere-triangulations.md).
It extends [recovery of packet angles](recovering-packet-angles-from-a-split-vertex-graph.md)
to paths that visit arbitrarily many packets. It also gives a
proof of the counting part directly on the original $12N$ names.

On the black flags write
$$
 P_j=r_0r_{j+1}\quad(0\le j\le2),\qquad
           \sigma=P_1P_2,\qquad B=P_2P_0.
$$
Use rightmost composition. $P_1,P_2$ and $B$ are fixed-point-free
involutions. Knowing a pair $B i=j$ supplies the two steps
$P_0i=P_2j$ and $P_0j=P_2i$. These are the two readings of the
same angle. The known part of the table consists of $P_1,P_2$
up to simultaneous conjugation. Its components are alternating
cycles, one for each original edge. The two $\sigma$-cycles in
each component are the two ends of this edge.

Only two facts about the unknown matching are needed for the count.

* The rotation $\sigma$ with pairing $B$ is plane on each orbit.
  Indeed $\sigma=r_2r_3$ and $B=r_3r_1$, so these are the
  rotations and links on edge ends at a vertex. Equivalently
  $c(\sigma)+c(B)+c(\sigma B)=12N+2v$, where $v$ is the
  number of joint orbits. Here $c(\sigma)=2(N+v)$, $c(B)=6N$
  and $c(\sigma B)=4N$ since $\sigma B=r_2r_1$.
* The components of $\langle P_1,P_0\rangle$ have size at most
  twelve, being contained in single $A_4$ packets. This bounds
  the length needed to follow any known path inside one such
  component.

## Two ranks

For a subset $S$ of the true pairs let $A$ be the graph on
$\sigma$-cycles using the pairs as links. Let $D$ be the
graph obtained by identifying the two nodes of $A$ that
belong to the same $\langle P_1,P_2\rangle$ orbit, for every
such orbit. Write $r_A(S),r_D(S)$ for the respective forest
ranks and put
$$
                 \delta(S)=r_A(S)-r_D(S).
$$
This is precisely $\beta(R)$ of the split graph there.
Indeed if there are $e$ original edges, then
$r_A(S)=2e-c(A)$, $r_D(S)=e-c(D)$, and $R$ has $e$ edges,
$c(A)$ vertices and $c(D)$ components. Isolated nodes count
throughout.

Starting from $S$, denote the currently known pairs by $L$.
In either of the following cases add a true pair $i,j$.

1. The cycles of $\sigma$ at $i,j$ are connected by the links
   of $L$ in $A$. There is no path length bound.
2. Either $i$ and $P_2j$, or $j$ and $P_2i$, are connected
   using $P_1$ and the known steps of $P_0$ in either direction.

Write $\operatorname{cl}(S)$ for the result of exhausting
both rules, computed on the true action. They are monotone,
so the order does not affect this set. Connectivity in rule 1
can use pairs obtained by rule 2, and conversely.

**Theorem.** Up to simultaneous conjugation, at most
$$
                             \exp(O(N))\,d!                       \tag{1}
$$
flag records admit $S$ with $\operatorname{cl}(S)=B$ and
$\delta(S)\le d$. The count applies to unmarked spheres by
the flag inverse. It also applies to the partial records with
just $S$ given, without the completion requirement. Pairs of
$S$ may be marked on either or both sides, at bounded cost.

## Starting forest

Select a spanning forest $T_D$ on $S$ in $D$. Its links are
also acyclic in $A$, since a nonzero binary circulation on
them would stay a circulation after identification. Extend
it to a spanning forest $T_A$ on $S$ in $A$. Then
$|T_A\setminus T_D|=\delta(S)$.

Supply the alternating cycles of $P_1,P_2$ together with
$T_D$ in linear space. In each tree root the cycles and
order children by the local positions of the chosen pairs
in the parent's alternating order, choosing a starting point
and direction locally. In tree preorder supply lengths in
unary, the first involution type and the parent and child port
marks. The position for the parent of a nonroot cycle is
unique by its mark. Thus the $i$th child port goes to the
parent port at the root of the $i$th child subtree. This
also works for an alternating cycle with just two sites.
Concatenate the trees. The result supplies common names.
Mark the remaining endpoints of $T_A$ and give the matching
at cost at most $2^{\delta(S)}\delta(S)!$ choices.

## Arbitrarily interleaved queries

Fix any witnessing order of additions and extend $T_A$ by
inserting each further pair that joins different current
components of $A$. The result is a spanning forest $T$ on
the final known pairs. At every step the part of $T$ already
supplied or inserted connects exactly the current components
of $A$. The steps on $S\setminus T_A$ can be performed first.

Use the [plane matching path queries](an-exponential-bound-for-all-neutral-schreier-switch-orders.md#routing-the-nonforest-edges-along-the-forest)
with rotation $\sigma$, the final matching and $T$. This uses
$O(N)$ bits on the named ports, with only the **ends** of $T$
marked. It tests the pairing of two nonforest darts as soon
as their tree path is known. In particular the entire matching
on $S$ can be read, by also marking its ports. For the
partial-record assertion take just the partial matching and
$T=T_A$. A submatching is still plane in the induced orders.

Every pair added to $T$ after $T_A$ must be an application
of rule 2. Choose its successful direction, say $i$ to
$P_2j$. Record at $i$ a word of length at most eleven in
$P_1,P_0,P_0^{-1}$ following a simple known path there.
Appending $P_2$ gives $j$. The words and their source marks
are another $O(N)$ bits.

Scan repeatedly for available path queries and evaluable
words, installing true pairs whenever found. A word whose
letters can be followed has the recorded value regardless
of when it is evaluated. Every positive query identifies
a true pair. For the earliest outstanding pair of the
witnessing order its word is available, or its tree path
is already present and its query succeeds. Thus this procedure
finishes without the order being supplied. This proves (1).

One can equivalently minimize just the number of paid pairs
over all orders. A pair is free if it joins two different
current components of $D$, or qualifies under rule 1 or 2.
Indeed the links joining components of $D$ in any order form
a forest there. Put them and the paid links in the initial
set and use monotonicity. Its rank difference is at most the
number paid. Conversely give $T_D$ first, pay for
$T_A\setminus T_D$ and use the two closure rules.

## A rank certificate for finishing

Return here to the flag mother $\Gamma=A_4*_{C_3}S_3$ and
assume the original first returns span the binary cycle space
of the graph $Q$ of packets. Suppose $D$ on $S$ is connected.
At a closed stage put the six local edge occurrences of every
packet $T$ into classes by the known angles there, using $P_1$
to identify the two positions on a local edge. Write $k_T$ for
the number of classes.

**If every $k_T\le 2$, every pair has already been recovered.**
In particular two entire known triangular faces per packet suffice
under these assumptions. Those two faces have one local edge in
common and together contain five of the six edges.

More generally make one variable per unordered pair of distinct
classes in a packet. Across a shared face identify corresponding
variables for pairs of its three edges. Let $w$ count the resulting
classes of variables. At every closed stage
$$
                   w\le\sum_T\binom{k_T-1}{2}.                    \tag{2}
$$
In fact the equations saying that the three differences on
each triple of classes sum to zero have full column rank on
these $w$ variables.

To see this, two local edges on one face have equal classes
exactly when the angle between them is known, by closure
under rule 2. This is the same on both sides by the matching
description. Thus the identifications above are well defined.
Assign binary values satisfying the triple equations. In each
packet these are differences of values on the classes, by
fixing one class at zero and reading all differences from it.
Only the triples containing this base class are needed, giving
the count in (2).

On the two sides of a face the three values on edge occurrences
now differ by a common bit. Give the corresponding edge of $Q$
that bit. Around each first return the sum is zero by following
one edge occurrence around its circuit. By full return rank
the bits form a cut of $Q$. Add the packet potentials of the
cut to all the chosen values in their respective packets. They
now agree across every face, defining a single value on each
original edge. These values agree at every known angle and
therefore everywhere by connectivity of $D$. Thus all the
difference variables were zero, proving the rank assertion.
For $k_T\le 2$ the right side of (2) vanishes, so there is
only one class in each packet. Rule 2 gives the conclusion.

[Matching, closure and difference checks](verify_flag_matching_closure.py)
