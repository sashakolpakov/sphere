# A permutation recorded by unordered, independently based commutator packets

There is a factorial source that does not require a reference mobile loop, a chronological order on the packets, or common paths basing their meridians. These requirements can be removed by putting the entire mobile word in the commutator subgroup. The geometric cost of supplying the pair corridors remains open; this note does not assert a subentropy realization of them.

The leading-commutator and unordered-tree principles are already present, in degree three, in [the four-component Brunnian construction](sphere-dual-graphs-as-four-component-brunnian-splitting-patterns.md). This note specializes them to degree two and combines them with the arbitrary-stationary-tangle theorem. Its distinction from the earlier class-two source is the single unbased mobile loop in place of a reference/variable pair, not a new general way to make pair corridors cheap.

## One unbased loop records the complete permutation

Let L be 2g disjoint oriented proper arcs in a material ball B. Each has one distinguished top endpoint. A retained ordered top chart names their meridian homology classes

    e_1,...,e_g, f_1,...,f_g.

The stationary arcs may be knotted and their bottom matching is unrestricted. Put X=B minus open tube neighbourhoods of L and G=pi_1(X). The [arbitrary-stationary-tangle class-two theorem](class-two-permutation-readout-for-arbitrary-stationary-tangles.md) gives the natural isomorphism

    gamma_2(G)/gamma_3(G) = exterior_square(H_1(X;Z)).

For pi in S_g require one oriented closed mobile curve K, disjoint from L, to have zero homology and class-two coordinate

    [K]_2 = sum_i e_i wedge f_pi(i).                         (1)

This recovers pi exactly: the coefficient matrix in the e_i wedge f_j coordinates is its permutation matrix. The datum is independent of the basepoint path to K, because conjugation acts trivially on gamma_2/gamma_3. It is also unchanged by any coordinate change fixing the oriented meridian homology classes. No interior spanning disks for the stationary arcs are required.

One way to obtain (1) is

    w_pi = product_i [x_i,y_pi(i)].

Unlike the earlier reference-and-variable positive words, each individual packet here already lies in gamma_2. For arbitrary h_i,k_i in G,

    [h_i x_i h_i^-1, k_i y_pi(i) k_i^-1]
      = e_i wedge f_pi(i)       in gamma_2/gamma_3.

The two basings may vary independently from packet to packet. The packets may also be conjugated as whole words and multiplied in any order. All these operations leave (1) unchanged. Only the indicated pair of oriented meridian homology classes must be preserved at each packet.

## Actual local packets and a linear unordered band sum

Suppose an actual triangulated ball chart of size R supplies the stationary arcs and g pair corridors. The corridor for i joins a short segment of the e_i arc to a short segment of the f_pi(i) arc. Its interior avoids all stationary arcs. Require these corridors and the selected stationary segments to have pairwise disjoint regular-neighbourhood boxes, with the sum of their material chart sizes included in R. These are actual charts, not abstract choices of which two ports should meet.

Each box is a regular neighbourhood of an H-shaped tree: two short stationary segments joined by the corridor. It is a ball meeting the stationary tangle in two trivial proper arcs. In this box insert the standard third Borromean component, whose class in the complement of those two arcs is their meridian commutator. A fixed relative template suffices in the standard box; an additive product collar preserves the supplied box boundary chart. All packets together cost O(R+g). Their ambient basings may be unrelated, which is permitted by the preceding calculation.

These g local mobile circles can be combined into a single curve at the same order of cost. Choose one short interval on each circle. In the complement of the stationary arcs and the mobile circles, take a dual-mesh tree joining short private access stubs at these intervals. Such a tree uses at most O(R+g) dual edges; it need not preserve an order of the packets. A bounded derived refinement makes its neighbourhood and all access stubs material.

Inside the neighbourhood take a narrow ribbon disk F carried by this tree, meeting each chosen circle exactly in its selected boundary interval. A tree ribbon is a disk, and every tree edge contributes only its two boundary sides. Thus F and its whole boundary use O(R+g) cells, rather than one copy of a root-to-leaf path for each packet. Orient the local strips so the intervals have the required circle orientations. Remove those intervals from the g circles and replace them by the complementary intervals of boundary(F). The result is one embedded oriented circle K. It is the iterated oriented band sum of the original circles, so its group word is a product, in some order, of conjugates of their words. Its class-two coordinate is therefore (1).

No claim that the resulting K is unknotted is needed. The connecting ribbon disk, pair corridors and separate packet circles may all be forgotten after constructing K. Retain only B, L, the ordered top chart and K. The actual tetrahedra used for the discarded construction remain priced in R until a separate geometric replacement removes them.

## What a lower-bound construction still has to provide

Doubling the actual ball chart gives a marked S^3 of O(R+g) tetrahedra. The retained compartment and top order recover (1), hence all g! source permutations. A fixed palette suffices to mark the two arc families, their ordered top sites, the mobile circle and the compartment. There is no factorial naming cost or packet-history mark.

Consequently an actual family of these packet charts with

    log(number of distinct permutation matrices) >= c g log g,
    R = o(g log g)

would establish the requested superexponential sphere count. The new freedom is that the pair gadgets can be placed and joined without any chronological bank or common meridian basing. It does not make an arbitrary paired-port corridor chart cheap. In particular, independently choosing conjugations is safe here because every packet is itself a commutator; applying that freedom to the earlier positive-letter words would change their recorded invariant.

Words independently checked the class-two calculation, the product-of-conjugates effect of the band tree, and the O(R+g) tree mesh with bounded dual degree and paid endpoint collars. The orientation of K and of the top meridians is retained in the stated finite palette. The audit does not reduce the unpaid pair-corridor chart R.
