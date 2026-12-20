# Sheet permutations at the turns of a free mother

Start with nonempty cyclic words on $s$ letters $x$ and their
inverses, with $m$ occurrences in total. Allow repetitions and
inverse pairs. Give the occurrences of each letter a cyclic order at
its source and the reverse order at its target. Each turn links
the terminal end of one signed letter to the initial end of the
next. Require this graph on the $2s$ ends to be connected and plane
in the specified orders. This is the one-vertex convention of the
[walk calculation](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).

For each directed turn $e$ prescribe a permutation $\delta_e$ on
$q$ sheets. A link from end $u$ to end $v$ now joins $(u,i)$ to
$(v,\delta_e i)$ for all $i$. Use the old rotations on each copy.
In this first version require

* the lifted turn graph is connected,
* $\sum_e(q-c(\delta_e))=q-1$.

A sufficient condition for connectivity is that deleting the
changed links leaves the original graph connected and the
$\delta_e$ generate a transitive action. In particular a single
link on two different circuits can carry an arbitrary full cycle.

## The free group and the count

Use the free mother on the $x$ and one additional letter $d_e$
per changed turn. Let $x$ act by an unknown permutation $\alpha_x$
and $d_e$ by its prescribed $\delta_e$. Read words in traversal
order, composing functions rightmost first. Take these returns:

* each $d_e$ separately,
* each given word, inserting $d_e$ at every changed turn in that
  word, including its closing turn.

Let $H$ stabilize sheet zero. Require $H$ to be normally generated
within itself by the based first returns, with access paths, of
all the listed words. The number $B$ of **named** tuples
$(\alpha_x)$ passing this test for the fixed data satisfies
$$
                       B\le 96mq\, S_{4mq}.                     \tag{1}
$$
Thus there is no division by a sheet factorial.

To see the coefficient condition, initially take $q$ disjoint
copies of the turn graph. Each transposition in a factorization
of a $\delta_e$ exchanges two link ends. The involution pairing
ends changes by a conjugating transposition, changing the number
of rotation circuits by at most two. Starting at Euler sum $2q$,
the final sum is therefore at least two. Connectivity gives the
opposite inequality, proving the plane equality.

The action of the $\delta_e$ is transitive by connectivity. In
the Schreier graph on these letters delete one arrow per cycle
of each permutation. The remainder is a tree since no deletion
alters connectivity and $q-1$ arrows remain. Pin this tree. The
individual $d_e$ returns make every remaining $d_e$ arrow bare.
Thus the normal generation test is exactly triviality of the
group on the $sq$ arrows
$$
                     X_{x,i}\colon i\longrightarrow\alpha_x i
$$
with one word for each orbit of each modified word. Read an $x$
step from $i$ as $X_{x,i}$, an inverse step as
$X_{x,\alpha_x^{-1}i}^{-1}$, and skip the $d_e$ factors in the
labels while still changing sheets.

Every original occurrence uses all $q$ copies exactly once. The
source end $(x^-,i)$ pairs to the target end $(x^+,\alpha_x i)$
with the original bijection of their ports. The end orders remain
opposite. The turns of these new cyclic words are precisely the
fixed lifted links. Thus the walk calculation in $F(t,p,q')$
with returns $t,p,q',pt,q't,q'p^{-1}$ applies at length $mq$.
Here $q'$ denotes a generator, independent of the sheet count.

The walk transfer has at most 48 readings. In one reading the
lifted turn graph has $2mq$ directed incidences. Identifying the
image of one specified incidence fixes the entire identification
with the prescribed connected graph, by following rotations and
link reversals. The pairings of the ends now give every $\alpha_x$
on the named sheets, proving (1).


## General fixed lifts

One can drop the sum condition entirely. Instead require that
the prescribed lift of the turn graph is connected and plane.
Choose coordinates on the sheets at each end making the links
of a spanning tree of the base graph act by the identity. This is
a bijective change of the unknowns since the source and target of
each $x$ have their own coordinates. Give each remaining link a
letter $d_e$, even for identity action. For their returns use the
boundary words of the rotation circuits, reading forward or backward
on each link and skipping tree links. Keep the modified original
words, inserting a $d_e$ at each nontree turn.

Indeed contracting all copies of the tree identifies the graphs
of the $d_e$ arrows with the contracted turn graph. The returns
of the boundary words read precisely the circuits upstairs.
Pin a spanning tree of the contracted graph. The remaining edges
give a tree on the circuits by the connected plane equality.
For connectivity here, a nontrivial cut of the circuits before
removing the pinned tree would be an even subgraph supported on
that tree. Elimination at leaves therefore makes all the remaining
$d_e$ arrows bare. This proves exactly the same group test and
(1) in the new coordinates.

## Which choices need distinguishing

Let $w_j$ be the $r$ modified original words and $\mu_j$ their
permutations on sheets. The presentation on $sq$ arrows gives
$$
                     \sum_j(q-c(\mu_j))\le q(r-s).              \tag{2}
$$
Also setting each $X_{x,i}=x$ maps onto the group with the old
words as relators. In particular its exponent matrix has full
column rank modulo every prime on a pass.

For a single full cycle as coefficient, a pass for which each
$\mu_j$ has all cycles of equal length within that permutation
must itself have regular image. Indeed every first return acts
as the identity on all sheets. Normal generation then puts the
whole stabilizer in the kernel. In particular the image is the
cyclic group already generated by the coefficient. A passing
tuple of this kind is determined by its named $\mu_j$ by the
full column rank over the integers, meaning that the rows span
the entire lattice since the old group is trivial.

For $q=2$ record the modified words moving the two sheets.
There are at most $r-s$ of these. Indeed a return of such a
word projects to twice the old exponent row, zero modulo two.
The other rows must still span after projection, since the group
upstairs is trivial. Thus the number of named choices is at most
$\sum_{i\le r-s}\binom ri$. At arbitrary $q$ there is also
a direct necessary test for each prime. The rows for which
$\mu_j$ has a cycle of length coprime to the given prime
must span modulo the prime.

## A chain with an exact test on the permutations

For $s\ge1$ take
$$
 x_1,\quad x_j^{-1}x_{j+1}\ (1\le j<s),\quad x_s^{-1}.
$$
The turn graph is a cycle on $2s$ ends with degree two throughout.
Place the full cycle $d$ just after $x_1$ in the first word.
Write $\alpha_j$ for the permutation of $x_j$. The following
permutations read the words with cyclic starts chosen at targets:
$$
 \Delta_0=\alpha_1 d,\qquad
 \Delta_j=\alpha_{j+1}\alpha_j^{-1}\ (1\le j<s),\qquad
 \Delta_s=\alpha_s^{-1}.
$$
Their product $\Delta_s\cdots\Delta_0$ equals $d$. Conversely any
such factorization recovers all $\alpha_j$ by successive products.

**Exact criterion.** The stabilizer test passes if and only if
$$
                    \sum_{j=0}^s (q-c(\Delta_j))=q-1.            \tag{3}
$$
The lower inequality follows by transposition length. The
upper inequality follows from (2) and parity of the product.
For sufficiency index the letters by their target sheets, so
$Y_{j,i}=X_{x_j,\alpha_j^{-1}i}$. Put $Y_{0,i}=Y_{s+1,i}=1$ and
$$
                 Z_{j,i}=Y_{j+1,i}Y_{j,i}^{-1}.
$$
On an interior cycle the word uses successive factors
$Y_{j,i}^{-1}Y_{j+1,\Delta_j i}$. Rotating by one letter
gives the product of $Z_{j,i}$ on that cycle. The two end
words give exactly the same rule. The change of letters leaves
one more relation per sheet, $Z_{s,i}\cdots Z_{0,i}=1$.

Make one vertex per sheet and one per cycle of each $\Delta_j$,
with an edge for each $Z_{j,i}$ between its sheet and cycle.
The graph is connected because the product is full. By (3)
the vertex count is one more than the edge count. Every leaf
sets its only remaining letter to one. This proves sufficiency
over arbitrary groups.

For completeness, the number of named choices is exactly
$$
                         \frac1q\binom{(s+1)q}{q-1}.            \tag{4}
$$
Root this last tree at sheet zero. Give every sheet one cycle
neighbour of each type in the specified order, and order the
children at each cycle vertex by its cycle beginning after its
parent. The result is a rooted ordered tree. Conversely its cycle
permutations have full product. To see this, expand the cycles
into transpositions on trees of their incident sheets. Together
these give a connected graph with $q-1$ edges, and multiplying
them in any order joins cycles at each step. Hence there is a
unique naming starting at zero for which the product is $d$.

With $z$ counting sheets, let $U$ count subtrees rooted at a
sheet with one specified parent type. Each of the $s$ other
types has an ordered sequence of child sheets. Thus
$U=z(1-U)^{-s}$, and the full series is
$z(1-U)^{-s-1}=U/(1-U)$. Lagrange inversion gives (4).
This count has bounded logarithm per occurrence. The test shows
that increasing the number of links in a single chain still
forces a minimum length factorization.

[Checks of rotations, named inverse and stabilizer words](verify_turn_sheet_permutations.py)
