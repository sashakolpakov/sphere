# The ordered source trees lie in one ball

Use the decreasing-bin, rooted-connector schedule on permutation
blocks of size g with the same ordered binary min-Cartesian tree.
Make no archive owner mergers. No source-to-proxy operation is
needed. At the end of the last visit to a node v, let U_v be its
fresh working tip and R_v the permanent bin of that visit. The latter
is the minimum label of its subtree. All U_v are private, even when
R_v agrees across blocks.

## Reading the trees

For each v keep the actual final tail R_v U_v. For each parent p and
child v in a block keep the final working edge U_p U_v. It occurs
in the two actual A-side wall caps. Mark roots, oriented tree edges,
left/right child roles, and the bin tails with a fixed palette. The
private working vertices join each incoming edge to its two outgoing
edges and its tail. Inorder traversal reads the g bin vertices in
block order. True-vertex equality compares bin labels across blocks.
All required marks lie on this graph.

Use two blocks. Mark one as reference, choose its heap labelling in
advance, and read the other relative to those g bin names. This
avoids an ordering device across many blocks when the size bound
is uniform in g. With many blocks, forgetting their order costs at
most r!, affordable for polynomial r as g grows.

There is a one-block decoder if the initial bin path is retained.
Mark its edges and one endpoint. Traversing the path gives each bin
vertex its absolute rank, with a fixed convention for decreasing
order. Different heap labellings give different marked readouts
already with r=1. The bin path lies in K, so the enlarged ball
below contains these marks. This replaces the reference block by
g-1 edges and a root mark. In the original indexed-partition problem
a single permutation block has only singleton classes. The extra
physical path distinguishes their numerical ranks here.

## Expanding the disk complex to contain the readout

Start with the embedded [internal-gap complex](sparse-run-cohort-disks-as-free-expansions.md).
Add every R_v U_v as one leaf expansion. For each within-block tree
edge pv, add U_p U_v and the midpoint disk of its final active red
wall. Write a for the child's last shared bin and b for the parent's
own last bin. The final active [wall word](preconverted-wall-fusion-and-trivial-row-deletion.md)
is

    a, remaining parent-only bins through b, U_p, U_v, back to a.

The part a through b follows the actual parent cohort word in the
existing complex. The two joining edges are the tails. All bins on
that segment are distinct. Both working tips are fresh and distinct.
The midpoint disk is embedded by its conical chart in this row.
Its open disk is disjoint from the other wall disks and bin and
working edges. The new edge U_p U_v occurs in no other disk in
this list.

This gives one elementary expansion for every tree edge. The
resulting embedded polyhedron K' collapses to the original bin
path. Its regular neighbourhood is a PL three-ball and contains
the whole marked readout graph. A small triangulation of this ball
carrying the graph can be doubled to give S³ at twice the cost.
One may also use any ball containing the same abstract marked
graph. Both constructions permit a fresh exterior and boundary
mesh. [Regular-neighbourhood theorem, Corollary 3.27](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/rsplx.pdf#page=49)

## Bounded terminal disks at the same input entropy

At a binary split with child size a, prescribe the decreasing-order
allocation word L R w L R for a>=2. The middle w has a-2 occurrences
of each letter. Use the sparse alternating positive-run compositions
of the original family there. Use the empty middle when a=2 and
the word L R when a=1. A nonempty middle starts L and ends R.
The number of new adjacencies is O(1+a/h) at a node, where
h=log2(g+1). Summed over a block this is O(g). The minimum of each
child lies one or two slots before the parent's minimum. Each final
disk has at most five sides, and each initial cap has at most one
parent-only visit before the first full visit.

For a-2>=4h let k=floor((a-2)/h). The number of choices of w is
binom(a-3,k-1)^2. Its logarithm is at least c(a/h)log h for an
absolute c>0 once h is large. Summing the top half of the complete
tree by height gives log H >= c' g log h, as in the [sparse-run proof](sparse-run-permutation-source-with-linear-cohort-edges.md).
With two blocks, one fixed and one variable, the source entropy
is already Omega(g log log g). A ball of o(g log log g) tetrahedra
uniformly on this two-block family, or on a comparably rich subset,
would suffice along an unbounded sequence of sizes. A bounded
palette has only exponentially many placements in the doubled mesh.

## What the terminal disks require

Consider the strategy that keeps the terminal disks and, whenever
it needs a noninitial chord, retains that chord's birth disk and its
parent-word attaching path. Every between-bin edge in every block
word is eventually needed.

Take consecutive x,y in the decreasing word at internal node p.
Its own minimum is last, so x belongs to a child C. If y is also
in C, the same physical edge occurs one level lower. Otherwise,
if x has a following C-letter z, the return xz of that child's
internal gap is born one level lower, and its attaching path
contains xy. If x has no following C-letter, x is the child's
last full visit and the terminal disk for p,C contains xy.
This exhausts the possibilities, including y equal to the parent's
minimum. Reverse induction on height proves the assertion.

For these bounded-end words, the sum of the lengths of all internal
runs at a node of size s is s-3. The two end runs each have length
one after the minimum is omitted. Summing over the perfect tree
gives Theta(g log g) internal-run letters per block. Retaining
every individual dependency therefore pays the whole raw perimeter.
A simultaneous triangulation or alternative filling preserving
the marked working trees at subentropy size remains open.

## A quantitative test for a proposed sweep

Fix a single block and the marked bin path. Write H for the number
of its bounded-end heap labellings, with log H >= c g log log g.
There are at most exp(CN) combinatorial types of simplicial shellable
3-balls of size at most N. A fixed flag palette on the ball still
leaves at most exp(C' N) possibilities, and each marked readout
gives one labelling. Consequently under the uniform distribution
on this family

    P(a marked shellable ball of size <= N exists) <= exp(C' N)/H.

For sufficiently small fixed epsilon this is exponentially small in
g log log g at N=epsilon g log log g. In particular, a polygon sweep
implemented entirely by shelling a simplicial three-ball cannot
give the required bound on a comparably rich subset. This conclusion
comes from counting the actual output meshes. A PL ball regular
neighbourhood and a shellable triangulation of it are distinct
hypotheses. [Benedetti, section 3, LC and shellable manifold bounds](https://arxiv.org/pdf/1007.3175#page=12)

For the closed-sphere search there is a quantitative counterpart in
the [nonlocal seam estimate](vertex-link-seam-code-for-handlebody-completions.md).
On the regular tree openings covered there, the marked outputs of
size at most N with at most j nonlocal face pairs have count at most
exp(CN) j!. If a rich subset has N=o(g log log g) and the construction
uses only such openings, its allowed j must satisfy
log(j!) >= Omega(g log log g). In particular j is at least of order
g log log g / log g. This tests any proposal based on a sparse list
of exceptional gluings. The estimate leaves their actual registration
entropy open.

## Collapsibility and the exact sparse-family entropy

The headless lower-bound search extended the shellability test to
every collapsible simplicial ball. Given such a ball B of size t,
attach the cone on its boundary. The result is a locally constructible
sphere with at most 5t tetrahedra. Indeed, deleting one cone
tetrahedron leaves a cone on a boundary disk glued to B. It collapses
onto B relative to the disk and then to a point. Locally constructible
three-spheres have exponentially many combinatorial types at fixed
size. Marking the chosen ball and all the readout roles costs exp(O(t)).
The same count applies if a fixed number of barycentric subdivisions
makes B collapsible, since each subdivision has constant size factor,
and the original marked graph can be carried by the subdivided edges.
[Benedetti and Ziegler, Lemma 2.25 and Theorem 4.4](https://arxiv.org/pdf/0902.0436)

For the two-block version fix the first ordered tree's labelling,
and let the other vary. At height j>=3 take the split word LRwLR
where w starts with L and consists of k_j alternating positive runs
of each letter. Each letter occurs m_j times in w, with
m_j=2^(j-1)-3 and k_j=max(1,floor(m_j/h)). At smaller heights
fix the split. For g=2^h-1 the number of labellings is exactly

    H_h = product_(j=3)^h binom(m_j-1,k_j-1)^(2^(h-j+1)).

There are 2^(h-j) nodes of height j, and the two positive
compositions independently determine the split there. Recursion
recovers the input. For m_j>=h³ Stirling's formula gives the log
of the binomial as (m_j/h)(log h+1) with error
O(m_j/h²+log m_j+log h). The omitted O(log h) heights contribute
at most O(g(log h)²/h) both to the true sum and to the main-term
approximation. Summing yields

    log H_h = (g+1)(log h+1) + O(g(log h)²/h).

All logs here are natural. For a uniform input the probability of
admitting a marked collapsible simplicial ball with <=t tetrahedra
is at most exp(Ct)/H_h. In particular at t=epsilon g log h it is
at most exp(-c g log h) for sufficiently small fixed epsilon.
This lower estimate concerns the minimum over all admissible
collapsible realizations and allows arbitrary knotting and exterior.
For unrestricted balls the [paid merge construction](hierarchical-permutation-ports.md)
has order g log h on this family. The counting obstruction leaves
open a subentropy price for a sufficiently large set of unrestricted
realizations.

There is a separate exact price for retaining the material gap disks.
A node of size 2^j-1 contributes 2^j-4 internal run letters (j>=2).
Across two blocks there are 2[(h-3)2^h+4] of these letters. Each
internal run of length l gives a disk with l+2 boundary corners
and hence at least l triangles in a simplicial realization retaining
that polygon. The embedded disk interiors are disjoint. At most
four triangles per tetrahedron are available, giving an explicit
Omega(g log g) mesh lower bound for this disk-retaining procedure.
