# Cyclic relations in five active columns of a fixed tangle cover

Take n rows of six sites in physical order p_i,b_{i,1},b_{i,2},b_{i,3},b_{i,4},f_i, optionally followed by one extra fixed site. The Hall generator a is the full successor cycle. Three independent permutations σ,α,β on the n row names specify t. It sends p_i to p_{σi}, pairs b_{i,1} with b_{αi,4}, pairs b_{i,2} with b_{βi,3}, and fixes the f sites and optional extra site. These give (n!)³ distinct rooted covers of the fixed two-string tangle exterior. The root is p_0. Its branched completion can be a ball only if c(t)+c(R)=d+1, where c counts cycles, d is the degree and R is the other geometric meridian. Call this equality the Euler test.

All (n!)³ unpadded tables have handlebody sources, with genus given by four permutation cycle counts at the end of this note. At most 64ⁿ members pass the Euler test. Within the (n!)²-member family α=β², precisely binom(3n,n)/(2n+1) give balls. Their source groups collapse by using two different equations together around cycles, even when no dependency order can eliminate the remaining letters. Some have a linear minimum directed feedback set and a linear-size strongly connected component, with full alternating or symmetric monodromy. At genus h the unpadded family has at most Aⁿ(n+1)^{3h} members by the [near-forest counting lemma](quadratic-permutation-equations-near-forests.md#low-genus-sources-in-the-full-five-column-model). The bounds concern this specified three-permutation family.

## The actual return group

After the Euler test the source has presentation x_{j+1}=x_j x_{t j}⁻¹. A fixed sheet kills its successor, so all anchor variables vanish, as do the first-column generators by the anchor relations. Set A_i=x_{b_{i,2}}, B_i=x_{b_{i,3}}, C_i=x_{b_{i,4}}. The last column relation eliminates the following f generator; extra fixed sites carry no surviving generator. The remaining equations are
$$ A_i=C_{αi}^{-1},\qquad B_i=A_i B_{βi}^{-1},\qquad C_i=B_i A_{β^{-1}i}^{-1}.$$
The last two together give C_{βi}=B_i⁻¹. Conversely that identity and the middle equation imply the last one. Eliminating the A and C variables gives the exact source presentation
$$ \langle B_i\mid B_i B_{βi}=B_{β^{-1}αi}\rangle . $$
At α=β² all the B_i die by cancellation. In this family the Euler test is sufficient for a ball by duality, capping and Poincaré. [Derivation of the lifted presentation](hall-tangle-star-and-near-star.md#an-exact-triangular-group-test-on-the-entire-hall-tree-slice)

Havas–Robertson construct infinitely many irreducible cyclic presentations of the trivial group for each fixed generator number ≥2, allowing the relator to vary. Howie–Williams treat length-three presentations obtained from two fixed powers of a common cyclic shift. Geometric realization of a pair β,β⁻¹α in the present construction additionally requires the Euler test below. [Havas–Robertson, Theorems 1.3 and 2.1, p. 488](https://staff.itee.uq.edu.au/havas/2003hr2.pdf#page=2) · [Howie–Williams](https://arxiv.org/pdf/1605.06412)

## Which triples pass the Euler test?

The cyclic order for the test is that of c=waw⁻¹ with w=at⁻¹. Reading keys w⁻¹x=ta⁻¹x in physical order gives the following sites in row i after omitting the f and padding sites:
$$p_i,\quad b_{σ^{-1}i,1},\quad b_{βi,4},\quad b_{β^{-1}i,3},\quad b_{α^{-1}i,2}.$$
The omitted sites are t-fixed, so their insertion does not affect noncrossing. The condition is that t⁻¹ provide forward rotations of a noncrossing partition in this order. Each row contains an anchor and two adjacent pairs of slots. In the first kind of pair the left slot in row i is matched to the right slot in row β⁻¹ασ⁻¹i; in the second kind the corresponding row is αβ⁻²i. Define
$$P=σ^{-1},\qquad Q=(β^{-1}ασ^{-1})^{-1},\qquad H=(αβ^{-2})^{-1}.$$
The test says precisely that P,Q,H give mutually noncrossing forward partitions on the interleaved points P_i,Q_i,H_i. Indeed, splitting a point of a partition into adjacent left and right slots pairs the right slot of each block member to the left slot of its forward cyclic successor. Conversely, a noncrossing matching of these split slots recovers the blocks by following its edges and the short arcs joining the adjacent slots. Contracting those arcs preserves compatibility with the other colours. Taking a small disk neighborhood of each block polygon recovers the original matching, including the short pair at a singleton.

For α=β² the partition H is discrete. The two free parameters correspond bijectively to P and Q since Q=(βσ⁻¹)⁻¹. Given P the possible Q refine the Kreweras complement of P. The number of intervals in the noncrossing partition lattice is binom(3n,n)/(2n+1), and all give balls. In the smaller β=σ family Q is discrete too, so exactly Catalan(n) of the n! choices give balls. [Edelman, Corollary 3.4, p. 174](https://personal.utdallas.edu/~nxw170830/docs/SLC93/papers/1980%20-%20Edelman%20-%20Chain%20enumeration%20and%20non-crossing%20partitions.pdf#page=4)

## An exponential upper at arbitrary α,β,σ

Write s for the successor on the n rows and ind for transposition length. Three interleaved forward partitions satisfy
$$\operatorname{ind}P+\operatorname{ind}Q+\operatorname{ind}H+\operatorname{ind}((PQH)^{-1}s)=n-1.$$
Let bar s be the successor on the 3n interleaved points and U act by P,Q,H on its three colours. The full-cycle geodesic criterion gives ind U+ind(U⁻¹ bar s)=3n−1. The latter permutation traverses the three colours in order; its third iterate on the first colour is P⁻¹sH⁻¹Q⁻¹, conjugate to (PQH)⁻¹s. Consequently c(U⁻¹ bar s)=c((PQH)⁻¹s), proving the displayed equality. Subadditivity gives equality at every intermediate factorization. In particular D=PQ=α⁻¹β and DH are forward noncrossing, ind(DH)=ind D+ind H, and the orbits of ⟨D,H⟩ are the cycles of DH. For the last assertion each transitive orbit of size m requires index sum at least m−1: each permutation cycle of length k joins at most k−1 components. The cycles of the product refine those orbits, forcing equality. [Biane’s cycle-geodesic characterization](https://www.sciencedirect.com/science/article/pii/S0012365X96001392)

Put E=β⁻¹Hβ=βD, so β=ED⁻¹. The group ⟨E,D⟩ contains H=βEβ⁻¹ as well as D, and has the same index sum because H and E are conjugate. The transitivity bound forces the orbits of the two groups to coincide. On each orbit of size m, the bipartite graph with D-cycles and E-cycles as vertices and the m sheets as edges is a connected tree: the index sum on this orbit is m−1, so it has m+1 vertices. Its oriented vertex rotations E and D⁻¹ give a single face, so β=ED⁻¹ is a full cycle there. This also follows by removing a leaf edge inductively. In β-order the permutation D⁻¹ is therefore forward noncrossing.

Record the physical orbit partition of DH in ≤4ⁿ ways. Within each orbit use temporary labels in β-order starting at its least physical sheet, and record its noncrossing D⁻¹ (≤4ᵐ possibilities). Compute β,D,E,H in the temporary labels. The cycle DH travels its physical orbit in forward order, so following it from the minimum recovers all physical labels, even for trees admitting symmetries. Finally record P in ≤4ⁿ ways. The identities σ=P⁻¹ and α=βD⁻¹ recover the entire rooted triple. This proves the 64ⁿ upper bound, before any fundamental-group test.

## Large cyclic dependency components in natural actions

Take β=σ, α=σ² and one extra final fixed site. For r≥1 let σ⁻¹ be forward on the first block of three anchors, the next consecutive block of length h=6r+1 or h=6r+2, and any noncrossing partition of the remaining 5r anchors into r five-blocks. Put n=3+h+5r and d=6n+1. All these sources are balls. The dependency arrows from A_i, B_i, C_i in the three-column equations lead respectively to C_{σ²i}; to A_i and B_{σi}; and to B_i and A_{σ⁻¹i}. Each σ-orbit is thus a strongly connected component on three times its size: the B vertices form a directed cycle, every other vertex reaches it, and every vertex is reachable from it. There are r+2 pairwise disjoint directed B-cycles, and one component has 3h vertices. Even after deleting the already trivial first-column generators, a minimum feedback set has size ≥r+2. The geometric identity C_{σi}=B_i⁻¹ resolves these cycles simultaneously.

Raising t to lcm(2,5,h) leaves just a 3-cycle on the first three anchors, at 0,6,12. Translating by a gives every consecutive 3-cycle in the step-six order since gcd(6,d)=1, hence generates A_d. The same holds for c by using the predecessor keys of the three anchors. Each row contributes two transpositions on its nonanchor sites, so the total sign is that of σ. The groups are A_d for odd h and S_d for even h, for both ⟨a,t⟩ and ⟨R,t⟩. The t-square moves all n anchors. Also ind(t)=3n−r−2, so Euler gives |supp(R²)|≥d−2c(R)=2r+3. On every first-column site ttᵃ and tᵃt land in different columns (respectively the fourth and third), with tᵃ=ata⁻¹. The commutator therefore moves at least n sheets.

Each h gives at least binom(5r,r)/(4r+1) unbased examples. The noncrossing five-block choices have series F=1+xF⁵. The root and fixed physical columns determine σ. An unbased equivalence is a translation preserving the unique 3-cycle support {0,6,12}; its unique large cyclic gap makes the translation trivial. Thus all examples have d distinct sheet roots. Doubling gives sphere covers over the fixed doubled link, with at most 24t₀d based projection choices per unlabelled source triangulation on t₀d tetrahedra. [Transfer and inverse cost](fixed-branched-cover-transfer.md#tetrahedron-cost-and-the-remaining-counting-task)

## A fixed-pair forest criterion for quadratic Hall equations

Let C,D be any two named permutations on n sheets, with ind(CD)=ind C+ind D. Equivalently their cycle-incidence graph, whose edges are the sheets, is a forest; its components O are the cycles of CD. These equivalences follow from the component index bound above and from the single-face property on each tree. The quadratic equation
$$u^2D=Cu$$
has at most ∏_O Catalan(|O|) solutions in the full symmetric group, hence at most 4ⁿ, without assuming any ambient cyclic order or any property of the completed source.

For a solution let E=u⁻¹Cu=uD. Exactly as above ⟨C,D⟩ lies in ⟨E,D⟩, with equal total index sums, so their orbit partitions coincide and the second incidence graph is also a forest. On each orbit u=ED⁻¹ is a full cycle and D⁻¹ is noncrossing in u-order. Starting that order at the least physical sheet, record D⁻¹ using one of the stated Catalan possibilities. In those temporary sheet names u is now known, so recover E, C=uEu⁻¹ and CD. The last cycle is given on the original named orbit; aligning its minimum and walking this fixed cycle identifies every temporary label. Thus the record determines u. Our width-five proof uses this argument with C=H and the known forward order of DC instead of CD.

In the original fixed meridian-pair test w²t=cw, c is a full d-cycle. The forest hypothesis there forces t=1, since ind c=d−1 is maximal. Its broader application in this note comes from factoring the width-five test into several orbits and two local matchings.

## All source topologies on the independent two-permutation family

Take α=β² in the unpadded d=6n table, with no requirement on σ or β. Every completed source is a handlebody of genus
$$ h=2n+1-c(σ)-c(σβ^{-1})-c(sβ).$$

To compute the group without a sphere assumption, first contract the t-meridian disks. Use P_i,A_i,B_i,C_i,D_i,F_i for the directed a-edges starting at the six successive sites of row i. These are edges between t-orbit vertices. If z=a⁻¹tx, the path of the R-word from sheet x contributes the chronological sequence of a-edges indexed by z (reversed), tz and t⁻¹atz. This gives the following path and end sheet, with j=β²σβ⁻²i in the b4 row:
   
| Beginning | End | Path |
|---|---|---|
| p_i | b1_i | P_i |
| b1_i | b3_i | C_{β²i}⁻¹ B_{βi} B_i |
| b2_i | b2_i | B_{βi}⁻¹ C_{β²i} A_i |
| b3_i | p_{sβi} | A_{β⁻¹i}⁻¹ D_{βi} F_{βi} |
| b4_i | f_j | P_{β⁻²i}⁻¹ P_{σβ⁻²i} D_j |
| f_i | b4_{β⁻¹i} | D_i⁻¹ A_{β⁻²i} C_{β⁻¹i} |

Each b2_i return disk substitutes A_i=C_{β²i}⁻¹B_{βi}. Each circuit through a p-sheet then contains a private F-edge traversed once; all such circuits can be eliminated. The remaining b4_i,f_j passages read P_{β⁻²i}⁻¹ P_{σβ⁻²i} C_j⁻¹ B_{β⁻¹j} C_{β⁻¹j}. The one B-edge here occurs exactly once over all remaining passages, since i↦j is a bijection. Thus every circuit has a private B-edge and can likewise be eliminated. A private edge and its disk are removed after homotoping any previously affected attachments using the substituted path; connectivity is preserved because the rest of that disk boundary joins the edge endpoints. The resulting spine is homotopy equivalent to a connected graph. In particular the group is free and H₂ vanishes. There are 3n+c(σ) t-orbits and n+c(sβ)+c(σβ⁻¹) R-orbits by the table. Euler characteristic gives the displayed genus, and the [free-group handlebody criterion](separated-support-hall-ball-covers.md#topology-and-the-euler-test) identifies the source.

The three factors (sβ, β⁻¹σ, σ⁻¹) have product s and their cycle counts sum to 2n+1−h. This is a bijection with ordered three-factorizations of the named n-cycle, so Jackson’s theorem gives the exact number of based examples of any genus h. For an explicit coefficient set
$$ M_{u,v,w}=[X^u Y^v Z^w](1+X+Y+Z+XY+YZ+ZX)^{n-1}.$$
The count is the coefficient of x^{2n+1−h} in
$$ (n!)^2\sum_{p,q,r=1}^n M_{p-1,q-1,r-1}\binom{x}{p}\binom{x}{q}\binom{x}{r}.$$
Indeed, for positive integral x, partition colour assignments to each factor’s permutation cycles by their distinct used colours, then apply the surjective-colouring count (Theorem 1.2). Polynomial identity extends this to an indeterminate x. [Bernardi–Morales, Theorem 1.2 and its three-factor proof](https://arxiv.org/pdf/1112.4970#page=3)

At the maximal genus h=2n−2 all three factors must be n-cycles. The exact count becomes
$$ \frac{((n-1)!)^2}{n}\sum_{j=0}^{n-1}\binom{n-1}{j}^{-2}.$$
For the full-cycle conjugacy class of size (n−1)!, the Frobenius product-of-class-sums formula gives its size cubed divided by n!, times the sum of χ(s)⁴/χ(1)² over irreducible characters. Only hooks (n−j,1ʲ) contribute, with value (−1)ʲ and dimension binom(n−1,j). In particular the maximal-genus family alone has logarithmic size 2n log n−O(n), whereas the exact genus-zero count grows exponentially in n. The mirror doubles are connected sums of h copies of S²×S¹; genus zero alone supplies spheres.

## Handlebody topology for all three independent permutations

In fact every unpadded action in the full (n!)³ family has handlebody source. In the preceding edge notation the complete return trajectories for arbitrary α,β,σ split into three families:

| Beginning | End | Path |
|---|---|---|
| p_i | b1_i | P_i |
| b1_i | b3_{β⁻²αi} | C_{αi}⁻¹ B_{β⁻¹αi} B_{β⁻²αi} |
| b3_i | p_{sαβ⁻¹i} | A_{β⁻¹i}⁻¹ D_{αβ⁻¹i} F_{αβ⁻¹i} |
| b2_i | b2_{α⁻¹β²i} | B_{βi}⁻¹ C_{β²i} A_{α⁻¹β²i} |
| b4_i | f_j, with j=ασα⁻¹i | P_{α⁻¹i}⁻¹ P_{σα⁻¹i} D_j |
| f_i | b4_{βα⁻¹i} | D_i⁻¹ A_{α⁻¹i} C_{βα⁻¹i} |

The formula for z above verifies the table directly. Eliminate each return through p via one of its F-edges. In the remaining disks a B-edge occurs only in a b2 passage, and each occurs there exactly once. Eliminate every b2 return via such an edge. The remaining b4_i/f_j passages reduce to P_{α⁻¹i}⁻¹ P_{σα⁻¹i} A_{α⁻¹j} C_{βα⁻¹j}; as j runs over the rows every A-edge now occurs once. Their disks eliminate one private A-edge per return. The same graph and handlebody argument gives the genus
$$h=3n+1-c(σ)-c(sαβ^{-3}α)-c(α^{-1}β^2)-c(βσα^{-1}).$$
In the three-partition notation, the four subtracted terms are the cycle counts of P, Q, H and (PQH)⁻¹s in a different order. Thus h is the total index of the four factors of s minus n−1. The four factors are correlated through the quadratic equation; the unrestricted four-factor Jackson count would count different data. The previous three-factor formula remains exact at α=β².
