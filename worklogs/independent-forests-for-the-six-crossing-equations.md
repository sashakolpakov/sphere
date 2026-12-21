# Independent forests for the six crossing equations

Take the [twisted square](two-permutation-pairs-and-the-six-crossing-equations.md)
$K^2=YKZ$, with
$$
 C=Y^{-1}K,\quad A=K^{-1}Z,\quad W=Y^{-1}Z=CA.
$$
Use two banks, respectively $(S,T)=(Y^{-1},Z)$ and $(C,A)$.
On each bank suppose that in each orbit of size $r$,
$c(S)+c(T)+c(ST)=r+2$, using the cycle counts on the orbit.
The banks need not be transitive. The actual correspondence
between the two copies of the names intertwines $W$.

We count up to simultaneous renaming. Equivalently take one
representative per bank type and count correspondences up to
the two independent automorphism groups. If both banks are
prescribed on fixed names and all bijections are wanted, one
must multiply the estimate by at most the product of their
automorphism orders. This distinction matters for repeated
components.

**Choices.** From each bank select some of the arrows $x\to Sx$.
Require that, when their endpoints are projected to the **other**
bank's orbits, the selected edges form a forest. This condition
is separate for the two selections. One may use $T$ arrows
instead or as well, representing $x\to T x$ by the reversed
$S$ arrow between $W x$ and $T x$. This changes neither product
cycle nor orbit at either end. Use a physical arrow only once.
If the full action is transitive one can select a spanning tree
in each projection, since the other bank's internal steps and
all the first bank's $S$ steps together act transitively.

Start with $W$ cycles and join the two end cycles of each selected
arrow. From this partition apply two rounds of the
[adjacent cancellations](transporting-internal-arrows-after-the-first-six-crossing-joins.md).
In each round use the cyclic list
$$
                  i,\ Ci,\ Ki,\ CKi,\ CZi,\ Zi .
$$
For any two disjoint adjacent pairs equal within their respective
pairs in the current partition, join the two remaining blocks.
Take components simultaneously.

**Bound.** If these choices can leave at most $q$ blocks, the count
is at most $\exp(O(n))q!$. The selections can depend on the
solution. In particular they need not come from a simultaneous
insertion into $K$.

## Recording the selected edges

The union of the selections is a forest on the product cycles.
Indeed a circuit would project onto a closed walk in either orbit
graph after deleting the edges internal to those orbits. Any
nonempty projection uses distinct forest edges, which is impossible.

Mark each selected edge on its own bank. Supply the endpoints and
links of its copy on the other bank as follows, using the freedom to name the orbits.

Each bank with the copied forest has an exponential number of
types. Root each tree of orbits and encode the individual
two-permutation types in preorder. In each orbit use a canonical
list of names and a bounded number of incident places per name,
one for each possible endpoint role of a copied arrow. Mark
the position of the parent link and all outgoing child
positions. Use their order as the child order. Thus the ordered
forest and local marks distinguish every link. No parent or
child address must be written. All marks cost $O(n)$ bits.
These data now fix the names on each bank separately.

## A common order inside each joined block

At each position $x$ in a $W$ cycle reserve two ports for each
bank. Use the same local order on both banks, with the incoming
port preceding the outgoing port for each bank. Within a bank
pair the outgoing port at $x$ with the incoming one at $Sx$.
First consider only that bank's own ports. Let $\rho$ turn to the
next port in the expanded $W$ cycles and $j$ exchange paired ports.
Then $\rho j$ acts on outgoing ports as $S$ and on incoming ones
as $WS^{-1}$. Consequently
$$
                     c(\rho)+c(\rho j)=n+2o ,
$$
where $o$ is the number of bank orbits. The rotation with edge
reversal thus has equality in the cycle inequality on each orbit.

Install the selected edges of the other bank in the ports reserved
for them. Each connects two different current orbits by the
forest property. It joins two $\rho j$ cycles, so the equality
persists with the new edge and orbit counts. Unused port
positions are just marks in the cyclic lists.

Contract all selected edges, including those of the bank itself.
Combinatorially this splices the two current vertex cycles at
the selected ends. Keep the two ends as **marks** for undoing
the splice. Each step joins different vertex cycles by the
union forest property. With contracted ends skipped, each
$\rho j$ cycle keeps its order, simply losing those ends.
A component consisting of an isolated vertex after contraction
needs only its circular list of marks. The same splices occur
on both sides because the selected ports correspond. Thus the
new order, with all the marks, is common to the two copies of
each joined block. It can also be obtained by composing the
original rotation on the full port lists with the transpositions
of the selected ends on the right.

On the single cycle of a joined block, the uncontracted edges
internal to that block form a noncrossing matching of their
ports. Indeed deleting edges preserves equality on each
remaining component by the split and join argument for rotations.
Two interlaced pairs alone at a vertex would yield one product
cycle instead of three. The splice marks themselves are also
paired without interlacing. Undoing splices in any order must
always split a cycle since their transpositions are disjoint
and the original edges formed a forest.

At linear total cost supply on each bank the other bank's
internal edges on these lists. The selected arrows are already
given, and the remaining internal pairs just need a bitmap and
parentheses. Choose a common starting port with a local mark per
block. The internal $T$ steps follow from $T=S^{-1}W$, as $W$
never leaves a block. This proves the internal transport
assertion needed to run one round.


## Why the second round also works

For the short-walk bound on an augmented bank use the following
permutations and partial matchings on the common port list.

* Use the contracted cyclic order and the remaining native pairs.
  Extend their exchange by fixed points at unused positions.
* Use one separate noncrossing matching within each list for
  the splice marks and one for the copied internal pairs.
  Keep a bounded port type at each position.

The first item has equality on each orbit. Adding fixed points
in the exchange at marked positions subdivides a product cycle
and contributes one singleton to the exchange count for each
new position. An entire list of marks by itself also has equality.
Hence on any subset the cyclic order and the exchange restricted
by skipping have at most exponentially many types in the subset
size, by the [skipping argument](transporting-internal-arrows-after-the-first-six-crossing-joins.md#short-walks-in-one-bank).
Retain flags for actual arrows. Each additional matching remains
noncrossing upon retaining just its pairs internal to the subset
on the restricted lists. These cost linear space independently.

The original unspliced order is a bounded word in these data
by the formula with the splice transpositions. Thus all native
steps, internal copies, and steps of the common cyclic order
cost bounded length in this diagram. Taking a fixed-radius
neighbourhood proves exactly the short-walk estimate on a joined
block or any union of them. Apply the
[common local naming proof](transporting-internal-arrows-after-the-first-six-crossing-joins.md#naming-the-two-copies-together)
using the spliced order as the initial connected marked cycle in
each block. This supplies the internal steps for the second round.
The remaining $q$ matches prove the bound.

## Application before the thirty-role insertions

In the [thirty-role action](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations)
the first pair has $o$ orbits and the coefficient equality on each.
The second pair has $o$ orbits as well by the
[orbit calculation](universality-of-the-pure-twisted-square-in-the-flag-mother.md#realizing-both-trees-in-the-permutation-table).
Since its factor cycle counts are exchanged and its product is
unchanged, it too has equality on every orbit.
Choose **any** tree of the first orbits using letters $i$
and **any** tree of the second orbits using rows $j$. A letter
links $i$ to $Ci$ on the second bank, a row links $Cj$ to $Kj$
by $Y$ on the first. Their projections are precisely the two
trees since $Ci$ and $Ki$ have the same first orbit and $Cj$
and $j$ have the same second orbit. Thus one may start the
cancellations after joining $[i]$ with $[Ci]$ for selected letters
and $[Cj]$ with $[Kj]$ for selected rows. Brackets denote original
$W$ cycles. The two index sets may be unrelated.

In particular, for the universal inputs the \(30\) roles can
be marked in \(O(n)\) bits. From \(K,Y,Z\) recover \(C=Y^{-1}K\)
and \(B=K Z^{-1}\). The role marks and the two permutations give
back the four old matchings by reading the paths between marked
chambers. Thus the unlabelled comparison applies before any orbit
mergers by insertion. With \(n=360N\), proving \(q=O(N/\log(2+N))\)
for some choice on every input would suffice for an exponential
bound on the sphere count. The estimate does not assert existence
of such choices.

[Permutation checks of both independent forests and the common order](verify_independent_crossing_forests.py)
