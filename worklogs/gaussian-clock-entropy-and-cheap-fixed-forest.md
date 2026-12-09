# Full offset entropy and a fixed forest with linear logarithmic cost

This is a combinatorial strengthening of the [clean/dirty packet program](clean-dirty-packet-clock-program.md). It does not supply its missing sphere initializer.

Put B=2^h and n=Bh. Start each original base register with 8h ordered data slots. Keep the same clean/dirty node rule and whole-arm prescribed moves. At a clean node choose an independent integer offset xi for EACH packet, with pivot floor((r+1)/2)+xi. There is no pair or quartet synchronization. Keep offsets zero in the last two depths. The queried-slot-depth inverse still replays this program; the clean-width-profile-only inverse is not used.

Let M be the number of variable offsets and Q the total number of queried slots, including the fixed terminal cuts. The clean packet-weight recurrence gives

    M = n/3 + O(B),     Q = M + O(B).

There are at least exp(M log h-O(n)) valid programs with every packet width between 5h and 10h, for sufficiently large h. Moreover one fixed original-base query-forest profile supports that many programs up to another exp(O(n)) loss and satisfies

    sum over queried nodes v of log(1+L_v) = O(n),

where L_v is the number of ORIGINAL data slots in that node's base interval before its query. In particular this is a cheap fixed geometric interval library together with superexponentially many clocks on it.

## Widths as a bounded family of linear forms

The whole-arm custody argument is unchanged: at any fixed prefix, each packet is the sum of two intact halves from distinct packets at its most recent clean ancestor. Dirty moves only re-pair these halves. Iterating over clean ancestors expresses a formal integer width as

    r_v = 8h + A_v xi + epsilon_v,

where -(h+1)<=epsilon_v<=0. The epsilon includes the accumulated integer pivot-centre roundings; no dirty move contributes a new rounding term. At j earlier clean generations, counting the nearest as zero, there are at most 2^(j+1) offset occurrences with absolute coefficient 2^(-j). Their spatial ancestors are disjoint, and offsets now belong to individual packets, so no variable repeats at that generation. Different generations use different variables. It follows that

    ||A_v||_2^2 <= sum_{j>=0} 2^(j+1)4^(-j) = 4,
    ||A_v||_1 <= 2 times the number of clean ancestors <= h+1.

These coefficient rows are determined by the packet program's source indices and branch choices, independently of the numerical offsets. Formal recursion is defined before discarding nonpositive widths. There are at most B(h+1)=O(n) packet rows.

## A continuous small-ball count, then rounding

Sample independent real Gaussians X_j of standard deviation h/16. Impose all the symmetric slab constraints

    |A_v X| <= h/2   for every packet row v,
    |X_j| <= h/8     for every variable j.

Each first marginal has variance at most h^2/64, so its probability is bounded below by an absolute positive constant. The same is true of each coordinate constraint. The centered Gaussian rectangle inequality applies to arbitrary correlations, including singular covariance by approximation. Thus the simultaneous event has probability at least exp(-C n). This is the classical symmetric-interval inequality of [Sidak, Theorem 1 and Corollary 1](https://www.math.toronto.edu/mccann/assignments/477/Sidak67.pdf#page=3); it is not an interval-pairing complexity estimate.

Round each coordinate of X to the nearest integer xi. Then

    |A_v(xi-X)| <= (h+1)/2,
    |xi_j| <= h/8+1/2.

Together with the actual pivot-centre rounding bound this puts every formal width in [5h,10h] for all sufficiently large h. Each actual free pivot is strictly inside its packet, since its offset is at most h/8+1/2 while the packet has at least 5h slots. Induction therefore realizes all the formal recursions as the actual word program, including its positive half-arms.

One unit rounding cube in R^M has Gaussian probability at most the maximum density,

    (16/(sqrt(2 pi) h))^M.

It follows that at least h^M exp(-C'n) different integer cubes meet the slab event. Each gives one valid offset code. This proves the count. We have used a continuous Gaussian inequality followed by a deterministic rounding estimate; no discrete Gaussian correlation inequality is assumed. Independent offsets are essential for the coefficient M; synchronizing quartets would give only one quarter as many variables.

## Pigeonhole the original query forests

For a fixed base with H=8h original ordered slots, queries recursively split their current intervals. Ignoring rounds that act on other bases or move an entire arm gives an ordered binary query tree, whose unqueried terminal intervals have specified lengths. The queried set is allowed to be a proper subset of the H slots.

If there are q queried nodes, their ordered tree has at most Catalan(q)<=4^q shapes. Their q+1 terminal gap lengths sum to H-q, and hence have binomial(H,q) possibilities. The inorder convention then determines every original query position. Thus the number of profiles is at most

    sum_{q=0}^H 4^q binomial(H,q) = 5^H.

Across all B bases there are at most 5^(8n)=exp(O(n)) profiles. One profile F therefore supports exp(M log h-O(n)) valid programs. Q is fixed by the deterministic clean-node pattern and equals the total number of query nodes in every such profile.

## Entropy forces a linear query-tree potential

For a query node v let q_v be the number of queried nodes in its rooted subtree. A rooted forest with q vertices has q!/product_v q_v linear extensions of its ancestor order; this follows directly by shuffling its child subtrees and inducting.

Each valid program on F assigns a depth in {0,...,h-1} to every query node, strictly increasing along ancestors. These depth assignments determine the programs by the queried-slot inverse. For a base with q nodes, even allowing weakly increasing assignments, their number is at most

    [q!/product_v q_v] binomial(h+q-1,q)
       <= (h+q)^q / product_v q_v
       <= (9h)^q / product_v q_v.

Indeed, refine equal-depth classes by a fixed tie convention to obtain a linear extension, then record the nondecreasing depth sequence. Multiplying over bases and comparing with the fixed profile's lower count gives

    sum_v log q_v
       <= (Q-M) log h + Q log 9 + O(n)
       = O(n),

since Q-M=O(B) and B log h=O(n). This is not an assumed balance property of the fixed forest: it is forced by its nearly maximal clock entropy.

## From queried-subtree size to actual interval size

The unqueried terminal data must also be included in a geometric interval budget. Complete the fixed query tree on one base to any full binary search tree T on all H original slots, by filling its terminal intervals. The q query nodes form an ancestor-closed subset. For them their full subtree sizes are exactly the original interval lengths L_v.

Count linear extensions of T. Among them are all extensions which put the q query nodes first, in any allowed order, then interleave the remaining rooted subtrees. The tree extension formula gives

    H!/[product_query L_v product_unqueried L_v]
       >= [q!/product_query q_v]
          [(H-q)!/product_unqueried L_v].

Cancelling yields the useful exact inequality

    product_query L_v <= binomial(H,q) product_query q_v.

Consequently sum_query log L_v <= H log 2 + sum_query log q_v. Summing over bases and adding at most Q log 2 proves sum_query log(1+L_v)=O(n).

The selected family thus has a SINGLE fixed interval library with linear logarithmic inventory and exp((1/3+o(1))n log h) distinct clocks. A bounded-overhead material implementation of that library and the necessary base/clock associations would retain the requested superexponential margin. This theorem does not assert that such an outside reference register or blank-guard gate has already been constructed.

## Independent reviews

Both other counting agents independently checked the Gaussian and integer-rounding argument, including the distinct spatial ancestors and the symmetric Gaussian rectangle inequality. They also checked the partial-query profile count and the exact full-tree cancellation. One review explicitly verified that an intact original-base interval travels as a block through every intervening dirty move, so these are genuine laminar query intervals despite later packet re-pairings. The tie convention in the depth-assignment argument can be a fixed topological order; the actual assignments are strictly increasing on ancestors in any case.

The material reading can be weakened to the [original base and temporal prefix of each queried slot](unordered-base-and-prefix-clock-readout.md). Full original slot order need not be retained as a separate geometric path: the temporal addresses recover the relative query order, and the chosen fixed profile supplies the absolute original positions. This still requires actual base associations and actual temporal incidences.

The equality Q=M+O(B) gives the stronger [sparse one-use clock reduction](sparse-antichain-clocks-for-the-gaussian-program.md): any fixed linear-size mask of query slots retains h^q exp(-O(n)) choices after every complementary clock is fixed. The logarithmic forest budget supplies such a mask of query leaves in disjoint bounded intervals, optionally with bounded parent/leaf associations. This reduces the required variable record without constructing its geometric carrier.
