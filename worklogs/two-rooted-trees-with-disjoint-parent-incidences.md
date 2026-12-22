# Two rooted comparison trees with disjoint parent incidences

In the [cubic generator comparison](two-cubic-generators-with-one-fixed-site-each.md)
the simultaneous selection admits a direct greedy proof. It
gives the following extra property. Root both $H(P)$ and
$H(R)$ at the pin word, where $PR=a$ and $R\le a$. The
incidence leading from any nonpin word toward the root in
$H(P)$ is different from the one in $H(R)$. The third incidence
can be prescribed in advance by **any** perfect matching of
words to names.

## Ordered lists of outgoing arcs

Here is the directed graph lemma. Take a root and $k$ other
vertices, each nonroot vertex the head of exactly two arcs,
and no arcs entering the root. For every vertex order its list
of outgoing arcs linearly. Parallel arcs are allowed. Suppose
each nonempty set of nonroot vertices has at least two incoming
arcs from its complement.

One can colour the arcs red and blue so that

* the red arcs are an outward spanning tree from the root, and
* for each blue arc replace its tail by the head of the
  immediately preceding arc in the same list, leaving the tail
  as is for first positions. These modified blue arcs are also
  an outward spanning tree from the root.

The preceding position is read in the **original** list,
irrespective of colour.

Start with the root reached. A candidate arc has unreached
head and reached modified tail. Delete any candidate preserving
reachability from the root in the remaining directed graph,
colour it blue and mark its head reached. The remaining graph
is initially reachable by the cut assumption.

To see this cannot stall, suppose unreached vertices remain.
There is a candidate. Indeed any original list at a reached
vertex with an unreached child supplies a candidate at its
first unreached child, and some such list exists by reachability.
If stalled, every candidate is a bridge, meaning its deletion
makes a nonempty set unreachable. Pick a candidate $e$ with
such a set $S$ of minimum size. Then $S$ contains the head
of $e$ but excludes its tail. Its only remaining incoming
arc is $e$.

No candidate has tail in $S$. Otherwise deleting such a
candidate $f$ leaves all vertices outside $S$ reachable
by paths avoiding $e$, since these paths never enter $S$.
It also leaves the head of $e$ reachable via $e$. Thus the
set lost by deleting $f$ is a proper subset of $S$, a
contradiction.

Take the nonempty set of unreached vertices in $S$. It gets
no arc from a reached vertex of $S$, since the first unreached
head in that list would supply a candidate. All its incoming
arcs in the original graph are still present, because removed
arcs have reached heads. It therefore has just one incoming
arc, contradicting the cut hypothesis. The greedy process
finishes. The remaining red graph is reachable with one
incoming arc at each nonroot vertex, proving the lemma.

## Application to the two cubic generators

Keep the typed names and words on $3k+1$ slots from the cubic
generator comparison. The exponent matrix is square and
invertible, so choose a perfect matching of names to incident
words using one actual slot for each match. Call these slots
reserved. The pin must be matched to the anchor. Index words
by their matched name, taking the pin as root.

At every name list its other slots in the order of $a$ starting
just after the reserved one. A slot at name $v$ belonging to
word $u$ gives the arc $v\to u$. Each nonroot word has two
incoming arcs. For a singleton set of nonroot words both
arcs are external, since its reserved nonanchor name occurs
only once. For a set of $d\ge2$ nonroot words, at most one
external arc would leave at least $d-1$ words supported
entirely on their $d$ matched names. There are no anchors
among these names. Since at least one internal word exists,
all three types are represented, and the internal columns
have two independent relations on their rows by type totals.
Their rank is at most $d-2$, impossible by independence.

Apply the directed lemma. Call a slot blue or red according to
its arc and keep the reserved slots separate. Let $P$ act
by first return of $a$ to nonblue slots, fixing the blue ones
individually, and put $R=P^{-1}a$. On each name, $R$ cycles
the nonblue slot immediately before a run of blue slots
together with that run in order. Other nonblue slots are
fixed. In particular $|P|=|R|=k$ and $R\le a$.

The graph $H(P)$ is a tree. Remove its singleton leaves from
blue slots and contract the reserved incidences, giving
exactly the red tree. Its parent slots at the word vertices
are the red ones. In $H(R)$ replace each cycle vertex by
the consecutive path through the incident words, starting
with its nonblue slot and following its blue run. Those paths
form exactly the modified blue tree. Thus $H(R)$ is a tree
with blue parent slots, as asserted. This proves the stronger
selection, including $k=0$ with empty arc lists.

Equivalently, with $[i]_a$ the name and $[i]_W$ the word,
one has chosen a single blue slot $i$ per nonpin word such
that both of the following are trees:
$$
   [a^{-1}i]_W\longrightarrow[i]_W,\qquad
   \{[Wi]_a,[W^2i]_a\}.
$$
The first is rooted outwards at the pin. The second follows
by instead suppressing the degree-two nonpin words after
removing the blue leaves of $H(P)$ and dropping the pin leaf.


## The triangle order can matter

It does not suffice in general to take the slot **after** the
reserved one in every triangle as blue, even if the perfect
matching can be chosen. The same is true for using the slot
before in every triangle, and even if both colours use the
original directed graph without any tail changes.

On $0,\ldots,15$ take $W$ with cycles $(i,i+5,i+10)$ for
$0\le i<5$ and pin 15. Use the following cycles of $a$ in
order, named $A,B,C,D,O,Z$:
$$
 (0,1),\quad (2,3,4),\quad(5,7),\quad(6,8),\quad(9,13,15),
 \quad(10,11,14,12).
$$
The plane test gives joint transitivity and difference cycle
count six. The words are $ACZ,ADZ,BCZ,BDO,BOZ$ with pin $O$.
They force $A=B$ and $C=D$ by direct cancellation. Hence
$Z=1$ by the first and fourth words, so all letters are
trivial. The three slot types are the consecutive blocks
of five sites.

For each matching below the string gives the reserved names
in order. A one indicates that the indicated arcs form an
outward spanning tree. A plus means using the slot after
each reservation and a minus means using the slot before.

| Reservations | Direct $+$ | Direct $-$ | Modified $+$ | Modified $-$ |
|---|---|---|---|---|
| ADCBZ | 0 | 1 | 0 | 1 |
| AZCDB | 0 | 0 | 1 | 0 |
| CABDZ | 0 | 1 | 0 | 0 |
| CAZDB | 1 | 0 | 1 | 0 |
| ZACDB | 1 | 0 | 1 | 0 |

These are all five matchings since the pin is necessarily
reserved. A direct and modified column of opposite signs
never both pass in a row, nor do both direct columns.

[Checks of the two selections and the order example](verify_greedy_blue.py)
