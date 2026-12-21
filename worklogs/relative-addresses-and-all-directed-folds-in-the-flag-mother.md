# Relative addresses and all directed folds in the flag mother

Use the flag action with rank changes $s_0,s_1,s_2,s_3$ on $24N$ flags.
Each generator is an involution, and $s_i,s_j$ commute for $|i-j|>1$.
The $\langle s_0,s_1,s_2\rangle$ orbits are the regular 24-flag packets.
We count up to simultaneous relabelling. The
[flag inverse](pure-triple-origamis-encode-sphere-triangulations.md)
recovers the original packet identifications. Take the one-vertex case
with edge degrees at most a fixed $D$. Equivalently the vertex residue
is transitive, with the plane cycle equality below, and each
$\langle s_2,s_3\rangle$ orbit has at most $2D$ flags.
The [bounded-degree recoding](../bounded-degree-one-vertex-recoding.md)
allows $D=24$ for the upper-bound problem.

## Two closure rules

Take a spanning tree of the graph on packets whose edges are the
$\langle s_0,s_1,s_3\rangle$ orbits (paired faces).
Start a partition of the flags with all $s_1,s_2$ links and all
$s_3$ links of tree faces. Close to stability by both of these rules.

* **Face.** If $x\sim s_3x$, join the two ends of every $s_3$ link
  on this paired face.
* **Edge.** If $x\sim y$ and $x,y$ belong to the same
  $\langle s_2,s_3\rangle$ orbit, join $s_0x$ and $s_0y$.

Here $\sim$ denotes the current equivalence. The closure is independent
of the order of legal moves by monotonicity. Write $q$ for the final
number of blocks.

**Theorem.** The number of these actions admitting some choice of
tree with at most $q$ final blocks is at most
$$
                           \exp(O_D(N))\,q! .                       \tag{1}
$$
Both rules may be used in arbitrary alternation for any number of
rounds. The edge rule permits **every pair** of occurrences of the
same oriented edge. No choice of reference occurrence is required.

In the [rank order $(3,0,2,1)$](the-five-cyclic-lists-on-the-thirty-roles.md#reading-the-rank-order-graph)
this has the following direct interpretation. A corner is a
$\langle s_1,s_2\rangle$ orbit. The tree identifications leave
$N+3$ corner classes, since each packet after the first contributes
one new corner. A paired face agreeing at any corner must agree at
the other two. For each old edge choose one of its two end orbits
in $\langle s_2,s_3\rangle$. Each flag $x$ at that end gives a
directed arc from the corner of $x$ to that of $s_0x$. Since $s_0$
exchanges the two end orbits, the edge rule identifies targets at
any common source and sources at any common target. This is the
usual deterministic folding rule in both directions. The remaining
arcs for a given oriented label form a partial bijection after
parallel copies are suppressed. In particular the rule does not
require the other lifts of a label to become loops just because one
lift is a loop.

## Relative addresses for partly known graphs

Let $G$ be a graph on $n$ sites, of bounded degree. Suppose each
induced subgraph on $m$ sites splits into parts of size at most
$\alpha m$ by deleting $O(m^{1-\epsilon})$ edges, for fixed
$\alpha<1$ and $\epsilon>0$ and all $m\ge2$. Then some bijection
$a:V(G)\to\{1,\ldots,n\}$ satisfies
$$
               \sum_{xy\in E(G)}\log_2(2+|a(y)-a(x)|)=O(n).       \tag{2}
$$
Indeed recursively place the children of each split in consecutive
intervals. Each edge cut there costs at most $\log_2(2+m)$.
Charging each site of the parent $O(m^{-\epsilon}\log(2+m))$
pays for that split. The ancestor charges at a site sum to a
constant by geometric growth. For plane graphs of bounded degree
one may use the [planar separator theorem](https://epubs.siam.org/doi/10.1137/0136016)
on the underlying simple graph, isolating the separator vertices
and paying for their incident edges. This gives $\epsilon=1/2$.

For fixed $r$ the same $a$ gives a linear sum in (2) over the
endpoints of **all walks of length at most $r$**. A walk's charge
is bounded by the sum of its steps' charges for nonempty walks,
by the triangle inequality and $2+b+c\le(2+b)(2+c)$. Each step
occurs a bounded number of times in this total. The constants may
depend on $r$ and the degree bound.

In particular take any graph of links that will gradually become
visible, and any list of requested pairs. If their joint logarithmic
sum in (2) is linear, store at each source the **signed difference**
$a(y)-a(x)$ for its link or query, in a self-delimiting binary code.
Assume the ports of each site are identified or separately marked.
The addresses themselves are unnecessary. When links are revealed,
give their reverse readings the opposite differences. Inside a
visible component, choose a temporary origin and integrate along
the visible links. The result is $a$ up to a translation, since
every visible difference is true. At a query source $x$ add the
stored query difference to this relative coordinate and look for
the result in the same component. There is at most one hit by
injectivity. A hit is the true target and occurs precisely when
the target belongs to this component. This argument allows
arbitrary orders of revelation, cycles of visible links and
interlaced query pairs.

## Applying the addresses to the flag generators

Name the flags using only the packets, $s_0,s_1,s_2$ and the tree
face identifications. There are $\exp(O(N))$ such records. Root a
packet tree, order its children by the local face positions, and
record the ordered tree, the used local faces and the bijections of
their triples. The packet coordinates and these data give $s_3$
on the tree faces. The tree need not have been chosen canonically.

Use (2) on the **other** graph, with generators $s_1,s_2,s_3$.
This graph is the connected trivalent vertex residue. In the
oriented flag action the two shores have opposite rotations of the
three colours, so the rotation circuits are the two-colour orbits.
Their counts for colours $12,13,23$ are $4N,6N,2N+2$ respectively,
counting packet corners, paired face corners and old edge ends.
This is the plane equality $24N-36N+(12N+2)=2$. See also the
[plane vertex test on the black flags](two-closure-rules-for-a-flag-mother-matching.md#two-ranks).
Only the existence of this plane graph is needed to price the record.

Use the names from the packet tree to store at every flag $x$
$$
                   \partial_w(x)=a(wx)-a(x)
$$
for $w=s_1$ and for all alternating nonempty words in $s_2,s_3$
of length at most $2D$. This includes $s_2,s_3$. Involutivity
reduces any word on these two generators to an alternating one.
Between any two flags of the same end orbit there is a simple
path of length less than $2D$. The total record costs $O_D(N)$
bits by (2), including all the word slots in a fixed order.

Initially the visible links are just those used to start the
partition. Their differences are supplied in the record.
Use the relative-coordinate lookup in the current visible components.

* A successful $s_3$ query at $x$ gives the actual flag $s_3x$.
  For all $u\in\langle s_0,s_1\rangle$ the rule
  $s_3(ux)=u(s_3x)$ gives the other links of that paired face
  using only known generators. Add them with their own $s_3$
  differences.
* A successful query at $x$ for a word $w$ on $s_2,s_3$ gives
  $y=wx$. Then $w(s_0x)=s_0y$, since both letters commute with
  $s_0$. Add that link with the recorded difference
  $\partial_w(s_0x)$. In particular no intermediate step of $w$
  at $s_0x$ has to be visible.

Repeated scans give precisely the stated closure. Every added link is
true, and the lookup succeeds whenever the corresponding hypothesis
of a rule holds. Neither the successful word choices nor a chronology
need be sent.

For $b$ final components choose one canonical flag per component
in the packet-tree naming and supply their absolute addresses. This
takes at most $\binom{24N}{b}b!$ choices. Translation in each component
now gives all addresses. Inverting the address table at
$a(x)+\partial_{s_3}(x)$ recovers $s_3x$ everywhere. This proves (1).

The bound is conditional on $q$ for the class being counted. It
does not prove that all passing inputs have a tree with $q=1$, or
even $q=O(N/\log(2+N))$. Either estimate would suffice for the
general exponential upper bound.

[Check on flag permutations, including shuffled asynchronous scans](verify_flag_relative_addresses.py)
