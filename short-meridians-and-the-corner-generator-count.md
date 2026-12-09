# Counting both ends of the range of unrestricted corner generators

Let `T` be a closed orientable triangulated mod-two homology sphere with `N` tetrahedra and any number of vertices. Set `g=N+1`. For a dual spanning tree and a primal forest the corner construction gives a group

    H = F_x * (C₂)^{*y}

before the cycle words of the simplified planar target graph are imposed. Write `ξ(T)` for the minimum of `x` over these choices on the same table. The count of tables, up to isomorphism, with `ξ(T)≤k` is at most `C^N(k+1)^k` by the [corner counting theorem](corner-potentials-and-alignment-count.md#counting-by-the-unrestricted-generators-alone). At the opposite end, the count of tables with `ξ(T)≥g−r` is at most

    C₁^N (r+1)^(1860r).

On one-vertex tables the exponent improves to `620r`. Thus both end ranges of width `O(N/log(N+1))` have exponential size. The bounds include generalized triangulations.

## Which native words vanish before the cycle relations

Fix the opening and forest. Orient each paired boundary face; its oriented sides give inverse elements of `H`. In this group a face generator equals the directed difference symbol of any of its three corners. The symbols for corners joining the same ordered pair of target vertices are equal, and a corner whose ends coincide has symbol one. These are the definitions of the signed equality presentation of `H`; they use no target cycle relations. The face variables generate `H` since every edge of the target comes from a corner of a boundary triangle.

For each primal edge choose one endpoint germ and follow it around the edge link. It returns to that same germ; a manifold triangulation does not identify an edge with itself in reverse. This applies also to a loop primal edge, whose two germs may belong to the same true vertex. Every passage through an opening-tree face stays in the same common component of the corner charts. Every cotree passage reads the oriented edge of the planar target `P` at that particular corner. Consequently the original signed meridian word in face variables also reads a *closed walk* in `P`, with precisely its raw cotree length. Deleting loop steps and identifying parallel edges gives its projection to the simple graph `U`. Whenever this projected walk freely contracts as a graph walk, its word is already one in `H`: oriented differences reverse on a backtrack, and a deleted loop contributes one.

In particular this holds for **every** original singleton or two-letter meridian. A closed walk of at most two steps in a simple graph consists entirely of backtracks. Therefore the free group on the `g` native face generators, modulo the actual short words alone, surjects onto `H`. Let `a₂` and `a₀` denote the ranks of their exponent columns over `F₂` and `Q`, respectively. Taking abelianizations in the stated fields gives

    x+y ≤ g−a₂,       x ≤ g−a₀.

These inequalities hold for every primal forest at the fixed opening. The same quotient and rank bounds apply to any larger selected family whose endpoint walks contract in `U`. A closed walk in `U` that runs round a genuine cycle can require a target cycle relation.

## The upper tail

There are `E=N+v` primal edges at `v` vertices. For any opening with `s` short meridians their binary exponent columns have rank at least `s/3`, or exactly `s` when `v=1`. Indeed the entire matrix has rank `g` and nullity `v−1`, and summing the positive raw lengths gives `3(v−1)=Σ_j(3−ℓ_j)≤2s`. Also `a₀≥a₂`, since an integer minor nonzero modulo two has nonzero determinant over the rationals. Thus `x≤g−a₂` follows from either field estimate. [Short-column rank argument](tree-exchanges-for-short-native-meridians.md#exact-group-eliminations)

If `ξ(T)≥g−r`, then `x≥g−r` at *every* opening and forest. The inequality above forces `s≤3r` at every opening; at one vertex it forces `s≤r`. The [all-openings count](few-short-meridians-over-all-openings.md) is `C^N(k+1)^(620k)` for at most `k` such meridians in every opening. Substitution gives the upper tail displayed above, absorbing the constant replacing `3r+1` by `r+1` into `C₁^N` for `0≤r≤g`. For larger `r` monotonicity suffices.

For example, a sphere family with at least `exp((ε+o(1))N log N)` members along a sequence of sizes, for fixed positive `ε`, would retain that growth exponent on the interval `δN<ξ(T)<g−δN` for any `0<δ<ε/1860`. This follows by subtracting the two tail bounds. For arbitrary superexponential growth, each fixed `A N/log(N+1)` can be discarded at either end at exponential cost. The estimates use binary homology for counting the upper tail. They give no estimate improving the [unrestricted original-size bound](three-entry-tree-pivots.md) in the interior of the interval.
