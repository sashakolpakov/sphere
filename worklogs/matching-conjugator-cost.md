# The geometric cost of conjugating a matching

Use fully meshed disk tangles on ordered sites, with fixed lateral boundary and disjoint proper strands. The cost p(σ) counts all tetrahedra. A disk tangle can be used in the sphere cylinder with a spare axial product strand at linear cost, and conversely. End charts can be standardized with the collars over the two half-disks. [Disk convention](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

Write J for the permutation exchanging each consecutive pair of 2m sites. If M is a perfect matching, also write M for its fixed-point-free involution. Let g(M) be the minimum cost of a tangle taking its pairs to consecutive pairs, with both the pair order and the order inside each pair free. In permutation coordinates the minimum ranges over τ satisfying τMτ⁻¹=J. Given one solution τ₀, the full solution set is C(J)τ₀ = τ₀C(M), where C(J) is the wreath product C₂ wr S_m. Left multiplication by C(J) reorders the target pairs and flips their ends.

Choose one representative in each pair, let L be those sites and R the others. Number each subset in its original increasing order. The pairs give a bijection σ from the m ranks in L to the m ranks in R. There is an absolute constant K such that for **every** choice of representatives

\[
 p(\sigma)\le K(m+g(M)),\qquad
 g(M)\le K(m+p(\sigma)),\qquad
 p(M)\le K(m+g(M)),\qquad
 p(\sigma)\le K(m+p(M)).
\]

A tangle can be restricted to a chosen subset of its strands. Retain its entire mesh and forget the other strands. At each end, keep the surviving sites in order and coarsen the unused slots with a disk collar cut along the diameter. Cone the boundary of each half-prism, with the active sites running vertically through its diameter rectangle. The cost is linear in the old end mesh. Reflection implements the inverse permutation at the same cost. These operations allow knotted strands.

Given a grouping tangle τ, stack it with a simultaneous adjacent exchange in each consecutive pair and then the reflection of τ. The middle layer uses one private constant-size disk per pair and a linear exterior. The composition carries M, proving the third inequality. Restricting a tangle for M to L gives the last inequality and hence the first one after changing K. Conversely stably separate L and R by a single binary partition, retaining the original order within each list. Leave L fixed and use a reflected copy of a tangle for σ on R, in a separate disk. Interleave the two lists stably. Consecutive sites are now the required pairs. Both partitions have linear cost. [Binary partition mesh](variable-degree-theta-telescope.md#the-actual-three-dimensional-port-charts)

## A uniform coupling and an exact counting criterion

Choose L uniformly among the m-subsets and σ independently uniformly in S_m. Pair site i of L with site σ(i) of its complement. Every matching appears exactly 2ᵐ times, once for each orientation of its pairs, so M is uniform. The inequalities above hold on this coupling without conditioning on an exponentially rare arrangement of endpoints. In particular the lower-tail probabilities of g(M) and p(σ) dominate each other after replacing a threshold u by K(m+u). Expected sublogarithmic cost per site for one of these two laws is equivalent to the same estimate for the other.

Write S_n for the number of uncoloured unoriented three-sphere tables at exactly n tetrahedra. Then

\[
 \limsup_n\frac{\log S_n}{n}=\infty
 \quad\Longleftrightarrow\quad
 \exists C:\quad
 \limsup_m \frac{\log((2m-1)!!\,\Pr[g(M)\le Cm])}{m}=\infty.
\]

In one direction use the marked expander telescope with a fixed number of six input slots, vary one numbered matching, and keep the other transports fixed. Its bounded-size colour encoding recovers every numbered input in an uncoloured sphere at O(m+g(M)) cost. Pigeonholing the sizes costs only their number. Conversely the Euler circuit in a sphere's tetrahedron dual supplies a numbered matching on 2n sites, with p(M)=O(n) and at most 24ⁿ6²ⁿ sphere inputs per matching. Both constants are absolute. The coupling also gives the equivalent expression m! Pr[p(σ)≤Cm] in place of the displayed numerator's count, since (2m−1)!!/m! is between 1 and 2ᵐ. The fixed linear budget in this criterion remains essential. [Euler extraction and counting loss](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port) · [Injective telescope](primitive-expander-seed-covers.md#sphere-realization-of-the-whole-imprimitive-tower)

## One-bit involutions

Take the numbered sites to be all n=2ʰ bit strings in binary order. Restrict M to perfect matchings of the h-cube. There are (h/e · (1+o(1)))^(n/2) such matchings. Choosing all even-parity sites for L makes the opposite-bank bijection particularly concrete. Project each side onto its h−1 high bits, which is a bijection preserving increasing order. The resulting σ is precisely a permutation of the smaller cube that fixes each address or changes exactly one bit there. Conversely every such σ specifies a unique cube matching, since the deleted bit is forced by parity. [Perfect matching estimate](https://eccc.weizmann.ac.il/eccc-reports/2008/TR08-087/index.html)

The whole family has a grouping construction of size O(n log(h+1)), using the coordinate of each matched edge. Stably sort the full list of sites by that coordinate with binary partitions. For a fixed bit i, split its sorted class into consecutive dyadic parents of length 2^(i+1) in the original address space, omitting empty parents. In each nonempty parent the selected low and high halves consist of exactly the same suffixes in exactly the same order. Interleave the two halves stably in a private interval disk to put the corresponding pairs consecutively. The sum of the interval sizes is n. Thus the telescope already gives that many pairwise distinct closed spheres, with the stated tetrahedron budget. A family of exp(Ω(n log h)) assignments whose grouping costs o(n log h) would give the superexponential result. Each matched pair in this test differs in exactly one coordinate; that coordinate may vary from pair to pair. Whether the cost saving is possible remains open.

## A fixed linear-size transport conjugated by edge colourings

Let d grow, put s=2ᵈ and take the least power of two k≥4d. At each vertex v of Q_d use a block of sites (v,j,b) with 0≤j<k and b∈{0,1}, in that order. There are N=2sk sites. Colour the edges of Q_d from the k named colours, requiring distinct colours at each vertex. A greedy step forbids at most 2(d−1) colours. Hence there are at least (k/2)^(sd/2) distinct colourings.

Initially pair the two b sites in every (v,j). For an edge vw of colour j, replace the pairs at (v,j) and (w,j) by the two matches (v,j,b) to (w,j,b). Properness makes the replacements disjoint. All matches flip one bit of the full address. Every edge colour is read from the resulting numbered involution, since there is exactly one slot coupling v to its specified neighbour w. This gives exp(Ω(N log d)) distinct matchings with just one used colour on every edge of the fixed high cube.

There is a common involution M₀ obtained by using colour i for dimension i, 0≤i<d. Its port costs O(N). Group by slot j instead of vertex v by transposing the s-by-k array of two-site packets. In an active slot i interchange the two consecutive halves of each dyadic address parent of width 2^(i+1). Such half-block exchanges are a stable two-class shuffle, independently in disjoint intervals, costing O(s) for the slot. Keep the b order. On an inactive slot interchange b locally. Return by the fixed transpose. The mesh of the transpose is linear in N, including both end disks. [Grid transpose and additive cabling](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

For a colouring choose a permutation φ_v of its k slots at every vertex, sending each canonical direction i to the colour on the incident i-edge. The k−d unused values are free. Write Φ(v,j,b)=(v,φ_v(j),b). Then M=Φ M₀ Φ⁻¹. Conversely a tuple of such block permutations gives this construction whenever φ_v(i)=φ_(v⊕e_i)(i) for every i-edge. Minimizing over the completions of the unused slots and putting the local ports in disjoint interval disks gives p(M) ≤ K(N + min Σ_v p(φ_v)). Parallel copies for b have bounded width.

The global connector incurs no factor growing with d. One may instead use any geometric conjugator, including ones that change the vertex blocks. Multiplying Φ on the right by any element centralizing M₀ preserves M. Thus the register is an explicit family of cosets with a cheap reference involution. Each distinct colouring gives a different uncoloured sphere by the numbered telescope injection at the indicated cost.

Under the uniform distribution on proper k-colourings the d ordered incident colours at one specified vertex are a uniform injection [d]→[k], by global symmetry of the colour names. The missing estimate is a simultaneous cheap conjugator on enough of the proper colourings. The individual generic slot routers give O(N log d), at the scale of the logarithmic count.
