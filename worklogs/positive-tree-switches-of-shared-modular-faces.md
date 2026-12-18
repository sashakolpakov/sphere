# Switching the registration of entire modular faces

In the single-return mother Λ=A₄ ∗_{C₂} V₄ write u for the common face permutation, P and M for the two edge involutions. Each modular diagram is planar componentwise, and the two involutions commute and act freely as a Klein four group. The bipartite incidence graph has one edge per common u-cycle. Each Klein orbit attaches a square, with its four edges in dart order i, Pi, MPi, Mi. The resulting fundamental group is the filled stabilizer. [Permutations and square presentation](one-peripheral-word-between-two-planar-modular-actions.md)

Select a union F of u-cycles such that PF=MF=T is disjoint from F. Leave the two planar diagrams unchanged as abstract diagrams, and allow reidentifications of their F-darts by permutations commuting with u. All other dart identifications are fixed. The initial diagram may be disconnected. This permits a stock of disjoint pieces for assembly.

Write b=PM restricted to F, p=u restricted to F and v=bpb. Then b is a fixed-point-free involution of F. If the minus bank alone is relabelled by σ on F and identically elsewhere, the new PM on F is b'=bσ⁻¹. The condition on b' is precisely that it be a fixed-point-free involution interchanging p and v by conjugation. In fact P and the new M automatically commute on the complement of F∪T. On F∪T they exchange the two sets, and their product acts on T by the P-transport of its inverse on F. Thus involutivity and freedom on F suffice there. Conversely the intertwining conditions give σ=b'b commuting with p. Relabelling leaves the rotations and planarity of the two banks intact.

## The groups joined at a switch

Split each edge of the incidence graph belonging to F into its two endpoint records, one in each bank. Keep every other edge and every square disjoint from F. Denote the resulting component complexes by K_C. Each removed square has precisely two opposite F-darts and two T-darts. Keep the original modular permutations separately in each bank for recovering the darts and their rotations.

The ports are the orbits O of ⟨p,v⟩ on F, in plus-bank coordinates. On each O form the connected bipartite graph B_O with black vertices the p-cycles, white vertices the v-cycles, and one edge per dart i joining its two cycle vertices. There is a natural graph map to one K_C. A black vertex goes to the plus component of its face. A white vertex represented by i goes to the minus component at bi. Its edge i goes to the outside edge [Pi], where brackets indicate u-cycle. Indeed M(bi)=Pi. These assignments are well defined throughout the respective cycles. In particular K_C contains all the exterior data of this port, even though its original plus and minus u-cycles need not coincide in the uncut registration.

A matched pair b'O=O' contributes B_O × [0,1]. Attach the two ends by the respective graph maps, using the isomorphism b' to exchange black and white at the second end. The vertical edge over a black vertex is the registered edge for its p-cycle on O. Over a white vertex it is the registered edge for the p-cycle of its image on O'. The vertical edges give all restored u-cycles in this pair once. Each strip over the edge i has the four sides represented by i, Pi, b'i, P(b'i), so it gives precisely its restored square. A fixed orbit instead contributes the mapping cylinder of the double cover B_O→B_O/⟨b'⟩ at that one attachment. Indeed exchange of the two ends and reversal of the interval identifies the two indexed strips per restored square. The involution of B_O is free on its realization since it exchanges shores and fixes no dart-edge.

These descriptions are valid even if some boundary map identifies graph vertices or edges. Van Kampen yields the associated group presentation without requiring injectivity of the maps from the edge groups. Killing all exterior component groups gives a free product with one free generator per circuit of the graph of paired ports and one C₂ per fixed port in a connected output. This follows by collapsing a spanning tree of the component graph, with the fixed-port contribution given by the free double cover. In particular a connected exterior can have a finite completion only with a single transitive port when F is nonempty. Then there are at most |F| choices for b', since the image of one dart determines an intertwiner of transitive pairs.

There is a positive criterion in the other direction. If the paired-port graph is a tree with no fixed port and each K_C has trivial group, the filled stabilizer is trivial. With one fixed port it has order two. More generally root a tree without fixed ports at a piece of trivial group. If the map of the incoming B_O normally generates the group of every other K_C, then the whole group dies. The conjugates of the incoming image are killed after its parent group is killed, giving induction down the tree. Outgoing port groups may have arbitrary images.

## Explicit positive pieces and their sizes

The 384-dart pair read from the eight-tetrahedron input with signature ivLAPQcdefgehghhovaabaovb has two separated ⟨u,PM⟩-orbits of 48 darts each which can be taken as F. Their four ports have 24 darts each. The outside incidence computation and exact Tietze simplifications give the following data. Size counts plus-bank darts, including the plus records of port darts.

| Type | Ports | Size | Generators after tree contraction | Generators after Tietze simplification |
| --- | ---: | ---: | ---: | ---: |
| First end | 1 | 120 | 14 | 0 |
| Middle | 2 | 144 | 11 | 0 |
| Second end | 1 | 120 | 14 | 0 |

At the middle ports p has eight cycles of length three and v has six cycles of length four. The end ports have the opposite types. Their full port isomorphisms are verified by propagation of the generators. Exchanging the plus and minus banks on an open piece gives its dual port type, through the local identification i↦MPi between its two sets of marked darts. Thus t middle pieces in alternating bank orientations fit between two end pieces with appropriate orientations. They give a genuine positive coset action on 144t+240 darts for every t≥1. The [checker](verify_one_sided_face_cylinders.py) constructs both modular permutations of the assembled action and simplifies the resulting square group for t=1 through 6, independently of the tree gluing argument.

In general an open piece consists of the full modular components on each bank belonging to one K_C, with all its outside identifications. On the marked faces the two banks still have their local dictionary i↦MPi obtained via the identified exterior dart Pi on T. In assembly, matching a plus port to another by b' identifies i to the *original minus* dart MP(b'i) in the latter piece. This is the σ⁻¹ formula in piece coordinates, so it constructs legitimate diagrams directly from the pieces. The number of outside darts, and the number of marked darts when counted on the plus side, are intrinsic to a piece.

## Amortizing two end pieces

Fix s and q pairwise nonisomorphic oriented two-port open pieces of size s. Their two specified ports must fit together along a directed sequence, with a trivial-group starting end and a closing end normally generated by its incoming port. It suffices that every middle group be normally generated by its incoming port. One may alternate with the bank-reversed catalogue when the induced port types so require, provided its incoming maps satisfy the same hypothesis. The two end sizes can depend on s and on port type. If their sum is a and there are t middle pieces, the positive inventory J at degree D=st+a satisfies

    J_D ≥ q^t / (2 binom(D,t+1)).

Take a fixed compatible isomorphism at each attachment. In the output there is one ⟨u,PM⟩-orbit per seam: p,v act transitively on each of the two matched ports and PM exchanges them. Record one representative of each seam, an unordered subset of t+1 darts. From this subset recover F by orbit closure, cut the incidence graph, and reconstruct the original local pieces and their outside identifications. The local dictionary uses only the *outside* identification of Pi and its minus mate, so it is unchanged in the recovered pieces. The matched-port tree supplies the sequence up to reversing the path. Once a direction is fixed, each incoming port is identified and the catalogue index of each piece is recovered. There are at most 2 binom(D,t+1) readings of an unmarked coset action. The bound also holds with end choices varying by the parity of t, using their actual total size in D.

Consequently any sequence of such open catalogues with log(q)/s unbounded would prove the sphere lower bound. Indeed taking t sufficiently large at each fixed s makes the end charge negligible, and the loss per middle piece is at most log(e(s+o(1)))+o(1), using the binomial estimate. The positive examples above show that a connected-sphere output can have two or more actual attachment sites. They do not establish unbounded catalogue entropy.

## What group a port can kill

In left permutation notation set r=p⁻¹v. This is a fixed-point-free involution on each port. Indeed with u=x⁻¹y, h=PM and [y,h]=1, the whole permutation u⁻¹huh is the y-conjugate of xhx⁻¹h. In the freely acting tetrahedral group ⟨x,h⟩ the latter is the third nonidentity element of its Klein subgroup. On a port we have v=pr. Thus B_O is the radial graph of the oriented map with vertex rotation p and edge involution r: its two shores are the vertices and faces; each dart gives one vertex-face corner. The boundary of its quadrilateral associated to the pair i,ri has edges i,pi,ri,pri in cyclic order. Consecutive pairs alternately belong to the same p- and v-cycles. Attaching these cells gives the oriented map surface, also for loops and repeated incidences.

Every one of these quadrilaterals maps to an *existing* exterior square. Put tᵢ=Pi and kᵢ=X₊tᵢ. Since X₊=Pu⁻¹ has order three and F∩T is empty, F,T and the k-darts are pairwise disjoint. The three-cycle gives kᵢ=u t_(pi) and u(Pkᵢ)=tᵢ. In the minus chart X₋=Mu⁻¹ gives X₋(pbi)=tᵢ. Thus X₋(tᵢ)=X₋⁻¹(pbi)=u t_(bpbi)=k_(ri). Equally X₋(tᵢ)=MPkᵢ=hkᵢ. The square based at kᵢ therefore has consecutive face edges [t_(pi)], [tᵢ], [t_(pri)], [t_(ri)]. This square stays outside because its orbit meets neither F nor T. It supplies the image of the radial boundary up to cyclic reversal.

It follows that the image of the port in the exterior group factors through an oriented surface group of genus

    g(O) = 1 − (c(p|O)+c(v|O)−|O|/2)/2.

In particular a planar port has zero image, even if the exterior group itself is complicated. For a tree with all ports planar and none fixed, the filled group is the free product of the exterior groups. A two-port catalogue seeking to kill a nontrivial exterior via its incoming map must have positive incoming genus. The positive 24-dart ports above have genus zero.
