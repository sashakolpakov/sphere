# Additive portal cost for permutation inflation trees

All Baxter permutations on h letters have a portal sphere certificate of weighted cost at most 6h−3, hence at most 8(12h−2) native tetrahedra. Their growth factor is eight per letter. A separate composition law works for arbitrary permutation inflations. It charges each internal node for a walk in its own prefix basis, with a single conversion factor of at most two, independent of its depth.

## Measure a closed walk of conjugators

Write Y for the product of the active letters Aᵢ in outer order π. The two physical face equations are equivalent to

```
Y = (Q₁⁻¹ A₁ Q₁) … (Qₕ⁻¹ Aₕ Qₕ).
```

Indeed take Qₕ₊₁=1, Bᵢ=QᵢQᵢ₊₁⁻¹ and Z=Y⁻¹Q₁⁻¹. The first face word ZB₁⋯BₕY telescopes; the second is exactly the displayed identity after removing Y⁻¹. Conversely the suffixes Qᵢ=Bᵢ⋯Bₕ recover this assignment. Measure the conjugator list by

```
V(Q) = |Q₁| + Σ_{i<h} |QᵢQᵢ₊₁⁻¹| + |Qₕ|.
```

This is a closed walk from the identity in the right-invariant word metric. Set X₀=1 and give the rank-h free group the basis X₁,…,Xₕ of outer prefix products. Equivalently, define A_{π(j)}=X_{j−1}⁻¹Xⱼ. The Aᵢ form a basis too, the weighted active length is exactly 4h−2 and |Y|=|Xₕ|=1. Thus Z and the neutral words add at most 1+V(Q). The [two-face theorem](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md) turns this into a green disk system, with weighted cost W(π)≤4h−1+V(Q), and a native sphere on at most 8(6h+1+W) tetrahedra for any certified upper bound W.

## Inflation at arbitrary depth

The leaves of an ordered rooted tree are the data in natural order. Each internal node v has m≥2 children, numbered in natural order, and a permutation τᵥ giving the order of their whole blocks in the output. Apply this rule recursively to get π. At v use formal active letters a₁,…,aₘ, with their own outer-prefix basis xⱼ=a_{τ(1)}⋯a_{τ(j)}. Supply any based words q₁,…,qₘ satisfying

```
a_{τ(1)} … a_{τ(m)} = (q₁⁻¹ a₁ q₁) … (qₘ⁻¹ aₘ qₘ).
```

Write Vᵥ for their closed walk length in that basis. Every τ admits such words. For instance take qᵢ as the inverse product, in outer order, of those letters strictly before i in that order whose natural labels exceed i. Move each successive natural letter left past that remaining prefix, using the identity uv=(uvu⁻¹)u.

Let the final outer leaf interval of v begin immediately after position lᵥ. Map aᵢ to the outer leaf product in child i. The image of the local prefix xⱼ is the product on a *single interval of the final leaf order*, from lᵥ+1 to the end rⱼ of local outer child j, hence X_{lᵥ}⁻¹X_{rⱼ}. This substitution has Lipschitz constant cᵥ=1 when lᵥ=0 and cᵥ=2 otherwise. It is applied directly in the final free group at every node.

Take a conjugator list on each child block obtained by recursion. Append the image of the local qᵢ **on the right** of each child-i conjugator. The resulting product on that child is its outer leaf product conjugated by this qᵢ. The local identity thus gives the parent identity and, at the root, the desired full face equations.

To bound the walk length, traverse the images of the local conjugators in child order, returning to the identity. At each such point insert the entire closed walk for that child, translated on the right by the local conjugator. This translation preserves all its distances. Shortcutting detours between visited leaves can only shorten the walk. Induction gives

```
W(π) ≤ 4h−1 + Σ_{v internal} cᵥ Vᵥ ≤ 4h−1 + 2 Σ_{v internal} Vᵥ.
```

In particular the old subtree costs are added unchanged when they are moved to their parent. No estimate requires writing long, shared ancestor suffixes afresh for individual leaves. A [stable binary shuffle](stable-shuffles-by-conjugating-low-portal-generators.md) allows the two child orders to interleave and prices the required high-prefix conjugations.

## Direct and skew sums

At a direct sum L,R take both q's trivial. At a skew sum the natural children are L,R and the outer children R,L. If Y_R is the actual outer product of the right child, append Y_R⁻¹ just to the L conjugators. This uses (Y_R Y_L Y_R⁻¹)Y_R=Y_R Y_L. Locally Y_R is precisely the first outer prefix x₁. Thus Vᵥ=2 at a skew sum and Vᵥ=0 at a direct sum. The bound is 4h−1+4s, at most 8h−5. The h=1 leaf has cost three. The general annular compiler retains the final order with polynomial ambiguity.

These orders have growth factor 3+2√2 per letter. To see this without counting binary parses, take the unique maximal splitting into direct factors when a direct split exists, or the corresponding maximal skew splitting. Direct and skew decomposability are mutually exclusive for a nonsingleton: a nonempty proper prefix of smallest ranks and one of largest ranks cannot be nested. All direct cuts are the prefix lengths whose entries are precisely the smallest ranks of that length; this determines the maximal direct splitting, and the reversed rule determines skew splittings. Consequently the canonical signs alternate and internal nodes may have any arity at least two. If B counts a leaf or a node of one specified sign, B=z+B²/(1−B) and the full series is 2B−z. Its first singularity is 3−2√2. This stock is exponential. The additive estimate also applies to unbounded simple skeletons, where finding a stock with a larger entropy-to-cost ratio remains open.

The [inflation verifier](verify_portal_inflation_words.py) assembles the actual based words and checks the active length, consecutive differences, product equation and physical disk compiler. It covers all 1,2,6,22,90,394 separable orders through h=6 and three nested examples using the simple skeletons 2413 and 3142. Their compiled costs were 21,69,141 at h=4,12,24. Run it with Regina available on the Python path.

## A sharper certificate for all Baxter orders

Write dᵢ for the outer position of i. In a Baxter permutation, when dᵢ<dᵢ₊₁, the entries strictly between these two positions consist of entries below i followed by entries above i+1. When dᵢ>dᵢ₊₁ the interval from i+1 to i has the opposite arrangement, high entries followed by low ones. These conditions for all i characterize Baxter permutations. The exact enumeration in the same source gives growth factor eight, by applying the elementary binomial bounds to its sum of products of three binomial coefficients and taking a central summand for the lower rate. [Bousquet-Mélou, §2 and Theorem 1](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_9/PDF/v9i2r19.pdf#page=7)

Use the explicit local assignment above on the entire order. Thus Pᵢ=Qᵢ⁻¹ is the product of the letters before i in outer order with labels greater than i. Let Tᵢ be the product, in outer order, of the letters strictly between positions dᵢ,dᵢ₊₁ with labels greater than i+1. If dᵢ<dᵢ₊₁, then Pᵢ₊₁=PᵢTᵢ and Bᵢ=Tᵢ. If dᵢ>dᵢ₊₁, then Pᵢ=Pᵢ₊₁ Aᵢ₊₁Tᵢ and Bᵢ=(Aᵢ₊₁Tᵢ)⁻¹. Also Bₕ=1 and Z=Xₕ⁻¹X_{d₁−1}.

For every permutation let rᵢ count the runs of consecutive outer positions selected for Bᵢ in those two formulas, including the initial i+1 in the descending case. Each run gives two prefix letters, except that a run starting at the very first position gives one. Between different runs their prefix letters cannot cancel, because an unselected position separates them. If d₁>1, the unique run starting at position one is in B_{j−1} for j=π(1); the extra letter in Z offsets its one-letter saving. If d₁=1, no run starts there and |Z|=1. The exact input cost for this assignment is therefore

```
L = 4h−1 + 2 Σ_{i<h} rᵢ .
```

For a Baxter ascent Tᵢ is the terminal high subinterval, possibly empty. For a Baxter descent Aᵢ₊₁Tᵢ is the initial subinterval starting at i+1. Thus rᵢ≤1 and L≤6h−3. A separable permutation is also Baxter: either forbidden ordering of intervening high and low entries would produce the four-letter subsequence 2413 or 3142. Both are indecomposable under direct and skew sums, and taking a subsequence of a separable permutation preserves separability. The verifier checks the exact run formula on every permutation through h=6 and compiles every Baxter certificate through h=7. The counts are 1,2,6,22,92,422,2074.
