# Fully cubic wave-free sphere diagrams in every genus divisible by four

For every d≥1 there is a complete genus-4d Heegaard diagram of S³ having connected incidence graph, three crossings on every curve of both colours, and no wave on either side. These are cyclic branched covers of a single doubly pointed genus-four sphere diagram. The base knot and the branch points can be checked from its twelve crossings. [Genus-four seed and dart numbering](cubic-wave-free-sphere.md)

In the displayed order of the seed's face cycles, mark the interiors of its second and third faces, the cycles with least darts 1 and 2. Put a vertical arc through each in the compression manifold X. Since the seed is complete and spherical, X is S³ with two open balls removed. In each capping ball join the two endpoints by a trivial proper arc. This closes the two vertical arcs to one knot K.

## The exterior group

Use the compression presentation by the bipartite curve-incidence graph. Name the twelve edges 0 through 11 in the occurrence order of the four words Xzz, YWW, zXY, wXY. Orient them from the first-colour curve to the second-colour curve. Collapse the tree with edges 0,1,3,4,6,8,9. Name the oriented cotree edges 2,5,7,10,11 respectively A,B,C,D,E. In the table an inverse edge of the tree has already disappeared. All words are cyclic; reversing a face gives its inverse. [Incidence graph and return relations](cubic-peripheral-amalgam.md#the-exact-group-of-the-compression)

| Least dart as listed in the seed | Face word | |
|---:|---|---|
| 0 | C⁻¹A⁻¹ | fill |
| 1 | E B E D⁻¹ | drill |
| 2 | C B⁻² D⁻¹ C A⁻¹ | drill |
| 4 | D A² | fill |
| 7 | B E⁻¹ | fill |
| 16 | D E⁻¹ C⁻¹ | fill |

An explicit rule reproduces the table. Start at a dart h in a listed face. Traverse the edge with index ⌊h/2⌋ forward, then ⌊s(h)/2⌋ backward, and replace h by r(s(h)). Iterate through the face, delete tree edges and take a cyclic origin. This follows the alternating first-disk and second-disk paths of the incidence presentation.

Drilling the selected proper arcs omits exactly their face relations. The four filled words imply C=A⁻¹, B=E, D=A⁻² and D=CE, so B=E=A⁻¹. These single-letter eliminations leave the infinite cyclic group on A with no remaining relation. Capping each side with a ball containing a trivial arc preserves the exterior group: the annulus on its boundary sphere maps isomorphically on π₁ to the exterior of that trivial arc. Thus π₁(S³ minus K) is infinite cyclic, and the classical unknot characterization gives that K is an unknot. [The unknot group characterization](https://stanford.edu/~sfh/knot.pdf#page=68)

## Lifting both cut systems

Take the connected cyclic degree-d cover of S³ branched fully along K. Its covering space is S³, as follows from the rotation model of the unknot. The splitting surface meets K in the two marked points. Its cyclic branched lift is connected of genus 4d by Euler characteristic. Each compressing disk misses the knot and lifts to d disks, each boundary mapping with degree one. Cutting and capping on each side lifts the corresponding cut sphere with its two marked points; that sphere has a connected sphere lift. Thus each set of 4d lifted meridians is complete. Each lifted curve has its original three crossings.

Each cut-sphere Whitehead graph is now an unbranched graph cover of the corresponding original graph because the branch points are in open faces. It is connected: equivalently, the preimage of each complementary disk on the cut sphere is a union of disks, whether the disk contains zero or one of the two fully ramified points. Filling those disks yields the connected covering sphere, so the preimage graph is connected. The base graphs are loopless and bridgeless. Every base edge on a simple cycle has each of its lifts on a simple cycle, by lifting the entire cyclic subgraph. The resulting connected cubic graphs are loopless and have no bridges, hence have no cut vertices. Every complementary face therefore has a simple boundary, and neither system admits a wave. Connectivity of either Whitehead graph also implies connectivity of the curve-incidence graph.

The argument excludes an algorithm that requires a wave as its first operation even in arbitrarily large fully cubic genus. Complementary pairs behave differently. In any connected complete fully cubic diagram of a mod-two homology sphere of genus greater than one, the signed intersection matrix modulo two is invertible and therefore has a determinant matching of odd entries. Three crossings between the same two curves would isolate that pair as a whole incidence component. Every matched pair must therefore meet exactly once. This pairs all the meridians into complementary pairs, including in the examples above. Crossings between different matched pairs remain, so this matching supplies no bound on an iterated destabilization or on the number of diagrams.
