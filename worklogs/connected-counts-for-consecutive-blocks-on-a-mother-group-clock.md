# Connected counts for consecutive blocks on the numerical clock

On h=kr sites numbered around the full cycle z, let R have r cycles, each traversing one interval of k consecutive sites in the clock order. Write Bₖ(r) for the [exact count over both packet transports](three-positive-cycle-systems-from-complementary-packet-transports.md#an-exact-sum-for-both-transports-over-one-fixed-anchor). Write Lₖ(r) for the terms with ⟨R,T⟩ transitive, counting each successful q as before. Thus L counts actual actions, and each finite Lₖ(r) supplies the unmarked lower bound S_{4kr} ≥ Lₖ(r)/(96kr) on the fixed two-packet anchor. There is an exact positive formula for every k,r:

    Bₖ(r) = Σ over π in NC(r) of  ∏ over C in π of Lₖ(|C|).

Indeed contract each interval of k sites to one position in the circular order. The orbits of ⟨R,T⟩ induce a noncrossing partition of the r positions. One direct proof draws a noncrossing tree in each block of T inside the circle; disjoint boundary intervals connect all sites of each R-cycle. Distinct components cannot have alternating boundary positions. Conversely for a prescribed noncrossing partition π, choose any connected T on the slots of each part, retaining their induced circular order, and take the disjoint union. Two T-blocks from different parts could alternate only if the two parts of π alternated, since they occupy disjoint complete intervals. This reconstructs every T once. The permitted q independently preserve and solve the presentation on these same parts, giving the formula by multiplication. The argument only uses the cycle partitions of permutations on a known numerical order.

With Bₖ(0)=1 and B(x)=Σ Bₖ(r)xʳ the equivalent formal identity is

    B(x) = 1 + Σ_{j≥1} Lₖ(j) xʲ B(x)ʲ.

The j gaps of the part containing the first position give the powers B(x)ʲ. In particular Bₖ(r)≥Lₖ(r) and, if Lₖ(j)≤K^{kj} uniformly, then Bₖ(r)≤Cat(r)K^{kr}. Thus nested interleavings over disconnected parts have a precise counting cost. To obtain a superexponential rate it suffices to do so in the connected coefficients of even one fixed k.

## Two consecutive triples beat the full-cycle count

At six sites, R=(0 1 2)(3 4 5) gives B₃(2)=18,928. The fully merged comparison R=z gives B₆(1)=Cat(6)²=17,424. The two z-prefixes are related by one merger. In general when R=z, every T≤z is allowed, and W(q),W(zq) by themselves kill all letters for each q≤z⁻¹: their cycle incidence graph is a tree. The sphere's necessary rotation test forces exactly this same condition on q. This gives Cat(h)² for all h in the fully merged case.

For a single triple B₃(1)=L₃(1)=25, so the all-r formula gives L₃(2)=18,928−25²=18,303. Even the connected contribution alone exceeds the complete six-cycle count. This disproves monotonicity under completing a retained permutation to its full clock. It does not determine the asymptotic growth of L₃(r).

The [six-site check](verify_consecutive_triple_transport_count.py) tests the displayed numbers on the actual two-packet tables. It independently isolates the connected coefficient by an orbit computation.

## Multiplying connected contributions

For every k and s,t≥1 one has Lₖ(s+t)≥Lₖ(s)Lₖ(t), with the same fixed k-cycle rotation on all slots. In particular L₃(2m)≥18,303ᵐ for every m.

Take successful connected inputs on consecutive disjoint intervals, form the union of their q's, and first take the disjoint union T of their prefixes. Write i for the last slot of the first interval and j for the first slot of the second. Replace T by T'=(T(i),j)T. The two T-blocks incident to this gap merge in their combined circular order, giving a noncrossing partition since both old blocks are exposed at the gap. The other blocks keep their old order. The new pair R,T' is transitive since the merger connects the two transitive components. The q and Rq words do not change. In the last family the switch combines exactly one Tq-cycle from each input into one cycle.

In each input the removed Tq word already follows from the other Tq words in its (T,q) component together with the q words there. To see this, use polygons with the positive q boundary words and the inverses of the positive Tq boundary words. Pair equal edge letters with their opposite orientations. The vertex cycles are the cycles of T up to conjugacy. On each component the three cycle counts sum to its number of sites plus two by the sphere's rotation test. Thus the complement of the interior of the chosen face supplies a spherical-diagram identity expressing its word in the normal closure of the other face words. Equivalently, shrink a tree joining the polygons in the dual graph and freely cancel the paired tree-boundary edges of the remaining one-face sphere. Deleting the selected word from each disjoint input still leaves a trivial presentation in each. The new combined word preserves triviality. Finally the restrictions of q and the first returns of T' to the two known intervals recover the original inputs. This proves the inequality for connected registrations.

There is also a variable-length construction in which the sizes of the inputs need no marks. Use connected inputs satisfying the extra condition that ⟨R,q⟩ is transitive on each input. After any number of the preceding joins, the orbits of ⟨R,q⟩ are exactly the original intervals: neither R nor q changed. Their order and sizes are recovered on the numerical clock. The first returns of the joined T to each interval give its original T, even after a later join. Thus arbitrary ordered sequences of these inputs inject at their total number of slots.

For k=3 there are 25 such one-triple inputs and 15,628 two-triple inputs. In the two-triple calculation, 2,675 of the 18,303 connected inputs have q preserving both triples, accounting for the difference. Using just lengths one and two gives L₃(m)≥Uₘ for m≥1, where U₀=1, U₁=25 and

    Uₘ = 25 Uₘ₋₁ + 15,628 Uₘ₋₂.

The resulting base per triple is at least (25+√63,137)/2, greater than √18,303 from repeating the two-triple coefficient at even sizes. These rates are for this specific fixed anchor. The recurrence with two input sizes still has a finite exponential rate.
