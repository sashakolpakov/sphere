# A wave-free genus-four diagram of the three-sphere

There is a complete Heegaard diagram of the three-sphere in which **all eight curves have exactly three crossings and neither system admits a wave**. The twelve crossings are in minimal position. The diagram has complementary pairs of disks meeting once.

## The signed diagram

Lowercase letters denote inverses. In order A, B, C, D the four oriented cyclic words are

    Xzz    YWW    zXY    wXY

Give position j of word k darts 6k+2j before the occurrence and 6k+2j+1 after it, starting at zero. The before-dart lies on the spot of the signed letter and the after-dart on its inverse spot. The involution s joins every after-dart to the before-dart of the next cyclic occurrence in its word. The opposite-spot involution t swaps the two darts of each occurrence. Use these rotations at the positive spots and the reverse order of their t-images at the corresponding negative spots.

| Spot | Cyclic order |
| --- | --- |
| W | 8, 10, 19 |
| X | 20, 14, 0 |
| Y | 22, 16, 6 |
| Z | 3, 5, 13 |

Writing r for their product including all eight spots, the cycles of the face map that first applies s and then r are

    (0,13) (1,12,23,11,22) (2,15,6,9,19,14,3)
    (4,5,20,8,17) (7,10,18) (16,21).

The graph is connected. Its eight vertices, twelve edges and six faces make the rotation system spherical. Remove the eight spot disks and glue their circles in four orientation-reversing pairs according to t. This gives a genus-four surface with four disjoint curves reading exactly the stated words. The four glued circles give a complete first system. The relations give Z=W=XY, X=Z² and Y=W⁻². Thus XY=1 and the presented group is trivial. Its abelianization implies that the signed intersection matrix is unimodular. Consequently the four disjoint opposite curves are independent in surface homology and form a complete second system. The resulting closed orientable manifold is simply connected and hence is the three-sphere. Each named letter occurs three times across the four raw words. [Cavicchioli–Ruini, classical faithful-embedding criterion, Theorem 10](https://rendiconti.dmi.units.it/volumi/25/07.pdf#page=10)

Reading the positive-spot orders gives the opposite cyclic words, indexed by W, X, Y, Z:

    BBd    DCA    DCB    aac.

Join the inverse of each letter to the next letter cyclically. The first Whitehead graph has the Hamilton cycle W,X,Z,z,x,Y,w,y,W and the second has A,a,C,d,b,D,B,c,A. Both are loopless and 2-connected. In either cut sphere each complementary face has a simple boundary, including possible digons between distinct spots. A face has at most one corner at any given spot. An arc ending twice in that corner is boundary parallel there, whereas a wave requires two distinct corners at the same spot. A bigon between the attaching curves themselves would give a turn from a spot to itself. The curves X and A nevertheless meet once. [Wave definition and genus-two theorem, Greene–Levine §7](https://arxiv.org/pdf/1411.6329#page=28) · [Earlier one-sided construction from Ochiai's diagram](wave-free-three-crossing-diagrams.md)

## Minimum genus with cyclically reduced raw words

Genus four is the smallest genus of a connected diagram with both systems cubic, all raw relators cyclically reduced and unimodular exponent matrix. In genus greater than one a triple edge in the bipartite incidence multigraph would form a whole component. The double edges therefore form a matching of size d. Each endpoint has one singleton edge, and its row or column of the exponent matrix modulo two has just that nonzero entry. Nonsingularity forbids two doubled rows with their singleton entry in the same column, and likewise for doubled columns. Each of the h=g−d undoubled vertices on either side has at most one neighbour among doubled vertices and at least two distinct undoubled neighbours.

If h=1 this is impossible. If h=2 and g≤3, then d≤1, but each of the two undoubled rows needs a third neighbour outside the two undoubled columns, requiring at least two distinct doubled columns. If h=3 and g≤3, the simple cubic graph is the complete bipartite graph on 3+3 vertices and the mod-two matrix has rank one. When h=0 the two matchings form one alternating cycle after each double is replaced by one edge. Cyclic reduction makes the two repeated crossings have the same sign in every relator. The only two determinant terms give absolute value 2^g−1 or 2^g+1, both greater than one for g>1. In genus one a cyclically reduced length-three relator has absolute exponent three.

A reduction requiring an initial wave therefore misses some exact-three diagrams of the three-sphere, even at minimum genus under the cyclic reduction condition. Drilling two of the six displayed faces also gives an unknot exterior, whose cyclic branched covers carry such diagrams in every genus divisible by four. The exponential counting question for all cubic sphere diagrams remains open. [Cyclic branched covers of this diagram](cubic-wave-free-unknot-tower.md) · [Counting reduction for cubic diagrams](cubic-heegaard-count.md)
