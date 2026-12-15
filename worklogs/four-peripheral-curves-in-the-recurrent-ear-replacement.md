# Four peripheral curves in the recurrent ear replacement

For the paired tetrahedron tables in the fixture, replacing the direct cap by the ear construction preserves the fundamental group of the compact core and fixes every loop carried by the common exterior, under the four peripheral conditions below. The statement allows arbitrary exterior relators and arbitrarily long paths through the exterior.

The starting [handlebody construction](a-permanent-numerical-edge-after-two-different-torus-fillings.md) records a permutation and supplies a free generator for each matched pair. At a given stage the direct operation attaches a two-handle along the two-edge loop for the current pair. The longer replacement adds an auxiliary handle, performs the two cuts at the boundary, identifies two three-tetrahedron windows, and fills the resulting torus at $U$ and the auxiliary loop at $Q$. Its purpose is to retain access to the remaining pairs. In the fixture these two operations have the same effect on the group, relative to the labeled exterior.

## The relative statement

Use the same connected exterior $Y$ for the two tables. The fixture identifies 58 triangular interface faces and 87 oriented runs through $Y$. A run follows the sector of a primal edge from one interface face to the next. Its entry and exit flags, including the transported edge endpoints, must agree with the fixture. The direct table has 42 local tetrahedra and the replacement has 135.

The four specified interface loops must be null-homotopic in both completed compact cores. Here are their lengths and their origins in the sample.

| Vertex | Number of exterior runs | Geometric certificate |
| --- | ---: | --- |
| $Q$ | 6 | A disk on the opened ideal-vertex link |
| $U$ | 8 | The link of an ordinary vertex |
| Spatial vertex 38 | 7 | The link of an ordinary vertex |
| Spatial vertex 37 | 6 | The link of an ordinary vertex |

The exact oriented words appear in the fixture. For the three ordinary vertices a loop in their spherical link contracts there. At $Q$ the disk condition needs a separate check in any new application. The finite pair was extracted at the third write of a width-five left-bank example with guard spacing ten, window offsets 1 and 6, and initial printing offsets 1 and 7.

## Why comparing the words suffices

Truncate each vertex and take the dual two-skeleton. Its vertices are tetrahedra, its edges cross paired triangles, and each primal edge contributes one relator by a full circuit of its link. This skeleton computes the fundamental group of the truncated manifold. Reinstating an ordinary vertex ball preserves that group.

Choose paths in $Y$ from one basepoint to the 58 interface midpoints. With these paths fixed, let $z_j$ denote the based class of exterior run $j$. The local calculation treats the $z_j$ as independent letters. The actual exterior supplies their values and supplies its own relations. Contract a forest in the local dual graph relative to the marked interface points. Walking around each primal edge now gives a word in the $z_j$ and local face letters.

An occurrence of a local letter exactly once in a relator allows a Tietze elimination. In this table the eliminations remove all 71 local letters for the direct cap and all 164 for the replacement. They leave respectively 23 and 22 relators over the exterior letters. After adding the four peripheral words, every direct relator reduces to the empty word using the replacement relations. The reverse calculation also reduces every relator to the empty word. Thus the two normal closures in the free group on the $z_j$ coincide after imposing those four words.

Substitute their actual values in $\pi_1(Y)$. The four words are trivial in both completed groups by hypothesis, so adjoining them leaves both presentations valid. The resulting isomorphism sends every exterior path class to itself. In particular, a marked generator represented entirely in $Y$ has the same image under the two operations.

## Reproduction

The fixture contains the two local gluing tables, the common boundary coordinates, the oriented exterior runs, and the four peripheral words. A gluing row records a tetrahedron, a facet, a neighbouring tetrahedron and the four images of the corner indices. Boundary rows use a common interface triangle number and assign coordinate 3 to the missing corner. The verifier reconstructs the edge circuits and checks both directions by free-word reduction using only the Python standard library. [Fixture](fixtures/recurrent-ear-relative-presentations.json) · [Verifier](verify_recurrent_ear_relative_presentations.py)

```shell
python3 worklogs/verify_recurrent_ear_relative_presentations.py
```

Applying this result through arbitrarily many writes requires identifying the interface flags, the exterior runs and the $Q$-disk at each stage. A sphere count also requires a size estimate, recognition of the retained data and closure of the resulting compact core.
