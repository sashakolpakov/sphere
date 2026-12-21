# Counting double merges by complementary tree choices

Fix a connected plane pair $A,B$ in the free mother and take a
contracted partner $C$ with full rational return rank. For **any**
reduced transposition word of $C^{-1}$ form two graphs on the
cycles of $A$ and $B$. Each step is an edge in both graphs,
using its original endpoints. Let $T$ count partitions of the
steps into a spanning tree on the first graph and a spanning
tree on the second. Distinct parallel edges are distinguished.

Write $h(C)$ for the fewest [double merges](sorting-double-merges-in-the-free-mother.md)
in any reduced word. Then
$$
                   1\ \le\ 2^{h(C)}\ \le\ T.                   \tag{1}
$$
Consequently if some word admits at most $T_0$ complementary
tree pairs, the number of such partners is at most
$$
                   K^n n^{\lfloor\log_2 T_0\rfloor}.           \tag{2}
$$
In particular $T_0=\exp(O(n/\log(2n)))$ suffices for an
exponential bound. One can minimize over all orders of the
four arrows as well. For a perfect matching there is only one
set of transpositions.

## Why the tree pairs exist

The steps form a forest on the names spanning each $C$-cycle.
Their oriented differences of site vectors give an integral basis
for the kernel of the $C$-cycle sums. Taking $A,B$-cycle sums
sends this basis to the stacked incidence columns of the two
graphs, using the same orientation on the two sides. This map
is injective by full rank of the $A,B,C$ cycle array. The graphs
are connected since $A,C$ and $B,C$ are transitive pairs.
The number of columns is $|C|=c(A)+c(B)-2$. Drop one vertex
row on each side and expand the resulting nonzero determinant
by its two row banks. Each nonzero term in this expansion is
a pair of complementary spanning trees and is $+1$ or $-1$.
Thus $T$ is positive. We count all these terms before any
sign cancellations.

## Isolating one partition

Starting with all $T$ partitions, choose any edge whose assigned
side varies in the current family and retain the smaller nonempty
class according to its assignment. Each choice leaves at most
half the previous family. Stop at a single partition, after
selecting a set $F$ of at most $\lfloor\log_2 T\rfloor$ edges.
Write $X,Y$ for the two resulting trees. No other partition
agrees with them on $F$.

For each $e\in X$ draw arcs from $e$ to the edges of the
$Y$-tree path between its ends in the second graph. For each
$e\in Y$ use the $X$-tree path in the first graph. A loop in
the opposite graph gives the empty path. This is the
[fundamental path dependency graph](common-tree-rank-potential-and-canonical-blocks.md).

After removing $F$ this directed graph is acyclic. Otherwise
take a shortest directed cycle. The only arcs among its members
are its own successive arcs, since any further arc shortens
the cycle. Exchange all edges on this cycle between $X$ and $Y$.
In the first graph, each incoming edge has exactly its successor
among the outgoing edges on its fundamental path. In the incidence
basis of the tree, the submatrix of the incoming columns on the
removed coordinates is thus a signed permutation matrix.
Replacing those columns preserves the basis, giving a new tree.
The same applies in the other graph. This gives a different
partition agreeing on $F$, a contradiction.

## Paying only for the selected edges

Read $F$ first. Then repeatedly choose a remaining vertex of
outdegree zero in the remaining directed graph. Its entire path
in the opposite tree has already been read. Thus on at least
one side the two ends already lie in the same coarse block.
Only steps of $F$ can join two blocks on both sides.

This order can be used even for transpositions that share sites.
Keep the unread factors in their original order up to conjugations.
Bring each chosen factor to the front of the unread word by
$tu=u(utu)$. After each choice every unread transposition still
has its original endpoints modulo the equivalences generated
by already chosen edges. Indeed a conjugation by the chosen
transposition just interchanges two newly equivalent endpoints.
The two coarse partitions therefore evolve exactly as in the
abstract edge order. The whole word remains reduced since its
product and length are unchanged. By the
[cycle change formula](all-parallel-classes.md#every-intermediate-prefix-of-genus-zero),
joining a coarse block is equivalent to merging cycles at that
step. This proves (1) and hence (2).

## Cancellation and the strict matching problem

For a pass the absolute incidence determinant used above equals
one. Indeed drop the two indicated cycle rows from the square
$A,B,C$ system. Omitting one row in each of two banks preserves
its integral row span since the sum in each bank is the all-ones
row. Triviality of the positive group gives the entire integral
lattice. In each $C$-cycle take the basis of differences along
the steps and one site vector. The $C$-rows on the extra vectors
form an identity matrix, leaving the stacked incidence determinant.
Thus the smaller of the two sign classes has size $(T-1)/2$.
A large forced value of $h$ necessarily entails cancellation.
For instance the [twelve-name insertion](forcing-double-merges-in-every-order-of-the-four-arrows.md)
forces $T\ge 2^{n/24}$ in every word in every ordering of the
arrows, even for a cyclic input.

For the [connected strict matching problem](connecting-both-projections-of-a-strict-matching.md)
all projections are connected plane, so the same proof applies
directly. A superexponential family can therefore be sought among
single strict matchings for which
$\log(T)\log(2m)/m$ tends to infinity. For any fixed upper
bound on this ratio the count is at most exponential by (2).
The inequality is a necessary growth condition. It does not
count different matchings from the different tree partitions
of one matching.

[Checks of tree isolation and word reordering](verify_tree_disclosures.py)
cover 240 words. The exchanges change 161 unread transpositions
with common endpoints. None of the 272 double merges occurs
outside the 280 selected steps.
