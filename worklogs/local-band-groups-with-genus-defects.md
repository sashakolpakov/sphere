# A seam code allowing positive genus and many initial components

Let the fixed, named orientable source patches and their known half-record partition have total size m, including all port flags and any needed source spines. Pairing a group determines all its bands at linear total local-type and witness-mark cost as in the [planar theorem](vertex-link-seam-code-for-handlebody-completions.md). Suppose the oriented completed band surface has total genus at most g. Among pairings admitting an order with at most j groups having no band with both ends already in one connected component, the count is at most

    exp(O(m)) j! (m+1)^{O(g)} .

The number of original components may exceed j. The exponent can equivalently be written O(m + log(j!) + g log(2+g)), because g log(1+m/g)=O(m). This does not remove the requirement of a local-group history when both the source component count and g are large.

Encode and install the exceptional groups by their unordered table exp(O(m))j!, with disjoint port intervals. All other groups remain local in their old relative order. Choose one witness port from each remaining half-record. Use the asynchronous queue, exposing precisely all witness pairs already internal to a single connected component, sewing those bands immediately and queuing their other bands. The earliest missing group in the original order gives the same exhaustion proof, independently of genus. We explain the cost of naming the ports.

At initialization of these patches, mark which witness pairs are internal. More precisely mark only the PORTS used by internal pairs, at O(m) cost, and encode the actual partial pairing separately on each individual source component. The [bounded-genus map code](bounded-genus-band-inverse-with-few-source-components.md) with one named component gives exp(O(m))(m+1)^{O(g)} for all of them together: the total genus after these initial bands is at most g, since subsequent orientable band additions cannot reduce total genus. If needed, encode per-component genus bounds in a composition. Subsequent ordinary seam costs will use two contour potentials with F(n) the Motzkin count and

    f(n)=log F(n)=n log 3−λ log(1+n)+O(1),     λ=3/2,
    Ψ=Σ f(n),                                  Φ=Σ log(1+n).

Here n counts the still-active ports on a boundary contour.

## A merge of positive genus

Suppose a nonwitness queue band merges two existing surface components U,V. Together with it, install all r true witness pairs that now have endpoints in one component for the first time. They cross U to V, although they might use several old contours. Form the parameter ribbon graph on the t OLD contours touched by these r+1 bands, treating each contour as its own disk vertex with the known cyclic order. Let x be the number of connected components of this graph and h its total orientable genus. The unaffected contours and old surface genera are spectators. Capping this parameter map shows that the t old contours have become 2x−2h−t+(r+1) new contours. The true surface component count has dropped by one and its Euler characteristic by r+1. Hence the increase of its total genus is

    d=t−x−1+h .

Each parameter component touches at least two old contours, one from each side. Therefore 2x≤t and x≤d+1, t≤2d+2, h≤d. When d=0 there are precisely two touched contours, one parameter component and genus zero. This is the original planar seam, irrespective of genus already residing elsewhere on U or V.

For a batch with d>0 name a spanning forest of this parameter map containing the input band. In each component, after contracting its chosen tree, retain also the complementary 2h_i edges of a dual spanning tree. Equivalently delete the edges of the dual tree in the original map while keeping the chosen primal tree. The retained submap, restored to its original vertices, has one boundary contour per parameter component, with the full parameter genus. There are t−x+2h≤2d+1 retained bands including the known input. Transmit the other retained true pairs by their original port indices; the cost for the indices, roles and counts is O(d log(m+1)). Every revealed true pair queues its own other bands as usual.

Install the retained bands first. Each remaining band has both ends on the same one-boundary parameter component. The remaining chords are noncrossing in that contour order: their actual full parameter genus equals the genus already present, so every further internal band must split a contour and cannot create a handle. The prepared contours consist of O(d+1) chunks in total, each a segment of an original touched contour separated at retained band intervals. Distinct chunks may be empty of active ports, but each has a well-defined old side U or V. Distinguish sides by original component membership. Every remaining true pair joins DIFFERENT chunks because it joins U to V.

On each prepared contour with n ports, code X as the set of its chords that join different chunks in a uniform noncrossing partial matching. For each actual X all its chords satisfy this condition. Once X is fixed, an additional chord inside one chunk cannot bridge across an endpoint of X in that chunk. It would cross the chord from that endpoint to a different chunk. The other chords are thus independent partial matches on the linear gaps within the chunks left by X. Consequently the sum-one probability is ∏F(gap)/F(n). Empty contours or contours consisting of a single chunk are included.

Write u for the number of ordinary chords after preparation. There are 2u+O(d+1) gaps total, with zero-length gaps included, and u+x final contours. An output contour having at least two segments on the original prepared boundary contains at least two gaps, one per segment. If it has only one segment and the prepared contour contained a chord, it is an ear cut off by one chord. Its endpoints came from DIFFERENT chunks, so the segment contains parts of at least two chunks, again giving at least two gaps. A prepared contour with zero chords can be an exception; there are at most x of these. Thus the sum over output contours of the excess over two in their gap counts is O(d+1). If a final contour contains gaps of lengths l_j and n'=Σl_j, every log(1+l_j) is at most log(1+n'). It follows that

    Σ_all gaps log(1+l_j) ≤ 2 Σ_touched output contours log(1+n') + O(d log(m+1)) .

## Telescoping with the same coefficients

The sum of the log Motzkin weights of the prepared contours differs above from that of the t original ones by O(d log(m+1)). There are O(d) contours and explicitly named bands, and preparation consumes O(d) active pairs. Apply the formula for f to the ordinary chord code. In replacing the sum of final f(n') by the gap weights one pays λ times the sum of gap logarithms minus the sum of final contour logarithms, plus O(u+d). The preceding inequality bounds this by λ times the final Φ on touched contours plus O(u+d log(m+1)). The touched original Φ is O(d log(m+1)) since t≤2d+2. Hence every positive-genus batch, with its retained indices, costs at most

    −ΔΨ + λ ΔΦ + O(r+1+d log(m+1)) .

For d=0 the [two-list proof](vertex-link-seam-code-for-handlebody-completions.md) gives this SAME leading coefficient λ, plus O(r+1+log(1+min(a,b))) where a,b are the two old active lengths. Indeed the gap correction f(a_i+b_i)−f(a_i)−f(b_i) is at most λ log(1+min(a_i,b_i))+O(1) by the precise asymptotic for f. The union-mass estimate bounds all such merger logarithms by O(m).

A nonwitness band joining two ends on the same component and same contour is an ordinary split and costs zero, with −ΔΨ+λΔΦ≥0. A nonwitness band joining two DIFFERENT contours of that same component consumes one genus unit. Its potential contribution has absolute value O(log(m+1)), since it combines two port lists without consuming active ports. No new witnesses are activated by this same-component step. Sum of all positive d and all such units is bounded by g. There are O(m) operations, total r=O(m), initial potentials O(m), and final ones vanish when all active ports have been processed. The stated bound follows. Intermediate bands are decoding bookkeeping on orientable surfaces, not a claim that incomplete groups form a triangulated 3-manifold.

## Independent audit

Root checked the Euler calculation using the actual boundary count of the parameter ribbon graph, including disconnected parameter maps. Every parameter component meets both original sides, which is the needed reason for 2x<=t and for the O(d) exceptional index budget. Removing a dual spanning tree after a primal tree leaves exactly one boundary contour per parameter component with its full genus; all remaining chords therefore split those contours. The multichunk probability sums to one because a chord contained in a single chunk cannot enclose an endpoint paired outside that chunk. Empty gaps must be retained in the gap count, as the proof does. An output ear spans two chunks, while uncut prepared contours account for only O(d) exceptions. These observations give the same coefficient 3/2 on the logarithmic contour potential as in the planar case, so the two kinds of batches telescope together. Same-component merges consume genus without activating new witnesses, and splitting one contour increases the logarithmic potential and decreases the Motzkin potential. The stated bound follows under the named-source, finite-group and orientable-surface hypotheses. This audit does not supply a low-cost extraction of those source data from an arbitrary sphere.
