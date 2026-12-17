# Rooted tree square groups for the phase-five lift

In the [four-word voltage test](exact-four-word-stabilizer-test-for-two-independent-monogon-jumps.md), take the phase-five registration with monogon roles paired as \((0,1),(2,3)\). Use the letters \(A=p^{-1}n, B=q^{-1}n\). Its four peripheral types are \(A,B,n,[D,n]\), where
\[
 U=B^{-1}A^{-1}B,\qquad V=A^{-1}BA,\qquad D=U n V.
\]
Take permutations \(A,B\) with connected bipartite incidence tree, normalizing \(AB=(0\ 1\ \dots\ k-1)\). Each such labelled tree occurs once from a noncrossing partition of the named cycle: \(A\) turns each block forwards and \(B=A^{-1}(AB)\). Equivalently this is the usual contour walk of a rooted bipartite plane tree. The denominator is the Catalan number of index \(k\). Take every involution \(n\) with zero fixed points at even \(k\) or one at odd \(k\).

After the \(A,B,n\) fills there is a free generator per pair of \(n\): the \(A,B\) incidence tree has already contracted. The last return is traced on the union of the matchings \(n,DnD^{-1}\). At most one independent relator comes from each alternating polygon, and an open path gives no relation. Finite residual forces the number of polygons to equal the number of pairs of \(n\), so every polygon is a double edge and \(Dn=nD\). Write \(e_i\) for the oriented letter of the edge from \(i\) to \(ni\), taking inverse letters at opposite ends and identity at fixed sites. Commutation gives exactly one square for each pair:
\[
              e_i e_{Vni}=e_{Vi} e_{Di}.
\]
Indeed the two paths from \(i\) to \(Dni=nDi\) read these respective words. The other endpoint gives the equivalent relator. The fixed sites give freely trivial words.

The [verifier](verify_tree_square_groups_for_the_four_letter_test.py) enumerates all trees and involutions at these sizes, then constructs the full nonabelian presentation. A zero-generator presentation certifies triviality. A one-generator presentation with nonzero finite abelianization certifies that cyclic group. The mod-two column refers only to abelianization. The counts are rooted permutation data, before identifying sheet relabellings.

| Copies | Trees | Matchings per tree | Commuting | Zero mod-two rank | Certified trivial | Certified nontrivial finite cyclic | Of which order two |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 3 | 3 | 0 | 0 | 3 | 0 |
| 4 | 14 | 3 | 14 | 0 | 0 | 6 | 6 |
| 5 | 42 | 15 | 40 | 15 | 15 | 5 | 0 |
| 6 | 132 | 15 | 96 | 0 | 0 | 24 | 24 |
| 7 | 429 | 105 | 504 | 42 | 42 | 147 | 28 |
| 8 | 1,430 | 105 | 1,518 | 0 | 0 | 286 | 286 |

For example \(A=(0\ 1\ 2)(3\ 4), B=(2\ 4), n=(0\ 2)(3\ 4)\) at five copies has trivial residual. Its native six-word group on 180 sites also simplifies to zero generators. No single-contour restriction is needed when transferring through the fixed transitive seed.

There is a rank condition directly on the transported pair \(U,V\). If \(c\) is any integer function constant on each orbit of \(\langle U,V\rangle\), set the additive weight of \(e_i\) equal to \(c(ni)-c(i)\). The square weights vanish since they telescope along \([U n V,n]\). Consequently finiteness requires \(n\) to preserve every orbit of the transported pair. In particular arbitrary matchings across distinct transported orbits contribute a homology class.

## Exhaustive continuation through twelve copies

For the same rooting \(AB=(0\,1\,\dots\,k-1)\), the [compiled enumerator](census_commuting_tree_matchings.cpp) visits every noncrossing partition and every involution with \(k\bmod2\) fixed sites. It tests \(Wn=nW\) on each orbit of \(n\), and passes every commuting instance to the [group checker](verify_commuting_tree_group_stream.py). The checker builds and simplifies every resulting signed square presentation, including those with positive first Betti number.

| Copies | Rooted trees | Involutions per tree | Commuting | Trivial group | Nontrivial finite cyclic certified | Of these, order two |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 4,862 | 945 | 5,985 | 279 | 1,003 | 252 |
| 10 | 16,796 | 945 | 19,086 | 0 | 1,956 | 1,956 |
| 11 | 58,786 | 10,395 | 85,965 | 2,046 | 7,722 | 1,870 |
| 12 | 208,012 | 10,395 | 255,924 | 0 | 13,752 | 13,752 |

In these four degrees, every smallest-possible mod-two dimension gave a trivial group at odd degree and \(C_2\) at even degree. All odd-degree zero-dimensional cases were checked against the actual presentation. On a single fixed rooted tree the largest number attaining this binary minimum was 2, 4, 4 and 7 respectively. These maxima come from counting minimum-rank packets on each tree before moving to the next. Neither a rooted count nor an exponential fit to this table gives an unrestricted asymptotic lower bound.

From the repository root with Regina's Python module installed, the degree-twelve computation is reproduced by
```sh
c++ -O3 -std=c++17 worklogs/census_commuting_tree_matchings.cpp -o /tmp/sphere-tree-census
/tmp/sphere-tree-census 12 | python3 worklogs/verify_commuting_tree_group_stream.py
```
