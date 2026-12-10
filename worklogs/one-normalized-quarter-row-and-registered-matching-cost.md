# One normalized quarter row preserves registered matching cost

An arbitrary ordered matching tangle can be converted into **one**
normalized involution row, and conversely, with a constant-factor mesh
change and linear additional stock. A square grid of independent rows
is unnecessary for this reduction. The equivalence preserves an
arbitrarily slowly diverging entropy-to-size ratio.

This combines the actual two-bank operations in
[matching-conjugator-cost](matching-conjugator-cost.md) with the relative
row-ball construction in
[opposite-edge-reads-with-unlabelled-cell-coordinates](opposite-edge-reads-with-unlabelled-cell-coordinates.md).
The new point is the single rectangular row, its involution normalization,
and the counting transfer without a factorial-density hypothesis. It is
not a cheaper construction of an arbitrary permutation tangle.

## Input and the distinction between a matching and its knotting

A registered matching tangle has k disjoint proper PL arcs in a meshed
ball, with their 2k distinct endpoints on one marked ordered boundary
circle. The ball and arcs are actual subcomplexes after a bounded
refinement. Its cost includes the entire ball, its boundary charts and
the arcs. An already meshed sphere carrying this marked ball supplies
such an input at no larger cost.

Choose one endpoint of each pair, let L be the selected k positions, and
let R be the remaining positions. The pairing gives a permutation sigma
from the increasing ranks in L to the increasing ranks in R. Stable
two-class boundary routing separates these two ordered lists into two
end banks at O(k) additional cost, using the actual relative collars of
the cited matching-cost lemma. The interior input ball is retained. It
has become a permutation tangle for sigma; its strands need not be
unknotted. Conversely, those collars can be reversed for any specified
L to restore the original cyclic endpoint order.

Boundary charts can first be standardized at O(N+k) cost when the input
mesh has N tetrahedra. The construction uses collars over the two bank
disks with their endpoint orders fixed; it does not overlay unrelated
boundary registrations. A ball can also be closed to a sphere by coning
its meshed boundary, at linear cost.

The permutation records the endpoint pairing, **not** the isotopy type
of knotted strands. The forward geometric construction can retain the
whole input ball and its knotting as a marked subcomplex, but the finite
subgroup action below does not encode that extra topology. All counting
claims concern distinct endpoint records, or a source with a separately
proved bounded-fibre reduction to such records.

## The normalized row

Put q=4k and partition the cyclic q positions into consecutive quarters
Q0,Q1,Q2,Q3. In quarter coordinates define

    pi_sigma(t)       = 2k + sigma(t),       0 <= t < k,
    pi_sigma(2k+t)    = sigma^{-1}(t),       0 <= t < k,
    pi_sigma(k+t)    = 3k+t,
    pi_sigma(3k+t)   = k+t.

This is a fixed-point-free involution; every quarter maps to its opposite
quarter. The only variable block is sigma. There is also a sparse
version that fixes Q1 and Q3 instead of exchanging them. Both versions
have the same geometric cost up to O(k), and the same inverse on Q0.

Take the join C4*Cq. Its four row balls are

    B_i = (a_i a_(i+1))*Cq,       i mod 4.

Their interiors are disjoint, they cover S3, and their boundary disks
are the two cone fans on the same marked rim Cq. The initial sphere has
4q=16k tetrahedra. Add bounded port charts in their boundary triangles.
Keep these actual common boundary charts fixed in all replacements.

In B_0 install a q-strand permutation tangle for pi_sigma. A copy of
the given sigma tangle handles Q0 to Q2. Its reflected copy handles Q2
to Q0, with endpoint maps sigma^{-1}. The two other packets have the
fixed shift, or the identity in the sparse version. Constant many
packet regroupings and fixed packet permutations cost O(k), by cabling
constant-size ports. All constituent tangle balls occupy disjoint
parameter boxes. Their remaining exterior is part of that actual
composition chart and is charged. Thus B_0 costs O(N+k), and the
original sigma tangle can be retained in one of its boxes.

In the other three row balls use the fixed half-shift, or use identity
for the sparse model. Their total cost is O(k). Every replacement is
a ball with the prescribed whole boundary. The glued result is
therefore an actual S3 of O(N+k) tetrahedra.

Conversely, take any marked realization in this row-ball model and cut
out B_0. Retain the strands from Q0 and forget all other passage marks;
the whole mesh is retained. Its selected output bank is Q2, so after
linear boundary standardization this is a sigma tangle. Consequently,
if P(sigma) is minimum registered permutation-tangle cost and R(sigma)
is minimum marked normalized-row sphere cost, an absolute C satisfies

    R(sigma) <= C(k + P(sigma)),
    P(sigma) <= C(k + R(sigma)).

No numerical improvement is hidden in these inequalities. They show
that the two geometric targets have the same asymptotic difficulty.

## A single fixed group and its unbased inverse

Use the fixed group

    Gamma = <r,c,p | [r,c]=1, p^2=1> = Z^2 * C2.

On Omega=(Z/4) x (Z/q), let r,c be its two translations. Let p apply
pi_sigma in row zero and the chosen fixed involution in the other rows.
These actions are transitive because r,c already act regularly.

An isomorphism between two actions with these named generators must
commute with r and c, hence is a translation of Omega. There are 4q=16k
such maps. Since pi_sigma restricted to Q0 recovers sigma exactly, any
family F of permutations gives at least

    |F|/(16k)

conjugacy classes of index-16k subgroups of Gamma. The same statement
holds for the sparse involution variant. No free or full-symmetric
monodromy claim is needed here.

The marked sphere records the interface disks and rim, their two cyclic
directions, and the passages inside each row ball. Cutting the marked
interfaces and following these passages recovers the action after
choosing origins for the row cycle and rim. A fixed finite set of cell
roles suffices. Thus a sphere with T tetrahedra has at most exp(O(T))
such markings, and at most O(k) choices of origins. There are no names
for the individual k strands and no k! inverse factor.

## Arbitrary matchings, joint ports and thin margins

For a deterministic orientation convention on the pairs of an ordered
matching, its image sigma need not recover L. Given sigma and L it does
recover the matching. Hence each sigma has at most

    binom(2k,k) <= 4^k

matching preimages. This exponential loss is enough: orientation bits
can either be retained as linear finite-role data or discarded with
the displayed bound. It is not necessary to select a positive fraction
of all (2k-1)!! matchings or of all k! permutations.

For example, suppose a family of F_k distinct ordered matching records
has registered hosts of cost at most N_k and

    log(F_k)/N_k -> infinity.

Distinct endpoints imply k=O(N_k). The construction gives normalized
row hosts of cost O(N_k), at least F_k/4^k permutation records and at
least F_k/(4^k*16k) subgroup classes. Forgetting the finite geometric
marks loses exp(O(N_k)) more. Thus the unmarked sphere count at sizes
at most O(N_k) still has unbounded logarithm divided by size. Pigeonholing
exact sizes costs only O(log N_k) in the logarithm. This applies even
when the divergence is an iterated logarithm.

If an **actual joint ball tangle** carries several independent block
permutations, use its direct-sum permutation as sigma, with k equal to
the total number of strands. The same construction uses the joint mesh
once and one reflected copy. It does not replace shared geometry by
a sum of independently priced row ports. Known block sizes determine
their boundaries; variable block cuts can be marked with O(k) bits.
This statement presupposes a joint registered ball chart. Separately
specified spatial rows do not acquire a common ball or common endpoint
order for free.

Finally, the native full-row adjacent-ear obstruction is not bypassed
by declaring crossing chords legal. These row hosts use arbitrary
relative ball tangles and a passage inverse, rather than a sequence of
noncrossing native reads or the degree-six token inverse. A cheap
normalized-row construction must still provide that actual ball chart.
What has been removed is unnecessary quadratic initialization and any
requirement that the successful source occupy a fixed factorial fraction.

Words independently checked the quarter permutation, the two-way actual
port construction, the 16k centralizer bound, and the matching fibre
bound. The thin-margin argument uses k=O(N) for a material k-strand
input, as stated above; it is not an estimate for externally supplied
endpoint lists with uncharged size.
