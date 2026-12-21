# Deleting every pinned occurrence in the signed cubic test

This uses the notation of [pinning cycle products](pinning-cycle-products-in-the-folded-schreier-graph.md).
Composition is rightmost first. Cyclic words are read in traversal order.
All orders of darts are part of the data. In particular the paired vertex
orders below are **preserved**.

## The active test

Take a nonempty list of cyclic words on the signed symbols
\(z_1,z_1^{-1},\ldots,z_k,z_k^{-1}\), with every generator used. Do
not freely reduce the words. Write \(K\) for their successor permutation,
\(z(i)\) for the symbol at position \(i\), and \(n\) for their total length.
Form a graph on signed symbols with an edge per position, oriented
\[
                i:\ z(i)\longrightarrow z(K^{-1}i)^{-1}.
\]
The outgoing and incoming darts are \(o_i,h_i\), paired by the edge
involution \(\alpha\). Define the partner involution
\[
            \psi(o_i)=h_{Ki},\qquad \psi(h_i)=o_{K^{-1}i}.
\]
It exchanges the darts of each vertex with those of the opposite signed
vertex. Require a connected graph and a rotation \(\rho\), one cyclic
order per vertex, with
\[
          c(\rho\alpha)=n-2k+2,\qquad \rho\psi=\psi\rho .
\]
This is the plane Whitehead graph, using the convention that a corner of
the word from \(z\) to \(u\) joins \(z^{-1}\) to \(u\).

A corner at a graph vertex is the gap \(d\to\rho d\). Its face is the
\(\rho\alpha\) cycle containing \(\rho d\). Put a labelled arrow from
this face to the face of the corner at \(\psi d\), labelled by the vertex
of \(d\). The opposite corner supplies the reverse arrow with inverse
label. Identify targets of arrows having equal labels and equal sources,
until there are no further identifications. Require

1. all faces to become one vertex, and
2. the given words to normally generate the free group on the \(k\) generators.

Every passing input gives a passing pinned action with at most \(2n\)
sites before the pin insertions. Conversely, after erasing all pinned
occurrences, a passing action gives a union of such inputs on disjoint
alphabets. In every passing connected input the number of words is exactly
\(k\).

## From a rotation to cubic permutations

At every gap with two outgoing darts insert one new incoming dart, and
at every gap with two incoming darts insert one new outgoing dart.
Extend \(\psi\) by pairing the new darts in corresponding gaps.
Corresponding gaps require opposite types, and the extended orders are
alternating. In each face, an insertion is required exactly at a change
between following an edge forward and following one backward in the face
walk. The two types of change alternate. Pair consecutive opposite new
darts within each old face, repeatedly deleting the selected pair from
the list. This defines the new edges, each with one outgoing and one
incoming end. Inserting an edge between these adjacent remaining corners
splits off a face with no further insertions on that side, so the completed
rotation is connected and plane. There are at most \(2n\) new darts.

Continue to denote the completed rotation and involutions by
\(\rho,\alpha,\psi\). The labels \(i\) now range over the \(m\le 2n\)
edges. Define \(S,D,K\) by
\[
 \rho(h_i)=o_{S^{-1}i},\qquad
 \rho^2(o_i)=o_{Di},\qquad
 \psi(o_i)=h_{Ki},\qquad T=S^{-1}K.
\]
In particular \(\rho(o_i)=h_{SDi}\) and
\(\rho\psi(o_i)=o_{Ti}\). Since \(\rho,\psi\) commute, \(T^2=D\).
The permutation \(T\) switches the two signed vertices in each pair,
so it has only even cycles. There is one \(D\) cycle per signed vertex
and one \(T\) cycle per generator. Face walks on outgoing darts give
\(S^{-1}\), and those on incoming darts give \(SD\). The plane equation
is therefore exactly \(c(S)+c(D)+c(SD)=m+2\). The group \(\langle S,D\rangle\)
is transitive. On edge indices the outgoing darts at a vertex are
connected by \(D\), and the incoming dart \(h_i\) there is adjacent to
\(o_{S^{-1}i}\), giving the \(S\) steps. Connectivity of the graph suffices.

Write \(v_i,w_i\) for the faces containing \(o_i,h_i\), respectively.
The corner after \(o_i\) has face \(w_{SDi}=w_i\), and its partner after
\(h_{Ki}\) has face \(v_{Ti}=v_{Ki}\). These are exactly the labelled
arrows of the pinned test. Old and new edge indices are separately
\(K\)-invariant. Pin all the new cycles. One pin at \(i\) identifies
\(v_i,w_i\), and folding then identifies \(v_{Ki},w_{Ki}\) by the
two arrows labelled \(z(i)\) out of those vertices. Equivalently one
can impose all these identifications initially. Contracting the new
dual edges restores the original faces. The two new corners replacing a
single old one now give duplicate arrows. Thus the fold result and the
retained words are precisely the specified ones.

The old positions are the unpinned positions, and their symbols are read
from the two alternating classes on each \(T\) cycle. Changing the
choice of positive class costs at most \(2^k\) possibilities. Relabelling
words or taking different cyclic starts is already absorbed if words
are represented by the permutation \(K\) on unlabelled occurrences. All
old rotations are recovered by deleting the new darts. In the transfer
of the pinned note, \(r\le m-n\le n\), \(m\le2n\) and \(k\le n\),
so the outer size parameter \(44(m+r)+k+3r\) is at most \(136n\).
Thus this construction preserves unbounded log count per occurrence.

## Erasing the pins and separating components

Conversely define \(\rho(h_i)=o_{S^{-1}i}\) and
\(\rho(o_i)=h_{SDi}\) on a pinned action. Define \(\psi\) as above.
The same computations, using \(D=T^2\), prove that the rotation is
plane, is connected, and commutes with \(\psi\). Erase both darts of
every pinned edge, using first-return orders at the vertices.
The erased set is \(\psi\)-invariant, so the surviving rotation still
commutes with \(\psi\). No signed vertex disappears. If a generator
has no retained occurrence the second test fails, and each occurrence
uses both signed vertices.

The face set after the imposed pin identifications is obtained by
contracting the erased edges of the dual graph. For a connected surviving
graph it is exactly the face set of its first-return rotation. In general
it is the union of the individual component face sets, with some faces
identified in a tree pattern. Here are details by deleting edges in any
order. Deleting a nonbridge in a connected plane component joins its
two distinct faces, as in dual contraction. Deleting a bridge splits its
one incident face into a face in each new component. Retain an identification
between these two copies in the contracted dual. Each such operation
splits one component into two joined by a new identification. Earlier
identifications on the split face may be assigned to either surviving
copy, since the copies are identified. This gives a tree of components.
These rules follow also from skipping the two deleted darts in the
rotations and tracing the incident face walks. No isolated vertices arise
because every vertex has a surviving dart. Each deleted corner arrow
reduces to a copy of an arrow at the containing surviving gap. After
contraction all face values in the gap agree, and the paired gap has
exactly the same property. This applies by erasing whole matched
sets, independently of the order of the dual contractions.

If signed vertices lie in components indexed by \(J(z)\), assign the
symbol \(z\) the element \(g_{J(z)}^{-1}g_{J(z^{-1})}\) on free
letters indexed by the components. Every word telescopes by its edge
incidences. Normal generation forces \(J(z)=J(z^{-1})\) for each symbol.
Thus the alphabets of the components are disjoint and each component
presentation is trivial by setting all other letters to one. Folding is
componentwise. After each individual fold to closure, take the same
tree of identifications of the corresponding quotient face sets. No two
vertices of a component are identified through that tree, and different
components have disjoint labels. Hence this graph is already folded.
Global collapse is equivalent to closure in every component.

## The forced number of words

Let \(L\) be the signed incidence matrix of the retained words against
the generators. For an element \(u\in\ker L^\top\) over
\(\mathbb F_2\), put weight \(u_C\) on every edge of retained word
\(C\) and zero on the erased edges. Each occurrence contributes an end
at each of its two signed vertices, so the weights sum to zero at every
vertex. These weights are differences of face values. Indeed the
binary gradients on the connected dual lie in the circulation space,
and their dimension is the number of faces minus one, equal to the
dimension of the circulation space by the plane equation.

Across the darts \(d\) and \(\psi d\) the edge weights agree since the two
edges belong to the same word. Thus the difference between the values
of two corresponding corners at opposite vertices is constant all the
way around that pair. It follows that for each label, the face value of
the target of its arrow is its source value plus a fixed bit. Pin
identifications and all subsequent folds preserve values. A single
vertex at closure forces the weights to vanish. This proves independence
of the retained rows over \(\mathbb F_2\) even without normal generation.
The latter forces full column rank, so exactly \(k\) words are retained,
and \(L\) is unimodular.

## Balanced folds suffice for normal generation

In the active test, the second condition is equivalent, under the first,
to having exactly \(k\) words. Here is a proof. It is convenient to allow
a more general matching of signed vertices for intermediate reductions.
At each opposite pair, the dart bijection may preserve the orders or reverse
them. It carries the intervening gaps accordingly. Record which convention
is used, even in degrees one and two. The arrows in the face graph join
*corresponding gaps*, with label the signed symbol at the starting gap.
Call this labelled graph \(\Gamma\). The binary circulation argument
above is independent of preserving or reversing the orders. Hence \(k\)
words and a complete fold imply an invertible square incidence matrix
modulo two throughout this argument.

For any connected graph with reverse arrows labelled inversely, complete
folding is equivalent to the labels of closed walks at one root generating
the full free group on the labels. An elementary fold preserves that
subgroup, since a path between the two vertices it identifies has label
one. In the folded graph every path reducing to the identity backtracks
all the way. In particular if all loop labels are available, the endpoint
of any path from the root must equal the root. Conversely, a single folded
vertex has all generators as loops when every label occurs.

### A reduction at a repeated face

Suppose the graph on signed vertices is connected and plane and has
more than one face. To start a successful fold, some signed vertex
\(z\) has two different gaps on a common face \(F\) whose corresponding
gaps at \(z^{-1}\) have distinct faces \(R_1,R_2\). Both intervals
between the gaps are nonempty. Split the cyclic order at \(z\) into
these two intervals, closing each separately. This increases the vertex
and face counts by one each because the two swapped successors were on the same
face. The resulting graph has two connected plane components, since
Euler's bound forces at least two and the split can produce at most two.
Call the side containing \(z^{-1}\) the outside and the other the inside.
Write \(z_0,z_1\) for the outside and inside parts of \(z\), and
\(F_0,F_1\) for their new gap faces. All the original incidences of
\(z^{-1}\) are outside.

Split \(z^{-1}\) at the corresponding gaps, using subscripts matched
to those at \(z\). This merges the two different outside faces at these
gaps into one face \(R\). Either old face could have been \(F_0\).
The outside remains connected. Otherwise reversing the split would join
different components at one vertex, making the two original cut gaps
incident to one common face. Thus the new outside is plane by Euler.
The corresponding intervals at the two split pairs keep their gap
bijections, with the two boundary gaps replaced by one closing gap
in each interval.

At this point the graph of faces still has full loop image. Indeed one
could first fold the two arrows \(F\to R_1,F\to R_2\), keeping a single
arrow to \(R\). The new graph has the two arrows \(F_0\to R,F_1\to R\)
labelled \(z\). The old incidences at \(F\) now use their outside or
inside copies. They can be connected in either direction by
\(F_0\to R\to F_1\) of label one. This lifts all old loop labels at an
outside root and preserves connectivity. If one of \(R_1,R_2\) was
the original \(F\), use \(F_0=R\) in this description.

Change each label \(x\) of an arrow from \(a\) to \(b\) in this face
graph to \(g_a^{-1}xg_b\), with \(g=z\) on all inside faces and \(g=1\)
on the outside. The loop image is unchanged up to conjugation. All
arrows at \(z_1\) now read the identity because their other ends are
outside. At \(z_0\) they still read \(z\). At any unsplit signed vertex
\(x\) they now read
\[
              z^{-I(x)}x z^{I(x^{-1})},
\]
where \(I(x)\) records membership in the inside component. This is one
automorphism of the free group fixing \(z\), as inversion respects the
formula and its inverse negates the two exponents. Apply that inverse
to all labels. Contract the identity edges and drop them. The graph
is connected with full loop image.

### Realizing the contractions by splicing

Reverse every rotation in the inside component if necessary so the two
inner split vertices \(z_1,(z^{-1})_1\) have opposite matched orders.
Carry all gap correspondences along, changing the preservation or reversal
flag at a pair whenever just one end was reversed. This does not affect
the abstract face graph. Denote the matched darts by \(d_j,e_j\),
\(j\in\mathbb Z/t\), in increasing order at the first vertex and decreasing
order at the second. Splice the two vertices by joining their incident
strands along the matched darts, removing both vertices.

Explicitly, replace the two vertices by \(t\) vertices, one for each
pair, add a temporary directed cycle through them in increasing order
with edge \(j\to j+1\) having darts \(g_j,h_j\), and use the rotations
\[
                      (d_j,g_j,e_j,h_{j-1}).
\]
These yield the two old sets of face walks, with the new edges inserted. After the gap at \(d_j\) a walk goes through \(g_j\) to \(d_{j+1}\),
and at \(e_j\) it goes through \(h_{j-1}\) to \(e_{j-1}\). This is one
connected plane graph by Euler, including \(t=1\) with a temporary loop.
The temporary edges have precisely the corresponding gap faces on their
two sides. Deleting them and suppressing the resulting degree-two vertices
implements the splice. By the earlier dual-contraction argument, the face
graph is precisely the one just obtained by contracting the identity
edges, allowing a tree of face identifications when the splice disconnects
the graph. The old gap pairings at all remaining vertices persist.

The spliced words have the old cyclic orders with exactly the occurrences
at the inner split pair removed. To see this on the words directly, use
the free group automorphism fixing \(z\) and sending every other signed
symbol to
\[
                    x\longmapsto z^{I(x)}x z^{-I(x^{-1})}.
\]
Along an edge joining two unsplit vertices the two new powers cancel
since its ends are on the same side. If the edge goes from a vertex
inside to the inside part of \(z\), the inserted power cancels precisely
the marked occurrence of \(z\) or \(z^{-1}\) at that incidence. A loop
at the inside part of \(z\) represents adjacent marked inverse occurrences,
which cancel each other. All other incidences are outside. This proves
the asserted deletion, using only the indicated cancellations and cyclic
conjugacy. Normal generation is therefore preserved in both directions.

In particular the incidence matrix remains square and invertible modulo
two. A whole word cannot disappear, nor can a cycle of only suppressed
degree-two vertices occur. It would be a closed alternating walk on
erased darts only, i.e. such a vanished word. Erasing paired darts joins
incoming to outgoing at each splice, so the remaining graph is again the
Whitehead graph of the shortened words with the induced rotations.

### Iteration and base case

Even without knowing normal generation, invertibility modulo two forces
every signed pair into a single component. Otherwise colour components
by bits so that one pair has different colours, and assign each generator
the sum of its two endpoint colours. This nonzero assignment telescopes
around every row. Thus the component alphabets are disjoint, each
component matrix is square invertible and, by the tree-of-faces argument,
each component has a complete fold. Apply the reduction recursively in
each component. Each step has removed at least one occurrence.

A connected component with just one face is a tree. More generally for
a forest with square invertible matrix, take any leaf. Its letter occurs
just once across all words. Eliminate that generator and the entire row
containing it by its unique occurrence. The remaining matrix is square
invertible by expansion along that column. The remaining Whitehead graph
is a subforest, since entire rows were deleted. Induction proves normal
generation. This completes the proof that the complete fold and the
equality of the word and generator counts suffice.

## Counting by the number of independent cycles

Set $b=n-2k+1$ for a connected input. There are at most
$C^n b!$ passing inputs up to relabelling, including the rotation.
Indeed each splice removing $t$ occurrences leaves at most $t$
components, by deleting a temporary cycle of $t$ edges from a
connected graph. Its last deleted edge can increase the component
count, but its first cannot. The total graph cycle rank therefore
falls by at least one. Mark each letter ever used at a split.
There are at most $b$ such letters.

Record the original directed plane rotation, with edges but without
the pairing of signed vertices. This costs $O(n)$ bits by describing
a spanning tree in contour order, then a noncrossing matching on the
remaining darts after contracting the tree. Include signs, mark both
vertices of each split letter and transmit those pairings, at most
$b!$ choices. The local shifts between paired cyclic orders cost
$O(n)$ bits even at unbounded degree, by marking one dart per vertex
as the start of its matched order.

Read the terminal forest eliminations backwards, skipping letters
already marked. Each new letter occurs exactly once in a row with
all the other letters known at that point. The corresponding
original row has only extra occurrences of split letters. To decode,
mark both darts of this occurrence per such row. Start at its
outgoing dart. Follow the directed edges backwards and cross the
known paired vertices until the first unknown vertex is reached.
Execute the read only when the stopping dart has the incoming mark.
It then gives the mate of the starting vertex, since no
other such mark is on this row. Skip a read whose pair is already
known. The reverse elimination order guarantees progress, with
no order needing transmission. This proves the count, in particular
an exponential bound for $b=O(n/\log(2n))$.

[Checks of expansion, splicing, cyclic word substitutions and terminal trees](verify_whitehead_pins.py)
