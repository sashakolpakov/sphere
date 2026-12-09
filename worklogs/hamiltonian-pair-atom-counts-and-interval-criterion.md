# Exact rooted sphere-atom counts with a Hamiltonian colour pair

An atom here means a connected native four-coloured bipartite table with no two-edge cut of ANY colours. Counts retain the four colour names and a black root chamber. This differs from a relative atom notion that permits cuts in two protected colours.

Fix the Hamiltonian pair I,A, normalize I=id, and use the root to set A=(0,...,s-1). The two other permutations B,C are independently noncrossing relative to A. These are exactly the native spheres with this specified Hamiltonian pair, with the root fixing their cyclic numbering.

## The exact interval test

Every two-edge cut in a proper bipartite four-coloured graph is monochromatic. Indeed, for a shore with b black and w white vertices, the number of outward black ends minus outward white ends is b-w in each colour. At least two colours have no cut edge, so b=w. Every colour contributing an edge must therefore contribute at least two. A cut of size two uses only one colour.

The I,A Hamiltonian circuit survives deletion of any B or C edges, so a two-edge cut must have colour I or A. Deleting two edges of that circuit leaves two interval paths. The shores are therefore exactly its proper cyclic intervals of even length. In sheet coordinates this gives two tests, over nonempty proper cyclic intervals S of {0,...,s-1}:

    an A-cut exists iff B(S)=S and C(S)=S;
    an I-cut exists iff A^(-1)B(S)=S and A^(-1)C(S)=S.

For the first test the shore contains black S and white S. For the second it contains black S and white A(S). These are necessary and sufficient physical cut tests; they do not infer a cut merely from a disconnected B,C action.

On the alternating Hamiltonian circle, B and C are the two noncrossing perfect matchings. Thus these atoms are precisely irreducible meandric systems: no proper circular interval is closed under both matchings. A circular interval that wraps around the root has a nonwrapping complementary interval, so the customary linear-interval test is equivalent.

## Only h=1,2,4 occurs beyond the two-tetrahedron atom

Let h be the number of unordered Hamiltonian colour pairs. For s>=2,

    h = 1 + 1[B in {I,A}] + 1[C in {I,A}]
            + 1[c(B^(-1)C)=1].                            (1)

For example I,B is Hamiltonian exactly when B=A: a noncrossing permutation with one cycle is the full cycle. Likewise A,B is Hamiltonian exactly when B=I, using c(B)+c(A^(-1)B)=s+1. The same applies to C. The remaining pair B,C is Hamiltonian exactly when its relative permutation has one cycle.

In an atom, if B or C is an extreme I or A, the other must be the opposite extreme. If B=I and C!=A, the noncrossing partition of C has a proper cyclic-interval block, giving an A-cut. The case B=A is the same argument after interchanging the two Hamiltonian colours, or using the complementary noncrossing partition of A^(-1)C. Therefore precisely two atoms, (B,C)=(I,A),(A,I), have h=4.

Let I_s count the fixed-Hamiltonian-pair irreducible systems, and M_s count connected meanders, equivalently c(B^(-1)C)=1. Every connected meander is an atom, since its B,C Hamiltonian circuit survives deletion of any I or A edges. For s>=2 the exact histogram is

    h=1: I_s-M_s;     h=2: M_s-2;     h=4: 2.             (2)

At s=1 there is one atom and all six pairs are Hamiltonian.

## Union over the six Hamiltonian colour pairs

For any fixed pair, weight an atom by 1/h. Summing over the six pairs counts each rooted colour-named atom once, and colour symmetry makes the six weighted sums equal. Hence the union count a_s is

    a_1=1,
    a_s = 6 I_s - 3 M_s - 3,      s>=2.                  (3)

No unrooted automorphism quotient is included in these coefficients.

| s | I_s | M_s | a_s |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 3 |
| 3 | 8 | 8 | 21 |
| 4 | 46 | 42 | 147 |
| 5 | 322 | 262 | 1143 |
| 6 | 2546 | 1828 | 9789 |
| 7 | 21870 | 13820 | 89757 |
| 8 | 199494 | 110954 | 864099 |
| 9 | 1904624 | 933458 | 8627367 |

The independently obtained I_s values agree with [OEIS A006664](https://oeis.org/A006664), which identifies the same irreducible-meandric-system convention and records its composition relation with the Catalan-square series. That relation can supply higher I_s without pair enumeration; the M_s terms remain genuine connected-meander counts.

## Reproducible independent checks

[verify_hamilton_pair_sphere_atoms.py](verify_hamilton_pair_sphere_atoms.py) generates the noncrossing permutations by inserting their largest letter, and checks the Catalan count at each size. Its fast atom test computes the two invariant-interval masks above. Through s=5 it independently deletes EVERY unordered pair of physical edges, including unlike-colour pairs, and checks actual graph connectivity. All 1,990 tables in that range agree with the interval test.

On every surviving atom through s=5, it also counts Hamiltonicity separately for all six relative permutations and checks the simplified formula (1). This added direct check was rerun successfully; its report is /tmp/hamilton-pair-atoms-direct-h.json.

Through s=7 it independently checks B,C Hamiltonicity on every ordered pair, including rejected non-atoms. Every connected meander survives. At s=8,9 it computes Hamiltonicity on the atoms; the all-size proof above ensures this counts all connected meanders. The histogram and the integrality of 6 sum 1/h are asserted at every size.

The completed run used:

    python worklogs/verify_hamilton_pair_sphere_atoms.py --max-size 9 \
        --output /tmp/hamilton-pair-atoms-words.json

It considered 23,639,044 ordered pairs at size 9. These are combinatorial checks of the exact sphere family, not a search for sphere recognition: spherehood of all pairs follows from the [two planar banks theorem](audit-of-two-planar-banks-and-an-intrinsic-melon-enrichment.md).
