# Splitting a commutator return in the five-generator mother

Use rightmost-first permutations. For each prescribed word take its first closed lift on each cycle, based by a path in the Schreier graph. Call a transitive action passing when the normal closure of these returns is the entire point stabilizer.

In the [five-generator mother chart](two-coherent-native-stems-with-prefix-conjugated-increments.md), impose identity monodromy for the two words at the first change of matching. Their singleton returns impose the actual relations `g1=h^-1` and `j=h`. Put `u=h²g2` and `v=h g2^-1 g3`. The next two return words are `u,h^-1 u h`. The last two are `v` and a cyclic conjugate of `u^-1 h u h^-1 v`. These are invertible changes of free generators. With `x=u^-1, y=h`, the mother and its return words are exactly

    F(x,y,v)       x, y, v, Cv       C = xyx⁻¹y⁻¹.

A passing degree-d action gives an unmarked sphere with 24d tetrahedra. A native action has at most 24 projections to the five-generator chart, and an unmarked output at most 24(24d) native readings. [Inverse multiplicities](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md)

## Exact fibre over a transitive pair

Fix the actual permutations x,y on d named cosets, with ⟨x,y⟩ transitive. Let U(x,y) be its filled stabilizer for x,y,C. The number of permutations v for which the four-word action passes is

    1[U(x,y)=1] · ∏ Cat(|O|),     O ranging over cycles of C.

Dividing the count by the order of the common centralizer of x,y gives a lower bound on simultaneous-conjugacy classes. This order is at most d because an equivariant map is determined at one coset.

Introduce z=C and split the group as F(x,y) *_{⟨C⟩=⟨z⟩} F(z,v). The left vertices of the induced incidence graph are the ⟨x,y⟩-orbits, the right vertices are the ⟨C,v⟩-orbits, and the edges are the C-cycles. One obtains this decomposition by giving the two sides their own copies of the cosets and attaching each cyclic z-walk to the corresponding C-walk with a cylinder. The returns x,y are left vertex relations and v,zv are right vertex relations. Killing all vertex groups leaves the free group of the incidence graph. Success therefore forces a tree. With one left vertex every right vertex has degree one, so v preserves each individual C-cycle.

On a right orbit of size l put a=v⁻¹ and b=vz. Then ab=z and filling a,b is the prescribed filling of v,zv up to inversion and conjugacy. The incidence graph of a,b has one edge per coset and one vertex per cycle of either permutation. Its cyclic successor orders give one boundary walk per cycle of ab. Algebraically, splitting each coset into two copies joined by an edge and contracting each filled monochrome cycle gives exactly this graph. Its free rank is l+1−c(a)−c(b). Here there is just one boundary, whose word traverses every edge twice with opposite signs. Killing this z-return changes none of the abelianization. The resulting lattice is a quotient of the full filled stabilizer, by killing all other vertex groups and edge words. Thus success forces rank zero. Conversely, a tree incidence graph has trivial group already before imposing z. Attaching one such group on each orbit kills precisely the C-returns on the left. This proves both directions for the full group.

For the exact count, tree factorizations ab=z on one specified labelled cycle are rooted ordered trees with l edges. Root at the a-end of the distinguished first edge, colour by distance parity, and use the two incidence rotations for a and b. The contour gives the edge order ab, so its first label determines all labels. The parenthesis words of rooted ordered trees give Cat(l)=binom(2l,l)/(l+1). The choices on the different orbits are independent.

For example take 2m vertices of a path, with x,y interchanging endpoints of alternate edges and fixing unmatched vertices. Their own first returns reduce the Schreier presentation to the path. Their product is a full cycle, so C=(xy)² has two m-cycles. The common centralizer is the order-two group of colour-preserving path symmetries. This gives at least Cat(m)²/2 passing action classes on the same 2m cosets before forgetting the native projection.

## Allowing disconnected pairs

Let A(d) count passing transitive degree-d pairs for x,y,C and B(d) passing transitive triples for x,y,v,Cv, both modulo simultaneous conjugacy. For an absolute K,

    A(d) ≤ B(d) ≤ Kᵈ max ∏ A(dᵢ),     d₁+⋯+dₖ=d, all dᵢ≥1.

For the lower bound take v=1. For the upper bound the orbit-incidence graph is still a tree. Killing all edge words and all other vertex groups gives each capped vertex group as a quotient. Each left vertex is consequently a passing pair. At a right vertex the incidence rotation of a,b has genus zero. Indeed if it has e edges, n vertices and f boundary walks, the cycle space has dimension e−n+1 and the oriented boundaries sum to zero, so its capped first Betti number is at least e−n+2−f. The Euler characteristic n−e+f of the connected closed orientable rotation map is at most two. Triviality forces equality. Rooted plane maps with e edges have an exponential code. Retain a rooted plane spanning tree, mark the positions of the other half-edges in its contour and give their noncrossing pairing. The two vertex types and root corner need at most exponentially many extra markings.

Root the incidence tree and each vertex chart at a coset. The named generators of a connected rooted chart order the cosets by first discovery, hence canonically order its C-cycles and choose a first coset on each. Specify the parent port at each nonroot node and list its children in port order. The resulting ordered tree has at most 2d nodes. Each cyclic identification of length l now needs only one phase from l choices. Their product is at most 2ᵈ because the edge lengths sum to d. Rootings and parent-port choices likewise cost exponentially in the sum 2d of the vertex sizes. The ordered tree, the ordered compositions of d on the two shores, the local charts and the phases reconstruct the action. This proves the upper bound without requiring a sufficiency criterion for the disconnected pair.

## A factorial fibre when the mother rank can grow

Replace the right return words by v₁,…,vᵣ,Cv₁⋯vᵣ in the free mother of rank r+2. In the path example put r=m−1. On the first C-orbit choose any ordered factorization of C⁻¹ into r transpositions. On the second orbit fix a star factorization of its C⁻¹ with a specified centre. Take vⱼ to be the product of the transposition in position j on each orbit.

There are exactly m^(m−2) inputs for m≥2. The edges of a factorization of a full cycle into m−1 transpositions form a labelled tree by transitivity. Conversely every ordering of a tree's edges multiplies to a full cycle, since every new edge merges components. The (m−1)! full cycles occur equally often by conjugacy. Counting trees by Prüfer words gives the formula. For the star, multiplying the centre-leaf transpositions in order reads off the leaves of the resulting cycle, so the prescribed cycle determines an ordering.

Every input passes. On a right orbit the singleton last returns eliminate z using the product of the transpositions. Each factor's singleton and length-two returns leave exactly one ordinary edge per transposition of that orbit. This is a tree, so the right group is trivial and the cyclic attaching word dies. The left pair passes after imposing these cyclic words. The total number of moved coset incidences is only 4(m−1).

The star is fixed throughout this family. Each star leaf identifies one factor by its restriction to the second orbit, even if external generator names are erased while their paired cycle supports are retained. The common centralizer of the path has order two. Consequently there are at least m^(m−2)/2 joint records of the path and the unordered collection of double transpositions. The datum with factorial growth is which first-orbit transposition shares a generator with which star leaf. The fixed-rank transfer above applies to one extra generator. A recoverable fixed-mother realization of these paired factors on o(m log m) cosets would prove the requested lower bound.

In fact the free choice can be confined to **one matching on one fixed path**. Use a path on m vertices for the first factor tree. List its odd-numbered edges first, followed by the even edges in a fixed order. The product is a full cycle by the successive-merger argument, and a single relabelling makes it the prescribed cycle. The odd edges are pairwise disjoint, so all floor(m/2)! orders have the same product, with the same actual edge set and the same final even factors. Their assignments to the fixed star leaves are different. This thinner family still has logarithm of order m log m and only 4(m−1) moved incidences. The [four-cycle registration](registering-two-transpositions-by-one-four-cycle-in-the-pure-mother.md) gives a linear-cost fixed-mother test for one way of storing those assignments.

The [verifier](verify_split_commutator_returns.py) reads the original eight native words independently. On paths with 2, 4 and 6 cosets, 1, 4 and 25 permutations respectively give zero filled mod-two homology. It also checks the product and full mod-two relation rank of every growing-rank input at m=2,3,4,5. The tree arguments above establish the nonabelian assertion.
