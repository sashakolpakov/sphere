# Removing a site that is fixed at one snapshot

Let $p_0,\ldots,p_L=p_0$ be a closed walk of permutations on $N$ names.
Consecutive snapshots differ by a right transposition, meaning that
they exchange two sources' images. Let $k$ be the number of components
of the graph on names whose edges are these transpositions. Suppose
$L=2(N-k)$.

If $e$ is a fixed point of **any** snapshot, erase $e$ by first return
from every snapshot and discard identity steps. The new closed walk has
exactly
\[
                         L'=2(N-1-k')
\]
switches, where $k'$ is its actual number of switch components. In
particular it is again a minimum-length walk on its components. This
applies successively to any collection of names that are each fixed at a
snapshot of their own. A singleton in a former snapshot remains a
singleton when other names are erased.

To prove this, start at a snapshot fixing $e$. While $e$ is nonfixed,
let $a=p^{-1}(e)$ be its current predecessor. A swap of $a$ and $e$
removes $e$ from its cycle and leaves the projected permutation
unchanged. Insertion into a nontrivial or singleton cycle from the
fixed state has the same property. Every other switch projects to one
switch:

* Swapping $a$ with $b\ne e$ while $e$ is nonfixed moves its predecessor
  from $a$ to $b$ and induces $(a\ b)$ downstairs.
* Swapping $e$ with $b\ne a$ induces $(a\ b)$ downstairs without
  changing the predecessor.
* A switch away from $a,e$ survives with its two sources, as does a
  switch away from $e$ while it is fixed.

Thus in each maximal time interval on which $e$ is nonfixed, its
predecessor visits only one reduced switch component. So do all names
exchanged with $e$ in that interval, including at insertion and
removal. Conversely the old switch graph is obtained, up to equality
of connected components, by joining $e$ to these visited reduced
components. For a projected switch $(a\ b)$ coming from an original
$(e\ b)$, the initial insertion and the subsequent predecessor moves
already connect $a$ to $e$ in the old graph. All other projected
edges lie inside old components as well.

If there are $t$ nonfixed intervals, the number of distinct visited
components is $k'+1-k\le t$. Exactly two steps per interval disappear.
Consequently $L'=L-2t\le 2(N-1-k')$. The opposite inequality holds for
every closed transposition walk: start the product of switches at the
identity. At least $N-1-k'$ switches join two as-yet separate support
components and hence decrease the number of permutation cycles. A
closed product has equally many cycle joins and splits. This proves
equality. It also shows that **each visited component has exactly one
nonfixed interval**, including the case of a permanently fixed name
with no visits.

As an application, a private auxiliary used to obtain a singleton
relator can be erased from an entire local switch table before optimizing
how the surviving strands move. Its extra two switches cannot become
extra steps on the surviving names. An auxiliary without a singleton
or a site shared between different local tables requires a separate
account of its returns. If the reduced switch graph disconnects, the
formula counts its actual components; a rooted inventory must separately
check how they are registered. [Selective permutation
schedules](realizing-selected-permutation-cycles-in-the-six-word-action.md)
