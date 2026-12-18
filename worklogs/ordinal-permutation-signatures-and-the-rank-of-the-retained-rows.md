# Reading an ordinal permutation and the rank cost of separated banks

A pole registration carries the same sheet label at all ordinals of a given pole in the [one-negative-letter reduction](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md). This permits a permutation readout with substantially more numerical information per call than for [independently labelled sites](pure-permutation-tests-for-the-sheet-lifts-of-a-matching.md).

On $b$ sites each with $d$ ordinals write the lifted matching as $X(i,a,z)=(Hi,a,zx_i)$, and give a prescribed transport the pure action $U(i,a,z)=(i,\sigma_i(a),z)$. Then
$$
                   X^{-1}UX(i,a,z)=(i,\sigma_{Hi}(a),z).
$$
The cancellation holds for independent, possibly noncommuting $x_i$. Across the $d$ ordinals, two passes read one of $d!$ signatures in $2d$ traversals. A representation using an inverse needs an actual inverse register or an equation ensuring the corresponding reversed lift. A positive occurrence at the numerically inverse site does not by itself give an inverse sheet label.

## A shared recurrence for the prescribed table

In a permutation presentation all $b=d!$ signatures can be generated with $O(bd)$ constrained transports, including their sheet equations. List the permutations as $\sigma_0=1,\ldots,\sigma_{b-1}$, each obtained by swapping the positions of two adjacent entries of its predecessor. Such a list follows inductively by inserting the largest symbol in every position of each preceding order, scanning the positions in opposite directions in successive orders. At a transition between orders the largest symbol stays at one end and the old adjacent swap still has adjacent positions. Use the inverses of the listed permutations so that $\sigma_{j+1}=t_j\sigma_j$ with $t_j$ an adjacent transposition.

On sites $(j,a)$ prescribe $L(j,a)=(j+1,a)$ and $P(j,a)=(j+1,t_j a)$ for each nonterminal layer. A register $K$ maps each layer to itself. Impose $KL=PK$ at every nonterminal site and specify the identity transport at layer zero. Induction gives the unique lifted solution $K(j,a,z)=(j,\sigma_j a,z)$: once a layer is pure and specified, so is its successor. There are $d$ initial equations and $(b-1)d$ propagation equations, of constant length. The numerical input consists of two straight transitions except for one adjacent swap at each interface. This count takes place in a signed permutation presentation. Planarity with accessible ports is a separate test. The reflected-insertion ordering is also used in the [earlier overlapping catalogue](a-linear-volume-overlapping-catalogue-of-permutation-surfaces.md#how-many-layers-are-needed). Here the register equations certify purity for arbitrary sheet labels.

For a switch network the exact algebraic criterion is simple. Let each switch $s$ have a distinct input reporter $i_s$; its $d$-port instruction is the pure permutation $\sigma_{H(i_s)}$ obtained above. Suppose its routed outputs define a bijection on the reporter banks and equal $H$ there. If the endpoint equations compare these pure routes with the lifted matching $X$ on every unknown pole, all $x_i$ vanish. For a feed-forward network with no repeated switch on a path, fixing every instruction except at $k$ switches leaves at most $d^{k^2}$ compatible instruction lists. Indeed each of their $k$ reporters can end at at most $d^k$ destinations by branching only at those $k$ switches, and its destination determines its instruction. This bounds instruction lists, not multiplicities from other numerical addresses giving an identical instruction. No large compatible class of endpoint permutations follows just from the count of unconstrained switch settings.

## The genus available after retaining native relations

Here is a necessary condition when a proposed readout exposes its ordered ordinal banks on separate boundary circles of a planar rotation. Take a connected planar signed rotation of the native system in a sphere with holes, with $k$ matched pole pairs. The holes here are *external interfaces*, disjoint from all named pole discs. Retain $t$ disjoint closed row circuits and any disjoint supplemental port paths that avoid them. All passages through a pole pair must follow corresponding ordinals in parallel. The port paths reach the external interfaces at distinct darts.

Form the orientable rotation obtained by removing the two pole discs of each pair and joining their boundary orders by an annular strip. Their prescribed orders run in opposite cyclic directions at the two poles. Thus matched ordinal passages are disjoint, and each strip adds one to the genus. The native row circuits are disjoint closed curves in this rotation. The signed traversal numbers of each retained row through the strips give precisely its exponent vector in the native letters: these numbers are its algebraic intersections with the central circles of the strips. Let $r$ be the rational rank of the retained exponent matrix.

Cap only the external interfaces temporarily and let $r'$ denote the rank of the row classes in this closed rotation. Then $r'\ge r$. Cutting the $t$ row circuits gives $c=t-r'+1$ components and total genus
$$
                            g=k-r'\le k-r .
$$
For the component count, the coefficient vectors of cut component boundaries span all dependencies among the row classes: a rational 2-chain bounding a row combination is constant on the faces of every component cut along those rows. The incidence graph of the cut components is connected, so the boundary span has rank $c-1$. The genus identity follows by Euler characteristic after capping the two new boundary copies of each cut. Removing the temporary external caps restores each interface in its original component. In a passing square presentation every subset of rows is independent in the exponent matrix. Withholding $h=k-t$ rows therefore leaves total genus exactly $h$.

In particular a planar local gadget with all its own generators pinned by full-rank internal rows cannot give a transparent crossing of alternating terminals on one external circle, even using extra internal matched pole jumps. The cut rotation has genus zero and the two proposed port arcs would intersect there.

## A bound for many separated permutation banks

Suppose each of $b$ batches has its own two external interface circles, each carrying $d$ ports in specified cyclic order. For batch $i$ the disjoint supplemental paths run between its circles with permutation $\sigma_i$ (no path used in two batches). After the row cuts, shrink the external circles to vertices. The $d$ paths of each batch give a two-vertex ribbon subgraph on the $d$ edges, and these subgraphs are vertex-disjoint between batches.

Put $\rho=(1\,\ldots\,d)$ and choose coordinates with positive order at the first vertex and negative at the second. Turning across an edge and around the other vertex, twice, gives the face permutation $\rho\sigma_i^{-1}\rho^{-1}\sigma_i$. Its number of cycles is $c_i$. The genus of this dipole is
$$
                      g_i=(d-c_i)/2.
$$
The genera of the vertex-disjoint ribbon subgraphs sum to at most the total genus of their host rotation: orientable subsurfaces with disjoint interiors carry independent symplectic pairs of homology classes, or equivalently one obtains the genus formula by joining complementary subsurfaces along boundary circles. Consequently
$$
                             \sum_i g_i\le k-r.
$$
This condition concerns actual disjoint paths between separately exposed batches. It does not presume that every internal switch interface of a native chart admits this separation.

With genus $g_i$ fixed, the face permutation has transposition length $2g_i$. A choice of $2g_i$ transpositions specifies it, and then a value of $\sigma_i$ on one point specifies $\sigma_i$: conjugating a full cycle leaves only its cyclic centralizer. There are therefore at most $d^{4g_i+1}$ possible signatures. With $h=k-r$ the ordered signature lists have size at most
$$
                  {h+b\choose b}\,d^{4h+b}.
$$
For the full alphabet of $b=d!$ distinct signatures the rank requirement is stronger:
$$
                  h\ \ge\ \frac{b}{4}\left(d-\frac{d}{d-1}\right)
                        \qquad(d\ge2).
$$
Indeed the conjugate of $\rho^{-1}$ by a uniform permutation is a uniform full cycle, so the mean fixed-point count of the displayed face permutation is $d/(d-1)$. Any permutation with $f$ fixed points has at most $(d+f)/2$ cycles. Thus a construction exposing the whole catalogue as disjoint paths on separate boundary banks must withhold order $bd$ independent row equations. Pure readouts implemented internally with banks sharing other circuits require a different rank analysis.

[Verifier for the shared adjacent-swap register and the exact ribbon genus identities](verify_ordinal_signature_register.py)
