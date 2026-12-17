# Fixing the entire second conjugate in the universal sphere count

Fix the universal retained pair \(Y_n=(u,v)\) on \(d=12n+1\) sheets, let \(e\) be the unique fixed point of \(v\), and let \(J=C_{S_d}(u,v)\), of order \(12^{n-1}(n-1)!\). In the [exact conjugator sum](a-two-colour-return-on-the-blocks-of-the-universal-mother.md) restrict the second conjugate to the **one named permutation** \(x^{-1}vx=v^{-1}\). This already forces \(x(e)=e\). Every unmarked \(n\)-tetrahedron sphere occurs in this restricted sum. Every nonzero sphere weight in the restriction is exactly \(1/|J|\).

More explicitly, let \(L_n\) count the named values of \(u'=x^{-1}ux\) in this slice that give a transitive sphere. Then
\[
 S_n\ \le\ \frac{L_n}{12^{n-1}(n-1)!}\ \le\ 48 S_{24n+2}.                    \tag{1}
\]
The target for an exponential upper bound is \(L_n\le 12^{n-1}(n-1)!\exp(O(n))\). Superlinear growth of \(\log(L_n/|J|)\) relative to \(n\) on a subsequence would give the requested superexponential sphere lower bound on a subsequence of sizes. This is the natural symmetric action on all \(12n+1\) sheets.

## A change of reference inside the fixed pair

On the oriented tetrahedron flags use rank 0 as the reference matching. Write \(s_i\) for a flag change of rank \(i\). On the black sheets take the retained pair and connector in the order
\[
 u_0=s_0s_2,\qquad v_0=s_0s_1,\qquad x_0=s_0s_3.
\]
There are twelve sheets per tetrahedron. The first two moves give the regular tetrahedral \(A_4\)-action and \(v_0\) cycles the three flags at each face occurrence. Since \(s_3\) commutes with \(s_0,s_1\), \(x_0\) is an involution and \(x_0v_0x_0=v_0^{-1}\). It exchanges the distinct triples of every paired face, using its prescribed reversing identification.

Perform the elementary two-tetrahedron insertion on one colour-2 edge. The reference is unchanged except for its new identity entry. In \(u\) the insertion extends one \(u_0\)-transposition to a 3-cycle. Both \(v\) and \(x\) extend by the fixed sheet \(e\), so the inversion identity survives. This is the very same retained pair type as the [original one-sheet promotion](one-marked-sheet-and-one-conjugated-matching.md). Reversing the numbering of the four corner positions interchanges the adjacent transpositions \(s_0,s_2\), fixes \(s_1\), and identifies the two marked regular actions. In particular \(s_2s_0=s_0s_2\). All possible source flags for the extended transposition are equivalent by a regular-action automorphism before insertion. The marked pair has its usual one 13-sheet component and \(n-1\) regular components. Its transitive completions fixing \(e\) have full symmetric image by the isolated 3-cycle in \(u^2\). Deleting the inserted sheet and reading the original rank labels recovers the face pairing. Thus each sphere gives at least one unlabelled successful triple, with the same fixed named \(v^{-1}\) for every input after identifying the retained pairs.

## The marginal planar equation forces an involution

This step applies to every \(x\) in the slice, including nonnative candidates. On the ordinary sheets, \(v\) consists of \(N=4n\) disjoint three-cycles. Since \(x\) inverts \(v\), it permutes these triples. Consider one cycle of \(k\) triples under this permutation. Its \(3k\) sheets form a single orbit of \((v,x)\). Each of \(x\) and \(v^{-1}x\) induces that same \(k\)-cycle on triples, so each has at most three cycles on this orbit. Planarity requires
\[
 C(x)+C(v^{-1}x)=2k+2.
\]
Thus \(k\le2\). For \(k=2\) both permutations must consist of three transpositions on the orbit. For \(k=1\), a permutation inverting a three-cycle is a transposition. Consequently \(x^2=1\) on all sheets. Conversely if \(x^2=1\) in this slice, both orbit types meet the planar equation, since \((v^{-1}x)^2=1\). Thus the single marginal planarity test is exactly involutivity.

Given the sole variable conjugate \(u'\), form \(B=\langle u,v,u'\rangle\). For an admissible involution, conjugation interchanges \(u,u'\) and inverts \(v\). It normalizes \(B\) and fixes \(e\), so the \(B\)-orbit of \(e\) is preserved by the transitive completed group. Thus \(B\) is transitive. The image \(x(e)=e\) and the three prescribed generator images determine \(x\) on all sheets. Conversely, discard an intransitive \(B\); otherwise propagate that one fixed image through the three generator arrows and reject inconsistencies. A consistent bijection intertwines the arrows and squares to the identity because its square commutes with transitive \(B\) and fixes \(e\). The reconstructed connector can now be submitted to the native six-return group test. There is exactly one successful connector or none among the \(|J|\) conjugators in a named fibre. On successful named \(u'\) the action of \(J\) is free, since a stabilizer commutes with \(B\) and fixes \(e\). This proves the mass formula. Forgetting colours and shores costs at most 48 by propagation in a connected table of \(2d\) tetrahedra, proving the upper inequality of (1).

## Exact inventory before the six-return test

The planar connectors have an elementary description. Pair some of the \(N=4n\) face triples, choosing one of three reversing identifications per pair. On every remaining triple choose one of its three transpositions. Each gives one involution and all occur. Thus before testing transitivity the exact count is
\[
 T_n=\sum_{k=0}^{2n}\frac{(4n)!\,3^{4n-k}}{(4n-2k)!\,2^k k!}.
\]
Put \(T_0=1\). On the \(n\) retained tetrahedron components make an edge for every paired pair of triples; invariant triples do not connect components. This graph is connected exactly when the completed action is transitive. Its component at the marked tetrahedron gives the recursion
\[
 D_n=T_n-\sum_{i=1}^{n-1}\binom{n-1}{i-1}D_i T_{n-i}.
\]
Every one of these \(D_n\) named planar transitive connectors has a different \(u'\), by the based propagation proof. There are \(n^{2n}\exp(O(n))\) such connectors: for the upper bound choose the paired subset, then one of at most \((4n)^{2n}\) matchings and exponential phases. For the lower bound use the connected ordinary pairings in the [native count](the-connected-native-transversal-in-the-symmetric-conjugate-sum.md). Hence the required relative saving among the \(D_n\) is \(n^{-n}\exp(O(n))\). The exact threshold is equivalently expressed by (1).

The extreme centralizer in the [fibre moment estimate](return-cycle-tails-in-every-symmetric-conjugator-fibre.md) occurs here: \(C(v,v^{-1})=C(v)\). A uniform second conjugate is \(v^{-1}\) with probability \(3^{4n}(4n)!/(12n)!=n^{-8n}\exp(O(n))\). Despite that rarity, the slice retains all original sphere inputs.

The [verifier](verify_inverse_conjugate_slice.py) checked the fixed-pair isomorphism, based reconstruction and recognized topology on eight sphere and nonsphere fixtures. It also exhausted all 1,944 conjugators inverting \(v\) at \(n=1\). Exactly 270 pass the planar equation and give 270 distinct \(u'\). Regina recognized 162 sphere tables among them. Grouped by zero, two or four invariant face triples, the sphere counts were 15, 66 and 81. These are named inputs in this slice; at \(n=1\) the retained pair has trivial centralizer.

## The remaining test on a graph, including invariant triples

Delete the marked sheet, undoing the same elementary insertion for every connector in the slice. Contract the simply connected three-colour complexes for the regular tetrahedral components of \((u_0,v_0)\). Keep an arrow \(g_i\) from the tetrahedron of sheet \(i\) to that of \(x(i)\). Each cycle of \(x,v_0^{-1}x,u_0^{-1}x\) reads the product of these arrows in its cycle order. The fixed colours cost no letters.

The first two families can be eliminated exactly. Both permutations are involutions, so their two-cycles give \(g_{xi}=g_i^{-1}=g_{v_0^{-1}xi}\); at a singleton the corresponding arrow is killed outright and the same equality holds. Hence \(g_j\) is constant on every \(v_0\)-triple. The two triples of a pair carry inverse arrows. An invariant triple contains an \(x\)-fixed site so its arrow is the identity. Conversely these rules imply every relation in the first two families, including those at singletons. The remaining arrows and endpoints are exactly the edges of the graph on tetrahedra above.

Choose a spanning tree and give its edges the identity. For \(k\) paired pairs of triples the other \(r=k-n+1\) edges freely generate. For each cycle of the single permutation \(u_0x\), read these letters or their inverses on paired triples and skip invariant triples. The sphere test is precisely normal generation of \(F_r\) by these words. In particular every connected tree of face pairs gives a sphere for every choice of phases and folds. When \(r=1\) the test is exactly that the exponent sums have gcd one. This derivation works on the original sheets and pays the size in (1) only once.

The [exact enumeration by graph rank](count_inverse_slice_face_pairs.py) gives the following complete second slice. Its size parameter 2 refers to the source tetrahedron components, so the promoted sphere tables have 50 tetrahedra. Rank zero uses the free presentation directly, rank one uses the gcd, and higher ranks use presentation simplification, integral abelianization and sphere recognition if needed.

| Free rank before final returns | Connected named connectors | Sphere connectors |
|---:|---:|---:|
| 0 | 34,992 | 34,992 |
| 1 | 122,472 | 43,128 |
| 2 | 93,312 | 13,104 |
| 3 | 7,776 | 948 |
| **Total** | **258,552** | **92,172** |

Dividing by \(|J|=12\) gives an exact restricted sum of **7,681**. At the first size the same graph presentation independently reproduces the 162 positive direct recognition results, with identical counts at each rank.

At the third size the [enumeration by face-pairing orbits](count_inverse_slice_support_orbits.py) exhausts the slice. The face symmetries form \(A_4^n\rtimes S_n\) and lift to relabellings of the unpromoted regular flag components. Count phases on one representative and multiply by its actual orbit size. The final division still uses the marked centralizer \(|J|\). This calculation reproduces the first two inventories and checks all three connected totals against the recursion for \(D_n\).

| Free rank | Connected named connectors at \(n=3\) | Sphere connectors |
|---:|---:|---:|
| 0 | 34,012,224 | 34,012,224 |
| 1 | 181,398,528 | 55,465,344 |
| 2 | 281,545,632 | 27,638,496 |
| 3 | 124,711,488 | 5,090,688 |
| 4 | 6,928,416 | 355,104 |
| **Total** | **628,596,288** | **122,561,856** |

Here \(|J|=288\), so the third restricted sum is **425,562**.

For every \(n\ge2\) the entire rank-zero contribution is
\[
 L_{n,0}=3^{3n+1}(n-2)!\,4^n\binom{3n}{n-2},\qquad
 \frac{L_{n,0}}{|J|}=\frac{36\cdot9^n}{n-1}\binom{3n}{n-2}.
\]
A labelled tree with degrees \(d_i\) has \(\prod_i(4)_{d_i}\) face assignments, using falling factorials, and \(3^{3n+1}\) choices of phases and folds. In the Prüfer code vertex \(i\) appears \(d_i-1\) times. Since \((4)_{k+1}/k!=4\binom3k\) for each multiplicity \(k\), summing over words of length \(n-2\) gives the formula. It verifies the rank-zero entries independently and has exponential base \(243/4\) per source tetrahedron in the restricted sum.

For any fixed finite target group, the moments of its homomorphism count weighted by the number of final return cycles have a [face inventory formula](finite-group-moments-on-the-inverse-conjugate-sphere-slice.md) on this entire slice. It includes the folded contributions and uses polynomially many arithmetic operations at fixed palette and group.

A sufficient lower-bound construction now accepts [prescribed normal-generating walks on abstract graphs](normal-generating-walks-on-the-core-of-a-face-pairing.md). At most three inserted tetrahedra per edge realize any requested partial matching with fewer than three through strands. The calculation also gives [all sphere-producing self-pair phases on the looped cycle](all-loop-phases-on-the-maximal-rank-sphere-ring.md).

The [fixed-rank count](fixed-rank-asymptotics-of-the-symmetric-conjugator-sum.md) gives the order of the full sphere contribution at each fixed graph rank, the proportion passing the group test there, and an exact two-parameter lower subfamily before any limiting operation.

The [uniform crossing-phase ring](a-catalan-count-for-all-finite-positive-triangle-matchings.md) has an exact Catalan-restricted finite-group count. Its proof also bounds [all cyclic-power two-word fillings of the free mother group](fixed-betti-bounds-for-cyclic-power-schreier-fillings.md) at any fixed first Betti number.

Cutting a bridge factors the success test through two internal groups and at most one mixed relation. Bounding successful bridgeless tables exponentially would bound this entire slice exponentially. A cyclic cut also gives an exact cyclic quotient and requires a strand of winding one in absolute value. At two source tetrahedra the contributions by the number of joining face pairs are 5,520, 1,980, 180 and 1. [Bridge reduction](splitting-the-inverse-conjugate-sum-at-a-bridge.md) · [Cyclic quotient and finite check](winding-at-a-cyclic-cut-of-the-inverse-conjugate-sum.md)
