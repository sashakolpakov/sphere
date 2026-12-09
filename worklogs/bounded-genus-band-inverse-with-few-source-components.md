# A bounded-genus alternative to the planar clock inverse

The low-component planar inverse does not require genus zero literally. Let a fixed orientable source consist of k connected surfaces, with a fully specified cellular structure and named disjoint boundary ports, of total combinatorial size at most m. Supply a fixed partition into half-records when the application needs grouped bands. Count compatible port pairings and finitely many band types for which the resulting surfaces have total orientable genus at most g. Ignore source components with no relevant ports or structure.

There is an absolute constant C, also depending on the finite type palette, such that the number is at most

    exp(C m) k! (m+1)^(C g).

Here m includes any fixed source spine, subdivisions and port flags needed to specify the rotations. The source, its grouping and its rotations must actually be recovered from the final material or charged as advice. This theorem does not grant arbitrary source cuts or hidden age labels. Unlike the grouped seam theorem, it needs no local-group history. Its useful parameter is the genus of the complete band surface with its ACTUAL rotations, not just the minimum genus of its underlying abstract graph.

## A self-contained map count

First count a connected rooted orientable ribbon map with e edges on its capped surface of genus t. Choose a spanning tree of its dual. Delete the primal edges of that tree, merging its faces to one disk. The remaining embedded graph U is connected, has one face and the same genus. One may delete the dual-tree edges in a contraction order of the dual tree: each deleted edge separates two distinct current faces and cannot be a primal bridge. Thus no connectivity is assumed for free.

The deleted edges can be restored as disjoint chords in the unique disk face of U. Place their endpoints in the boundary-walk corner gaps, allowing multiple endpoints at each corner, and specify a noncrossing matching. Weak compositions of the endpoints and Catalan counting together cost exp(O(e)). Repeated vertices in the boundary walk cause no difficulty because its individual corners are distinct positions. The case where U is a single vertex has the same chord code. It is not necessary to transmit arbitrary endpoint vertex names.

If t=0, U is a plane tree and has exp(O(e)) possibilities. If t>0, prune its degree-one vertices, then suppress every maximal degree-two chain. Its resulting ribbon scheme has minimum degree three. Its cycle rank is 2t, so, writing v_0 and e_0 for its vertex and edge counts,

    e_0-v_0+1 = 2t,
    3 v_0 <= 2 e_0,
    v_0 <= 4t-2,     e_0 <= 6t-3.

The core cannot be just a cycle because 2t>=2. Encoding a scheme by permutations of its O(t) darts costs (e+1)^(O(t)), since t<=e. Subdividing its edges has at most exp(O(e)) choices: the lengths are a composition with total at most e. The pruned branches are plane forests attached in the cyclic corners of the subdivided scheme, also with exp(O(e)) choices. A root on a restored branch or subdivision can be specified with a further O(log(e+1)) bits. This proves

    number of connected rooted maps <= exp(O(e)) (e+1)^(O(t)).

An ordered list of such maps, of total size at most m and total genus at most g, has exp(O(m)) (m+1)^(O(g)) possibilities. Edge-size and genus compositions and the number of components cost exp(O(m)); no independent factorial of their edge labels is used. This supplies an upper code for unlabelled disconnected maps as well.

## Applying the map count to a fixed source

For disk sources, contract each disk to a vertex. The bands form precisely an orientable ribbon map on k vertices. A generic map in the preceding code has at most k! assignments of the k named source disks to its vertices. At each vertex choose the origin and direction of its prescribed cyclic port list. The product of these choices is exp(O(m)), because the sum of the degrees is O(m). This assigns every named port; the map edges now determine the entire pairing. Invalid cyclic lists or half-record pairings are rejected. Thus grouping can only reduce the count.

For connected source surfaces with several boundary contours, first use a specified ribbon spine, extended to the port flags, whose regular neighbourhood is the source. Its size is included in m. Contract a fixed spanning tree within each connected source spine. This leaves one vertex per source component, known source-loop edges, and the band ports, with a fixed cyclic order. These tree contractions preserve genus. In the generic map code mark which edges belong to the fixed source, at exponential cost. Once a source component is assigned to a vertex and its cyclic origin/direction is chosen, its fixed source darts and all named ports are assigned in that order. Their pre-existing pairings must match the marked source loops. No arbitrary labelling of those loops is allowed or needed. The remaining edges give the unknown bands. This proves the same bound for the stated fixed sources.

The genus is the sum over connected completed components, after capping their boundary circles. Isolated irrelevant components may be dropped. Orientations and any finite local types contribute only to the exponential factor.

## Clock budget

For the sparse clock scales B=2^h and n=Bh, an O(n)-size extracted source with k=O(B) and g=O(B) has only exp(O(n)) possible completions, since log n=Theta(h). This weakens the earlier target from a planar completion to a completion of genus O(B). More generally its inverse cost is

    O(n a(h)) + log(k!) + O(g log(n a(h)+1))

for material size O(n a(h)). With h^q exp(-O(n)) input records, q>=c n, a sufficient thin-margin condition is that this cost is o(n log h). Constants and a positive residual difference suffice as well when comparing the exact terms. At linear size and k=O(B), one may in particular allow g=o(B log h).

For the proposed historical/terminal AC-ring source, the rings and all port rotations must be the actual final ones. A sparse underlying incidence graph alone neither establishes these rotations nor bounds their genus. The new theorem is a conditional inverse tool, not a proof that this source has the required genus or that its paired records recover the input clocks.

The upper-bound agent independently checked the map and registration estimate. Deleting a dual spanning tree cannot disconnect the primal map; corners of the remaining one-face map give the ordered chord endpoints. Pruning and suppression leave a nonempty minimum-degree-three scheme for positive genus since its cycle rank is even and at least two. A named connected source spine, including ordered port flags, contributes a fixed cyclic dart list after contraction of its chosen tree. Therefore assigning the source component and its cyclic frame determines all its original loop and port names, even for several boundary contours. A finite mark for omitted ports, if present, and all disconnected size compositions fit the exponential factor. The estimate counts the supplied source and the actual output rotations as stated.

## A sharper factorial genus term

The bound above improves to

    exp(O(m)) k! (2g)!.

Here is a direct tree/cotree code, avoiding the larger general scheme. First consider a one-vertex ribbon map with j edges, equivalently a pairing of 2j ports in a specified cyclic order. If its genus is t, deleting a dual spanning tree leaves precisely 2t edges and one face. Choose their 4t endpoint positions in at most 2^(2j) ways and pair them in

    (4t-1)!! <= 2^(2t) (2t)!

ways, with the empty case counted as one. Discard core pairings that do not have one face. Every unused port has its known place in a corner gap of this core. Reading the sole face orders all those unused ports: the order of the corner gaps follows the core face walk, and their internal orders come from the original cyclic list. The erased edges are noncrossing chords in that face disk. There are at most 4^(j-2t) such matchings. Thus the number of the original named cyclic pairings is at most 16^j (2t)!. This prices the actual retained positions; no endpoint labels are supplied for free.

For a general connected map on v vertices and e edges, choose a primal spanning tree and contract it to one vertex. Encode the embedded tree as a rooted plane tree, at exponential cost. Its 2v-2 contour corners receive the 2(e-v+1) non-tree darts in their cyclic order. A weak composition specifies how many go at each corner, at exp(O(e)) cost. This recovers every original vertex rotation when the tree is expanded. The contracted map has the same genus, so the preceding one-vertex code applies. A root whose original edge was contracted needs only a further choice among O(e+1) positions. For v=1 use one corner and the empty tree. This proves exp(O(e)) (2t)! for connected rooted maps without assuming any bound on the number of vertices.

For disconnected maps, order their connected components, supply the exponential-size list of edge and vertex totals, and use the same code componentwise. With total genus at most g,

    product_C (2 genus(C))! <= (2g)!.

Genus profiles and the sum over smaller genus cost only exp(O(m)). The assignment of the k named source templates and all fixed source-loop/port rotations is exactly the earlier k! exp(O(m)) step. This establishes the sharper bound for the same fixed-source hypotheses, including several boundary contours. It does not change any geometric extraction requirement.

Consequently the sparse-clock fibre bound can use

    exp(O(n a(h))) k! (2g)!

and the output logarithm is at least q log h - O(n a(h)) - log(k!) - log((2g)!). At linear material size, k,g=O(B) remain affordable. The exact factorial terms also permit comparisons of their leading constants with the retained clock entropy, rather than losing an unspecified constant in g log m.

The upper-bound agent also checked the sharper genus factor. In the one-vertex chart the retained endpoint mask determines all positions in the cyclic datum, and a one-face core supplies the full face order, including repeated corners, for the erased chords. Expanding the primal plane tree from its corner counts recovers the rotations before contraction; rooting and the irrelevant empty-tree component require only the stated exponential overhead. Thus the fixed-source assignments indeed leave just k! (2g)! beyond the exponential factor.
