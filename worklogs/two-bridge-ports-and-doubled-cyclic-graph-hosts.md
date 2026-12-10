# Two bridge ports and doubled cyclic graph hosts

Let γ be a fixed rooted n-cycle and let c be any n-cycle on the same
sites, with n≥3. Write G(γ,c) for the colour-named bipartite cubic
multigraph with vertices A_i,B_i and three edge matchings

    Z: A_i—B_i,     U: A_i—B_(γ^(-1)i),
    V: A_i—B_(c^(-1)i).

Parallel edges are distinct material edges. Suppose the marked graph
is supplied as a TRIANGULATED PAIR of size T: a subdivision of G lies
in the 1-skeleton of a T-tetrahedron triangulation of S³, with its
vertices, edge paths, colours and root materially identified. All
subdivisions needed to make that embedding a subcomplex are included
in T. An unspecified PL embedding into the underlying space of a
small triangulation is not such a bound. Arbitrary knotting of the
material graph is allowed. Then the doubled construction below
has a sphere completion of size O(n+T), retaining its full two-wall
root record and recovering the original rooted c by a finite-role
decoder. No permutation routing for a separately specified conjugator
is needed.

This is a host-transfer theorem. It does not give a cheap host of
G(γ,c) for arbitrary c. The positive point is that an arbitrary graph
host, with no unknottedness or prescribed ribbon framing assumption,
suffices for this factorial-source sector of the
[two-strip primitive-page construction](two-strip-primitive-pages-for-transverse-paired-banks.md).

## The relative geometric operations being charged

We use two elementary material facts.

First, a bounded number of new graph edges, vertex splits or bounded-
degree rewires can be installed in an existing T-tetrahedron sphere
at cost O(T). Choose paths in its tetrahedral dual between small
endpoint balls. Each path can be simple, so it visits a tetrahedron
at most once. A fixed number of such paths has a bounded number of
strands in every tetrahedron. Perturb their interior arcs to be
disjoint and to avoid the retained graph, and use bounded local tube
templates with consistent face subdivisions. Endpoint balls supply
the required bounded-degree attachments. All cells and all paths are
paid; this assertion is not an O(1) charge for arbitrarily distant
feet. Two supplied sphere hosts can first be joined by an ordinary
connected sum in balls disjoint from their graphs, at additive cost.

Second, any specified orientable ribbon rotation on a bounded-degree
embedded graph can be realized by vertex disks and edge bands in its
regular neighbourhood, at linear aggregate chart cost. The vertex
balls realize the prescribed cyclic orders of their bounded number
of ports. Actual edge tubes transport the band frames, with bounded
local end adjustments. A bounded derived refinement of the given
mesh prices the vertex balls, tubes and bands together. No planar
projection of the spatial graph is required. The framing of the new
surface is chosen in this host; no independently prescribed integer
twist on each edge is part of the input.

Here is the two-port consequence. Suppose one such hosted connected
ribbon surface R has two prescribed boundary intervals, and F₀ is a
separately specified planar ribbon surface with two boundary intervals
and an O(n)-cell chart. Then the surface obtained by joining F₀ to R
with the two registered rectangles has a host of size O(T+n).

For a direct relative construction, join the two intervals in R by
an actual simple path in its chart and push its interior to one
normal side. The pushed path and its two small foot collars have a
ball regular neighbourhood. Its interior misses R except for the
specified end collars. The ball chart costs its actual path and
collar size L; for one path L=O(T+n) after the single refinement.
Replace this ball by a ball containing the planar F₀ and the two
joining rectangles, with the exact old foot maps. The remaining cuff
circles of F₀ lie inside this ball. Since only two feet must be
registered, an ordinary cut-disk/prism collar prices this replacement
in O(n+L). This preserves the whole exterior and its knotting.
Equivalently one may use the bounded-number-of-routes construction
above. The two foot intervals may belong to the same or different
cuffs; their specified orientation-compatible attachments are kept.

If a short path between the two feet is already material, the added
charge is O(n+L). Abstract graph distance gives that sharper estimate
only when the corresponding vertex and edge charts are also priced.
The O(T+n) conclusion does not require them to have constant size.

## Doubling an arbitrary cyclic input

Let p be the unique permutation fixing 0 with

    p^(-1) γ p = c.

For example p(c^j0)=γ^j0. On Ω={0,…,n−1}×{L,R}, define

    τ(i,L)=(p i,R),       τ(i,R)=(γ p^(-1)i,L).

Put d=pγp^(-1). Then

    τ²=γ on L,     τ²=d on R.

Thus τ is a full 2n-cycle. Let D=γ⊔γ, let s₀ exchange 0_L and 0_R,
and fix the splice convention

    Γ=D s₀.

It swaps the outgoing arrows at those two roots, so Γ is also a full
2n-cycle. Direct calculation gives

    C₀=τ^(-1)Dτ=c⊔d,
    C=τ^(-1)Γτ=C₀(0_L s),
    s=τ^(-1)0_L=(d^(-1)0)_R.

The graph G(D,C₀) is a disjoint union of G(γ,c) on L and G(γ,d) on
R. Relabelling the second copy by p^(-1) gives G(c,γ), namely the
same input graph with U and V exchanged. This is a relabelling of an
entire supplied copy, not a physical bank transport of p: no second
independent site registry is fixed inside that copy. The two copies
need only the bounded number of root neighbourhoods specified below.

Passing from (D,C₀) to (Γ,C) rewires a bounded number of matching
edges. Their feet are near the copy roots. For Γ the changed source
sites are 0_L,0_R; for C they are 0_L and s. In the p^(-1)-labelled
second copy, s is (γ^(-1)0)_R. All affected edge images are also one
step away in the displayed cyclic matchings. Hence the first
geometric fact gives a host of G(Γ,C) at cost O(n+T), using two copies
of the original host and a bounded number of actual rewires.

## The literal top page and its two bridge sites

Use Ω as the block set in the two-strip construction. Its active
tags are (v,b), v∈Ω, b∈{0,1}; hence k=4n. Let P flip b and let

    α(v,1)=(Γv,0),     β=α.

Both α∪P and β∪P are Hamiltonian. Let Y advance the block by τ,
preserving b except on the transition into o=0_L, where it flips b.
Then Y is full, Y^(2n)=P, and its first half from (o,0) is exactly
S=Ω×{0}. All hypotheses of the two-strip theorem hold.

Before the one phase exception, the selected full-f top row has
vertex rotations

    A_i: (Z_i,U_i,V_(C^(-1)i)),
    B_i: (Z_i,V_i,U_(Γi)).

Its underlying graph is exactly G(Γ,C). The actual phase exception
changes only the two A rotations at

    s=τ^(-1)o,       r=C^(-1)s,       t=Cs.

They change from

    (Z_s U_s V_r), (Z_t U_t V_s)

to

    (Z_s U_s Z_t U_t), (V_s V_r).

This is a bounded-degree rewire. The two-strip selection then deletes
the single U_o edge. These local changes leave a connected top
portion by the connectivity proof in the two-strip theorem.

For the chosen splice convention the sites are explicitly

    s=(d^(-1)0)_R,   r=(d^(-2)0)_R,   t=(c0)_L.

After relabelling R by p^(-1), their distances from its root use at
most two γ steps. The A bridge foot is on the new two-valent disk
with V_s,V_r. The B bridge foot is on B_(Γ^(-1)o), within one Γ
step of the first root. The deleted U_o has its two endpoints at
A_o and B_(Γ^(-1)o). Thus the splice, phase correction, deletion and
bridge feet use only boundedly many rooted neighbourhoods. Possible
coincidences among these names are handled as distinct local port
occurrences; no growing number of new routes is introduced.

The selected bottom portion is planar. Indeed, with γ=δ=Γ, the
full-f row has Γ and Γ^(-1) as two facial cycles and one additional
face per site, so its genus is zero. Deleting its V_o joins its two
distinct adjacent faces and does not change genus. This portion has
a fixed O(n)-cell planar chart, with its two bridge intervals.

Apply the ribbon-neighbourhood construction to the hosted top graph,
using the exact rotations just displayed. Then install the bottom
planar portion by the two-port construction. This hosts the literal
primitive face F, including its cuff maps, at cost O(n+T). Doubling
the supplied O(n)-size W across its complementary page and replacing
the hosted regular neighbourhood of F yields an actual S³, again at
O(n+T) cost. Only the already proved product-pair certificate is used;
there is no assumption that the entire host graph or page is unknotted.

## Inverse and scope

The complete old W record is retained. Its finite band, disk and
clock roles recover α and Y; then P=Y^(2n) and the α∪P Hamiltonian
clock recover the block registry. This inverse does not require
α∪β to be Hamiltonian: here α=β. Root the block clock at o and mark
the two Γ splice flags. Undoing that one splice recovers D and its
two rooted γ cycles. Read τ from Y on the P-pairs and compute

    τ^(-1)Dτ restricted to the D-component containing o.

It is exactly the original c in the order supplied by γ. No table of
p has to be marked. These root, side, colour and splice choices use
a fixed finite cell-role palette and a bounded number of flags, so
forgetting them costs exp(O(N)) at final sphere size N, as in the
single-piece decoder.

Consequently any entropy-to-host-size improvement for a family of
the arbitrary cyclic graphs G(γ,c) transfers, up to fixed constants
and the usual exponential decoration ambiguity, to this actual
sphere family. The theorem proves that the two bridges, the
full-cycle requirement on τ, and the arbitrary knotting of a supplied
graph host add no asymptotic registration cost. It does not assert
the required superexponential host family exists.
