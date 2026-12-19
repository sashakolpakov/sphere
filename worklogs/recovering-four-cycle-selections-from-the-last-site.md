# Recovering four-cycle selections from the last site

Use the [four-return action](splicing-common-first-returns-in-the-mother.md)
of $G=\mathbb Z*C_2*C_2$ with $D=AY$. On the sites take the graph
in which two different sites are adjacent if they lie in a common
cycle of **any** of
$$
                            A,\quad AX,\quad D,\quad DX.
$$

Every nonempty connected set $S$ in this graph can be recorded
in a passing extension by $8|S|$ sites. **One selected site in the
output recovers the full set and the previous action.** One may
select sites added by earlier operations.

In particular take a chain of choices $S_1,\ldots,S_b$ in which
each successive pair of sets intersects. Start at a fixed rooted
passing action of degree $n$. Fix $r_j=|S_j|$ and use deterministic
choices in the extensions. If there are $F$ histories and
$M=n+8\sum_j r_j$, then
$$
            S_{2M}\ \ge\
            \frac{F}{48 M^2\prod_{j=2}^b r_j}.                     \tag{1}
$$
If the original root belongs to every set, the denominator
improves to $48M$. In either case there is no need to label the
new orbits chronologically, even if all have the same size.

## Two families of components

Divide $S$ into its components for just the first two permutations,
and independently for just the last two. Call these the first
and second partitions. Their incidence graph has one edge per
selected site and is connected by assumption.

1. For every part of the first partition use the
   [connected-set extension](recording-any-connected-set-in-one-new-dihedral-orbit.md),
   adding one orbit of $X,Y$ per part.
2. Interchange $A,D$ and do the same for every part of the
   second partition, then interchange back.

The interchange preserves the four-return test, simply exchanging
return families. At the first stage different parts use disjoint
cycles of both $A$ and $AX$. An insertion does not change any
cycle missing its contacts. The first stage preserves the first
returns of $D,DX$ to the old sites, so every second part is
available at the second stage. Again they lie in disjoint pairs
of cycle families. Each stage adds $4|S|$ sites.

## The exact inverse

Call the previous sites old, including those from any earlier
record. In each of the two insertions the change to $A$ is a
left multiplier on the contacts and an equal number of sites from
the new orbit. In the second insertion this follows from
$A=DY$ and the fact that the matchings are disjoint unions.

After the first stage the old targets of $A$ arrows from each new
orbit are exactly its part of $S$. After the second stage these
arrows have all changed targets to sites of the corresponding
second-stage orbits. In particular the external $A$ arrows have
the following properties.

* Every arrow out of a first-stage orbit into another orbit
  ends in a second-stage orbit.
* Every arrow entering a second-stage orbit from outside it
  starts in a first-stage orbit.
* Between these two families the arrows from first to second
  form the incidence graph of the partitions, with multiplicity.
  The external targets of the second-stage orbits are precisely
  the old sites of $S$.

Here an orbit always means an orbit of $X,Y$. For the first
assertion all original exits had old targets in $S$. For the
second, before the second stage, every incoming arrow at a site
of $S$ came from the first stage. Each change at a selected site
creates exactly the arrow of the third assertion.

Given $s\in S$, start from the orbit of $A^{-1}s$ in the output.
It is a second-stage orbit. Follow all external incoming arrows
to first-stage orbits, then all external outgoing arrows from
those to second-stage orbits. Repeat until closed. This finds
exactly the two families by connectedness, even if older orbits
have identical sizes and permutations. Their second-stage exits
read off $S$.

To remove the second stage take the first return of $A$ to its
complement and restrict $X,Y$. To remove the first stage take the
first return of $D$ to the old sites, then restore $A=DY$.
These are the two one-orbit inverses. Successive first returns
to nested sets agree with first return to the smallest set.
The recovery requires neither the orders of insertion within a stage
nor internal names for any removed orbit.

## Counting chains

Fix a deterministic site order by first visits from the root in
a fixed order of the generators. Use this order at all choices
in the construction. In a final unmarked action name the root
and one member of $S_b$. After reading $S_j$ for $j>1$, an index
in $S_j$ gives a member of $S_{j-1}$ for the next inverse step.
There are at most $r_j$ possibilities. The rooted old action and
the recovered set determine that step of the history because an
automorphism fixing one site in a transitive action is trivial.
This gives (1) by the [48 readings](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost).
With a permanent root one names it once and uses it at each step.

For example, starting at a specified site $s_0$, choose a neighbour
$s_j$ of $s_{j-1}$ in the current four-cycle graph, and record
$\{s_{j-1},s_j\}$. If $W_b$ counts walks making $b$ such steps, then
$$
              W_b\le48 (n+16b)^2\, 2^{b-1}\, S_{2n+32b}
                      \qquad (b\ge1).
$$
The initial site and the sequence of unordered pairs determine
the walk. These are walks in the evolving action. The
[cycle length bound](a-cycle-length-bound-for-intersecting-records.md)
shows that this walk count and even the general intersecting
history count are at most exponential in the final degree for
each seed.

[Independent reverse traversal and signed checks](verify_four_cycle_recording.py)
