# Interval identifications and the cost of resolving them

This continues the user's proposed singularity-resolution viewpoint alongside the native lower-bound construction. The [interface integral](persistence-of-shared-filling-interfaces.md) is a geometric cost certificate proved directly from the actual facet maps. A continuous counterpart must likewise be derived from explicit operations and a stated cost; no external interval-pairing algorithm supplies that counterpart here.

## The actual partial maps

Give each open mixed row piece its own integer interval of sector positions. An actual compatible bank run determines an order-preserving or order-reversing affine bijection between two subintervals. Remember the bank ports and the full triangular face maps as well as this bijection. Following the other bank at each step traces consecutive sectors around one physical blue edge. Fixed incident sectors terminate these trajectories. A bound of D occurrences of that edge in any row bounds visits of a trajectory to any one original row, rather than its total number of rows.

The weighted run graph forgets the interval positions but retains one vertex per row piece and one edge per run. Its cycle integral J is the total weight outside a maximum-weight forest. Gluing only the forest runs forms parameter balls; reconing and restoring all other facet maps costs at most h+2b+z+2J. The second reconstruction in the linked proof, under its stated simple-rim and multiplicity hypotheses, gives

    N = O(A k + J_w/k),    A = h+b+M,

where M is the run count. Thus an estimate on residual cycle weight can replace an estimate on all historical fan traffic. The gluing maps remain essential: an abstract graph filtration alone does not certify the sphere.

## An exact local descent calculation

Fix a maximum-weight spanning forest F and an unselected run R whose endpoints lie in one forest component. Split one row v at a sector junction. Require R and the two incidences of its fundamental cycle at v to be uncut, with those incidences assigned to opposite daughters. At an endpoint of a non-loop R, this means its R port and its one forest-cycle port. For a loop it means the two disjoint R ports. These conditions can be checked on the actual ordered bank intervals.

For any other forest run that straddles the junction, retain its heavier daughter. All unaffected forest runs remain. At most two run ports straddle a single junction, one per bank. Let L be the sum of the discarded lighter daughter weights. The retained graph F_0 is a forest: projecting a cycle would give a cycle in F, since at most one daughter of each old forest edge was retained. The old unique forest path between R's endpoints is broken at v, so adding R to F_0 is still a forest. Total run weight is unchanged by subdividing runs. Consequently

    J_after <= J_before + L - weight(R).

The split costs two more initial boundary-cap triangles. It is therefore a useful resolution whenever the recovered cycle weight exceeds the two possible tails. This calculation is distribution-free and also works for fixed positive sector weights. It does not assert that a profitable junction always exists.

There are two bookkeeping requirements in extending this calculation. A cut splits both banks of its row, including a run unrelated to the cycle being repaired. Moreover, later cuts can turn a formerly acyclic run graph into a cyclic one: splitting the middle vertex of B--A--C while both runs straddle the cut gives the four-edge graph on B,C,A_left,A_right. An argument that repairs several graph forests separately must control this interaction.

## The continuous claim requires an independent proof

The earlier version described a published logarithmic-width construction as a concrete continuous counterpart. That endorsement is withdrawn. The user challenged the reliability of the cited argument, and no such external algorithm or potential is used to justify the native estimates in this note. This correction does not assert a particular error in that paper without an identified and checked counterexample.

Our proved operations are the parameter-ball forest reconstruction, the local cycle-opening calculation, and the recursive turn replacement, with their displayed assumptions. A continuous model must specify its interval measure, its boundary data, what a resolution changes, and how its cost transfers to tetrahedra. In particular, the active inventory shortened in the turn proof is the **number of current sectors**. Merging two sectors into one does not halve their original Lebesgue width if that width is transported additively. Treating these two quantities as interchangeable would be a gap.

The replacement is now derived independently in [measured interface resolution](independent-measured-interface-resolution.md) and [return bands and seam erasure](measured-return-bands-and-interface-erasure.md). Real-width forest gluings have boundary cost 2ab+z+2 integral beta_1(H_t) dt. The halfway-height bands have an exact exit-transport flux formula, proved from their isometries in both travel directions. Neither statement converts arbitrary real widths into tetrahedron counts. The finite turn argument separately proves a sharper mesh bound using the sum of logarithms of the initial row and run sector counts. Root and crossings checked both derivations. A seam split with unchanged transport can increase the logarithmic potential without bound, so a general descent claim still requires a priced resolution operation.

## Resolving components with several cycles

The [coordinated circuit-opening proof](opening-long-interface-circuits.md) now bounds the number of required cuts by the actual cycle rank. At a threshold t, let C range over the components of the heavy-run graph, let b_C count its row pieces, and let g_C be its cycle rank. Put K_t=Σ_C b_C(g_C+1). With multiplicity bounded by D, the relative construction has size

    O((h+M+D K_t) sqrt(1+t)).

Root independently checked the proof. Suppress degree-two chains in the graph's core and keep their exact partial interval maps. There are O(g_C) endpoints to propagate at the remaining branching rows. A transported interior junction retains its two adjacent physical blue labels, so one starting mark has only O(D) possible positions in each original row. The synchronized subdivision leaves at most one whole-interval match per bank. A surviving circuit would close a physical blue-edge link without its fixed sector. The chain portions that cannot be traversed from end to end are trees and receive cuts only outwards. This also explains why treating different cycle generators independently would overcount propagation.

The sufficient asymptotic statement is now quite specific: for bounded D, linear h+M, and factorially many readable native matchings, it would suffice to find thresholds t_n with (n+K_{t_n}) sqrt(1+t_n)=o(n log n). The pseudoforest case has K_t≤2b and permits t=o(log² n). These are geometric reductions of the lower-bound problem. An estimate of K_t on the required family is still outstanding.

## The counting target is unchanged

For factorially many recoverable matchings, A=O(n) and J_w=o(n log^2 n) would give N=o(n log n), after optimizing k. The existing fixed-palette readout then loses only an exponential factor in N. One can instead let A grow, provided A=o(n log n) and A J_w=o(n^2 log^2 n). No such aggregate estimate for the native factorial family is proved here. The outstanding step concerns compatible resolutions of its interval system, not counting arbitrary height labels on one fixed sphere.

## Composing the forest reduction with recursive turn repair

The [recursive turn theorem](recursive-shortening-of-native-fan-turns.md) improves these sufficient estimates. Assume a uniform per-row physical blue-edge multiplicity D and the other hypotheses of the residual-interval construction in the [interface note](persistence-of-shared-filling-interfaces.md#a-second-cut-on-residual-weighted-traffic). Put A=h+b+M. Choose a maximum forest for ordinary run lengths. Recone its parameter balls, retain the cap and exterior cones, and keep the end cells of every exposed run as prescribed there. The remaining mixed intervals have total sector count at most 2J. Their fixed inventory, row count and compatible interface count are all O(A): the last assertion is the finite first-return argument for the cone-tip bank in that construction. Each interval is a subword of one original bank, so its label multiplicity remains at most D. Original fixed sectors remain incident to those physical blue edges. Thus recursive turn repair applies to this residual archive and gives

    N = O(D² A [1 + log(2 + J/A)]).

One may use the weighted forest instead and replace J by J_w. This is a composition of two relative replacements on the supplied sphere, not an assumption that the forest cone cells themselves have a cheap arbitrary decomposition.

The same composition strengthens coordinated circuit opening. At a length threshold t, apply the opening theorem to **all descendants of the original heavy runs**, not merely those descendants still longer than t after subdivision. They form a forest. If c cuts were made, the new row and run counts are O(b+M+c). Extend that heavy forest to a spanning forest of the full subdivided graph. Every unselected run is now a piece of an originally light run, so its total length is at most Mt. The maximum forest leaves no more weight. With

    A_t = h + b + M + D K_t,

the opening theorem bounds c=O(D K_t), and the reconstruction therefore satisfies

    N = O(D² A_t [1 + log(2 + Mt/A_t)]).

In particular, for bounded D, linear h+b+M, and K_t=O(n), any threshold t=n^(o(1)) would suffice on a factorial family. This is weaker than the earlier required threshold t=o(log² n). Neither such a threshold estimate nor the alternative Q=n^(1+o(1)) routing estimate has been established for that family.

For precision, let L_n be any uniform bound supplied by one of these constructions for exp(c n log n-O(n)) readable inputs. If L_n=o(n log n), forgetting the fixed finite palette and a bounded number of distinguished occurrences loses exp(O(L_n)) times a polynomial factor. Pigeonholing the at most L_n output sizes gives at least exp(c n log n-O(n)-O(L_n)-O(log L_n)) different uncoloured spheres at one of those sizes. Their logarithmic count divided by size tends to infinity. This rules out an exponential counting bound and supplies a superexponential subsequence. A statement at every prescribed tetrahedron count additionally requires the usual controlled padding or a suitably dense size schedule; that stronger quantifier is not silently inferred from pigeonholing.
