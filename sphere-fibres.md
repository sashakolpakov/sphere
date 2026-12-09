# One-vertex triangulations of the 3-sphere with a prescribed modular link

At six tetrahedra, 27,239 oriented one-vertex triangulations of the 3-sphere realize 27,069 distinct oriented modular links. One link has four oriented sphere triangulations. It is the first link with more than two in this census.

| Tetrahedra | Sphere triangulations up to all isomorphisms | Oriented sphere triangulations | Oriented flag-rooted sphere triangulations | Oriented links admitting a sphere | Links with one sphere completion | Links with two | Links with four | Maximum |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 12 | 1 | 0 | 1 | 0 | 2 |
| 2 | 3 | 5 | 48 | 4 | 3 | 1 | 0 | 2 |
| 3 | 20 | 39 | 894 | 35 | 31 | 4 | 0 | 2 |
| 4 | 128 | 248 | 9,288 | 238 | 228 | 10 | 0 | 2 |
| 5 | 1,297 | 2,587 | 140,392 | 2,556 | 2,525 | 31 | 0 | 2 |
| 6 | 13,660 | 27,239 | 1,882,560 | 27,069 | 26,901 | 167 | 1 | 4 |

The six orientation-forgotten counts agree with Burton’s Table 1. His census extends that column to nine tetrahedra. The link census has zero triple fibres at every size in the table. [Burton, *The Pachner graph and the simplification of 3-sphere triangulations*, §3.1](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-pachner-scg.pdf#page=6)

## Recognition, links and symmetries

Regina enumerates connected closed face pairings, searches all orientable finite gluings with no minimality or primeness filters, and returns each combinatorial isomorphism class once. The program keeps valid one-vertex triangulations with spherical vertex link and applies `Triangulation3.isSphere()` to recognize the underlying closed 3-manifold. This exact decision procedure combines Rubinstein’s sphere recognition with Jaco–Rubinstein 0-efficiency techniques. [Regina census engine](https://regina-normal.github.io/engine-docs/classregina_1_1GluingPermSearcher_3_013_01_4.html) · [Regina sphere recognition](https://regina-normal.github.io/docs/tri-analysis.html)

For the chosen orientation, each of the $4N$ tetrahedron corners gives a link triangle. Its three side incidences are darts. On the $12N$ darts, $b$ cycles each triangle’s sides in the induced orientation and $t$ exchanges paired sides. We group realizations by simultaneous conjugacy of $(b,t)$. The code for a rooted dart numbers newly discovered darts in breadth-first order, visiting $b$ before $t$, and records both permutations. The minimum over all roots is a complete invariant of the oriented modular link. Reversing the orientation sends $(b,t)$ to $(b^{-1},t)$. [Link permutation and canonicalization routines](face_pairing_census.py)

For each triangulation $T$, coherently orient its tetrahedra and let $A^+(T)$ consist of combinatorial automorphisms whose tetrahedral vertex permutation has positive sign. There is one oriented class over $T$ when $T$ admits an orientation-reversing automorphism, and two otherwise. A positive flag fixes a tetrahedron and a positive ordering of its four vertices. Its stabilizer is trivial by propagation across faces. Each oriented class contributes $12N/|A^+(T)|$ rooted classes.

For $N=1,2,3$, every double sphere fibre consists of opposite orientations of a single unlabelled triangulation. At $N=4$ six double fibres have this form. In one of the other four, `eLAkbcbdddecmc` with its positive orientation and `eLAkbcbdddecic` with its negative orientation yield the same oriented modular link. Each contributes 48 rooted classes. Here the signs refer to the output of `fromIsoSig(signature).orient()`, with `orient()` applied in place. At $N=3$ one oriented link admits both a sphere and a non-sphere closed-manifold completion. The signatures are `dLQbcbchxcb` for the sphere and `dLQabccbcor` for a manifold with first integral homology $\mathbb Z/2$. Both positive orientations induce that link. At $N=4$ two links admit both topologies.

The unique quadruple fibre at six tetrahedra consists of both orientations of `gLALQcbbfeefiiclbgj` and both orientations of `gLALQcbbfeefiiclbgw`. Both triangulations have trivial full automorphism group. Each of the four oriented realizations therefore contributes 72 rooted classes and forgetting orientation leaves two distinct sphere triangulations over this link.

## Consequence for the exponential bound

Let $M_N$ be the maximum number of oriented one-vertex $S^3$ triangulations realizing a single oriented link, and $S_N$ their total number. The link is an oriented cubic planar map with $6N$ edges. Bounding the number of such links by Tutte’s count of all rooted planar maps with that many edges gives
\[
M_N\le S_N\le \frac{2\,3^{6N}}{(6N+1)(6N+2)}\binom{12N}{6N}\,M_N.
\]
Thus a uniform exponential upper bound on one-vertex sphere fibres is equivalent to an exponential upper bound on the one-vertex sphere census. The maximum is two through $N=5$ and four at $N=6$. An exponential upper bound on $M_N$ for general $N$ remains open. [Tutte’s formula in Collet, Drmota and Klausner, §1](https://www.dmg.tuwien.ac.at/drmota/vertexdegree.pdf#page=1)

## Reproduction

With the Regina Python package installed, run the following in this directory. The census used the `regina==7.4.1` wheel. The second command emits every sphere member as an isomorphism signature, orientation sign and positive flag-root count under its full canonical link table. The cross-check compares every manifold fibre, including sphere and non-sphere completions, with the separate direct face-pairing enumeration through three tetrahedra. [Census program](sphere_fibres.py) · [Regina Python distribution](https://pypi.org/project/regina/7.4.1/)

```sh
python3 -B sphere_fibres.py --check-direct 1 2 3 4 5 6
python3 -B sphere_fibres.py --members 4
```
