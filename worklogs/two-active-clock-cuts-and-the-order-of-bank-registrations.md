# Two active clock cuts and the order of bank registrations

Use the [four positive cycle families](a-full-clock-for-the-unrestricted-nine-comparison-count.md) in left-composition coordinates. The three comparison permutations other than the moving row are denoted by s, q₁ and q₂. Both q's are noncrossing in the forward order of the full clock s.

## One new sheet in three active rows

Take any action and a new sheet x. For j = 1,2,3 let Rⱼ be its old clock or page, and place x just before aⱼ in that permutation. Place x just before one old sheet b in the moving permutation p. Write cⱼ = p(aⱼ). Suppose two comparisons, j = 1,2, place b and cⱼ in the same old pRⱼ-cycle, and the remaining comparison places them in different cycles.

In the third comparison let U be the old word on the cycle based at b and V the word on the cycle based at c₃. Let H be the old group with just U,V omitted. In comparisons 1 and 2 let Lⱼ be the old word from b up to but excluding cⱼ on the corresponding cycle. Take the empty word if b = cⱼ. Then the new group is precisely
```
H / ⟨⟨ L₁ L₂⁻¹, L₁ V L₁⁻¹ U ⟩⟩.
```
Indeed substitute T = Xₓ and Yᵦ = XₓXᵦ. The moving row now has its old words on the Y letters. Each splitting comparison restores the old relation and adds T = Lⱼ by the [one-sheet cut calculation](noncrossing-extensions-at-all-common-fixed-sites-of-the-clock-pages.md#insert-a-single-new-sheet). In the equal-cut case T = 1 restores that row. The joining comparison contributes T V T⁻¹ U. Eliminating T gives the formula. In particular, when the third row is s the endpoint parameter (d+1−c(p)−c(ps))/2 increases by one. The resulting group can still be trivial.

## A block of insertions at the same two cuts

On 2m old sheets, m ≥ 2, take
```
s₀ = (0,1,…,2m−1),
q₀ = (0,1,…,m−1)(m,m+1,…,2m−1),
p₀ = (0 m).
```
Insert a consecutive block X = (x₁,…,xₜ), t ≥ 1, just before 0 in the clock. Starting with q₀ on each page, insert X just before 0 on page q₁ and just before m on page q₂. These are noncrossing pages. Choose a fixed set of k ≥ 1 old bank sites from {1,…,m−1}. Require every x to lie on a moving cycle of one of these bank sites, with prescribed first return p₀ on the old set. A bank site can receive arbitrarily many visits, including zero. There are exactly
```
                         binom(k+t−1,t)
```
successful moving permutations. If every visit must use a distinct bank site, there are exactly binom(k,t), with zero when t > k. In particular one new sheet can choose freely among all k sites, and any selected multiset occurs.

Here is the precise registration. List the new sheets in forward clock order. Their old bank partners form a weakly decreasing sequence. The moving cycle on a site b with a nonempty run xᵢ,…,xⱼ is (b,xⱼ,…,xᵢ). This characterizes the successful permutations completely.

To prove necessity, delete all old p-fixed sheets. Their moving singleton words already kill their letters, and first return of pR on the other sheets is the restricted p times the first return of R since p fixes the deleted sheets. The two pages remain noncrossing by restriction. Write B for the list of used bank sites in increasing order and write A = (B,X) for the single cyclic order on the n = |B|+t remaining nonspecial sheets. The moving permutation there is some P, while its other cycle is (0 m). On these sheets q₁ consists of (0,B,X) and the fixed m. The necessary first-endpoint cycle equality for zero binary homology is
```
                  c(p)+c(q₁)+c(pq₁) = (n+2)+2 o(p,q₁),
```
where o counts the joint orbits. [Row-rank proof](complementary-planar-maps-in-the-four-page-clock.md#the-rank-supplied-by-a-single-page). The two permutations here act transitively. The cycle count of pq₁ is c(PA), since the consecutive visits m,0 just subdivide the arrow out of the last x. Also c(p)=c(P)+1 and c(q₁)=2. The equality becomes c(P)+c(PA)=n+1. Thus P is an oriented noncrossing partition in the reverse cyclic order on (B,X). Every one of its blocks has one bank site. If b < b′, a visit to b preceding a visit to b′ would alternate the two blocks. Consequently the sequence is weakly decreasing, and the orientation then determines P.

Conversely take any weakly decreasing sequence and the specified cycles. The moving row makes the two special letters inverse. Their consecutive occurrences in pq₁ cancel. On the other letters these two families now impose the positive words of P and PA. The incidence graph between their cycles is connected since their joint group contains A, and has n edges and n+1 vertices. Pruning the tree kills all the bank and new letters. In q₂ the cycle on the first bank starts (0,B), and the cycle on the second bank is (m,X). The product pq₂ interchanges 0 and xₜ, since p sends the least used bank site to the last visit in its run, which is xₜ. This two-letter relation kills the remaining special generator. This proves nonabelian sufficiency for every multiset.

The endpoint parameter is exactly one for every one of these multisets. After fixed sheets are deleted, put r = |B|. The moving row has r+1 cycles. In the ps row all but the last x of each equal-label run are singletons. There is one four-cycle through 0, xₜ, m, and the greatest bank site. Each of the other r−1 bank sites lies in a two-cycle with the last x assigned to the next greater used bank site. This gives t cycles and (r+t+3−(r+1)−t)/2 = 1. Adding back p-fixed sheets does not change the parameter.

## Allow moving cycles made entirely of new sheets

Keep the k permitted bank sites in the reduction, even when unused. Now allow additional p-cycles containing just new sheets. The group succeeds exactly when P is an oriented noncrossing partition in the reverse order on (B,X) with at most one bank site in any block. Here B consists of all k bank sites so that their labels have fixed positions.

Necessity follows from the same q₁ cycle equality, and having at most one bank site per block is exactly the prescribed first-return condition. Conversely the tree argument for q₁ kills every letter on (B,X). With only the two inverse special letters left, the clock and q₂ suffice for any P satisfying the noncrossing test. Indeed s=(0 m)q₂ since the transposition exchanges the starts of their two blocks. The moving p preserves {0,m}, so ps=(0 m)pq₂. Switching the arrivals at 0 and m separates the special letters in exactly one of these two return permutations. That word kills the special generator. This also covers the case in which none of the new sheets is attached to a bank.

The resulting count, including the new-only cycles, is
```
                      binom(2t+k,t)−binom(2t+k,t−1).
```
This is the same oriented partition inventory as the [one-seam ballot count](noncrossing-extensions-at-all-common-fixed-sites-of-the-clock-pages.md#exact-count-at-one-clock-seam), on k consecutive old sites followed by t new sites.
