# Induced flag groups in two exact prime-fibre censuses

Fix the black rotations \(R,V^{-1}\), write the four matchings as \((R,TV,1,T)\), and range over every \(T\in S_p\). Retain a registration if its white graph is a tree, equivalently if \(RTV^{-1}T^{-1}\) has one cycle. The two black trees used here, in zero-based notation, are

| \(p\) | \(R\) | \(V\) |
|---|---|---|
| 5 | \((01)(234)\) | \((12)\) |
| 7 | \((01)(234)\) | \((025)(46)\) |

Each black pair generates \(S_p\). It is transitive of prime degree, and \(R^3\) is one transposition. The graph of conjugates of that transposition is connected by primitivity, so its edge swaps generate \(S_p\). The same reasoning works on the connected white tree, whose first rotation is the same \(R\). The respective joint centralizers are trivial, hence distinct rows of the count represent distinct named unrooted covers, with the shore specified. The associated mother-group action has degree \(24p\), with 24 blocks of size \(p\). The underlying table uses \(2p\) tetrahedra. [Universal tree presentation](a-universal-tree-presentation-for-the-sphere-count.md)

## Exact order for the full flag action

For a named cover, let \(D\le S_4\) consist of the permutations of the four colours realized by a graph automorphism that preserves the shores for an even permutation and exchanges them for an odd permutation. Put \(h=|D|\). For these two trees the exact order of the induced flag group is

\[
                      96\,|A_p|^{24/h}.
\]

To prove this, consider the index-24 free normal subgroup \(K\) of the mother group that acts within the fibres. Its commutator has 24 coordinate epimorphisms onto \(A_p\). Equal kernels imply that their epimorphisms differ by an automorphism of \(A_p\), which is induced by a permutation of the \(p\) letters for both \(p=5\) and \(p=7\). For \(p=5\) one can see this by the faithful action of \(\operatorname{Aut}(A_5)\) on the five Sylow 2-subgroups: if an automorphism fixes the five subgroups, it induces the same action for every element as its image, and the natural \(A_5\) action is faithful. Equality up to conjugation on \([K,K]\) extends to \(K\) since the centralizer of \(A_p\) in \(S_p\) is trivial. The corresponding \(K\)-sets are equivalent exactly when the associated deck transformation lifts, by the graph-cover dictionary. This is the orientation-compatible condition defining \(D\). Thus there are \(24/h\) distinct kernels. On one coordinate for each kernel, the commutator has the full product image by the simple-group subdirect-product lemma. Its remaining coordinates are determined by those representatives. [Independence argument and graph-cover convention](a-single-imprimitive-target-for-sphere-triangulations.md#independence-of-the-24-alternating-factors)

The restrictions of \(K\) itself on two coordinates with the same commutator kernel are conjugate, so an element of its image with only even coordinates is determined by at most \(24/h\) alternating entries. Hence this even kernel equals the commutator image already counted. The signed quotient has order 96: each of \(R,V\) is odd and the block sign has weight two modulo the all-ones vector. Its colour orbit spans two characters over \(\mathbb F_2\), giving four kernel signs and 24 block permutations. In particular \(h=1\) gives the full tree target, up to naming colours. At any given parity of \(T\) the character, hence its signed quotient in the usual fixed transversal, is the same throughout. [Signed quotient on tree shores](a-universal-tree-presentation-for-the-sphere-count.md#rigidity-and-the-fixed-imprimitive-image)

## Counts by flag image

Regina performs sphere recognition on the tetrahedral table for each registration. The two surface genera are computed from the opposite pairs of cycle counts in the four-word presentation. [Surface genus formula](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation)

| Fibre size | \(h\) | Alternating factors | Sphere | Other | Sphere with both genera positive | Other with both genera positive |
|---:|---:|---:|---:|---:|---:|---:|
|5|1|24|20|36|0|36|
|5|2|12|16|0|0|0|
|7|1|24|306|948|72|948|
|7|2|12|18|21|0|21|
|7|4|6|3|0|0|0|

There are 72 and 1,296 two-tree registrations respectively. At seven sheets all 72 successful simultaneous positive-genus cancellations occur with the full flag image. Holding the block character fixed as well, the even \(T\)'s with \(h=1\) alone give 148 spheres and 464 other outputs at seven sheets, or 10 and 18 at five sheets. Thus the same imprimitive permutation image occurs at both answers to the sphere test. These finite counts are per chosen black tree and allow all compatible white trees. They do not measure asymptotic growth.

The [native verifier](verify_prime_flag_image_census.py) computes the deck stabilizer by propagating each potential root image on the connected four-coloured graph. It also constructs the actual \(24p\)-point permutations \(s_0s_1,s_1s_2,s_1s_3\) on oriented local flags. GAP independently checks their generated group order on one representative of every observed pair (deck stabilizer order, sphere outcome), eight direct group computations in total. The routine requires Regina's Python bindings and GAP on the executable path.
