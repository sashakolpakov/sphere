# Two distinct hub colours in the modular core

Use the [nine permutations and 15 remaining words](the-rank-of-a-fibre-in-the-modular-mother.md#free-basis-and-remaining-words).
Consider cores with just two cycle vertices of **different colours**,
every edge joining them. Write $n$ for the number of edges, so the
free rank is $n-1$. An edge is visible in the intersection of the
word sets of its chain colours. The two ends have cyclic orders.

**Reduction.** At every colour pair except $4,9$, the number of
passing cores is at most $C^n$. At $4,9$ all potentially unbounded
growth is in the following explicit permutation problem. The
reduction costs only $O(n)$ bits in either direction and preserves
the full group on a pass. No condition on the lengths of the return
words after taking first returns is needed.

Choose two cyclic lists of the same symbols, one occurrence of
each symbol per list. Partition the symbols into five sets
$X,Y,Z,H,W$, allowing empty sets. Require agreement of the cyclic
orders separately on $X\cup W$ and $Z\cup H\cup W$. Only the
registration of the $Y$ positions needs more than a linear record.
For a set $L$, use the order of the first list on $L$ at the first
vertex and the **reverse** of the second list on $L$ at the second
vertex. Take all circuits by traversing an edge and leaving on the
next edge in the local order. The four sets to use are
$$
\begin{array}{c|l}
 A & X,W\\
 B & X,Y,H,W\\
 C & Y,Z,H,W\\
 D & Z,H,W .
\end{array}                                                       \tag{1}
$$
Test whether the signed circuit words kill every edge generator
after setting one to one. Equivalently identify all generators of
$X\cup W$ with each other, likewise those of $Z\cup H\cup W$,
and test only $B,C$. Those identifications follow from the digons
of $A,D$. When either control set has just one element its
identifications are vacuous.

The core realizing (1) uses endpoint colours $4,9$. Insert one
intermediate cycle vertex of colour $3,1,7,8$ on the respective
types $X,Y,Z,H$, and none on $W$. Insert a site between consecutive
cycle vertices. Indeed the rows $A,B,C,D$ are $BC23,BC12,BD12,BD02$.
Their two endpoint signs are always opposite. The restrictions on
each chain are read in both directions, and when a chain is broken
its remaining parts are trees. The two lists and types are
recoverable from the core, since its hub colours distinguish the
ends and the visibility sets distinguish the types. This realizes
the test with at most $2n$ sites when $n\ge3$.

## The cycle form

For the finite checks below, at each pair of distinct colours the
relative sign is constant over the words seeing both. Reverse one
stored order if necessary to work throughout with a single rotation
pair. Simultaneously reversing both local orders has no effect on the
normal closure, since it reverses the circuits with all traversals
inverted.

Over $\mathbb F_2$ let $V_L$ consist of the even subsets of $L$,
viewed as vectors in the full even space $V$. Choose a cut in each
of the two rotations and use the alternating form
$$
 J(x,y)=\sum_e x_e y_e+
               \sum_{\text{both ends}}\ \sum_{e<f} x_e y_f .
$$
Evenness makes this independent of both cuts. In any restriction
$L$ the binary circuit vectors span $R_L$, the radical of $J$ on
$V_L$. Here is a direct verification. Values on the outgoing
corners of the two rotations must change by $x_e$ across the slot
of each edge $e$. They are partial sums of $x$ with one additive
constant per end. They are constant along circuits exactly if the
sum of the two values just before $e$ equals $x_e$ for every
$e$. The constants can do this precisely when
$x_e+\sum_{\text{both ends}}\sum_{f<e}x_f$ is independent of
$e$, which is the radical test. This identifies the circuit span,
including the case of a single edge. For nonempty $L$ the number
of circuits is $1+\dim R_L$, since the only corner assignments
giving zero edge differences are constant throughout.

Full binary rank requires $\sum_L R_L=V$. Also $V_L$ is isotropic
exactly when the two rotations on $L$ are opposite. For $|L|\ge3$
test two pairs with one common edge to see the orientation of each
triple. The smaller cases are automatic.

## Deleting edges visible in a single word

An invisible edge prevents full rank for $n>1$. First suppose
some edges occur in at least two words and call them shared.
For each word, let $P$ be its singly visible edges and $L$ its
shared edges. The projection of $R_{P\cup L}$ to $P$ is onto,
since no other word uses them and any assignment on $P$ extends
to an even vector. Thus if $P$ is nonempty so is $L$. Moreover
$$
     V_{P\cup L}=V_L+R_{P\cup L},\qquad
     R_L=V_L\cap R_{P\cup L}.
$$
The first identity follows by projection and implies the second.
The shared restrictions still have full rank by projecting to the
singly visible coordinates in any sum of circuit vectors.

The circuit count in this word has increased by exactly $|P|$ from
adding these edges. A single insertion either splits one circuit
or joins two, by cutting at its two corners. Hence in **any** order
of insertion each edge splits a circuit. In the group the two new
words have forms $eU,e^{-1}W'$ after cyclic shifts. Eliminating
$e$ restores the old word $UW'$ up to cyclic shift, and the other
words outside this restriction never see $e$. This proves preservation
of the full group under deletion.

For reconstruction, mark the positions for each word at each end.
In the old circuits the two corners of every new edge are on the same
circuit and the pairs within that circuit are noncrossing. Indeed
after one split all later pairs must stay on one side of the split.
This works also for several positions in the same corner, using
their order along the old walk. Hence a Catalan record per circuit
suffices and all these choices cost $O(n)$ bits. If no shared edge
exists, full rank requires a single nonempty restriction, by parity
on each word separately. Its two rotations must then be opposite.

## Which shared edges can still move?

With just two nonempty word sets $L,M$ whose radicals span $V$,
both $V_L,V_M$ are isotropic. In fact for $x\in V_L$ write
$x=r+s$ with $r\in R_L,s\in R_M$. Then $s\in V_L\cap V_M$,
so such $s$ pair trivially with one another while $r$ is already
in the radical on $V_L$. The other case is symmetric.

For every distinct endpoint pair except $4,8$ and $4,9$ at most
three words see both ends. On shared edges with three words there
is always one word seeing all edges. Pass to the quotient by the
**global** radical, eliminating that word's contribution. The other two
sets cover the edges and their radicals project to two isotropic
subspaces spanning this nondegenerate quotient. Each projected
radical therefore equals its own orthogonal complement. The full
even space supported on its set is orthogonal to that radical,
so is isotropic too. For $4,8$ the shared masks in word order
$BC12,BD02,BD03,BD12$ are among
$$
                       14,\quad 24,\quad 124,\quad 1234 .
$$
The third word contributes only vectors supported on the all-four
mask. Every even vector there is orthogonal to all four radicals
and is thus in the global radical. Drop that word and apply the
three-word argument. These finite facts follow by intersecting
the nine support sets in the modular table.

For $4,9$ the shared masks are precisely those allowed in (1).
The two sums $R_A+R_B$ and $R_C+R_D$ are isotropic because
$A\subseteq B$ and $D\subseteq C$. Again their images are
their own orthogonal complements modulo the global radical.
Now $V_A$ is orthogonal to the first sum, and $V_D$ to the
second. This proves the two order agreements claimed in (1).
Given the two lists of types, agreement on any set costs at most
one cyclic phase, proving the counting statements.

## Three types and two systems of potentials

Here is a further exact test for the case $H=W=\varnothing$ with
$X,Z$ both nonempty. Use the first and second lists in their
**forward** directions. Identify corresponding gaps between
successive $X$ symbols in the two lists. Make a directed graph
$G_X$ on these gaps. Each $y\in Y$ is an arrow from its gap in
the first list to its gap in the second. Rotate the ends within
each gap in first-list order followed by reverse second-list order.
Do the same using $Z$ to form $G_Z$.

On a pass both graphs are plane componentwise. Once this holds
the exact group test is whether, in every group, the equations
$$
  b_{i(y)}^{-1}b_{j(y)}
          = z\,c_{k(y)}^{-1}c_{l(y)}\qquad(y\in Y)               \tag{2}
$$
force $z=1$ and all potentials trivial. The two arrows are
$i(y)\to j(y)$ in $G_X$ and $k(y)\to l(y)$ in $G_Z$. Pin one
potential per component of each graph. In particular solutions of
(2) include all the freedom in the two lists of ordered products.

To verify this, set the common $X$ generator to one and the common
$Z$ generator to $z$. The $B$ circuits are the facial walks of
$G_X$ on letters $y$. When a walk encounters an $X$ edge, crossing
it changes banks at the corresponding end of the gap, exactly the
indicated continuation in the rotation. The $C$ circuits similarly
use $z^{-1}y$, by changing the common base generator to $z$ in
that restriction. In a plane component the facial products force
a gradient, by contracting a spanning tree and eliminating the
remaining edges along the dual tree. Conversely gradients satisfy
the products. This proves (2) given planarity.

For necessity, write $I_X,I_Z\le\mathbb F_2^Y$ for the binary
cycle spaces of the two gap graphs, and $F_X,F_Z$ for the spans
of their facial vectors. These spans satisfy $F_X+F_Z=\mathbb F_2^Y$
by full rank after projecting away $z$. Also there is an odd
vector in $F_X\cap F_Z$, since the second family on a vector $v$
has $z$ coefficient equal to its parity and the first family
has zero coefficient.

Choose one reference $X$ symbol. Lift each vector on $Y$ to an
even vector by putting its parity there. Write $J_X$ for the
restriction of $J$ through this lift. Then
$$
                    F_X=\operatorname{rad}(J_X|_{I_X}).
$$
Indeed a lift is orthogonal to $V_X$ precisely when the incoming
and outgoing incidences of $v$ have equal parity at each gap.
Test the consecutive pairs of $X$ symbols in the formula for $J$.
These lifts of $I_X$ together with $V_X$ give the orthogonal of
$V_X$ in $V_B$. The radical of $J$ there projects to the stated
radical, since $V_X$ is isotropic and taking the orthogonal twice
recovers $V_X$ plus the ambient radical. Equivalently, a functional
vanishing on this orthogonal can be cancelled by adding a vector
of $V_X$. The same holds for $Z$.

The two induced forms $J_X,J_Z$ agree on pairs of even vectors.
On $F_X\cap F_Z$ they both vanish. For $v,w\in I_X\cap F_Z$, add
the common odd vector as necessary to get even vectors. To control
the mixed terms, that common vector is orthogonal under $J_X$ to
$I_X$. It follows that $J_X$ vanishes on $I_X\cap F_Z$, since
there the adjusted vectors lie in $F_Z$ and are even. As
$I_X=F_X+(I_X\cap F_Z)$, the form vanishes on $I_X$.
Thus $F_X=I_X$, and similarly $F_Z=I_Z$. The face count in each
connected component is consequently the plane equality.

[Checks of the visibility sets, circuit deletion, gap words and rank test](verify_two_distinct_modular_hubs.py)
