# Cancellation of matching entropy across a Whitehead-graph cut

In the common return tree of the one-tetrahedron mother, the
triangular overlap presentations for one pair \(A,W\) all have the
same cubic Whitehead graph. The matching of opposite generator germs
is still unknown. The following estimate controls a whole bank of
such matches at once from rational first homology. It also applies
to arbitrary triangular presentations with a fixed cubic Whitehead
graph. [Fixed graph and tree decomposition](series-parallel-return-incidence-and-four-sheet-free-factors.md)

Specify a Whitehead graph \(L\) with its individual edge incidences
numbered at each vertex. Vertices represent the two germs of each
generator, prior to specifying which two belong together. A
completion pairs the germs and pairs the incidences at each matched
pair bijectively. Reversing a graph edge traverses a relator corner.
Transferring across paired incidences traverses the intervening
generator. Require the alternating circuits of these two involutions
on incidences to read triangles, with their three generator
occurrences counted separately. Repeated symbols in a word and
loops of \(L\) are allowed. The port bijection at each germ can be
recorded independently of its unknown mate by its permutation of the
three local port numbers.

Partition the germs into two parts. Let \(t\) be the number of edges
of \(L\) crossing this cut. Fix all germ pairs internal to either
part and specify the port permutations. The unmatched germs on
each side are then known, with common number \(m\). Let \(B\) be an
upper bound for the rational first Betti number of a completed
presentation. The total number of possible crossing bijections in
such completions is at most
\[
 \left(\sum_{j=0}^{\min(3m,3t)}\binom{3m}{j}\right)^2
                  \max(1,m)^{\min(m,t+B)}.                         \tag{1}
\]
In particular a bounded cut has polynomial crossing multiplicity
at \(B=0\), even when a linear number of generators cross. If the
port permutations have not been specified, recording all of them
costs at most \(6^{|V(L)|}\) for the entire presentation. One
recording serves all cuts.

## What the homology cancels

Call a triangle exceptional if one of its corners crosses the cut.
At most \(t\) triangles are exceptional since each edge of \(L\)
is one corner occurrence. Orient each crossing generator from the
first part to the second and kill all internally paired generators.
A triangle with no exceptional corner returns to its starting side
after traversing its three generators. It therefore uses either
zero crossing generators or two in opposite directions. Its
surviving relator is empty or identifies two of the oriented
crossing generators. This includes identification with itself.

On the \(m\) crossing generators form the graph of these good
two-occurrence identifications, counting isolated vertices. If it
has \(c\) components, the surviving good rows present a free group
of rank \(c\). The exceptional triangles add at most \(t\)
relations. Hence the abelianization of the quotient has rational
dimension at least \(c-t\). A quotient cannot increase the first
Betti number, giving \(c\le B+t\).

## Reconstructing the crossing bijection

On each shore mark the incidences of crossing generators belonging
to exceptional triangles. Each exceptional triangle marks at most
three incidences on either shore. There are at most the first factor
of (1) choices for the two masks.

Start at an unmarked incidence on a crossing germ in one shore.
Follow its graph edge. At an internal germ continue across the known
internal pair using its port permutation and follow the next graph
edge. Stop on reaching a crossing germ, retaining its port number.
In a completion the procedure traces precisely the part of its good
triangle in this shore. It terminates after at most two graph edges
since the whole triangle has two crossing occurrences and at most
one internal occurrence. Reversing the path exchanges its end
ports. Inconsistent masks may be discarded.

The traces give one graph on the crossing germs in each shore with
specified incidences. They represent the same identification graph
on the two copies of the generators, with each edge coming from the
same good triangle. The crossing mate maps the first graph to the
second with the specified port transfers. Knowing the mate of a
single germ thus forces the mate at every vertex in its component:
transfer the starting port, trace the other shore, and read the
germ at the end of that trace. An arbitrary fixed traversal order
suffices and a conflict simply rejects a proposed seed. There are
at most \(m\) possible images for each of at most \(\min(m,t+B)\)
seeds. This proves (1), including \(m=0\).

For the one-tetrahedron presentation, the cut can separate two
branches at the fixed return-tree decomposition. In fact each
incidence of that tree has two ports: detaching its two subtrees
and assigning both ports to the black-node subtree cuts at most
two Whitehead edges, the white-node matching edges at those two
ports. Keeping them with the white-node subtree instead cuts at most
four black cycle edges. Thus (1) controls arbitrary interchanges
between two such branches after their internal pairs are given. At
a later split inside a branch, some exposed germs may still match
outside the branch. Bounding these partial assignments across
several cuts requires additional information.

## Simultaneous matches between several banks

Partition the germs into any number of banks, and now let \(t\)
count all Whitehead edges between different banks. Prescribe the
internal pairs at each bank, the port permutations and, at each
exposed germ, the name of the bank containing its mate. Let \(m\)
be the total number of inter-bank pairs. Suppose that at most \(r\)
triangles avoiding cut corners traverse three distinct banks. The
number of possible inter-bank matchings is at most
\[
 \left(\sum_{j=0}^{\min(6m,6(t+r))}\binom{6m}{j}\right)
                         \max(1,m)^{\min(m,B+t+r)}.                 \tag{2}
\]
This includes \(r=0\) whenever the graph of allowed bank pairs is
triangle-free. If each exposed germ is allowed to choose one of at
most \(\Delta\) specified destination banks, the count increases by
at most \(\Delta^{2m}\).

Declare the triangles traversing three distinct banks exceptional as
well as those containing cut corners. A remaining triangle projects
to a closed walk on bank names of length at most three, after
discarding its internal generators. The only nonempty possibility
is a step across one bank pair followed by the return across the
same pair. Orient generators separately for each unordered pair of
banks, consistently between them. All good relators again identify
two cooriented generators or give no constraint. Their identification
graphs are disjoint across the different bank pairs, with *total*
number of components at most \(B+t+r\) by the same quotient argument.

There are \(6m\) port incidences at the exposed germs, and at most
\(6(t+r)\) are used by exceptional triangles. Mark them once and
trace all remaining paths entirely in their respective banks, using
the specified internal pairs. For each pair of banks the
corresponding source and target germ sets are known from the
destination names. The port propagation on their traced graphs is
exactly the earlier reconstruction. A single seed per component,
at most \(m\) choices per seed, establishes (2). The exponent counts
all components across the whole assembly.
