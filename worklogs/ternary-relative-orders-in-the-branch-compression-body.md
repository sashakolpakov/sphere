# Ternary relative orders in the branch compression body

The [planar branch-graph construction](the-planar-branch-graph-and-its-compression-body-covers.md)
with P=id and Q,R full d-cycles gives a genus-(d−1) handlebody for every
pair of cyclic orders. Its two ball pieces and their d actual joining
disks retain those orders and their pairing. This note restricts the
factorial source to relative permutations of order three. The restriction
has an explicit all-size construction and a literal inverse. It also
separates the entropy of sparse support from that of its active matching.

No sublogarithmic sphere-cap estimate is proved here.

## Every triple partition has a full-cycle orientation

Fix a full cycle Q on [d], and choose h disjoint unordered triples, with
3h≤d. Process the triples in a deterministic order, for example increasing
minimum. If F is the current full cycle, read the current triple as a,b,c
in its F-cyclic order and append the factor (a b c) on the right.

Exactly this orientation preserves one cycle. Cutting the successor arrows
after a,b,c gives three intervals. Replacing the successors by

    a→F(b),  b→F(c),  c→F(a)

joins all three intervals into one circuit. The reverse 3-cycle closes
each interval separately. Thus induction produces R=Qπ full, where π is
a product of h disjoint 3-cycles and fixes the other d−3h points. Its
unordered cycle supports are exactly the supplied triples, so the output
recovers the input partition.

Consequently the number of named records is at least

    A(d,h) = d! / ((d−3h)! 6^h h!).                         (1)

The entire family of full R with this relative cycle type has between
A(d,h) and 2^h A(d,h) records, since a triple has only two orientations.
Simultaneous relabelling while Q remains fixed costs at most its cyclic
centralizer d. A finite root/orientation mark removes that ambiguity.

The orientable dipole ribbon surface with vertex rotations Q and R⁻¹
(equivalently, the oppositely oriented port orders Q and R) has d edges
and c(QR⁻¹) faces. Conjugation gives

    c(QR⁻¹)=c(π)=d−2h,

so its genus is exactly h. This ribbon genus is not the genus d−1 of the
three-dimensional handlebody. Confusing the two would incorrectly price
the required positive-boundary cap.

At d=3h, (1) has logarithm 2h log h+O(h). Thus ternary relative monodromy
alone does not reduce the input entropy to exponential size. Every one of
these inputs has the automatic topological sphere completion supplied by
the compression-body theorem.

## A fixed-orientation permutation subfamily

There is an especially transparent g!-sized subfamily on 3g symbols. Put

    Q = (A₁,C₁,A₂,C₂,…,A_g,C_g,B₁,…,B_g).

For any σ∈S_g define

    πσ = product over i of (A_i C_i B_{σ(i)}),
    Rσ = Q πσ.

All factors are disjoint, and their orientations are fixed independently
of σ. Direct successor evaluation gives

    Rσ = (A₁,…,A_g,
           B₁,C_{σ⁻¹(1)}, B₂,C_{σ⁻¹(2)}, …, B_g,C_{σ⁻¹(g)}).    (2)

Indeed R(A_i)=A_(i+1) until R(A_g)=B₁;
R(B_j)=C_{σ⁻¹(j)}; and the latter point maps to B_(j+1), or A₁
at j=g. Thus Rσ is always full and Q⁻¹Rσ has exactly g 3-cycles.

Use the three finite symbol roles and a root in the Q cycle. Its alternating
A,C segment gives the A_i,C_i names, and its B segment gives the B_j names.
Equation (2) then reads σ from the actual R-successors of the B slots.
There are no unbounded individual numerical tags. Alternatively the
projected native table supplies the rooted Q fibre in the original
compression-body decoder.

This gives two literal adjacency systems: A_i,C_i are consecutive in Q,
and B_j,C_{σ⁻¹(j)} are consecutive in R. Each individual adjacency is a
short arc in its own actual ball-port chart. It does NOT provide a whole
simultaneous disk system for the positive boundary: a disk must also
specify its return through the other chart. No such return is assumed free.

This is a concrete possible repair target: a full permutation is already
present with uniformly ternary relative orbits and two local adjacency
systems. An additive O(g) treatment of those local pairs that retains
their joint pairing would settle the lower objective. A cost
o(g log g) on a family of size exp(εg log g), for any fixed ε>0, would
also suffice. The known O(g log g) compatible cap only matches its entropy.

## Sparse support is exactly common block inflation

Let S be the support of π and let Q_S be the first return of Q to S.
For each c∈S let J_c be the nonempty Q-interval after the preceding S-point
up to and including c. These intervals partition [d]. Every point of J_c
except its last point is fixed by π, so R follows Q inside that interval.
At its last point a∈S, the first return of R is

    R_S(a)=Q_S(π(a)).

Therefore Q and R are obtained from Q_S and Q_Sπ by the SAME block
substitution c↦J_c. Inactive points introduce packet sizes and gap positions,
not a new independent permutation registration.

For the reduced two-ball target this has a material interpretation. Suppose
a sphere host for the active core is supplied with actual framed product
charts for its joining handles and the two cyclic port disks. Replace the
handle for c by |J_c| parallel handles in its product neighbourhood, refining
both feet in their common packet order. The host is unchanged; the chosen
handlebody is replaced by the union of the balls and the smaller parallel
tubes. A coarse product chart at each tube, joined to the old chart by a
collar linear in their boundary sizes, permits this at additive O(d) cost.
The two port cycles undergo exactly the displayed common substitution.
The reduced cyclic-order and disk-pairing inverse is consequently retained.

This is the same paid framed-tube operation as the
[additive cable construction](linear-cables-for-brunnian-biclique-patterns.md).
The framing and actual tube/foot charts are hypotheses. It does not assert
that every chamber of the original native table can be restored without
an explicit relative collar; that stronger marking is unnecessary for
the reduced two-order inverse.

For this reduced model the existing
[surface-map embedding theorem](../surface-map-heegaard-embedding-cost.md)
actually supplies the bound O(d+h log(h+1)). Apply it to the two-vertex
dipole with vertex rotations Q,R⁻¹. It has d edges, d−2h disk faces and
genus h. Its regular neighbourhood is the required ordered two-ball
handlebody. The exterior joins the two genus-h Heegaard handlebodies
through the d−2h face disks, so it too is a handlebody, of genus
2h+(d−2h)−1=d−1. Its meshed neighbourhood retains the joining-handle
co-cores and the actual port rotations. This prices a compatible cap of
the reduced input, not merely an abstract surface embedding.

There is a matching information calculation:

    A(d,h) = binom(d,3h) · (3h)!/(6^h h!),
    log A(d,h) ≤ d log 2 + 2h log(h+1) + O(h).              (3)

The first factor only chooses the active slots. The second is the fully
active ternary matching problem. Thus the available O(d+h log(h+1)) cap
still merely pays the full entropy of this entire sparse family. Diluting
defects among many unchanged slots cannot alone turn that estimate into a
superexponential sphere lower bound. The active matching cost must itself
be improved, or a different source must retain additional information
beyond common block inflation.

Equations (1)–(3) give an independent algebraic comparison target for any
proposed geometric repair. Short relative cycles and the availability of
the local arcs do not improve the surface-map cap by themselves.

## A comparison that drops the complementary disk requirement

For the explicit family (2), consider the reduced marked input consisting
of the two port balls, the 3g joining handles, the actual two cyclic port
charts, and the finite A,B,C roles. Let H(σ) be the least size of a sphere
host retaining these data with meshed product charts on the handles. The
complement is not required to be a handlebody. Let p(σ) be the least size
of a ball containing a possibly knotted proper permutation tangle for σ,
with its two ordered end charts charged. Then, with absolute constants,

    H(σ) = Θ(g+p(σ)).                                      (4)

For the forward construction, put the g-strand σ tangle and two identity
streams for A and B in parallel product boxes. At the ends use the existing
linear stable binary partitions to interleave A with C at the Q end and
B with C at the R end; these are a fixed number of regroupings, not an
additional arbitrary matching. The result is a ball with the full 3g
strand set and exactly the port lists in (2). Its double is S³. Place the
two disjoint port balls in end collars and take small product tubes around
the strands. Their union is the required handlebody. All roles, collars
and tubes have size O(g+p(σ)). Internal knotting of the tangle is allowed;
it only changes the complement of this embedded handlebody.

Conversely, in a supplied host take the two port balls and one A-handle.
Their union, with corners rounded, is a regular neighbourhood of a tree
and is a ball. Its complement in S³ is a ball by PL Schoenflies. All C
handles give disjoint proper arcs in that complement. Each old port sphere
minus the chosen A-foot is an actual boundary disk carrying its remaining
ordered ports; discard the other A and B strands and retain the C sublists.
They read C₁,…,C_g on one end and C_{σ⁻¹(1)},…,C_{σ⁻¹(g)} on the other.
After bounded collar refinement this is the σ port at O(H(σ)) cost. The
same construction prices the entire complement, not just its strands.

The stable-partition and parallel-composition charts used above are the
existing [relative disk-port charts](variable-degree-theta-telescope.md#the-actual-three-dimensional-port-charts).
The reverse uses only the explicitly retained ball and tube charts. This
proves (4) for the reduced decoder; it does not assume a linear restoration
of an arbitrarily reparametrized native interior triangulation.

Thus a positive-boundary *simultaneous disk* improvement is sufficient but
not necessary for this factorial source. Any cheap knotted permutation
port works. Conversely, uniformly ternary relative monodromy and the two
local adjacency systems have not made arbitrary port registration easier
by themselves: it is recoverable from the proposed sphere host at linear
cost. This is an independent comparison with a geometric target already
present in the repository, not a claim of a new routing estimate.

Verifier: [verify_ternary_branch_orders.py](verify_ternary_branch_orders.py).
It checks all 280 partitions of nine symbols into triples and the explicit
permutation formula through g=6; it does not enumerate manifolds.

Routing independently checked the common-block geometry and equation (4),
including the actual boundary charts after taking the tree-ball complement.
Routing also identified the applicable surface-map cap, which was then
checked against its graph-neighbourhood and exterior construction.

## Exact partial iteration and the sibling-trisection comparison

The fixed-orientation family has a stronger intermediate invariant than
just its final formula. For any subset S of the indices, put

    R_S = Q product_{i in S}(A_i C_i B_{sigma(i)}).

This is one cycle. Its cyclic word is obtained from Q by deleting each
processed C_i from immediately after A_i and inserting that same C_i
immediately after B_{sigma(i)}. No other relative cyclic order changes.
Indeed, before processing i the successors at A_i and B_{sigma(i)} are
C_i and some next letter, respectively. Right multiplication by the
displayed three-cycle removes C_i from the first location and places it
at the second. Neither of those two addressed locations was used by
another triple. This proves the assertion in any processing order.
Consequently every unprocessed A_i,C_i pair stays adjacent, and every
completed B_{sigma(i)},C_i pair stays adjacent. The dipole with rotations
Q and R_S inverse has genus exactly k after k processed triples.

This is a precise geometric target for iteration: one registered letter
moves between two addressed banks while all other live positions keep
their cyclic order. It is consistent with, and does not improve on, the
older [sibling-leaf trisection invariant](batched-leaf-trisections-in-a-face-prism.md).
There a uniformly short sibling interval survives every earlier merger,
and the cyclic order of all unused leaves is unchanged. In both models
the still-unpriced datum is the material connection from the chosen
source position to its chosen destination. The second local adjacency
here is the far endpoint of the same C-handle; it is not an independently
supplied return disk through the other bank. Equation (4) makes this
distinction intrinsic even when arbitrary knotting is permitted.

There is also an exact limit on directly reusing the already proved
noncrossing face-prism batch. For two unprocessed triples i<j, their
A,C pairs occur in that order in the first bank, and their B endpoints
occur in increasing index order in the second bank. The two triples
are noncrossing in this circle precisely when sigma(i)>sigma(j).
Thus a simultaneous batch of these triples must be a decreasing
subsequence of sigma. Earlier completed triples do not change this
test, because the partial-word formula preserves the order of all
unprocessed endpoints. A decomposition into k such batches is possible
exactly when the permutation has no increasing subsequence longer than
k. For the needed direction, a partition into k decreasing subsequences
meets any increasing subsequence at most once; conversely, assigning
each entry the length of a longest increasing subsequence ending there
partitions the entries into decreasing classes.

Permutations admitting k batches have at most k^(2g) descriptions:
assign a class to each source and to each destination, then match the
members of each class in reverse order. In the existing sibling-leaf
model, the proved fresh-chart batch construction costs O(gk) when
invoked on the full marked rim at each stage. Applying it directly to
the native two-ball chart would additionally require its actual leaf
and tether hypotheses; the cyclic-word calculation alone does not
supply them. These are a count bound and an available construction cost
for the sibling implementation, not a lower bound on arbitrary hosts.
They do not give a growing entropy-to-cost ratio. A successful new
iteration must therefore improve the shared chart/registration cost,
or permit more general simultaneous moves than the present planar
noncrossing batches.
Words independently checked the triple orientations, the explicit inverse,
the partition count, the first-return formula, the entropy comparison and
the two-ball comparison. The opposite port-orientation convention is
explicit above.
