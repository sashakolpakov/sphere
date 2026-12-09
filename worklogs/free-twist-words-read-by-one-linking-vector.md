# A free word read from the linking numbers of one knot with an unordered unlink

Fix even q≥4. Every word in a free group on q−1 specified generators gives a link in S³ consisting of one distinguished knot and a q-component unlink. The q signed linking numbers with that knot distinguish all reduced words when the unlink is oriented and indexed. Forgetting its indexing and orientations costs at most 2^(q+1) q! readings, independently of word length. No cut surface, projection, chronological order, or marked spanning disks are required in the final inverse.

## One homology class distinguishes the words

Attach q orientable bands to a disk. The 2q feet occur in circular order 1,…,q,1,…,q and equal slots belong to the same band. The boundary of the thickened rose has one component since following its boundary advances q+1 on 2q slots and gcd(2q,q+1)=1. The surface P has genus q/2. Orient the q simple core curves and join each pair of feet by its diameter inside the disk. In the interior the diameters meet at their common centre. Each two distinct curves meet transversely once. Their classes e_i form an integral basis for H₁(P) and all off-diagonal algebraic intersections have absolute value one.

Let U_i be the sixth power of the Dehn twist about e_i for 1≤i<q. It acts by the integral transvection adding ±6 times the intersection with e_i to the i-th coefficient alone. Put

    X_j = {x : |x_j| > 2 Σ_(h≠j) |x_h|}.

For x in X_j with i≠j write A=|x_j|, a=|x_i| and b=Σ_(h≠i,j)|x_h|. Any nonzero power of U_i produces |x'_i|≥6(A−b)−a. This exceeds 2(A+b) because A>2(a+b). The other coefficients are unchanged. Consequently each nonzero power sends X_j into X_i. Starting at the spectator e_q, a nonempty freely reduced product, grouped into nonzero powers of successive different generators, ends in a domain different from X_q. Hence it cannot fix e_q. Applying this to the quotient of two words shows

    W ↦ W e_q

is injective, already for the integral homology action. In particular the U_i freely generate. This supplies a homological alternative to the earlier [full point-push braid decoder](one-punctured-page-recovers-the-full-sphere-kernel-braid.md).

## A sphere realization whose inverse uses only a link

The three-manifold H=P×[0,1] is a genus-q handlebody. Give it the handle structure thickening the displayed rose. Place it as an unknotted handlebody in S³ and choose a finite compatible triangulation of its exterior and parametrized boundary, once for each q. On its boundary take the q oriented meridians μ_i bounding the co-core disks of its band handles. These disks are disjoint. For every oriented knot K in the interior of H, lk(μ_i,K) is the i-th coefficient of [K] in the rose basis, after fixing signs.

Inside the product insert a mapping cylinder of W followed by its reversed cylinder. The whole product, including its exterior boundary parametrizations, is unchanged up to homeomorphism. Put K on the middle page as the simple spectator curve. The inclusion into the initial coordinates reads [K]=W e_q, using the inverse word if the interval convention is reversed. The meridians remain on the original boundary. This constructs an actual sphere containing the stated link for every word. Only the link is needed thereafter. One bit can distinguish K from the union of the other circles; their components are intrinsic, and the latter form an unlink in the ambient S³ even though K may pierce their co-core disks.

At word length m the classical cost here is B(q)+O(m log(q+1)), with an absolute constant in the variable term. Triangulate the central disk by bounded-degree concentric rings of successively halved size and each band by a constant chart. At a specified time, the two feet of one band can be joined by a simple arc through O(log(q+1)) triangles. With the band core this is the indicated simple closed twist curve, up to isotopy. Realize a unit twist by page-framed unit surgery, repeating six times per letter at distinct levels. In each triangle prism cut at the levels used there, match those cuts on the incident sides, and cone each slab. Bounded spatial valence charges all side and corner refinements to the total number of visited triangles. The disjoint surgery tubes and their unit fillings have linear cost in the same total. A fixed middle-page chart preserves the spectator and the two end charts are supplied. The reversed cylinder doubles this cost. The setup B(q) absorbs any fixed compatible exterior and meridian charts. [Relative mesh for page twists](ribbon-expander-hopf-pages.md)

For the counting implication it suffices to realize the same unordered absolute linking vectors in *any* triangulated spheres of size at most B(q)+m A(q). The meridians need not remain an unlink for that implication, and the knot or its companions can be embedded differently. A finite marking of the link as an edge subcomplex costs exp(O(N)) at size N. There are (q−1)^m distinct positive words and at most 2^(q+1)q! words per unordered absolute vector. Letting m grow first for each q, any uniform A(q)=o(log q) would give an unbounded logarithmic count per tetrahedron. The checked construction attains O(log q) per letter. The remaining geometric problem concerns the linking vector alone.
