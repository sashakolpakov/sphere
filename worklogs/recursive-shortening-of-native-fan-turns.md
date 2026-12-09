# Sharing the repair of a repeated two-sector turn

Consider a supplied owner-filling archive in a certified sphere. Let h be the fixed tetrahedron count and Q the remaining sector count in r mixed row charts. The charts may be open intervals with retained caps or circles. Assume their two rims are simple on their respective banks, the two-red face maps preserve the row chart, and every physical blue edge being used has a fixed incident sector. Partition the actual one-red face pairs within the active rows into M compatible interval matches, counted once per pair as in the [interface certificate](persistence-of-shared-filling-interfaces.md). Write D≥1 for an upper bound on the multiplicity of a physical blue edge in any one original row and set A=h+r+M. There is a relative sphere reconstruction of size

    O(D² A (1+log(2+Q/A))).

In particular for the sparse owner policy, bounded D and A=O(n) make a factorial family of histories with Q=n^(1+o(1)) sufficient for superexponential sphere growth. A mean bound of that order also suffices by Markov selection. The route-length estimate is still required. With a quadratic Q bound alone this result gives O(n log n) and does not beat factorial log entropy.

For nonuniform row and interface lengths, [individual-lifetime accounting](inhomogeneous-shared-fan-shortening.md) strengthens the cost to `O(D²[h + Σ_rows log(2+L_i) + Σ_runs log(2+q_R)])`. It uses these same geometric moves and retires short good-interval certificates in the accounting, so it need not charge every interface for the longest row's lifetime.

## One round on the old rows

Keep only descendants of the initial r rows active. At the start of each round make remaining rows of length at most two permanently fixed, at most two cells per original row over all rounds. Each longer open row admits its internal turns; on a circle use every junction. A turn links the two consecutive blue edges in a length-two row interval I=(a,v,c). The condition on the row length makes this a proper interval, including at a circular wrap. Each red end of the active row still has a simple rim or subarc of its original rim.

Choose one of the two endpoint germs independently and uniformly on **each physical blue edge**. Even a labelled loop has two endpoint germs in the valid triangulation. Select a turn when both edge occurrences choose their common middle germ at v. The criterion uses no orientation for the row word. It is invariant under reversal and transported face maps. Two adjacent junctions cannot both be selected, since their common sector edge cannot choose both endpoint germs. A turn of two distinct physical edges is selected with probability 1/4, even when some underlying true vertex names coincide. Same-edge turns need no probability estimate.

Follow a selected turn across either bank exactly when both faces of its I match an entire turn of an active row, with the spokes and their order transported coherently. The mate is selected by the same two physical choices. A bank has at most one such mate. A simple row rim precludes a one-port fold. A circuit would follow the entire sector link of one blue edge without a fixed sector (use two laps if needed for reversed order). Hence the matching components are paths. In each component the paired charts are a parameter ball P*I, P a red path of s successive row occurrences, I the common two-edge interval. Distinct selected turns use disjoint tetrahedra, even within a repeated original row. Extra identifications of their boundary spokes, stations or true tips are restored only at the exterior.

Perform the [direct complementary join exchange](online-rectangle-shortcut-hubs.md#a-direct-edge-in-place-of-the-intermediate-blue-hub) on every selected component. In the parameter three-sphere (P union E)*(I union f), close both parameter paths by fresh edges E and f. Replace P*I by (P*f) union (E*I) union (E*f), preserving its entire marked boundary. Keep the s sectors of P*f on their respective old red rows; they now use the single new physical blue edge f=ac. Make the two E*I tetrahedra and the E*f tetrahedron permanently fixed. One stack therefore costs three fixed tetrahedra, independently of s, and deletes one active sector per participating turn. All exchanges can be made simultaneously since their tetrahedron interiors are disjoint and every external facet pairing is restored. The width-two subintervals may share boundary stations.

The old rows keep their two-red continuations and their surviving station sequence, with every selected middle station deleted. In particular simple radial directions on the old rims remain simple. On a stack's internal banks the newly adjacent old-row faces coincide along the full replacement edge. On its end banks the original exterior faces instead meet the new helper, which is allowed in the estimates below. Every new blue edge has its fixed E*f sector. Old blue edges have their previous fixed sectors. Active-row multiplicity never increases above D: each current blue edge admits an expansion back to a word of original physical blue edges, up to reversal. A new f joins two constituent words with the same endpoint germs throughout the stack. Each occurrence on a given old row represents a disjoint subword of that original row. Charging copies of f to any one original label in its expansion proves the bound; it also covers newly created blue loops.

## Tracking interfaces without counting old helpers again

For each of the M initial matched runs keep one pair of coherently matched subintervals of the current active banks, initially its full two sides. Count a bank sector outside their union as bad; count the two banks separately. There are at most O(M+r) maximal bad intervals, including entirely bad circular banks. At the outset B₀≤4h before retiring short rows. When a length-at-most-two row retires, delete matching certificates involving it; the still-active opposite banks lose at most four formerly good sector occurrences per retired row. Across all retirements this costs at most 4r.

A pair of matched subwords can keep **one central matched subword** after a round. Consider an interior station of that match. Its two sectors face the corresponding two mate sectors. When the turn is selected, the two occurrences are consecutive in the same stack at that bank, so their shortened single sectors are still matched, with consistent endpoint germs. When a sector and both neighbours lie inside the matched interval, the possible merges to either side agree on both banks. Retain all common resulting blocks entirely within its old interval except a bounded number of end blocks if a contraction crosses the old endpoint or one side has different end behaviour. This gives one consecutive matched interval, possibly empty, with at most a constant loss at each end. It remains a certificate for that same original run. In a circular row these are parameter arcs in the cyclic order; if a full circle had been split into runs use their marked endpoints. The construction never replaces one old run by many new certificates.

An output block arising partly from an old bad interval is charged to that interval. A contraction wholly inside a bad interval lowers its charge by one. Every new bad block containing no old bad sector is at one of the O(M) endpoints just discussed. Consequently, if B is the current bad bank-sector count and L is the number of selected internal turns of its bad intervals, counted by bank occurrence, the next bad count is at most B−L+O(M+r). This includes the optional short-row retirement.

For a bad interval of length l, at least l/D−1 internal junctions use **different** physical blue edges. Indeed every maximal run of identical labels has length at most D. The expectation of selected internal turns is at least (l/D−1)/4, by linearity; no independence between junctions on that row is used. A wholly bad circle can be opened at any one junction for this lower estimate. As there are only O(M+r) bad intervals, setting ρ=1−1/(4D) gives

    E[B_next | current state] ≤ ρB + O(M+r).

Therefore E B is O(D A) uniformly in the round number. At an end of any selected stack, its two sectors on the terminating bank cannot lie together in one of the certified matched intervals, since that would give a coherent selected continuation. Its terminal turn therefore touches a bad sector or an endpoint of one of those intervals. Each such occurrence accounts for at most a constant number of ends. The expected number of stacks and hence new permanently fixed helper cells per round is O(D A). This uses the *initial* number of interfaces M, rather than treating the budget of all previously deposited helpers as a new input boundary.

Lastly the same distinct-neighbour count in a whole active row bounds active sector count after a round by ρQ_current+O(r) in conditional expectation. After T rounds the expected active inventory is therefore at most ρ^T Q+O(Dr). Including the original exterior, short-row retirements and new helper cells gives O(h+Dr+TD A+ρ^T Q). Choose T=ceil(4D log(2+Q/A)). At least one sequence of the finite endpoint choices attains at most this expected size. All moves rebuild actual relative balls in the supplied sphere and retain the original exterior reference. Uniform D and M hypotheses concern the native execution before the reconstruction; no new routing policy or numerical curve fit enters this proof.

## Edge-simple rims and the residual forest

It suffices that the parameter end disks, or their open-row subarcs, have **edge-simple rims**. A rim may revisit a radial direction, as in the [guarded directory refund](native-owner-lookup-directories.md#sampling-after-a-vertex-pinch). Edge-simplicity means that its different sector occurrences have different physical one-red faces. This excludes a one-port fold during stack formation. At each relative replacement, first take distinct occurrences of all red and blue parameter vertices and restore every additional boundary identification only after the replacement. A new active rim face containing the interior blue edge f of its stack can pair with another active face only across an ordinary internal bank of that same stack, at the two occurrences that met on their constituent old faces. Two occurrences in the same old rim could not meet in this way. Faces outside the selected turns keep their old pairings with each other or meet a fixed helper. The active rims consequently remain edge-simple. The three helper tetrahedra for each stack, including E*f, never become active in any later round. This argument uses the supplied count of initial compatible intervals. The guarded directory interface also supplies the required linear initial count when its protected flank hypotheses hold.

Alternatively, apply the [red-cone forest replacement](persistence-of-shared-filling-interfaces.md#a-second-cut-on-residual-weighted-traffic) before the turn rounds. Its residual rows have total length at most 2J_w, with O(h+b+M) fixed cells, rows and compatible matches. Multiplicity is inherited from original words. The end at an old red vertex is an original subarc, while the fresh cone end is simple because the original row embeds in the parameter forest ball and no postponed boundary identification reaches the new cone point. Thus the relative mesh costs O(D²A[1+log(2+J_w/A)]), with A=h+b+M for the initial open pieces. After [coordinated heavy-run cuts](opening-long-interface-circuits.md), put A_t=h+M+D K_t, including any isolated row in K_t. All descendants of initially heavy runs belong together to a forest. Extend it to a spanning forest. Its rejected weight is at most the total weight of the initially light runs, since cutting partitions each original run with inherited additive weights. For integer threshold t this gives J_w≤M(t−1) even for the optimum weighted forest. The resulting size is O(D²A_t[1+log(2+Mt/A_t)]). Here M is the number of initial runs before any cuts. Estimating K_t or Q on an entropy-rich native family remains necessary.

## Closed stacks do not require a fixed sector per edge

For this turn recursion alone, the hypothesis that every active physical blue
edge has a fixed incident sector can be dropped. Retain the actual protected
exterior, the mixed row charts, edge-simple bank rims, the initial interface
certificates and multiplicity bound D. Select only turns on two **distinct**
physical blue edges. The same probability and distinct-neighbour counts used
above apply, since those estimates already count only such turns.

The matching components can now be paths or circuits. A circuit cannot reverse
its blue two-edge interval I=(a,v,c): reversal would exchange its two distinct
physical edge labels. The transported endpoint germs fix the interval
pointwise as a combinatorial chart. Its support is therefore the parameter
join C*I, where C is a red circle. This is a three-ball with boundary
C*{a,c}. Replace it by C*f, with f one edge from a to c. This is another
three-ball with exactly the same marked boundary and uses s rather than 2s
tetrahedra when C has s edges. No helper cells are needed.

Every facet containing the middle vertex v is already paired inside this
support. No deferred boundary facet contains it, so its corners cannot gain
an exterior identification when those maps are restored. It has its whole
spherical link inside the support and no exterior star to retain.
Any further equalities among boundary vertices or edges are postponed and
restored with the original boundary maps. A protected vertex incident to a
retained exterior sector cannot occur as this internal v. Different selected
supports have disjoint tetrahedron interiors, just as for the path exchange.

Keep the usual three helpers on path components. Circuit components have no
ends and add no bad bank sectors. Their shortened rows and bank matches retain
the same physical-word expansions, so multiplicity and the one-certificate
per original interface argument remain valid. Every subsequent round admits
both component types; the newly shortened edge of a circuit need not receive
a fixed sector. The same bound O(D² A[1+log(2+Q/A)]) follows. This removes a
potential artificial fixed-cell charge; it does not remove real opened
radial faces or justify changing a row's red/blue chart across such a face.
