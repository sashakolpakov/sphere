# Sphere registrations with no common interior edge split

Consider the rigid prime templates of the [two-tree model](a-universal-tree-presentation-for-the-sphere-count.md). Keep every ordered pair of plane trees on $p$ edges for which both rotation groups are the full symmetric group, and every registration on that pair. A registration gives a bijection between stars (vertices of the same colour and degree) as well as their cyclic slot identifications. The first count below retains those slot choices. The last column forgets them, separately on each fixed pair. All counts are for named colour and shore data. These prime examples have an imprimitive flag action with 24 blocks, while their natural action on the $p$ sites is primitive. The [composite census](small-composite-tree-action-census.md) tests imprimitivity directly on the sites.

| Sites | Tree shapes | Ordered pairs present | Registrations | Sphere registrations | Star bijections admitting a sphere |
|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 4 | 4 | 1 |
| 5 | 4 | 4 | 240 | 128 | 24 |
| 7 | 30 | 126 | 43,536 | 10,484 | 1,398 |

At seven sites 2,208 sphere registrations have positive genus in each of the two partial surface presentations. Of these, 1,520 have no common interior edge split, and they realize 228 different star bijections counted across the ordered pairs. Here a split means that deleting one interior edge of each tree gives the same vertex partition, with the red ends of both cut edges on the same side. Pendant cuts are omitted. The [common-split factorization](positive-cycle-presentations-on-tree-shore-maps.md#a-common-split-factors-the-sphere-condition) therefore does not account for these 1,520 registrations by cutting the given trees into two smaller nontrivial parts.

Sixteen of the 1,520 still have surviving letters after every available positive singleton elimination. In all sixteen cases signed relations of length at most two suffice for successive Tietze eliminations. For example, the permutations below are written as image lists starting at zero.

```
R = (0,2,1,6,5,4,3)
V = (1,3,2,0,6,5,4)
T = (3,2,5,4,0,6,1)
```

The two genera are 2 and 1. In the order $T,TV,TR^{-1},TVR^{-1}$, the four lists of cycle relators are `034, 1256` then `0256, 14, 3` then `0315, 2, 46` then `02463, 15`, where each digit denotes its site generator. The singleton relators kill 2 and 3. Then the words `04`, `14`, `46`, and `15` imply $y_0=y_1=y_6=y_4^{-1}$ and $y_5=y_4$. The original word `1256` now gives $y_6=1$, so the group is trivial.

The [enumerator](census_rigid_prime_tree_registrations.py) normalizes by the cyclic order of the unique black face, enumerates all site permutations, and canonicalizes the white tree in its own face order. It independently checks the expected total of all white-tree registrations for each black tree before restricting to rigid white shapes. Run it with Regina's Python bindings and `--all-native` to verify every sphere decision against the actual glued triangulation. This checked all three rows of the table. At seven sites each of the 33,052 failures had nonzero first homology over the field of two elements.
