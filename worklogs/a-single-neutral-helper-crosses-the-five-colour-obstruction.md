# One earlier neutral helper permits the complete graph on five colours

Take the eleven zero-based visits (0,1,2,0,3,1,4,2,3,4,0). Every pair of distinct colours occurs exactly once at consecutive visits. With no helper the successive-colour graph is a planar minor of the slot comparison diagram for every choice of comparison trees. Here the successive-colour graph is K₅. [Slot model and no-helper proof](free-colour-classes-from-neutral-interval-generators.md)

Number the two slots of visit i by 2i,2i+1. Keep the five tree paths through the following slot numbers, one path per line.
```
0 20 6 7 1 21
3 11 10 2
4 14 5 15
17 9 8 16
18 12 13 19
```
Every slot has its usual word E_t⁻¹ X_i, with t=i on the left and t=i+1 on the right, except slot 8. Its actual word is E₄⁻¹ E₄ E₁⁻¹ X₄. The middle helper letters are allowed at visit 4 since its independent helper arm may use E₀ through E₄, all known to be trivial upon arriving at that visit. More explicitly slot equality at visits 0 through 3 successively kills E₁,…,E₄ given the singleton E₀. At visit 4 the two slots then have values X₄ and E₅⁻¹ X₄, killing E₅. The rest of the induction is unchanged. The group is free of rank five on the colours. The explicit out-and-back in slot 8 is part of the occurrence data.

The full table has 23 generators, 18 rows, and 73 letter incidences. The [stored rotation witness](verify_single_crossing_neutral_helper.py) verifies the registration of the two poles at every generator, checks all 146 corner darts, and obtains spherical Euler characteristic separately in all six components of the vertex link. It runs with Python alone from the repository. Thus the positive example uses a single exceptional slot and two helper letters; the extra letters occur in both adjacent tree rows. This proves that the no-helper necessary condition of a planar successive-colour graph genuinely fails with earlier neutral letters. One fixed colour word gives no asymptotic count.

## Repeating at one colour

For any k≥1 concatenate k copies of the eleven visits. Share colour 0 between all copies and use four fresh colours per copy. Shift the earlier neutral names in the exceptional slot of each copy along with its numerical endpoints. Identify the terminal E of each preceding copy with the initial E of the next one, keeping only the first singleton. Add a forest edge from slot 21 of the preceding copy to slot 0 of the next copy in their local slot numbers. Each new comparison joins two formerly different trees for colour 0. The resulting stock has 11k visits and 4k+1 colours. Its simple graph of successive colours consists of k copies of K₅ sharing exactly one vertex. It consequently has arbitrarily many nonplanar blocks through a single colour. For example deleting the common vertex leaves k separate copies of K₄.

Here is an all-size rotation construction. After removing its singleton, the certified block has one pole component containing all positive E and X poles, another containing the negative E poles, and one negative X component for each colour. These component memberships follow by tracing the displayed rows, and the rotations restrict to plane embeddings upon deleting the singleton corner. The orientation convention here puts the internal turn of an ordinary slot between its two positive poles. At a seam identify positive E poles by a planar one-vertex sum and likewise identify the two negative E poles. The incoming block's positive and negative components are disjoint, so these sums do not create an additional cycle of identifications. Reverse the cyclic concatenation at the negative pole to match the registrations.

The new bridge row is E⁻¹ X_last X_first⁻¹ E, with the same seam name E at both ends. On the positive side choose an existing corner of each attaching slot. Both slots are plain. Make the cuts for the two old cyclic E orders next to these corners in their respective components. Duplicate each chosen positive E-to-X corner by a parallel edge on the side of the seam; the two fresh darts at E can thus be consecutive in the new cyclic order. On the negative E side their prescribed occurrence slots are consecutive too, so the new terminal corner is a self-loop in a small empty sector. At the two negative X poles the prescribed sides of the new corner are joined by a single bridge between distinct old colour components, possible with any prescribed endpoint sectors. No other registration changes. Subsequent copies attach by the same rule.

This gives 73k native row letters before the seams, minus k−1 redundant singleton letters and plus four letters per seam, or 76k−3 in total. Each exceptional visit still uses only earlier neutral names. The free group rank is 4k+1. The example proves an unbounded departure from the no-helper planarity restriction at linear cost. Repeating one fixed block supplies no unbounded logarithmic inventory per site.
