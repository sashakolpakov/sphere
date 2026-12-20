# Normalizing free-mother returns by splitting along a sheet tree

Use the [turn lift of the free mother](sheet-permutations-at-the-turns-of-a-free-mother.md).
The base has cyclic signed words $w_1,\ldots,w_r$ on $s$ letters
with $m$ occurrences, connected plane turn graph, and opposite
occurrence orders at the two ends of each letter. Index all turns
individually, including repeated uses of the same two ends.

Let the original letters act on $q$ sheets by a transitive tuple
$\alpha$. Its **ordinary group** is the stabilizer in the free
mother divided by the normal closure of the based first returns
of the original words, with all access paths. No extra letter or
sheet permutation occurs in this test.

## A sufficient condition with no prescribed full cycle

Choose at most one turn from each word. Require each chosen link
to be a nonbridge of the base turn graph. Read each chosen word
from immediately after its chosen turn, and write $\beta_j$ for
its permutation on sheets, composing functions rightmost first.
Suppose the $\beta_j$ together are transitive.

**Theorem.** The number of such tuples with trivial ordinary group,
up to simultaneous conjugation and with a root sheet allowed, is
at most
$$
                    (16m)^{q-1}\,96mq\,S_{4mq}.                 \tag{1}
$$
The choices of turns need only exist. For example one can select
all the generator singletons if present on nonbridges. No individual
$\beta_j$ needs to be transitive, and deleting the selected links
all at once may disconnect the base graph.

Take $q-1$ arrows $i\to\beta_j i$ forming an undirected spanning
tree on the sheets. For a given $j$ the selected arrows are a
disjoint union of directed paths, since they come from a permutation
and cannot contain a cycle. On each path $v_0,\ldots,v_k$ put
the inverse of the cycle $(v_0\ \ldots\ v_k)$ into the change
$\delta_e$ at that turn. Use the identity elsewhere. The
permutation of the modified word is $\delta_e\beta_j$. It fixes
all the selected sources and on the rest reads first return of
$\beta_j$ to the unselected sources.

Give the original generator arrows variable labels in traversal
order. Put label one on every change of sheet at a turn, as in
the turn lift. Each selected source now supplies the equation
that the original path for its one traversal of $w_j$ has
label one. After imposing those equations, the remaining cycle
equations are exactly the old first returns, since the skipped
traversals have label one.

The selected paths give a valid change of coordinates. If $p_i$
is the coordinate at $i$, change a label $X$ on an arrow
$i\to k$ to $p_i^{-1} X p_k$. The same formula holds for the
product on any path. Pin the coordinate of the root to one.
Along the selected sheet tree there is then a unique way to
set all the selected path labels to one. This works even with
repeated letters, shared generator arrows and negative occurrences.
Normalizing in the same way on an ordinary spanning tree of
generator arrows gives the usual stabilizer presentation.
The two normalizations are inverse by uniqueness, over arbitrary
groups. Thus the modified presentation is isomorphic to the
ordinary group. The lifted rotation and the count follow below.

## More than one change in a word

Here is the general version. Start with disjoint copies of all
base turns, each carrying the identity permutation. The current
words on generator arrows are obtained by following lifted letters
and the current turns cyclically. A visit to a turn $e$ is indexed
by the sheet where its **next** letter starts. Left multiplying
the current $\delta_e$ by $(a\ b)$ exchanges the two continuations
at visits $a,b$. This is a split if the visits are on one current
word, and a join otherwise.

Take $q-1$ such operations satisfying three conditions.

* The unordered pairs $\{a,b\}$ form a tree on sheets.
* The turns used are individually nonbridges.
* Every operation is a split at the moment it is performed.

Then (1) also bounds the tuples admitting this more general
choice and having trivial ordinary group. In the earlier
construction a path's inverse cycle is realized by transpositions
$(v_0\ v_1),\ldots,(v_{k-1}\ v_k)$ applied in that chronological
order. Each cuts off one traversal at its selected source.

To prove the group claim with several changes per word, consider
a split at $a,b$. Read the old cyclic word as $L M$ starting
after visit $a$, where $L$ runs up to the turn ending at $b$.
The new equations are $L=M=1$, equivalent to the old equation
and $L=1$. In a coordinate change constant on each component of
the forest of earlier operations, all the earlier changes of
sheet have trivial labels. The product $L$ therefore changes
by $L\mapsto p_a^{-1} L p_b$. Its two endpoint components are
distinct. Starting with the old equations, these additional
normalizations can be made successively and uniquely modulo
the coordinates constant on the new forest components. At the
end only the single pinned coordinate remains. Equivalently
one may use these very substitutions in the presentations.
This proves the group claim without assuming disjointness of
the subwords used at different steps.

## Connected rotation and count

Each prefix of the tree operations gives one connected turn graph
component per forest component on sheets. At the start this is
true by hypothesis. A swap uses one lifted link in each of two
distinct components. All copies of original nonbridges are still
nonbridges by induction. Removing the two links keeps each
component connected, and the exchanged links connect them to each
other. The two new links lie together on a cycle. Every other old
nonbridge still has a cycle through it, since a missing link of
an old cycle can be replaced by a detour through the other component.
This also works with loops and parallel links.

The transpositions at each separate turn form a forest and hence
their product has transposition length equal to their number.
Thus the changes have total transposition length $q-1$. By the
turn lift the final connected rotation is plane, and for fixed
changes the number of named passing tuples is at most
$96mq\, S_{4mq}$.

It remains to encode the changes without a sheet factorial. Give
the incident edges at each vertex of the sheet tree their linear
order of use. Root at the chosen sheet and retain the order
restricted to children. The resulting rooted ordered tree costs
at most $4^{q-1}$ possibilities. Record the position of the parent
edge at each nonroot vertex in at most
$\prod_{i\ne o}\deg(i)\le 4^{q-1}$ ways, and a turn per edge
in at most $m^{q-1}$ ways. These data suffice. Give the sheets
names by tree traversal and take any order of operations respecting
all the local orders. Such an order exists for valid data. For a
fixed turn its resulting permutation is unchanged, since any two
linear extensions are related by swapping adjacent incomparable
operations and those have disjoint sheet pairs. The argument only
needs the final permutations. This proves (1) also for the
general split condition.

## Necessity at minimum total length

Suppose conversely that the original $\alpha$ is transitive,
the prescribed lift is connected and the changes have total
transposition length $q-1$. Factor each change minimally, in
any order respecting its own product. Their transposition graph
on sheets is connected by the lift, and is therefore a tree.
Every changed turn must be a nonbridge. Otherwise do a swap
on such a bridge first. Two disjoint connected copies then
become two components again. Each later swap decreases the
component count by at most one, making connectivity impossible.

**Finite abelianization of the modified group forces every swap
to be a split.** In fact, if $b$ operations are joins, the
abelianization has rational rank at least $b$.

For the proof let $c$ be the initial number of cyclic words
on lifted letters and $c'$ the final number. We have
$c'=c+q-1-2b$. Group the original words upstairs by merging
their classes whenever an operation joins two current words
from different classes. Splits retain the class. There are at
least $c-b$ final classes, each containing exactly the same
letter occurrences in total as at the start.

In the presentation on all $sq$ generator arrows, test additive
labels of the form $p_k-p_i$ on $i\to k$. These constitute a
space of dimension $q-1$ by transitivity of $\alpha$. The sum of
the final word rows in each class vanishes on this space because
at the start all words were closed on the sheets. So the rank
of the final equations there is at most
$c'-(c-b)=q-1-b$. This proves the assertion. In particular, for
transitive original actions in the minimum-length turn lift, a
pass is equivalent to the ordinary group test and the split
condition.

[Checks with signed words, multiple cuts and noncommuting labels](verify_sheet_tree_splits.py)
