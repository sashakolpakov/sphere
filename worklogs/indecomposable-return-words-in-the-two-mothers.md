# Indecomposable return words in the two mothers

In the [fixed-rotation comparison](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
we can impose a strict form of Hall's condition at **no change to
the two directions of the theorem**, up to an absolute exponential
factor. Use the occurrence graph of the triangular presentation.
Its left part consists of the $t$ words and its right part of the
$t$ letters. Join a word to every letter in it, ignoring signs and
counting even occurrences as well.

Let $I_t$ be the same maximum as $B_t$ with the extra condition
$$
    |\mathcal N(U)|\ \ge\ |U|+1
       \qquad(\varnothing\ne U\subsetneq\{\text{words}\}).      \tag{1}
$$
Then for some absolute $C$,
$$
    \frac{I_t}{288t}\le S_{12t},\qquad
    S_N\le C^N\max_{\sum t_i\le N+1}\prod_i\max(1,I_{t_i}).      \tag{2}
$$
In particular one can look for unbounded $I_t^{1/t}$ using a
single transitive pair $V,\rho$ in $\Lambda=S_3*C_2$ at each
chosen size. Every letter in a block of order $t>1$ occurs in
at least two distinct words, by applying (1) to $t-1$ words.

The main issue is that a square subsystem with determinant
$\pm1$ need not be visibly normally generating. Here the
permutation equalities provide an explicit retraction. They also
control what happens to the coefficient permutations of the
other subsystem.

## A square subsystem and its second transitive action

Start with a connected balanced instance in the comparison.
Use $V$ for the link involution, $T$ for the turn involution,
and $\rho$ for the rotation at the individual stars. Permutations
act rightmost first. A word is read in traversal order. Write
$\theta=VT$ and $R=T\rho$, so $\theta R=V\rho$.

Allow an intermediate instance with shorter nonempty words.
Suppose $k$ of its words use exactly $k$ letters between them,
the incidence graph on them is connected, and the whole binary
matrix is square invertible. Call these words internal. Retain
only the links of the internal words, with their endpoints in
the induced cyclic orders. This restricts $T$ too, since the
internal words use whole circuits. Temporarily use the symbols
$V,T,\rho,\theta,R$ on this restriction.

Let $a$ be the number of its links, with $2a$ ports. The square
internal matrix is invertible by block triangularity. The
[component argument](expanding-blocks-of-first-return-pairings.md#the-known-links-and-their-components)
gives transitivity of $\langle V,\rho\rangle$. In detail,
give its orbits arbitrary bits and take differences across
paired stars. They sum to zero around each word, so vanish
by binary rank. Connected incidence then forces just one orbit.
Link deletion preserves the zero charge in the
[cycle formula](fixed-rotation-and-an-exact-free-hexagon-lower-test.md#cycle-bookkeeping-for-the-reduction-from-the-flag-mother).
Thus
$$
      c(V\rho)=a+2-2k,\quad c(\theta)=2k,\quad c(R)=a.
$$

In fact **$\langle\theta,R\rangle$ is also transitive**. Give
its orbits arbitrary bits $q(x)$. As $T=R\rho^{-1}$ and
$T\theta T=\theta^{-1}$, the value
$$
                    q(x)+q(\rho^{-1}x)=q(x)+q(Tx)
$$
is constant along both $\theta$-cycles of a word, with a common
value for the two cycles.
Sum this equality over any one star. The left side telescopes
and the right side sums the word values with the multiplicities
of the corresponding letter. Each turn uses one port at each of
the two stars of its letter. Thus the **transpose** of the
internal matrix kills the word values. They vanish, so $q$ is
constant under $T,\rho$ and $V=\theta T$. This gives the claim.

Consequently the rotation $f=V\rho$ and matching $R$ are
transitive and have zero charge too, since $fR=\theta$ and
$c(f)+c(R)+c(\theta)=2a+2$.

## How external ports are distributed

Keep the symbols of the internal restriction. A gap after
internal port $x$ consists of the external ports following it
up to the next internal port $\rho x$ on that star. The full
turn pairs the gap after $x$ with the gap after $Rx=T\rho x$
in reverse order. Form an auxiliary rotation on the external
links as follows.

* Keep every star outside the $k$ internal pairs unchanged.
* Replace the $2k$ internal stars by $F=c(f)$ new vertices,
  one for each cycle of $f$. Concatenate the gaps in cycle
  order, retaining the order inside each gap.

Count an empty vertex as one isolated component with one face.
Here a face is a cycle of the link involution times the rotation.
The new face count on the external system equals the old count
on the full system. Indeed, after an internal port $x$ the old
successor reads the first port of its gap and crosses its link
if the gap is nonempty. Otherwise it goes to $V\rho x=fx$.
On reaching the end of a gap the same bypass applies. Thus
the new face permutation is the first return to external ports,
with one isolated face for each entirely empty cycle of $f$.

The auxiliary system has $F-2k$ more vertices and $a$ fewer
links than the original. Its vertices minus links plus faces
therefore total
$$
                     2+F-2k+a=2F .
$$
Every component contains one of the $F$ new vertices by original
connectivity. The permutation cycle inequality forces exactly
$F$ components, each of charge zero. In particular **no two
distinct $f$-cycles are connected through outside stars**.

## Retraction and erasure

In the group $K$ of the internal presentation give the step
$x\to Rx$ the signed letter $g(x)$ for crossing from the
star of $x$ to its mate. Then $g(Rx)=g(x)^{-1}$. There are
elements $h_A\in K$ on the $f$-cycles such that
$$
                  g(x)=h_{[x]}^{-1}h_{[Rx]},                    \tag{3}
$$
where $[x]$ denotes the cycle of $x$. Indeed the words around
$fR=\theta$ are trivial in $K$. One $\theta$-cycle reads the
word and its partner reads its inverse up to cyclic shift.
On the connected zero-charge system $(f,R)$ these equations
imply (3). To see this, integrate the labels along a spanning
tree on the $f$-cycles and change the labels by these vertex
potentials so the tree labels become one. Contract the tree.
The remaining links join the face cycles in a connected graph
because $\langle fR,R\rangle$ acts transitively after contraction
when links remain. There is exactly one fewer link than faces
by the zero charge and single remaining vertex. Peel the leaves
of this tree of faces. The equation of each leaf forces the
last label there to be one. With no remaining links the
conclusion is immediate.

Give each outside star the potential of the unique new vertex
in its auxiliary component. Assign each outside generator the
difference $h_A^{-1}h_B$ from its first star to its second.
Keep the internal generators unchanged. A turn across a gap
has exactly the difference (3), since it crosses the same
pair of stars as $x$. An external link has equal potentials
at both ends. Thus every other word telescopes, giving a
homomorphism of the full presentation group to $K$ identical
on the internal generators. This is a retraction. In particular
normal generation of the whole system forces normal generation
on the internal square. On the remaining letters erasing all
internal ones gives a quotient, so that normal generation holds
there as well.

Erasure also preserves zero charge on the remaining links.
In the second system $(f,R)$ replace every paired link
$x,Rx$ by as many copies as the size of the gap after $x$,
ordered oppositely at its two ends. Zero copies means deletion.
This has zero charge by parallel duplication and deletion.
Its rotation is now the concatenation of the gaps on each
$f$-cycle. Its links are exactly the turns between those gaps.
Invert all rotations of this copy, preserving the cycle counts.
Splice each nonempty vertex of the copy to its corresponding
new vertex of the auxiliary system by the identity on their
ports, a reversal. Each splice is between distinct components
because each auxiliary component has just one new vertex.
The [splice lemma](fixed-rotation-and-an-exact-free-hexagon-lower-test.md#cost-of-splicing-two-matched-stars)
gives zero charge throughout. After bypassing all these turns
the surviving links are precisely the full external links spliced
at the erased letters. Empty components are discarded. This
proves the claimed erasure rule.

## Obtaining the strict condition

Apply this decomposition to each balanced input of the
fixed-rotation comparison. Use a perfect matching from words
to letters in the occurrence graph, which exists by the
determinant expansion. For each letter draw arcs from it to all
letters occurring in its matched word. Take strongly connected
components. A sink component of $k$ letters gives exactly the
connected internal square above. Erase it and repeat. The other
components remain strongly connected and the perfect matching
on them survives. The preceding argument applies separately on
every connected component after erasure, since the binary matrix
is still square invertible and the group is still trivial.
Exactly the matched words of the sink disappear.

Inside the square being erased, the remaining words of its
matched rows, restricted to the sink, satisfy (1). Indeed any
tight proper set of rows would have its matched letters as its
entire neighbourhood, a proper nonempty set with no outgoing
arc. If $k=1$, the pairing within the square costs at most a
constant, since its two stars have size at most three. If $k>1$
there are no singleton rows. The binary rows are a forest on
the letters by independence. Contract their two links per row
as in the [paired contraction rule](fixed-rotation-and-an-exact-free-hexagon-lower-test.md#erasing-and-merging-classes).
The relations identify their letters up to inversion. This
leaves a transitive zero-charge system of $t$ triples on $t$
letters with trivial group, where $t$ is the number of trees
including isolated vertices.

Each tree has one letter matched to a triple because every one
of its tree edges is matched to a distinct endpoint. Thus the
old directed graph after contracting these trees is precisely
the graph for a perfect matching in the new presentation, up
to loops. Strong connectivity persists, proving (1) on the
triples. This uses all occurrences in the new words even when
two powers cancel. We have obtained one of the fixed inputs
for $I_t$.

## Recording the blocks without their addresses

On the original directed links mark every end by one bit.
It is local if the corresponding letter is in the component
of the letter matched to the word of this link. Otherwise
it is external. Thus both ends of a turn have the same mark.
Mark also the links belonging to words which will have two
turns at their own component, and distinguish the one-letter
components. These are bitmaps on the original data.

The receiver keeps the original links, joins all local ends
on the same star, and joins external ends across installed
turns only. A connected component of the unused graph is ready
if it has no waiting external end. In the completed graph
the components are exactly the prescribed squares. In fact
bypassing the external turns yields, for each square, precisely
the connected restricted system proved above. No join mixes
two squares. A ready component must already be a whole such
component, since a subsequent join cannot touch it. It is a
sink among the unprocessed components because any outside
letter used by its words has its turns installed. At least
one component is ready by existence of a sink. Take the ready
component with least original end, so no address is sent.

The receiver now knows the local rotations, the restricted
directed links, and the links of the binary forest. Contract
the latter and read the pairing by its ordinal on this fixed
input. The rotations, including the contractions, can be formed
before the pairing is known. One can use any spanning forest
contraction order on the marked links, since on a tree the
cyclic list is obtained by following the old rotation across
each contracted link until a surviving port is reached.
A surviving paired port recovers the full reversal on its
original stars, and reversed binary links propagate the
identification throughout the tree. Every tree has a surviving
paired port. For a one-letter component supply the reversal
directly. In either case the shifts extend uniquely to the
original stars because a single corresponding port determines
a cyclic reversal. This also installs the turns at the external
ends using the same letters.

All the bitmaps and the rounding of the ordinals cost $O(t_0)$
bits on a starting problem with $t_0$ words. The sum of the
orders of the compressed problems is at most $t_0$, since every
original word belongs to a single square. This gives
$$
              B_{t_0}\le 2^{O(t_0)}
                \max_{\sum t_i\le t_0}\prod_i\max(1,I_{t_i}).
$$
Together with $I_t\le B_t$ and the fixed-rotation comparison
this proves (2).

[Checks on sink squares, both transitive actions, the distribution
of gaps and successive erasures](verify_balanced_return_blocks.py)
