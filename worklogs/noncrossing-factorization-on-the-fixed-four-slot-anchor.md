# Exact factorization on the fixed four-slot anchor

Use the [universal fixed prefixes](two-fixed-prefixes-for-the-unrestricted-sphere-count.md). In consecutive quartets (lᵢ,mᵢ,pᵢ,rᵢ), let R swap lᵢ,mᵢ and pᵢ,rᵢ. Let T have the long cycle P on H=(l₁,r₁,…,lₙ,rₙ) and all transpositions (mᵢ,pᵢ). Put T₀=P⁻¹T. Let Mₙ count all q with trivial positive group J=⟨X | W(q),W(Rq),W(Tq)⟩. This includes q mixing the two banks.

Form a graph on the n quartet indices with an edge between the quartets of x and qx for every slot x. Write Kₙ for the number of passing q for which this graph is connected. Then

    Mₙ = Σ over π in NC(n) of ∏ over C in π of K_|C|.

In particular the unrestricted sphere count has unbounded log count per tetrahedron exactly when log Kₙ/n is unbounded on the positive coefficients. Indeed Kₙ≤Mₙ and Mₙ≤Cat(n) max(1,max_{1≤j≤n} Kⱼ^{1/j})ⁿ, while the fixed-prefix reduction compares Mₙ with unmarked spheres at linear size.

## Reading quartet components in a successful action

Let g be the first return of T₀q to H. For a passing q the rotation test for (T,q) is planar on every orbit, since the native table is a sphere. The g-cycles are noncrossing in the reverse H order. Here is a permutation proof. Let d₀ be the number of (T₀,q) orbits meeting H and b=|H|. The long cycle merges these d₀ orbits. Every such orbit contains a g-cycle, so c(g)≥d₀. The cycle count changes between T₀q and Tq by c(Pg)−c(g), since their cycles away from H agree. The number of T-cycles decreases by b−1. If e₀≥0 is the sum of the genera of the (T₀,q) permutation maps, subtract the Euler sums to obtain

    c(Pg) = b+1+c(g)−2d₀+2e₀.

Transposition length gives c(g)+c(Pg)≤b+1. Hence c(g)=d₀, e₀=0 and equality holds.

Partition the quartet indices by joining the two H slots of each quartet and all H sites in each g-cycle. Call the result π. It is noncrossing since the g-cycles are noncrossing and the two H positions of each quartet are consecutive. Every g-step follows q and T₀, so π refines the quartet graph component partition.

Conversely name a free letter v_C for each part and send Xᵢ to v_C(i)⁻¹ v_C(qi), where C(i) is the part containing the quartet of i. The q and Rq words telescope because R acts within quartets. Tq-cycles missing H telescope as T₀q-cycles. On a Tq-cycle meeting H, each segment starting at i in H follows T₀q up to g(i), with one final P step changing the next starting point to P(g(i)). The segment word maps to v_C(i)⁻¹ v_C(g(i))=1. The assignment respects every relator. Since J=1, every image generator is trivial and q preserves the parts. Thus π is exactly the quartet component partition of q.

## Splitting and joining the long cycle

For any noncrossing partition π of the quartets, take the first return P_C of P to each part's H-slots. Their product Pπ is a prefix of P. Change Pπ to P by |π|−1 left transpositions each merging two cycles. Leave R, T₀ and the q's inside the parts fixed. At each merge the two affected (P_current T₀)q cycles came from disjoint part unions and are joined into one. The combined word is a product of the previous two words, each cyclically based at its cut. Hence the fully split presentation is a quotient of the fully joined one. Triviality of the joined group implies that of each split component.

In the other direction assume the two input component groups in a merge are trivial. The old anchor of each is connected and plane since the two fixed rotations are prefixes of its numerical order. In each passing input any one chosen word of W(T_current q) follows from W(q) and the other W(T_current q) words in its orbit, by the [two-row face identity](connected-counts-for-consecutive-blocks-on-a-mother-group-clock.md#multiplying-connected-contributions). All other old words are retained, so the combined presentation is trivial. Intermediate long cycles have the induced order of their union, giving the same fixed-anchor form on each merged component. Success persists to the final P.

The restrictions of q to its quartet components recover the inputs, with numeric names in their induced order. Conversely every choice of one connected input per part gives exactly that quartet partition. This proves the formula. Concatenating two interval inputs also gives Mₙ₊ₘ≥Mₙ Mₘ, so the normalized log of M has an extended limit.

The [direct check](verify_fixed_quartet_factorization.py) evaluates the first returns and the native sphere test on connected, noncrossing and crossing quartet registrations.

## A lower estimate from the first two connected coefficients

The four-slot and eight-slot tables give M₁=K₁=17 and M₂=3,510. Hence K₂=3,510−17²=3,221. Retaining just singleton parts and pairs in the formula proves a lower estimate for every n. If Bₙ is this subtotal with B₀=1, its generating function satisfies

    B(x)=1+17xB(x)+3,221 x²B(x)².

The singleton at position one leaves one interval. Pairing position one leaves two intervals. Solving the quadratic, the first positive singularity is at 1/(17+2√3,221); the other factor of the discriminant is positive there. Consequently lim Mₙ^{1/n}≥17+2√3,221. Equivalently one may count the terms at n by choosing 2j paired positions and one of Cat(j) noncrossing matchings on them, giving Σ_j binom(n,2j) Cat(j)17^{n−2j}3,221ʲ. These are named registrations on one fixed pair of permutations at every size, with S_{8n}≥Mₙ/(192n). Their finite growth-rate estimate concerns this specific family.
