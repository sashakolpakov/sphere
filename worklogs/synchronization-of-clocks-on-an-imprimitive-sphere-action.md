# Synchronization of clocks on an imprimitive sphere action

Let a transitive table \(I,A,B,C\) on \(rd\) sites preserve a partition into \(r\) fibres of size \(d>1\). Suppose \(B\) preserves each fibre individually. The other rows can permute the fibres and have arbitrary transport bijections between them. The count below allows the fibre partition and all three rows to vary, up to simultaneous relabelling. It also bounds the inventory with a distinguished, unordered fibre system.

**One full clock per fibre.** If \(B\) is a full cycle on each fibre, every sphere table has an alternating path or an even alternating circuit as its action on fibres. For each given path shape, the number of coloured sphere tables is between \(\operatorname{Cat}_d^2/(2d)\) and \(\operatorname{Cat}_d^2\). On a given circuit shape there is exactly one. In particular, arbitrarily many synchronized full clocks give an entropy bound independent of the number of fibres.

**Several clocks per fibre.** Write \(s_i=c(B_i)\) for the number of cycles on fibre \(i\). All transitive tables with three planar pair maps in this sector, on fixed \(r,d\) and with \(\sum_i s_i=S\), have
\[
  \log(1+\#\text{tables})=O\!\left(\min\{d+S\log(2+d),\;rd+(rd-S)\log(2+d)\}\right).
\]
In particular, the inventory is at most exponential in \(rd\) for bounded \(d\), and whenever either the average number of cycles or the average transposition length per fibre is \(O(d/\log(2+d))\). The fibre action can branch, and some individual fibres may lie arbitrarily far from the average.

### Local transposition budget

The planar test for \(A,B\) on a union of fibres is \(c(A)+c(B)+c(A^{-1}B)=\#\mathrm{sites}+2k\), where \(k\) counts components on that union. Consider one cycle of the induced \(A\) on fibres, of length \(l\). Both \(A\) and \(A^{-1}B\) pass through these fibres in one cyclic order or its inverse. Their cycle counts are the numbers of cycles of their first returns \(M,N\) on one fibre. For \(|P|=d-c(P)\) this gives the exact equation
\[
              \sum_{i}(d-s_i)+2k=2d-|M|-|N|.                 \tag{1}
\]
When every \(s_i=1\), it gives \((l-2)(d-1)\le0\). The same conclusion \(l\le2\) holds whenever all \(s_i\le d/3\), since three summands would already give \(2d\) before adding \(2k\). Apply the argument also to \(C,B\). The connected two-colour diagram on fibres now has at most one incident transposition of each colour at a fibre. It is an alternating path, including a single vertex, or an even alternating circuit, including two parallel edges.

For paired fibres \(i,j\) let \(f:i\to j\) and \(g:j\to i\) be the two arrows of the transporting row. With products acting from the rightmost factor first, the two returns on \(i\) are \(M=gf\) and \(N=f^{-1}B_jg^{-1}B_i\). Thus
\[
    f^{-1}B_j f=N B_i^{-1}M, \qquad g=M f^{-1},\qquad
    |M|+|N|=s_i+s_j-2k.                                      \tag{2}
\]
In particular two full clocks are inverse under the physical transport, which itself is involutive on their union.

### What the two ends retain

Choose a base end on a path and identify all fibres by their successive forward arrows. Normalize the first full clock to a numerical cycle \(R\). All internal transports now have identity coordinate bijections and the clocks alternate \(R,R^{-1}\). At the two ends, the rows fixing those end fibres can be independent permutations. Each is noncrossing, with its induced cycle orders, in the local full clock by Euler's formula for the corresponding pair map. This proves the upper count.

Every pair of such end choices works. In the \(A,C\) incidence graph the internal transpositions are valence-two vertices. For each of the \(d\) coordinates they form a separate path from one end permutation to the other. Suppressing the valence-two vertices gives the two opposite drawings on one named circle. On each side put the stars of the associated noncrossing permutation in its own disk. At the initial end read its row positively if it is \(A\), negatively for \(C\). The required signs at the other disk give the reverse sense on the common numerical circle: with an odd number of fibres the two fixed rows have different colours and the local clocks agree, while with an even number they have the same colour and the clocks are opposite. This verifies the third planar test, also for a single fibre.

The [triangle presentation as a cone over the retained incidence graph](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md#a-forest-retained-pair-and-the-remaining-independent-edge-matches) now computes the group. Its target graph \(Y\) has a vertex per \(A,B\) or \(C,B\) component and an edge per full \(B\)-clock. Along a path, \(Y\) is a tree: its internal vertices correspond to the inter-fibre transpositions and its endpoints to the two fixed ends. The cone on each connected component of the \(A,C\) incidence graph imposes relations on the tree group, which is already trivial. Thus each pair gives an actual sphere. A conjugacy is determined by the image of the initial fibre (at most two choices for a path isomorphism) and a rotation of its full clock (at most \(d\) choices), with all other identifications forced. The full clocks themselves specify the fibre system. This proves the lower count, and forgetting the three row names and tetrahedron shores costs at most the usual factor 48.

On a circuit, omit the final transport when choosing fibre coordinates. Equation (2) says its forward bijection is a rotation of \(R\), call it \(T\), because the circuit has even length; all its orbits have length \(e=\operatorname{ord}(T)\). Here every \(A,C\) incidence component is an alternating polygon. The map to \(Y\), itself one circuit, takes that polygon once through every fibre per turn of the transport. Its degree is \(e\) up to orientation, including on two-fibre circuits. Consequently the cone presentation is \(\langle u\mid u^e\rangle\). The identity transport is the unique spherical choice. Pair planarity in this case is immediate from the parallel-edge drawings and the polygons.

### Counting the mismatch at several clocks

First encode the base pair \(a,c\) induced on the fibres. It is transitive. Every cycle of an induced row permutation lifts to at most \(d\) cycles, including for \(A^{-1}C\). With \(o\ge1\) the number of upstairs \(A,C\) components, planarity gives
\[
 rd+2o=c(A)+c(C)+c(A^{-1}C)
      \le d\big(c(a)+c(c)+c(a^{-1}c)\big).
\]
The sum on the right inside parentheses exceeds \(r\), hence equals \(r+2\) by the connected orientable map Euler formula. A rooted plane-map code can therefore specify the two induced permutations up to relabelling in \(O(r)\) bits. This also gives deterministic names to the base fibres.

For every induced cycle of either row of length \(l\ge3\), equation (1) implies \(\sum_i s_i\ge(l-2)d+2\), so \(ld\le3\sum_i s_i\). Summing over both rows, the total length of these exceptional cycles is at most \(6S/d\). In the chosen fibre coordinates, specifying *all* their arrow bijections explicitly costs \(O(S\log(2+d))\) bits. Removing those arrows from the connected base graph leaves at most \(1+6S/d\) components. The remaining nontrivial edges arise from induced transpositions and form alternating paths, isolated vertices, or even circuits. The induced singleton cycles are known from the base code. Each retained path/circuit has at most two fixed-row ends carrying internal permutations, including the two possible ends of a single-vertex path.

In each such component choose an initial fibre, specify its \(B_i\) up to conjugacy by its cycle lengths, and use successive forward arrows as the remaining coordinates on a path, opening a circuit by omitting one seam. The initial partitions of \(d\) cost \(O(d+S)\) bits in total. At a subsequent paired edge, record \(M,N\) by shortest transposition words and their two lengths. Equation (2) determines the next clock and the backward arrow. The lengths summed over all paired edges are at most \(2S\) since each fibre has at most two such neighbours. The delimited transposition words therefore cost \(O(S\log(2+d))\) bits altogether, including the \(O(r)\) delimiters. At a circuit seam (2) specifies a conjugacy problem for the last \(f\). It has at most \(d^{s_j}\) solutions because an element of the centralizer of \(B_j\) is determined by one dart image per cycle.

At each fixed end a further permutation \(P\) must make the labelled pair \(P,B_i\) planar. There are at most \(C^d\) unlabelled componentwise planar pairs by the rooted plane-map code with size compositions. For each pair isomorphic to one with specified \(B_i\), there are at most \(d^{s_i}\) choices on the coordinate-labelled sites, by the same centralizer bound. The cost of the end maps summed over the components is \(O(d+S+S\log(2+d))\). This proves the first bound.

For the complementary bound, record the upstairs planar \(A,C\) map as well, with one marked dart in each of its components, for \(O(rd)\) bits. Every component projects onto the transitive base under the equivariant map sending each site to its fibre. The image of the marked dart specifies this entire projection on that component. There are at most \(d\) components, so these extra images cost at most \(d\log(2+r)=O(rd)\) bits. In the resulting named fibres store \(B_i\) as products of in-fibre transpositions, whose total length is \(rd-S\). This proves the second estimate.

### A branching sector that retains every sphere input

The middle range of the bound already includes a universal positive construction. Take any connected sphere table \((I,P,Q,R)\) on \(d\) sites, with \(Q\) fixed-point-free. On two fibres put
\[
 A(0,x)=(1,x),\quad A(1,x)=(0,Px),\qquad
 B=(Q,I),\qquad C=(R,I).
\]
At each old site this splits its \(P\)-arrow with a new site fixed by the other two rows. This is the usual insertion of two tetrahedra joined along the three unchanged face colours along the old fourth-colour edge: a proper 3-dipole insertion, also for a fixed point of \(P\). The moves on distinct arrows can be performed successively. Each output is a sphere. The moved set of \(B\) is precisely the original fibre, and taking first returns of all three rows on it recovers the whole input. Different coloured inputs up to conjugacy therefore give different coloured outputs. For a fixed-point-free involution \(Q\) the average number of clocks is exactly \(3d/4\).

More generally choose a plane bipartite tree with \(r\) edges and distinguish a root edge. Its edge set will index the fibres. Start with the root edge alone. Add each leaf edge by inserting it in the cyclic permutation at its old endpoint and giving it a fixed point in the opposite row. This produces the two permutations on tree edges for the two vertex colours, with the chosen cyclic senses (one may use the inverse sense on one colour). Carry out the insertion at every site of the designated predecessor fibre, always in the indicated row \(A\) or \(C\), and fix the new site in the other two rows. Each is a proper 3-dipole insertion. The resulting induced \(a,c\) are the specified tree rotations. The \(B\)-moved fibre again recovers the whole input by first returns separately in every row. With the flag input every ordinary sphere triangulation is represented at a constant linear cost, with a fixed-point-free row available. Distinct plane base trees may also be read directly: the quotient blocks are recovered by transporting the intrinsic \(B\)-moved fibre under words in the three rows. Thus branching fibre diagrams with any prescribed finite degrees do support arbitrary independently chosen base trees and sphere inputs. They give a linear-size embedding of the original counting question for each fixed \(r\), so resolving the entire middle sector remains as hard as the unrestricted bound. [Flag encoding and coloured inverse](one-variable-cycle-in-the-prime-symmetric-sphere-sum.md)

The [checker](verify_clocks_on_an_imprimitive_sphere_action.py) tests (1) and (2) by direct permutation arithmetic and checks the path and circuit groups against native sphere recognition. It verifies 1,296 distinct pair transports in degree three, recognizes 900 path spheres on up to four fibres, and checks the integral homology and sphere status for 105 circuits of fibre size up to eight. It recognizes all 338 five-fibre branching transfers from connected four-site sphere inputs with the prescribed fixed-point-free row, and checks their exact first-return inverse.
