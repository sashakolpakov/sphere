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

## Consecutive triples already retain unrestricted growth

Let Dₖ(m) count the inputs in Lₖ(m) with ⟨R,q⟩ also transitive. These are the inputs in the variable-length construction. For every fixed k≥2 the following are equivalent:

* Unmarked sphere triangulations have unbounded log count per tetrahedron.
* The sequence log Dₖ(m)/m has unbounded limsup.
* The sequence log Lₖ(m)/m tends to infinity.

The [two-bank rebase and native checks](the-unrestricted-count-inside-consecutive-pair-clock-actions.md) give the k=2 case. For necessity use the [square presentation of a paired registration](square-relators-in-a-bouquet-model-for-the-mother-group.md). Its input has n names, a perfect matching η and rotations u,v with ⟨u,v⟩ transitive. The connected-side normalization in that transfer retains the unrestricted count at linear cost with at most exponential inverse ambiguity. Number the sites so the full cycle L above η and u⁻¹ is the numerical cycle. On two banks rᵢ,sᵢ the square transfer has a acting by L on r and η on s, b exchanging corresponding sites and w acting by u on r and v⁻¹ on s. Its four matchings are 1,t=ab,a,aw. Renaming white sites by t⁻¹ and permuting the colours gives the three-positive-system table with inverse matchings R=b, T=t and moving row q=bw. This preserves the group on all inputs of the transfer.

In the order r₁,s₁,r₂,s₂,… one has

    R(rᵢ)=sᵢ,     R(sᵢ)=rᵢ,
    T(rᵢ)=s_{ηi}, T(sᵢ)=r_{Li},
    q(rᵢ)=s_{ui}, q(sᵢ)=r_{v⁻¹i}.

The numerical clock z agrees with T on the s-bank and sends rᵢ to sᵢ. Thus T⁻¹z restricts to η on the r-bank and fixes the s-bank. T has c(Lη)=n/2+1 cycles because η is noncrossing on L. Hence c(T)+c(T⁻¹z)=2n+1, proving T≤z. The consecutive R-pairs also satisfy R≤z. The group ⟨R,T⟩ is transitive since RT acts by L on s and R exchanges the banks. The group ⟨R,q⟩ is transitive since it contains w and b, with u,v jointly transitive on the underlying names. In these named slots η,u,v can all be read back from T,q. Thus the image lies in D₂(n).

For k>2 insert k−2 fresh slots after sᵢ within each R-pair in the clock. Extend R across them to one consecutive k-cycle. Extend T and q by fixing them. T remains a prefix of the new numerical clock by the noncrossing partition criterion. Both generated groups remain transitive: the new R-cycle connects all slots in a block, and the old actions connected the blocks. Each new letter is trivial by a one-letter W(q) word. W(Tq) is unchanged on old letters. In W(Rq) the step formerly entering rᵢ from the end of its R-pair now passes through the k−2 fresh letters; erasing them gives the old word. These substitutions preserve the full group, also verified by direct comparison of the reduced cyclic words. Deleting the known filler positions recovers the input. The resulting action lies in Dₖ(n) on kn sites.

For sufficiency the numerical two-packet construction gives S_{4km}≥Dₖ(m)/(96km) and the same bound with Lₖ(m). Thus an unbounded normalized count on either sector suffices. Finally Lₖ(m) is positive for every m (take T=z and q=1) and supermultiplicative by the splice above. Fekete's lemma gives the extended limit of log Lₖ(m)/m as its supremum. This proves the three implications. The criterion applies to exactly the consecutive-triple seed counts used in the six-site calculation.
