# Two-face splicing stays inside four-edge-connected sphere tables

There is a second zero-overhead sphere splice that does not introduce two-edge cuts. It joins two native sphere tables by swapping two colour targets at one black chamber in each. If the inputs are 4-edge-connected, so is the output. With unused black attachment chambers, the separating black pairs provide an exact tree inverse and an unconditional recursive enrichment of this edge-irreducible stock.

The recursion below is deliberately a subfamily with disjoint separator pairs. Reusing a separator chamber can produce overlapping pairs, so its extra histories are not counted by this inverse. Finite-rate primitive stock still gives a finite-rate recursive family.

## The local operation is a sphere connected sum

Let G1,G2 be disjoint connected proper bipartite four-coloured sphere graphs, and let u,v be black chambers, one in each. Fix two colours c,d and exchange the two c targets and the two d targets:

    c(u) <-> c(v),       d(u) <-> d(v).

The c and d faces of one tetrahedron form an embedded disk. Their common edge is interior to the disk, their four boundary edge colour pairs are distinct, and their four vertices have different colours. Thus no global coloured identification makes this disk self-intersect. Slit each sphere along this two-triangle disk. The resulting ball has the two copies of that disk as its boundary banks. Crossing the corresponding banks between the two inputs gives their connected sum. The displayed target swaps are exactly those face pairings after the temporary product collars are suppressed. There are no new chambers, so sheet and tetrahedron counts are additive.

We use c,d among A,B,C below, leaving I fixed. There are three choices of the unordered pair. A choice involving I is equivalent to its complementary pair after exchanging the names of the two black hubs; retaining I removes that redundant description.

## Connectivity and 4-edge-connectivity

A 4-edge-connected 4-regular graph remains connected after deleting one vertex. Otherwise each resulting component would have at least four incident edges to the deleted vertex, exceeding its total degree. In particular G1-u and G2-v are connected. In the spliced graph H, each of u,v has two edges to each of these pieces. Hence H is connected and

    H - {u,v} = (G1-u) disjoint_union (G2-v)               (1)

has exactly two components.

H is also 4-edge-connected. Consider any nontrivial vertex shore S and compare its cut size with the cuts that the same vertex membership induces in the two old inputs. If u and v have the same membership, the total cut size is unchanged. If they have different membership, the swaps can reduce the total by at most four. When both old cuts are nontrivial they cost at least eight, leaving at least four. If one old input lies entirely on its hub's side, its two newly crossed edges contribute a gain of two, offsetting the possible loss of two in the other input. If both old inputs are whole opposite shores, the new cut has size four. These cases exhaust S.

More generally, every separating pair of black vertices in a 4-edge-connected native graph has the local attachment pattern of this operation. Removing the pair leaves at most two components, because each needs at least four of the eight incident edges. For a component Z, colour balance gives the same number of outgoing white incidences in every colour. Its four boundary edges therefore contain each colour once. Each of the two hubs must contribute exactly two of them: a 1/3 contribution would give a two-edge cut after adjoining one hub to Z, and a 0/4 contribution would give a cutvertex. Thus each component has complementary two-colour attachments at the two hubs. This identifies the two disk banks at any such pair, although it does not by itself give a nonoverlapping decomposition of all pairs.

For sphere inputs the inverse is geometric for every such pair. The four exposed facets of Z have the four different missing colours. At each colour-pair edge there are exactly two possible exposed facet occurrences; edge-link parity forces them to be the same physical edge. They therefore assemble as the boundary of one tetrahedron. The three facets at each vertex give its embedded triangular link, so this tetrahedral sphere is locally flat. By PL Schoenflies, Z is the ball on its side of that sphere. Cap it by one new black tetrahedron. Doing the same for the other component produces two native spheres and replaces the two deleted black chambers by two cap chambers, preserving the total size exactly. The unresolved issue for arbitrary repeated use is thus the canonical arrangement of overlapping separators, not the local sphere cap.

Each capped input also remains 4-edge-connected. Given a nontrivial cut in that input, use the shore avoiding its cap chamber. This is a subset of Z and has exactly the same boundary size in H, with both old hubs outside. Hence its boundary has size at least four. Induction therefore decomposes every 4-edge-connected native sphere into 4-edge-connected spheres without separating black pairs, at additive total size. This is an existence statement about the full decomposition; it does not count arbitrary choices of successive split pairs as different outputs.

## An unused-hub lemma with an exact separator inventory

Call a black chamber unused when it belongs to no separating pair of black vertices. Assume u,v are unused in their respective inputs. Then

    SplitBlack(H) = SplitBlack(G1) union SplitBlack(G2)
                    union {{u,v}}.                       (2)

Here the old chambers retain their identities. A complete case check proves (2):

* Deleting two black chambers in the same old input, neither its chosen hub, has exactly the old effect on connectivity. The other input and its hub replace the rerouted two-colour paths through one connected piece. They attach only inside the old component containing that hub and do not connect two formerly separate components.
* Deleting one nonhub black chamber from each input leaves G1-{u,x} and G2-{v,y} connected by the unused-hub assumption. Both surviving hubs have neighbours on both pieces. Their neighbours are white and were not deleted.
* Deleting one hub and one other black chamber leaves the analogous two connected remainders, joined by the surviving hub.
* Deleting the two hubs gives precisely (1).

Words independently checked this argument. In particular, a join at unused chambers creates just one new pair and leaves all other unused black chambers available.

## An adaptive companion when the hub was already in split pairs

At a fixed black chamber u, all separating pairs {u,x} induce the same 2+2 partition of the four colours incident to u. Delete u and root the block-cut tree of the connected remainder at its I-neighbour. Every such x is an articulation vertex, and its component away from that root contains exactly two of u's other three coloured port occurrences. These two-element subsets must be laminar, whereas two different two-element subsets of a three-element set cross. They are therefore equal. Coincident white neighbours only impose further equalities on the port subsets and cause no exception.

Thus a hub has at most one old separator partition. Choose a 2+2 partition different from the old partition at each of u and v, if defined. Among three partitions there is always at least one such choice. Choose its representative swapped pair not containing I.

For this adaptive join the exact inventory is

    SplitBlack(H) = {old split pairs avoiding u and v} union {{u,v}}.

Indeed an old pair involving u splits G1-{u,x} into two components with the old 2+2 port partition. Both halves of the newly chosen partition meet both components. The surviving hub v therefore reconnects them. The analogous statement holds at v. In the cross-input case, either old remainder can split into two components, but each surviving hub has a neighbour in each of those pieces, so the output remains connected. Pairs avoiding both hubs have the same effect as before. Hence the new pair is an isolated edge in the graph of separating black pairs.

This is a genuine extension of the local site choice to arbitrary centres of edge-irreducible inputs. It does not distinguish a newly created isolated pair from an old isolated pair elsewhere in the output. It also does not treat all bicoloured four-edge cuts: after later operations, the ends of an earlier seam need not be concentrated at a pair of chambers on either shore. A claim of four independently decoded edge slots per sheet needs a further inverse addressing those cuts.

## A uniquely decoded tree family

Take any stock of 4-edge-connected rooted native sphere graphs having no separating black pair. Let a_n count stock elements with n black chambers, rooted at a black chamber. Each rooted colour-preserving graph is rigid.

Construct a planted object as follows. Choose a stock atom, reserve its root chamber for possible attachment to a future parent, and at each of its other n-1 black chambers independently either attach nothing or attach one planted child. For an attachment choose one of the three pairs AB,AC,BC and use the child's reserved black root. The reserved root was not used within that child. Every chosen chamber is therefore unused at the time of the join.

All outputs are 4-edge-connected spheres. Equation (2) says their separating black pairs are exactly the join pairs, and these pairs are pairwise disjoint. There is no hidden separator marking.

To invert, find those intrinsic pairs. For each pair {u,v}, remove it and find its two components. The component containing u's I-neighbour identifies u's original side. Exactly two of A,B,C point to the other component; those are the crossed colours. Swap those two target pairs back. The domain transpositions for distinct separator pairs are disjoint, so these inverse swaps commute. After all are undone, the connected components are exactly the stock atoms, with one attachment edge in a tree for each former separator pair.

The supplied root lies in the top atom and was never a join endpoint. Root the attachment tree there. For every other atom its parent edge identifies its original root black chamber. Every child position is an actual black chamber of the now rooted atom, and the crossed colour pair is already known. This recovers the complete input with no construction-history multiplicity.

If F(x) counts these planted rooted tables by black sheets, the exact equation is

\[
            F(x)=\sum_{n\ge1}a_nx^n(1+3F(x))^{n-1}.       \tag{3}
\]

Using only BC replaces 3 by 1. An atom with q sheets and M rooted choices alone gives

\[
 [x^{qk}]F(x)
 =\frac{M^k3^{k-1}}{k}\binom{(q-1)k}{k-1}.
\]

Thus this is an unconditional positive count whenever a nontrivial stock is supplied. The boundary of the four-dimensional cross-polytope is one such atom: its native dual is Q4, it has eight black chambers, and deleting any two black chambers leaves it connected. Its root is therefore available and gives a concrete infinite family through (3). No competitiveness claim for this one-seed constant is needed.

## The remaining amplification question

This construction supplies new 4-edge-connected sphere tables from a verified stock without paying an edge-splice collar or auxiliary cells. Its rate can consequently be used to enrich an edge-atom catalogue. It does not automatically have an unbounded rate.

For example, if a_n<=C^n, then (3) is coefficientwise dominated by

\[
 \overline F=\frac{Cx}{1-Cx(1+3\overline F)}.
\]

The majorant has positive radius 1/[C(1+2sqrt(3))]. Hence an exponentially bounded primitive stock gives an exponentially bounded family here. A radius-gap argument needs further information about the actual stock or a new source of disjoint parameters; it cannot repeatedly declare these same composites to be independently labelled primitive inputs.

The unused-hub condition is substantive. Join three copies using the same two colours and reuse the first hub. The three hubs form a cycle of two-colour connections. Every pair among them separates, so three overlapping separators replace the matching in (2). The final cyclic order can be decoded in that example, but the simple tree inverse no longer applies. General repeated-hub assemblies need a further canonical split-pair decomposition, including such polygon pieces, before their histories can be counted.

## Native verification

[verify_double_colour_black_splices.py](verify_double_colour_black_splices.py) constructs the cross-polytope table, performs three joins using all three colour-pair choices, and builds the actual Regina triangulations with 16,32,48,64 tetrahedra. All are valid, orientable and recognized as S3. It checks 4-edge-connectivity, computes all separating black pairs, and recovers the exact original four disjoint atom tables by the intrinsic simultaneous inverse. The repeated-hub control returns exactly the three overlapping pairs predicted above. These are tests of the explicit face tables and inverse, supplementary to the all-size proofs.
