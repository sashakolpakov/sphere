# Prepared strands for composition and cabling

The [whole-strand cable construction](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) has a normal form in which subsequent compositions do not multiply the cost of the old exterior. This concerns actual registered ball tangles; the proper strands may be knotted.

Fix disk-port boundary charts with the ordered terminals on an end-disk diameter, a fixed lateral annulus, and bounded incidence at every terminal. Two fans on the sides of the diameter supply such end disks: their high-degree poles are not terminals. Let `t_a(p)` be the minimum number of tetrahedra of a port for `p` in these charts, including its marked strands.

Call a port **prepared** if every strand has at most `L` edges and every vertex on every strand, including its two boundary terminals, belongs to at most `L` tetrahedra. Here `L` is one fixed sufficiently large absolute constant. Let `t̂_a(p)` be the minimum prepared size, in the same outer charts. There are absolute constants `C,L` such that

\[
 t_a(p)\le\widehat t_a(p)\le C(t_a(p)+a),                     \tag{1}
\]
\[
 \widehat t_a(qp)\le\widehat t_a(p)+\widehat t_a(q)+Ca.       \tag{2}
\]

More generally, prescribe a positive cable width `k_i` on input strand `i`, and the same width at its target `p(i)`. Write `K=Σ_i k_i`. The order-preserving cable within each packet has a prepared port of size

\[
                   \widehat t_a(p)+CK.                     \tag{3}
\]

Consequently the permutation applying `p` identically to `k` consecutive rows of width `a` satisfies

\[
 \widehat t_{ak}(\operatorname{diag}_k p)
                    \le\widehat t_a(p)+Cak.                \tag{4}
\]

These are coefficient-one statements for the prepared size. Equation (1) is a one-time comparison with unrestricted ports, not a coefficient-one normalization of their raw tetrahedron count.

## Preparation and the terminal stars

Take disjoint regular tubes around the original proper strands. A tube is a parameter `D²×I` meeting the boundary of the ambient ball in its two aperture disks; its lateral annulus lies inside the ball. A fixed derived-neighbourhood construction gives total exterior and frontier complexity `O(t_a(p)+a)`. Frontier complexity, rather than merely the number of edges along the strand, is the quantity charged here.

Apply the cited relative annular transition to each tube. It retains the old exterior, replaces the interior by a one-layer bounded-lateral product, and puts any long old annulus in a surrounding collar. The two longitudinal seams and their endpoint frame vertices specify the actual product registration. No unrecorded permutation of the packet ends is allowed. Since only the same parameter tube is replaced relative its lateral boundary, arbitrary knotting is retained.

The core transverse disk has a bounded rim and one interior terminal site. For a cable it instead has `k_i` sites on an interior diameter segment, triangulated by two fans. Every site has bounded degree, even though the fan poles can have degree proportional to `k_i`. A fixed product triangulation carries the sites vertically. Thus each core strand is one edge with bounded full star, including its endpoints. The complicated lateral transition meets only the rim of this disk and stays away from the sites.

At the two ambient end disks use the ordered diameter rectangle, with a vertical edge at each site, to pass to the prescribed standard chart. Triangulate the two half-disk prism pieces by coning their boundary meshes. Each site and its vertical edge meets only boundedly many end and rectangle triangles. Cone vertices and other high-degree vertices are off the strands. If an aperture is inset, the short terminal connector uses a fixed additional product piece. Every proper strand therefore has boundedly many edges and bounded full stars, including its final terminals. The total cost proves (1), with the original chosen outer chart reinstated.

## Relative normalization after composition

Glue the output end disk of one prepared port to the input end disk of the next, preserving each numbered terminal and both sides of its diameter. Equivalently insert the fixed linear-size mating collar. The union is a ball. Each new strand is the concatenation of two prepared strands and boundedly many interface edges. Its length and every full vertex star remain bounded by an absolute constant.

There are consequently only `O(a)` tetrahedra incident to these strands. Take disjoint small tubes in this union of local stars and replace their interiors by the preceding bounded core products. This is a relative local construction, not a new subdivision of the whole port. Finite truncation templates in the affected tetrahedra suffice. Any face on the boundary of this affected region has no strand vertex; the tubes and local refinements can therefore avoid that face, leaving it whole. Overlaps of closed stars away from the strands cause no multiplicity problem: each affected tetrahedron has only its fixed finite set of corners, and simultaneous small tube neighbourhoods are disjoint. Endpoint pieces use the same bounded terminal chart.

Only `O(a)` cells are changed. Both large old exteriors remain literal, and the new core products restore the original universal constant `L`. This proves (2). It also explains why the terminal-vertex bound is essential: bounded degree of open strand edges alone would not bound the interface cost.

For cabling a prepared port, the entire tube frontier now has size `O(a)`. Replace the cores by the width-`k_i` disk products. Their total size is `O(K)`, and the lateral and end transitions cost `O(a+K)=O(K)`. They again satisfy the prepared bounds, proving (3). Source packets occur in input order; target packet `p(i)` has precisely the same ordered sites and the same product frame. Different widths at different strands are harmless. Zero-width strands can instead be omitted with the safe overhead `O(a+K)`; the sharper formulation (3) uses positive widths.

For (4), put the `k×a` rectangular transpose before the cable and its inverse after it. The fixed transpose has `O(ak)` cells, and can be prepared once at that same order of cost. It gathers the `k` copies of each site into one packet. Apply (3), then compose the three prepared modules using (2). The resulting transport returns to the original row order and applies `p` within each row.

Repeated uses of (2)–(4) therefore have additive costs. Only the primitive supplied ports require the one-time factor in (1); a global derived subdivision at every recursive level is neither used nor justified.

## Ordered row tables and independent hash variables

For completeness, let `f_j:[k]→[V_j]` be any fixed maps, for `1≤j≤d`, and let `g_{j,v}∈S_h` be supplied prepared ports. No spatial embedding of the incidence graph of these maps is needed. Stable sorting of the row packets by each `f_j`, repeated transport within each equal-value group, and inverse sorting give the corresponding row stage. Compose its `d` stages in the original row order. The size is

\[
 O_d\!\left(kh+k\sum_j\log(V_j+1)
              +\sum_{j,v}\widehat t_h(g_{j,v})\right).       \tag{5}
\]

Repeated values in a table may be paid for only once. Inverses have the same cost by reversing a prepared port. Thus arbitrary signs in the row products are permitted. If `log(V_j+1)=O(h)` and the total library cost is `O_d(kh)`, (5) is `O_d(kh)`, independently of the geometry of the hash incidence graph. The library condition must not be omitted. For example, the generic `O(h log(h+1))` permutation-port bound makes it sufficient that `Σ_j V_j=O_d(k/log(h+1))`.

There is also a precise independence criterion. Take all table variables independent uniform in `S_h`. In a chosen set of rows, suppose every nonempty remaining row set has a variable occurring in exactly one of those rows, and occurring exactly once in that row's word. Peel that row using its unique variable and continue. The selected output permutations are then independent uniform. Indeed, fix all unpeeled variables; multiplication on either side, and inversion if present, are bijections in the witness variable. Solve the prescribed output of the removed row uniquely and induct. This proves constant fibres as well as uniformity. Fixed interspersed multipliers do not change the proof.

For the graph case `p_e=g_v g_u^{-1}`, this is the forest criterion. On an arbitrary edge set `S`, the output is uniform on the flat assignments and has entropy `( |V(S)|−c(S) ) log(h!)`, with deficit `β(S)log(h!)`, where `β(S)=|S|−|V(S)|+c(S)`. Independent correction permutations on the `β(S)` edges outside a spanning forest restore full independent uniformity; their actual ports and the linear mating cost must be charged. High girth gives forest independence for sets with fewer edges than the girth, without any extra geometric hypothesis.

## Independent check

Words independently checked the prepared geometry, including the full stars at end terminals, the local relative normalization after composition, and the variable-width two-fan core. The audit specifically excludes repeated global derived subdivisions and does not assert coefficient one for the raw minimum `t_a`.
