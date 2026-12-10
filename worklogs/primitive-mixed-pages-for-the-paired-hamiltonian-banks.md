# Primitive mixed pages for the paired Hamiltonian banks

Every full root Y^n=α in the paired Hamiltonian-bank construction has an actual primitive boundary page of linear chart size. This replaces the planar end-page cap, which leaves F_(n−1)*C₂, by a product certificate on a different boundary face. Embedding the new face still carries the n-site order in which Y visits the α-pairs. A supplied tangle for that order gives a sphere at cost O(k+p(τ)), where k=2n. No subentropy tangle bound is obtained here.

Use the physical conventions of the [paired-bank note](paired-four-cycle-banks-and-a-factorial-projective-sum-family.md), with no spare. The fixed pairings α,β have an alternating Hamiltonian union, Y is a full k-cycle with Y^n=α, and the E wall is rotated by P=α. There is a zero-word inactive exterior strip between the two time copies of each A end disk and of each B end disk. Choose one such strip per block. These k actual disjoint strips, not arbitrarily matched paths, will be the connectors below.

The common-wall graph spine has a central vertex O, one vertex per A and B block, spokes a_x,b_x directed from the indicated end vertex to O, and one loop t at O. Its rank is k+1. In these groupoid coordinates,

    f_x       = a_x b_x^(-1),
    g_x       = a_x t b_(αx)^(-1),
    f′_x      = a_(Yx) b_x^(-1).

The different access slots within a block remain different spokes. The inactive strips identify the appropriate end vertices, with their existing port orders.

## A rank-exact selection for every root

Put S={0,Y0,…,Y^(n−1)0}. It contains one member of every α-pair, and YS is another such transversal. Keep:

* every incoming f band;
* one incoming g band per α-pair, choosing g₀ on the pair of 0;
* the n outgoing f′ bands indexed by S;
* the k inactive connectors, and all their incident end disks.

An outgoing end disk without a retained band merely supplies a dangling disk and can be omitted or retained. The regular neighbourhood of this whole graph in ∂W is an actual connected orientable subsurface F. It has O(k) cells. Contracting the k connector edges leaves k vertices and 2k bands, so rank π₁(F)=k+1.

Its map onto the ambient free group can be checked by literal labelled folds. Split each incoming f path at a vertex O_x. A retained g_x is a t edge from O_x to O_(αx). A selected outgoing f′_x, together with the two actual connector identifications, folds O_x to O_(Yx). Thus the n selected outgoing bands join the n+1 consecutive positions

    0,Y0,…,Y^n0=α0

into one central class. The retained g₀ is now a t loop there. For every other α-pair, one endpoint is in that class and the other is not. Its retained t edge, in either orientation, folds the other endpoint into the class. All O_x consequently merge. Every a_x and b_x remains because all incoming f bands were kept, and t remains because g₀ was kept. The folded graph is exactly the ambient spine.

The inclusion therefore surjects onto the free group of rank k+1. Its domain is free of the same rank, so Hopficity makes it an isomorphism. The boundary-product recognition argument in [the previous mixed-page theorem](a-boundary-product-and-sphere-fillings-for-fixed-power-roots.md) now proves that (W,F) is a product pair. In particular this is an actual primitive boundary subsurface, not only an interior free-basis graph. Its cyclic orders are those inherited from ∂W; the proof does not assert that F is planar.

## What the new page has to register

Name the α-pairs by their positions around the fixed bottom clock. The quotient of Y on those pairs is a full n-cycle τ. Selecting S chooses one binary phase in each pair. On the incoming part of F, the f bands form the fixed alternating Hamilton cycle. Since P=α, each retained g_x is parallel, as an abstract edge, to f_(αx). Thus this part is a fixed plane cycle with local parallel-edge choices.

There is one selected outgoing f′ endpoint at every A block because YS is a transversal. Its other end is at the B block of its selected tag x. In clock coordinates that endpoint is one of the two B neighbours of the α-pair of x, a local binary choice. The outgoing bands therefore carry exactly the transport from an α-pair to its τ-successor, with those finite local choices.

A registered n-strand τ tangle supplies these bands. Fixed local fingers carry its source feet to the chosen adjacent B slots; each clock interval sees boundedly many such fingers. The bottom cycle, its parallel bands, all small end disks, connector rectangles and local framing choices cost O(k). Thicken the actual supplied strands to ribbon bands with the prescribed endpoint frames. This embeds F in S³ at cost

    O(k+p(τ)).

The strands may be knotted; only their actual marked ball and endpoint order are needed. Double W across the complementary boundary face and substitute it for the regular neighbourhood of this embedded F, as in the previous mixed-page theorem. The resulting sphere retains the original paired-bank record and has the same cost. General permutation routing gives O(k+n log(n+1)), which is still the information scale of the factorial roots.

## A fixed-phase variant with an especially transparent residual chart

Number the bottom clock so that α pairs 2i with 2i+1 and β pairs 2i−1 with 2i. Let E be the even tags. Restrict to roots whose first half, starting at 0, lists E in any order and whose second half is its α-copy. There are exactly (n−1)! such roots.

Now retain all outgoing f′, and at the bottom retain f_e and g_(αe) for every e∈E. Keep the same k inactive connectors. The bottom part is n disjoint native bigon annuli: each pair of its edges joins one A block to one B block, and the even f edges form a perfect matching of those blocks. The outgoing f′ graph is one Hamilton cycle. The connected mixed graph again has rank k+1.

To check generation, use central access vertices V_x along the outgoing f′ graph. The bottom f_e identifies V_e with V_(Y^(-1)e). Since all E occupy one consecutive half of the Y cycle, these identifications merge n+1 consecutive vertices. The g_(αe) edges become one t loop at that class and n−1 t edges incident to it. They fold every remaining central vertex into it. All ambient spokes occur among the outgoing f′ paths. Hence this selection is also a primitive boundary page.

Its simple graph is the outgoing Hamilton cycle together with the perfect matching A_i–B_i; each matching edge has a parallel second copy. In outgoing-clock coordinates the matching reads τ. This explains why the apparently harmless local annuli do not make the entire mixed face planar. For example, at n=3 the quotient cycle τ=(0 2 1) makes the simple support K_(3,3). More generally the page retains a Hamilton cycle with a freely registered matching, rather than a collection of independently embeddable annuli.

The positive conclusion is the explicit primitive-face and sphere-completion theorem. The remaining lower-bound target is a geometric saving for this registered matching chart, or a different primitive face whose chart forgets enough of τ while the retained W still decodes it.

## A primitive face with the sharp n+1 connectors

For n≥2 the number of connectors can be reduced from k to n+1 for
EVERY full root Y^n=α, while the outgoing part becomes a disk. Set

    S = {0,Y0,…,Y^(n−1)0},     x_* = Y^(n−1)0.

Keep the following actual boundary bands and strips:

* all k incoming f_x;
* incoming g_x precisely for x∈S;
* all outgoing f′_x except f′_(x_*);
* one inactive A strip for each of the n A end disks;
* one inactive B strip for the B end disk containing 0.

The prescribed representatives S in the second item matter to the proof.
This version does not allow an arbitrary choice of one g per α-pair.
There are n+1 connectors, all with their existing physical endpoint
registrations.

### The strips are present in the supplied boundary

On the A half the bridge co-core traces occupy the active X exterior
rails. Every E rail is inactive and meets no co-core. Each stationary
four-cycle has two such E rails; choose one to join its bottom end
disk to its corresponding top end disk. On the B half the reflected
construction interchanges the active and inactive rail types. Its
inactive X rail at the block of 0 supplies the remaining strip. These
are exterior rails of the original two half-ball charts. Rotating the
E WALL changes the disk-gluing slots, not these exterior rectangles.
The terminal end disks are identified in the same physical frame as
the displayed a_x,b_x spoke formulas.

Thus the connectors are literal bottom-to-top boundary rectangles,
not paths drawn after an abstract relabelling of the end disks. Their
co-core words are empty. In the shared-disk spine they identify the
two copies of the same end vertex without a conjugating word. The A
rectangles lie on distinct inactive rails, and the B rectangle lies
in the other half, so their interiors are disjoint.

Take thin collars of the chosen bands and strips inside the boundary.
Where a strip and a band meet an end disk, retain separate small foot
intervals and the actual intervening disk sectors. Each stationary
disk is a four-cycle disk with boundedly many selected feet. A bounded
subdivision of its supplied chart therefore makes all these choices
simultaneous. Summed over the end disks, strips and original cheap
co-core charts, this uses O(k) cells. In particular no long new seam
or independently prescribed permutation of strip feet is being
introduced. This is the same inactive-strip convention used in the
[half-page construction](primitive-mixed-strip-pages-in-the-linear-braid-half.md).

### Exact rank and generation

The bottom f graph is the fixed alternating Hamilton cycle. Its n
retained g edges give a connected graph of rank n+1. The full top f′
graph is also a Hamilton cycle: its two pairings are Y^(-1)αY=α and
β. Removing f′_(x_*) makes it a spanning path, whose regular
neighbourhood is one disk. Join these two connected parts by the
n+1 strips. The resulting actual boundary surface F_* is connected
and has rank

    (n+1) + 0 + ((n+1)−1) = 2n+1 = k+1.

Equivalently its graph has 2k end vertices and 3k edges. This rank
calculation counts the strips before contracting them; it does not
assume that joining several strips is a boundary connected sum with
no additional cycles.

Split each bottom f path at O_x. Its retained g_x is an oriented
t edge O_x→O_(αx), for x∈S. After folding the A strips and their
a-labelled spokes, the central access point of top f′_x is O_(Yx).
Whenever its B end disk is identified with the corresponding bottom
disk, the equally labelled b_x spokes give

    E_x: O_x = O_(Yx).

The B strip at the block of 0 gives E_0; its band is present because
x_*≠0. The following are literal labelled folds.

* If E_x holds and neither x nor βx is x_*, folding the two copies of
  b_x identifies their B end disks. Their other b spoke gives E_(βx).
* If x and Yx both belong to S, the two retained positive t edges
  start at the equal vertices O_x and O_(Yx). Folding them gives
  O_(αx)=O_(αYx)=O_(Yαx), hence E_(αx). If both are outside S,
  the retained positive t edges both end at those equal vertices,
  so fold their inverses instead. Here Yα=αY is essential.

Membership in S changes between x and Yx only for x=x_* or
x=αx_*. Thus α-propagation is available on every α edge except the
pair containing x_*. The available α and β propagations contain the
original alternating Hamilton cycle with the vertex x_* deleted.
That is a connected path containing 0. It follows that E_x holds
for every x≠x_*.

These equalities are all the edges of the full Y cycle except one.
Consequently all O_x merge. All a_x and b_x spokes survive because
all bottom f bands were kept, and the retained g edges supply t.
Any remaining top copy folds onto its equal bottom spoke. The final
folded graph is exactly the ambient common-wall spine. Therefore

    π₁(F_*) → π₁(W)

is onto. Both groups are free of rank k+1, so this map is an
isomorphism. The boundary-product recognition used above makes
(W,F_*) an actual product pair. In particular this is a primitive
BOUNDARY face, rather than merely a generating interior graph.

### Sharpness and the geometric charge that remains

The [end-disk connector criterion](which-end-disks-must-be-connected-in-a-primitive-page.md)
shows that this count is sharp among subpages of the two given end
pages joined by these direct inactive strips. In the present case
there are n classes of ⟨Y^(-1)αY,P⟩=⟨α⟩ on the A side and one
class of ⟨β,P⟩=⟨β,α⟩ on the B side. Every class needs a strip
even for surjectivity. The construction above supplies exactly one
per class and also has the required free rank. Sharpness is not
asserted for arbitrary boundary paths or other kinds of connectors.

Creating and retaining F_* inside the supplied W costs O(k), including
the simultaneous strip and foot subdivisions. Its outgoing portion
is a disk, but the n+1 attachments of that disk to the incoming planar
part retain their inherited order. No linear-size sphere embedding
of this newly selected face follows from the disk description.

The earlier, k-connector face already supplies the proved sphere
completion O(k+p(τ)) for this SAME family of roots. That cost statement
does not require replacing its registered host by a free host for
F_*. The sharper construction improves the primitive-face certificate
and attains the connector lower bound; it does not remove the paid
τ transport or establish a superexponential sphere count.
