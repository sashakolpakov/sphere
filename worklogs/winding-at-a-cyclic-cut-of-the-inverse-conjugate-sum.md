# Winding at a cyclic cut of the inverse-conjugate sum

Consider the [sphere test in the symmetric inverse slice](the-inverse-conjugate-slice-contains-every-sphere.md). Suppose contracting disjoint connected pieces of the face-pair graph to vertices leaves a single cycle of links. This includes two components joined by two face pairs, with parallel edges forming the cycle. Let \(G_i\) be the internal group of piece \(i\), with its two cut faces left open: impose only closed internal strand words, and contract an internal spanning tree. Write \(Q\) for the full six-return group. Then
\[
 Q/\langle\!\langle G_i:\text{ all pieces }i\rangle\!\rangle\ \cong\ \mathbb Z/d\mathbb Z,
 \qquad d\in\{0,1,2,3\},
\]
where \(d=0\) denotes the infinite cyclic group. In particular a necessary condition for a sphere is that some single closed strand has winding \(+1\) or \(-1\) about the cycle. If all \(G_i\) are trivial this condition is sufficient for the sphere test of the slice.

To prove this, add all but one of the linking edges to the union of the spanning trees. Once the internal generators are killed, only the last seam letter survives. A closed unoriented strand gives its signed winding as exponent, and a strand ending at a terminal gives no relator. The sum of the absolute values of these windings, over the unoriented closed strands, is at most three, the number of seam ports. Consequently their gcd is one precisely when at least one absolute winding is one. The integer bound rules out the usual alternative of two relatively prime exponents of absolute values two and three. For a fixed finite filled group the same quotient must be cyclic of order dividing its abelianization order.

The projection can be evaluated with six terminals regardless of the number or size of the pieces. Open the last seam, and trace internal and linking strands to find the partial matching on the remaining two triples. Open-to-terminal paths leave their endpoints unmatched. Joining pieces before the final closure only concatenates paths and discards internal circuits of zero projected winding. Close the last seam in each of its three reversing phases. Trace the resulting closed components and add one or minus one for each seam passage. The abstract inventory over all 76 matchings is

| Through paths in the open matching | Infinite | Trivial | Order two | Order three |
|---:|---:|---:|---:|---:|
| 0 | 48 | 0 | 0 | 0 |
| 1 | 54 | 54 | 0 | 0 |
| 2 | 18 | 27 | 9 | 0 |
| 3 | 0 | 12 | 0 | 6 |

Each count includes the seam phase. These are counts of terminal states, with no claim of equal weight in the symmetric conjugator sum.

At two source tetrahedra the resulting exact sphere weights by the number of face pairs joining the two tetrahedra are
\[
                         (5{,}520,\ 1{,}980,\ 180,\ 1).
\]
The one-link term is the [bridge computation](splitting-the-inverse-conjugate-sum-at-a-bridge.md). For two links, prescribe their face subsets on both named tetrahedra. The tetrahedral rotation group is transitive on each size of face subset. By ranks one, two and three respectively, the winding condition admits 486, 468 and 114 registrations of the two pieces; the complete group test admits 486, 148 and 26. Thus the two-link sphere mass is \(\binom42^2(486+148+26)/12=1{,}980\). At three links there are 135 successes per fixed pair of subsets, and at four there are 12. The total is the independently known weight 7,681. The [verifier](verify_inverse_slice_cyclic_cut.py) enumerates the six-terminal matchings and performs the original signed group test on the closed two-tetrahedron tables.
