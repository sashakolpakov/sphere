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
