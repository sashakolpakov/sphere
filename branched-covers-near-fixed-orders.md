# Branched covers with few sheets violating fixed meridian orders

Fix a compact three-manifold with a link or proper tangle, let G be its exterior group, and choose meridians µ_i. Fix positive integers m_i and suppose Q=G/⟨⟨µ_i^{m_i}⟩⟩ has an infinite cyclic normal subgroup with finitely generated virtually free quotient. For an arbitrary connected degree-n branched cover, let M be its completed source and k=Σ_i|supp ρ(µ_i^{m_i})|. The actual local degrees are unrestricted. There is a constant C depending only on the fixed data such that

\[
 \#\{H:[G:H]=n,\ b_1(M;\mathbb Q)\le b,\ k\le K\}
 \le \exp(Cn)(n+1)^{b+CK}.
\]

In particular sphere and ball counts are exponential when K=O(n/log(n+1)). The homology cutoff is on the completed source, not its exterior cover; the earlier theorem cannot be applied directly using that cutoff. [Earlier cyclic-extension argument](homology-near-cyclic-extensions.md)

## A partial-presentation lemma

For a fixed presentation Q=⟨S | R⟩ and a transitive permutation tuple ρ(S) on n sheets, put δ=Σ_{r∈R}|supp ρ(r)|. Form Y_ρ from its Schreier graph by attaching an r-cell at each starting sheet where the r-path closes. The tuple need not be an action of Q. If Q is as above, the number of rooted tuples with δ≤K and b₁(Y_ρ;ℚ)≤b is at most exp(Cn)(n+1)^{b+CK}. Rooted means simultaneous conjugacy with one distinguished sheet.

Choose lifts x_i of generators of the virtually free quotient B and an infinite cyclic generator z. Then

\[
 Q=\langle z,x_1,\ldots,x_r\mid
 x_i z x_i^{-1}=z^{\epsilon_i},\quad r_j(x)=z^{a_j}\rangle,
 \qquad \epsilon_i\in\{1,-1\}.
\]

This is an exact presentation: its cyclic kernel over B maps injectively to the infinite cyclic subgroup of Q. Add these generators by fixed word definitions, retaining supplementary original generators and relations expressing their images. This changes defect by at most a fixed factor and partial-complex first Betti number by O(K). To check the latter, word-definition edges with all their cells preserve homotopy type. Every other relator in either presentation is a fixed product of conjugates of relators in the other. Except at O(K) starting sheets all factor paths close, so its cellular boundary lies in the old boundary span. At most O(K) independent boundaries remain. The expressions in both directions compare the two spans. All constants depend on fixed words only.

Let c count the cycles of ρ(z). Outside O(K) source and target cycles, each x_i maps a whole cycle bijectively to a whole equal-length cycle with the prescribed orientation. Complete these partial cycle bijections arbitrarily. Their base-relator defects occur on O(K) cycles: away from completed steps, a failure moves every sheet of the starting cycle. Linear permutation stability of B repairs them to an exact, possibly disconnected B-action β on the same c cycle vertices, changing O(K) entries. When K is comparable to c, the trivial action gives that bound directly. [Lazarovich–Levit, Theorem A and Remark 7.1](https://ems.press/content/serial-article-files/30267?nt=1#page=16)

## Cohomology on the original partial complex

Let W=ℚ^c with the genuine Q-action through β, and U=ℚ^n with the original generator permutations. U need only be a module of the free group on the generators. Let j:W→U make functions constant on each z-cycle and p:U→W average on each cycle, so pj=1. Both generator-intertwining errors have rank O(K), supported on exceptional source or target cycles; the z errors vanish. Supplementary generators mapping trivially in Q have O(K) moved entries. Fixed-word errors obey the same estimate by telescoping.

Use the generator coboundary matrices D⁰_W,D⁰_U, the full Q-relator evaluation D¹_W, and the evaluation D¹_Y on U restricted to closed relator paths. The latter is an actual cochain complex because D¹_YD⁰_U=0. On Z¹(Q;W), the map D¹_Yj has rank O(K): compare evaluation before and after j along each fixed relator. Restricting to its kernel loses O(K) dimensions and produces cocycles on Y_ρ. If an image is D⁰_Uu, applying p expresses its preimage as a W-coboundary plus an element of im(pD⁰_U−D⁰_Wp), whose rank is O(K). It follows that

\[
 h^1(Q;W)\le b_1(Y_\rho;\mathbb Q)+O(K).
\]

Inflation from B is injective. Shapiro on β's individual orbits consequently bounds the sum of the rational first Betti numbers of their B-stabilizers by b₁(Y_ρ;ℚ)+O(K). No finite cover of the original source is used.

The rest is the existing cyclic-extension reconstruction. Disconnected B-actions with stabilizer Betti sum h have exp(Cc)(c+1)^h records. Order orbit sizes and Betti allocations; no labelling factorial is added. Assign fibre-cycle lengths summing to n. Each nonexceptional generator map needs only a phase and its prescribed sign; all phases cost at most ∏l_v^r≤exp(rn). Whole exceptional cycles need targets and phases. Broken cycles split into O(K) consecutive runs, determined by source and target starts and lengths, at cost (n+1)^{O(K)}. Supplementary generators have O(K) moved entries. These records and one marked sheet recover the original tuple. This proves the partial-presentation lemma. [Virtually free homology count](finitely-presented-homology-growth.md) · [Detailed cycle reconstruction](homology-near-cyclic-extensions.md#reconstruction-and-counting)

## Actual meridian returns

Apply the lemma to a presentation of G with the added relations µ_i^{m_i}. Original G-relators hold everywhere, so its defect is precisely k. The corresponding exterior cover group is H. To obtain π₁(M), attach one disk along the actual return of each meridian cycle; remaining completion cells do not affect π₁.

On a cycle of length ℓ dividing m_i, the closing power µ_i^{m_i} traverses that return m_i/ℓ times. Over ℚ, these power cells have exactly the same boundary span as the primitive return cell. On a cycle whose length does not divide m_i, no such power path closes. Its primitive return contributes at most one further independent homology relation. There are at most k exceptional cycles. Therefore

\[
 b_1(Y_\rho;\mathbb Q)\le b_1(M;\mathbb Q)+k.
\]

This proves the theorem. For all m_i=2 the number of exceptional cycles is at most k/3, since their lengths are at least three. Each rooted exact G-action determines one actual subgroup, whether normal or not. No bound on the exceptional cycle lengths enters the constant.

## The two-string candidate

For meridians t=Y and R=XY⁻¹XYX⁻¹Y, the order-two quotient has infinite cyclic normal subgroup generated by U²=V³ and virtually free quotient C₂²*_{C₂}S₃. The theorem applies with k=|supp ρ(t²)|+|supp ρ(R²)|, with arbitrary actual widths. In the full-cycle-X family or the whole transitive family, ball covers with k=O(d/log(d+1)) have exponential count. Any superexponential construction in this parent must therefore have unbounded k log(d+1)/d along some contributing sequence. Actions with many sheets on longer cycles remain outside this conclusion. [Exact group and meridians](nontrivial-free-tangle-ball-covers.md)
