# Inverse-paired levels with retained middle visits

The permutation-level hub source has a subfamily in which every
variable transition is immediately followed by its inverse. This
cancels the outer colour permutation of each pair. It does not
cancel the intervening visit to a marked leaf handle.

## Exact source and entropy

Fix the full cycle R=(1 2 ... g), put r=2s+1, and independently
choose A_0,...,A_(s-1) in S_g. In the
[level normal form](permutation-level-normal-form-for-a-rich-hub-family.md)
set

    pi_(2t)   = A_t,
    pi_(2t+1) = A_t^(-1),             0 <= t < s,
    pi_(2s)   = R.

Their chronological product is R. Thus the successor permutation
on the g(2s+1) occurrence sites is one cycle. Insert the unique
anchor before (1,0), as in the normal-form construction.

The array read by this cycle has, in row i, precisely

    i, A_0(i), i, A_1(i), i, ..., A_(s-1)(i), i.

Its rows are read in the order 1,2,...,g. Each column is a
permutation of the g letters, so each leaf letter occurs exactly
r times. This is therefore a subfamily of the balanced one-hub
source with the same fixed end meshes and the same fixed outside
packets. The anchored word recovers each A_t directly from its
odd numbered column. Consequently the family contains EXACTLY

    (g!)^s

distinct conjugation orbits and distinct anchored free words.
Writing k=g(2s+1), the elementary bound log(g!)>=g log g-g gives

    log count >= s g (log g-1)
              = [s/(2s+1)] k (log g-1).

For fixed g and s tending to infinity this has entropy per leaf
visit tending to log(g!)/(2g). As g grows this is asymptotic to
(log g-1)/2. Thus any sublogarithmic cost per strand in this
paired subfamily would still give the required lower bound; the
loss of a factor two in entropy is harmless.

## The relative piece which has to be retained

For one pair, label its three transverse levels L,M,R. A colour i
at level L is routed to colour A(i) at level M. The fixed outside
leaf packet at that middle site is then traversed. The next hub
strand routes colour A(i) at M back to colour i at level R.

The two middle sites are on different end faces of the hub. They
are distinct physical sites. They are connected through the
outside leaf packet with its marked generator x_(A(i)); they are
not an internal common endpoint which may simply be suppressed.
After replacing this outside connection by a formal identity the
two permutations compose to the identity. In the marked handlebody,
the intermediate leaf letter is still A(i), and the displayed
anchored word reads it.

A genuine folded-pair replacement must therefore include:

* the g incoming sites on level L and g outgoing sites on level R;
* BOTH g-site middle banks on the two actual hub end faces;
* the pairing i -> A(i) in its first half and A(i) -> i in its
  second half; and
* the prescribed relative strip and lateral boundary charts, or
  paid collars which supply them.

Framing and knotting of the hub strands remain free. In particular,
one may choose the second tangle to be the reverse of the first
when that is helpful, but a proof only using the composite outer
permutation has omitted the middle registration.

The rest of the sphere costs O(k)+B_g by the established one-hub
construction. The final R transition and the anchor require only
one fixed-g return piece, with its actual connection to the end
charts still to be supplied in any chosen geometry. The principal
positive target is a simultaneous relative mesh for s inverse
pairs of total cost

    a_g g s + B_g,                  a_g=o(log g).

This note proves the source, the exact inverse, and the retained
middle-port obligation. It does not assert that the displayed
relative mesh exists.

## A paid folded-pair port and compression of a constant run

There is a concrete relative port for one inverse pair which
keeps both middle banks. On the incoming end use the two slots

    (i,0) = level-L incoming,   (i,1) = level-M incoming

for each colour i. On the outgoing end use

    (j,0) = level-M outgoing,   (j,1) = level-R outgoing.

Both lists are in colour-major order. The required permutation
of these 2g slots is exactly

    Q_A(i,0) = (A(i),0),
    Q_A(i,1) = (A^(-1)(i),1).

A stable binary separation of the two slot kinds, separate
relative permutation ports for A and A^(-1), and a stable binary
merge give a relative Q_A port of size F_A=O(g log(g+1)). The
linear end-chart changes put its sites in the actual two-level
row strips. Choose the end frames to retain a fixed word-independent
chart on every outer strip rim. This is a ball containing 2g
proper strands, not a cancellation which identifies its middle
input and output points. Closing those points uses the original
outside leaf packets.

More useful for repeated copies, a run of ell consecutive identical
inverse pairs has a relative ball of size

    C F_A + C g ell,

where C is absolute. This applies to any supplied relative Q_A
template, including a template with knotted strands. It does not
copy that template ell times.

First use the established
[whole-tube cabling operation](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)
to replace each of the 2g proper strands by an ordered packet of
ell strands. Its cost is O(F_A+g ell), including the actual tube
frontiers, aperture collars, end charts and longitudinal frames.
Both endpoints of each cabled strand retain its copy index t.
At the middle banks the forward cable indexed t and the inverse
cable indexed t are separate physical endpoints; choose their
ordered packets to agree with the outside leaf occurrence order.
If a transported disk diameter has the opposite orientation, the
physical half-turn port costs O(ell), already included below.

In each incoming colour row the cabled port has two consecutive
packets: ell copies of slot 0 followed by ell copies of slot 1.
Apply an inverse stable binary partition in a small disk collar
of that row to interleave them as

    L_0,M_0,L_1,M_1,...,L_(ell-1),M_(ell-1).

In each outgoing colour row perform the corresponding interleaving

    M_0,R_0,M_1,R_1,...,M_(ell-1),R_(ell-1).

These row collars have disjoint interiors, fixed exterior rims,
and total cost O(g ell). The order in each packet is preserved.
Consequently copy t has precisely the two hub connections

    (i,2t) -> (A(i),2t+1),
    (A(i),2t+1) -> (i,2t+2).

The middle output and input at level 2t+1 are still joined by
the same outside leaf packet for A(i). No middle assignment is
forgotten or inferred from the composite outer identity.

To avoid putting any actual strand endpoint on the interface
between two boxes, use slightly slanted transverse side disks.
Write u for the transverse level coordinate, v for the handle
coordinate with end faces v=0,1, and let eta be less than a
quarter of the uniform level spacing. At a run boundary of level
a use the disk

    u = a + eta(2v-1).

On the incoming face this boundary lies just before level a,
and on the outgoing face just after it. Thus the incoming site
of level a belongs to the later box, and its outgoing site to
the earlier box, both in the interiors of their respective end
faces. All other strand endpoints are also interior end-face
sites. These side disks are parallel, disjoint, and give actual
parallelepiped boxes. They have fixed O(g) boundary charts.

Refine the global uniform end charts at all possible offset
levels a-eta and a+eta before choosing the run decomposition.
This is only a constant factor more level lines and costs O(k).
It keeps the central-ball identity event pairing and the fixed
outside leaf packets, by the common-diagonal construction and
its stated linear collars. Hence these added end lines do not
encode the run boundaries for free: they are present for every
candidate boundary, independent of the word. The ordinary row
diameter collars match the cabled sites and the remaining dummy
vertices to these prescribed strip charts at O(g ell) cost.
The row meshes, intervening corridors, and refined lateral rims
all have linear total size. Their annular collars are included
in this budget. The construction is relative on all faces.

Runs can now be glued on their slanted side disks. The union is
a ball and no actual strand end lies on a glued disk. If R_0 is the number of
constant runs in A_0,...,A_(s-1), the resulting ordinary paired
part has size

    O(gs + sum_over_runs F_(A_of_run))
      = O(gs + R_0 g log(g+1)).

This proves genuine repeated use within a constant run while
retaining the middle registration. Applying it to independently
varying A_t still gives the old logarithmic coefficient. Sharing
templates between nonconsecutive runs, or compressing a rich
family of different pairs jointly, remains the missing step.

Root independently checked the exact array inverse and the
constant-run construction. Cabling preserves the copy index at
both ends, and the two rowwise binary interleavings give the
specified level 2t -> 2t+1 -> 2t+2 matches without identifying the
two middle banks. The slanted seams place the incoming site of
a boundary level in the later run and its outgoing site in the
earlier run. Adding every possible offset line beforehand has
only linear size and makes those seam charts independent of
the run sequence. The single wrap and anchor can be restored
by the separately priced return collar in the level normal-form
note. This still gives no saving for independently varying A_t.
