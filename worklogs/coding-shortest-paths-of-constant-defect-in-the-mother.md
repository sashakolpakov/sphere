# Counting shortest paths of constant defect in the mother

Fix an arbitrary numerical permutation $A$ on $n$ names. Use the
[free mother path theorem](double-cosets-along-permutation-paths-in-the-mother.md)
with long cycle $H$. A jump to $B$ on a passing path must satisfy
both plane equalities. Assume that it admits a shortest factorization
into transpositions with $g$ constant throughout, where
$2g(P)=n+1-c(P)-c(HP)$.

**There are at most $C^n$ such endpoints $B$, uniformly in $A$.**
This counts the retained jump. Orders of commuting switches are
immaterial. Consequently the [reusable walk bound](reusing-an-arbitrary-permutation-in-the-path-mother.md)
needs jumps beyond this class for an unbounded rate. A sufficient
criterion for membership is a surjection of free groups below. More generally
the cost in (1) counts only the switches joining cycles on both
sides, minimized over all shortest paths.

Write $\alpha=A,\ \beta=HA,\ T=B^{-1}A$. All permutations act
rightmost first. Use the labels and the two plane equalities of
[the path test](double-cosets-along-permutation-paths-in-the-mother.md).
The incidence graph $G_A$ has one vertex per $\alpha$ or $\beta$
cycle, and an edge named $i$ joining its two cycles. The graph $G_T$
has the two joint orbit sets of $(\alpha,T)$ and $(\beta,T)$ as vertices,
and the $T$ cycles as edges joining their two joint orbits. Both graphs
are connected. The map
$$
                    F:G_A\longrightarrow G_T
$$
sends each name to its $T$ cycle, preserving the two vertex classes.

## An elementary sufficient condition for factorization

Suppose the two plane equalities hold, $g(A)=g(B)$ and $F$ induces a
surjection of fundamental groups. Then there is a shortest transposition
path from $A$ to $B$ along which **every** switch preserves $g$.
In particular the jump is a bijection of label lists over every group.

Indeed $G_A$ and $G_T$ have the same rank $2g(A)$ by (4) in the path
test. If $T$ is nonidentity, some two different edges $i,j$ in one
$T$ cycle share a vertex in $G_A$. Otherwise $F$ is locally injective.
For two vertices with the same image take a reduced path between them.
Its image is a reduced loop, also the image of a reduced loop at the
initial vertex by surjectivity. The two images coincide since based
homotopic reduced paths in a graph are identical. Unique path lifting
forces the two vertices to coincide. Local injectivity now forces edge
injectivity, which is impossible. Nor can $i,j$ share both ends,
since their two-edge cycle would die under the induced surjection on
first homology between free abelian groups of equal rank.

Switching $i,j$ thus splits one list and joins the other, preserving
$g$. Write $A'=A(i\ j)$. The remaining permutation is $T'=T(i\ j)$,
one step shorter. Both plane equalities persist by minimum-path
interpolation.

For the remaining surjectivity suppose the $\alpha$ cycle splits.
Identify the two $\beta$ vertices at $i,j$ and fold the edges $i,j$
to one edge. This gives a quotient $C$ of $G_A$ through which the old
map to $G_T$ factors. The new incidence graph $G_{A'}$ is obtained from
$C$ by splitting that $\alpha$ vertex and giving each piece a copy
of the folded edge, namely $i$ or $j$. Its projection to $C$ is
therefore a single fold.

The projection $G_{T'}\to G_T$ also folds the two new edge classes.
Their $\beta$ endpoints coincide because $i,j$ have merged there.
Their $\alpha$ endpoints are distinct. Indeed the $\alpha$ joint orbit
count increases by one by the plane equality, since both $c(A')$
and $c(T')$ increase by one. The old joint partition is recovered by
joining these two vertices, since adjoining $i\sim j$ to the new
cycle partition of $A'$ restores the old one, and $B$ is unchanged.
The analogous joint partition on the $\beta$ side is unchanged by
the second plane equality and the merger.

Each fold identifying two edges with one common vertex and two
distinct opposite vertices induces an isomorphism on fundamental
groups. Extend the two edges to a spanning tree and use its image
tree in the folded graph. The remaining edges give corresponding
free bases. The two paths from $G_{A'}$ to $G_T$, via $G_{T'}$ or
via $C$, agree edge by edge. This proves surjectivity at the next
stage. The case of a split in the other list interchanges the
vertex classes. Iterate to obtain the stated path. Each step is
a label bijection by the single-switch calculation in
[the reuse argument](reusing-an-arbitrary-permutation-in-the-path-mother.md),
and interpolation applies to their composition.

This argument treats the initial surjection as a sufficient hypothesis.

## Replacing repeated uses by disjoint pairs

Given any such factorization on $n$ names, write its switches in
chronological order, so that $A$ is multiplied on the right by
their product. At site $i$ take $m_i$ consecutive copies in **both**
initial rotations, where $m_i$ is the number of switches using $i$
or one if there are none. Use each site's copies in decreasing order
of copy number. Thus the new switches form a disjoint matching.

The first copies always represent the original names. At every
prefix, taking first returns of either rotation to these copies
gives the corresponding old rotation, and every cycle meets them.
Before a switch involving $i$, the chain from the first copy to
the copy about to be used is still consecutive, since all earlier
uses were later in the chain. Switching successors at two such
copies therefore exchanges the next first copies exactly as in
the old operation. If this splits a cycle, each part still contains
one of the two first copies. This proves the assertions by induction.

The joint orbit counts comparing the initial rotation to any prefix
are unchanged on each side. Indeed all copies of one name lie in
one initial cycle. In the old system the product of any prefix has
cycles precisely the connected components of its switch graph.
This holds because a shortest transposition word joins distinct
cycles at every step starting from the identity. Thus its switch
graph is a forest. In the new system the pairs join exactly the
same initial cycles as those forest edges. The same argument works
for a subword between two prefixes by using the representative chains
at the earlier prefix for the still unused copies. Hence both plane
equalities hold on the enlarged system. In the Euler differences
the initial and final cycle counts and joint orbit counts agree
with the old ones, and the transposition lengths are unchanged.

If there are $k$ switches on $t$ touched names, their forest gives
$k\le t-1$ when nonempty. The enlarged size is
$n+2k-t\le 2n$. For a fixed original pair of rotations the copy
counts cost at most $\binom{2n}{n}$ choices, by distributing at most
$n$ extra copies. Given these counts and the disjoint matching,
one recovers all original switches and the order of uses at each
site. The precedence constraints admit the original chronological
order. Any two linear extensions are related by interchanges of
adjacent incomparable switches, for example by successively moving
the desired next switch to the front. Incomparable switches have
disjoint supports and commute. Thus the original product and $B$
are determined, with no cost for the schedule.

## Decoding disjoint switches

We now have two arbitrary fixed permutations on $N\le2n$ names.
Take any partial matching of the names. A switch exchanges the
successors at its two sites in each permutation. Suppose that

1. on each side the initial and final permutations satisfy the
   plane equality, and
2. in some common order of the switches each splits a cycle on
   one side and joins two cycles on the other.

We give an $O(N)$ bit description of this matching. The two sides
can be processed at **different times**.

On one side call the unions of initial cycles connected by the
pairs already used the components. In any order of the matching,
a switch within a component always splits a current cycle.
To prove this, let $c,c'$ count initial and final cycles, $o$ final
components and $d$ pairs. The plane equality is
$c+c'=d+2o$. Exactly $c-o$ switches join components. Each must
join cycles, and the total number of joins is
$(c+d-c')/2=c-o$. This argument works in reverse as well.

Orient the work by the order in condition 2. On either side the
pairs joining components in that order give a forest on the initial
cycles. Every splitting pair has its ends connected by a path of
earlier forest edges, possibly empty. Each forest edge is a splitting
pair on the other side. This gives acyclic dependencies, used for
the proof only.

Initially on each side specify all pairs on single initial cycles.
These pairs are noncrossing in each cycle since applying one then
an interlacing one would give a join within a component. Use two
parenthesis signs and a blank on the names in each cycle, read from
the least name, to specify them. Apply these splits on this side.
Queue the pairs for processing as joins on the other side. Use any
fixed rule for initial ordering and for breaking ties in the queue.

When processing a queued join, apply it on its joining side, then
specify and perform **all** newly enabled splits on that same side.
Queue their joins on the opposite side.

Specifically, on the encoding side, use the forest just described
and enable a splitting pair as soon as its path is present.
The queued joins always connect distinct components by the forest
property. Each newly enabled split crosses from one old component
to the other. Its two sites are on the single cycle just formed,
since they must be on the same cycle and no other cycle meets both
components. The acyclic dependencies ensure every pair is eventually
processed. Otherwise the first missing split in the original common
order would have all its required joins processed by the time the
queue empties.

### Recording the new splits

The newly joined cycle is a concatenation of two known intervals,
one from each old cycle. A new splitting pair has one site in each
interval. Give a stop bit if there are no new splits. Otherwise
choose one such pair. Switching it cuts the cycle into two children,
each consisting of a suffix of one interval followed by a prefix
of the other. Each remaining new split must lie within one child,
again by the component rule. Recurse on the children in a fixed
order, always using their two inherited intervals.

To record one split, give a bit saying which child is shorter,
then the lengths of its suffix and prefix. This identifies both
cut sites since the split exchanges successors. With self-delimiting
binary integers this costs $O(1+\log(1+s))$ bits where $s$ is
the smaller child size. There are $O(N)$ stop and decision bits.

Reverse the actual order used on this side. At the reversal of
each split, its two children are joined in **different** reverse
components. If the smaller component size is $t$, then $s\le t$.
Charge $\log_2(1+t)/t$ to each name of the smaller component.
Its size at least doubles at each charge to that name. The charges
to a name sum to at most $\sum_{j\ge0}(j+1)/2^j$ by monotonicity
of $\log(1+t)/t$. Thus the total is $O(N)$, on both sides together.
The decoder follows the recorded splits and deterministic queue.
It needs no forest, vertex names beyond the original numbering,
or chronological order. This proves the bound.

[Checks of the two orders, disjoint copies and recovery](verify_constant_defect_code.py)

## Only simultaneous joins need explicit partners

There is a version for **every** jump satisfying both plane
equalities. Over its shortest transposition paths define $d(A,B)$
as the minimum number of switches that join cycles on both sides.
Then for $r\ge0$
$$
       \#\{ B:d(A,B)\le r\}\ \le\ C^n (2r-1)!!,                  \tag{1}
$$
with $(-1)!!=1$. The minimum number of simultaneous splits is
$d(B,A)=d(A,B)+g(A)-g(B)$ by reversing the same paths.

Indeed expand the copies along a minimizing path. This works
unchanged for variable $g$. On the expanded slots mark the four
types (split on the first, second, both, or neither). Specify
the matching on the simultaneous joins explicitly in at most
$(2r-1)!!$ ways. Postpone all simultaneous splits on both sides
and begin both queues with the known joins, after recording
the initial splits among the pairs of mixed type. Use the same
procedure for the mixed pairs. The dependency paths for their
splits involve only joins in the original order. Every such
join either was given or corresponds to an earlier mixed pair.
The bound on split descriptions works for the actual order
extended by any valid ordering of the postponed splits.
Finally every postponed pair is on one current cycle on each
side, since all joins have been executed. The postponed matching
is noncrossing on the cycles on the first side and a parenthesis
word per cycle suffices.

For a disjoint matching one can also find $d$ by a closure rule.
Start by declaring some pairs known. Repeatedly declare a new
pair known if its sites are connected on either side by the
initial cycles and the known pairs. The least number of initial
pairs needed to reach all pairs equals $d$. Indeed every shortest
word for a disjoint matching uses exactly its pairs, by the
switch forest property. A switch joins both sides exactly when
neither connection is present. Taking all such switches as
initial pairs suffices. Conversely applying the initial pairs
first and following the closure gives at most that many
simultaneous joins.
