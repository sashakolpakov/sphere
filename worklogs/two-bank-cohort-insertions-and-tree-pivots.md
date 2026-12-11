# Inserting a cohort at independent natural and outer slots

Two certified portal orders can be stably interleaved independently on **both** banks. The high cohort keeps its original active words and conjugators. The low cohort can have any certified internal permutation. A separate high-group pivot for each low basis letter gives an exact marginal price, minimized by cuts in a finite graph. There is an explicit double binomial gain when the high host is the identity, with the new cohort and both sets of slots intrinsically recoverable.

## The two prefix walks

Use the based equation Y=∏ᵢ Qᵢ⁻¹AᵢQᵢ in natural order, where Y is the outer active product. Write Oₛ for the outer prefix of length s and N_g for the natural prefix of g conjugated factors. Use Pₛ=Oₛ⁻¹ and the distance d(p,q)=|pq⁻¹|. For the ith natural letter put

```
Cᵢ⁻=QᵢNᵢ₋₁⁻¹,          Cᵢ⁺=QᵢNᵢ⁻¹=Aᵢ⁻¹Cᵢ⁻ .
```

The neutral costs are the distances from Y⁻¹ to C₁⁻, from Cᵢ⁺ to Cᵢ₊₁⁻, and from Cₕ⁺ back to Y⁻¹. This follows by cancelling the common right factor in each distance. Denote these ordered pairs, including the first and last, by (U_g,V_g), 0≤g≤h. Together with twice the active length this inventory is exactly the supplied certificate cost. [Two-face compiler](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md)

Take high and low certificates H,L on disjoint alphabets. The prescribed natural merge retains the natural order of each child and the outer merge retains each child's own outer order. Renumber the combined natural list at the end. Work in their free product. Choose any high word Tₓ for each low basis letter x. Extend φ(x)=Tₓ⁻¹xTₓ by the identity on the high factor. This is an automorphism, with inverse given by reversing all pivot conjugations. For a low letter i following g high entries naturally and s high entries in outer order, take

```
A′ᵢ = Pₛ φ(Aᵢᴸ) Pₛ⁻¹,        Q′ᵢ = Pₛ φ(Qᵢᴸ) N_g ,
```

where Pₛ,N_g come from H. For a high letter keep A,Q. Every mixed outer prefix is φ(O_low)O_high, and every mixed conjugated natural prefix is φ(N_low)N_high. In each case a high event multiplies just the last factor, whereas the conjugation on a low event moves its factor past the accumulated high prefix. The full products agree. The generated group contains the high child, since its A,Q survive. Removing high factors from low A′,Q′ gives φ of the low child and hence the whole free product. Normal generation follows by killing the high active words first and projecting to the low factor. Thus these words compile to a sphere for arbitrary placements. The equal-pivot, consecutive-natural-block case recovers the [one-bank stable shuffle](stable-shuffles-by-conjugating-low-portal-generators.md).

## Exact price and choice of pivots

For a reduced low word w with underlying basis names x₁,…,xᵣ, write E(w;p,q)=|pφ(w)q⁻¹|. For r>0 it equals

```
r + d(p,T_x₁) + Σ_{j<r} d(T_xⱼ,T_xⱼ₊₁) + d(T_xᵣ,q).
```

For r=0 it is d(p,q). This is free-product normal form: a zero intervening high word leaves adjacent low letters, which cannot cancel since w was reduced. The signs of the letters do not change their pivots.

The following table encodes each endpoint of the mixed natural walk as pφ(a). A high event has r preceding low natural entries; a low event has outer high slot s.

| Event | Before (p,a) | After (p,a) |
|---|---|---|
| High i | (high Cᵢ⁻, inverse low Nᵣ) | (high Cᵢ⁺, inverse low Nᵣ) |
| Low i | (high Pₛ, low Cᵢ⁻) | (high Pₛ, low Cᵢ⁺) |
| Initial or final point | ((Yᴴ)⁻¹,(Yᴸ)⁻¹) | same |

For each neutral gap from (p,a) to (q,b), charge E(ab⁻¹;p,q). Add twice the original high active lengths and twice E(Aᵢᴸ;Pₛ,Pₛ) per low active. The resulting sum is exactly the new word inventory, since the endpoint table follows from the prefix identities. Subtracting the high inventory gives the marginal cost. Physical pruning in the compiler may reduce it further.

This price is a constant plus lengths of edges of a finite graph. Use pinned vertices for the high words p,q and one free vertex for each Tₓ. Each occurrence of E contributes its constant |w| and the consecutive graph edges of the displayed route, retaining multiplicities. Project any assignment onto the finite subtree of the right-invariant Cayley tree spanned by the pinned vertices; distances can only decrease.

For each edge e of that subtree, let λₑ be the minimum graph cut separating pins on its two sides, with the recorded edge multiplicities. The exact minimum distance charge is Σₑλₑ. Each tree edge gives a lower bound by pulling back its sides. For simultaneous attainment root the tree. For each edge take the inclusion-minimal minimum cut side Sₑ containing all pins beyond it and excluding the other pins. For nested pin sets the corresponding cut sides are nested: intersect and unite the two sides, use cut submodularity and then minimality of the smaller side. For disjoint pin sets use their two differences and the inequality cut(A)+cut(B)≥cut(A∖B)+cut(B∖A); minimality makes the sides disjoint. Each free vertex now belongs precisely to a chain of successive rooted subtrees. Put its pivot at the end of this chain, using the root for an empty chain. All edge-induced cuts are the chosen minimizers.

Here the variables are conjugators of low generators and the pinned words belong to the high group. A separate [prefix-renewal construction](renewing-selected-portal-prefixes-by-cuts-of-the-word-turn-graph.md) changes the two ends of high generators in the low factor to preserve selected slots for the next batch.

## A price for actual blocks and a two-bank count

Insert k nonempty certified blocks at nondecreasing natural gaps g_b≥1 and nondecreasing outer slots, with the same order of blocks on both banks. Each block stays contiguous on each bank and may have a different, nonidentity internal permutation. Use independent free factors for the blocks, treating their direct sum as the low cohort. Keep their internal Q words without further conjugations in that direct sum. Write P_b for the old inverse outer prefix at block b, and choose this pivot for every basis letter of that block. All new active words then remain the literal child words. Let

```
J_b = 2 Σᵢ|Aᵢᵇ| + |Q₁ᵇ| + Σᵢ<ₘ |Qᵢᵇ(Qᵢ₊₁ᵇ)⁻¹| + |Qₘᵇ| + |Y_b|.
```

For a list of points define detour(U;points;V) as their successive walk length from U to V minus d(U,V), also allowing no points. The exact cost increase is

```
Σ_b J_b
 + detour(U₀;P_k,…,P₁;V₀)
 + Σ_{g≥1} detour(U_g; the P_b at gap g in natural order; V_g).
```

To check the formula, the interior neutrals of each block are its unchanged Q differences. At a natural gap one enters its first block through the point P_b and pays the first |Q₁ᵇ|. One exits the last block through its own P_b and pays |Qₘᵇ|. Consecutive blocks at the same gap have different low alphabets, so neither end word cancels across the intervening high transport. The initial neutral, in which there are no insertions, contains the inverse block totals in reverse block order, separated by the displayed high prefix differences. Each total is nontrivial when the block's active letters form a free basis. The same formula holds for general certified blocks: their h active abelianization vectors are an integral basis because h words normally generate a rank-h free group. Hence the sum of those vectors is nonzero. Subtract the original neutral distance at each gap to get the formula. In particular if the P_b visit each indicated geodesic monotonically, the transport surcharge is zero.

For the identity high host on h letters take its outer-prefix basis, with all Qᵢ=1. Then Pₛ=Xₛ⁻¹, with X₀=1. Every gap g≥1 has U_g=V_g=X_g⁻¹, and the baseline endpoints are Xₕ⁻¹ and 1. For k distinct natural gaps from 1,…,h and k arbitrary weak outer slots from 0,…,h, the gap detours total at most 4k and the baseline detour is at most 2k. Thus Σ_b J_b+6k bounds the marginal price, with no dependence on the separation of the chosen slots. Inserting the same fixed simple permutation σ=2413 in each block yields at least

```
binom(h,k) binom(h+k,k)
```

distinct orders at that budget. For k=o(h) the logarithmic gain is 2k log(h/k)+O(k). Both banks supply location choices. The original identity host still counts toward total sphere size.

## Erasing the cohort without bank labels

An interval is a set of consecutive natural ranks occupying consecutive outer positions. A σ-interval, normalized on its own four ranks, cannot overlap any interval without nesting. A proper intersection of size two or three would be a forbidden proper interval of σ. A one-point overlap between two unnested intervals would put the shared point at an extremity of the σ-block in both orders, which is impossible for 2413. In particular all copies of σ are disjoint.

After inserting whole σ-blocks, every visible σ-copy is planted or consists entirely of old letters. Deleting the planted blocks preserves any all-old visible interval in both orders. Thus if the old host has none, the visible copies are exactly the new ones. Erase them all; their positions on each bank recover both sets of slots and their partners. This proves the two-binomial count. More generally the same inverse works when each previously visible σ-copy is split by a new insertion strictly inside its range on at least one bank. Requiring this condition at each round allows the same fixed marker to be used at arbitrary depth. The proof accounts for overlaps with old registrations and imposes no size-dependent index labels. Future rounds must still pay their actual detours in the updated tree.

[Verifier for independent slots, exact prices and erasure](verify_two_bank_portal_cohorts.py)
