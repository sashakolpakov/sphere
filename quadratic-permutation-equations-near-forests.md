# Counting solutions of a quadratic permutation equation near a forest

Fix two permutations C,D of n named sheets. Their bipartite incidence graph has one vertex for each cycle of C and of D, with the sheets as edges. Write t₀ for its number of connected components (the number of orbits of ⟨C,D⟩), and v₀ for its ordinary cycle rank, summed over them:
$$v_0=n-c(C)-c(D)+t_0.$$
Here c counts permutation cycles, including fixed points. Let e=ind C+ind D−ind(CD), with ind X=n−c(X). Then 0≤v₀≤e, since e−v₀=c(CD)−t₀≥0.

For some absolute constant A, the number of solutions u on the named sheets to
$$u^2D=Cu$$
is at most Aⁿ(n+1)^{v₀+min(v₀,t₀−1)}, in particular at most Aⁿ(n+1)^{2e}. If ⟨C,D⟩ is transitive the exponent is v₀. At v₀=0 the [forest criterion](five-column-cyclic-hall-covers.md#a-fixed-pair-forest-criterion-for-quadratic-hall-equations) gives the sharper bound ∏ Catalan(|O|) over the given orbits O.

## Orbits and rotation systems

For each solution put E=uD=u⁻¹Cu. Then u=ED⁻¹, and C=uEu⁻¹ belongs to ⟨E,D⟩. The orbits for E,D merge some original orbits for C,D. If there are t₁ resulting orbits and m=t₀−t₁, their incidence graphs have total cycle rank
$$v_1=n-c(E)-c(D)+t_1=v_0-m.$$
In particular m≤min(v₀,t₀−1). The original orbit partition and its member labels are fixed input. Specify the grouping by marking the least original orbit in each group (order the original orbits by their minima). For each of the m nonleaders give its leader. There are at most 2ⁿ(n+1)^m records for this step.

A connected bipartite rotation system specifies a cyclic ordering of incident edges at each vertex of each colour. Its edges are the sheets, and the cyclic orders on the two vertex colours are precisely the permutations E and D. Root it at the edge representing the least physical sheet of that merged orbit. We only need to count these rotation systems without physical edge names. For a connected graph with N edges, V vertices and v=N−V+1, that count is at most Bᴺ(N+1)^v for absolute B. Choose a spanning tree inheriting the vertex rotations and choose a root corner on it. Its rooted plane tree has at most 4^V descriptions and the bipartite colouring has at most two choices. Insert the 2v remaining edge ends into the cyclic corners of that tree, in their local order. Recording the numbers in each corner is a weak composition of 2v into 2(V−1) parts, costing at most 2^{2N} possibilities. All stub positions are now distinguished by the tree traversal, so pairing them costs at most (2v−1)!!≤(2N)^v when v>0, and one choice when v=0. Mark the true root edge among the N reconstructed edges. The marked rooted records therefore satisfy the claimed bound. Every relevant graph has an edge and two different vertex colours, so V≥2. Parallel edges cause no change. The same upper bound, with constant colours recorded on vertices or incidence positions, will be used below.

For the merged orbits the sizes N are already known from the grouping. The nonnegative cycle ranks v summing to v₁ have at most 2^{O(n)} possible allocations, by weak compositions, since t₁≤n and v₁≤n. List the rooted records in order of merged-orbit minima. Their total cost is at most B₁ⁿ(n+1)^{v₁}.

## Recovering every physical sheet

The rotation-system records give temporary edge names, the permutations E,D in those names, and hence u=ED⁻¹ and C=uEu⁻¹. In each merged orbit the temporary root edge already names the minimum of its leader original orbit. For each of the m other original orbits specify the temporary edge corresponding to its known minimum, at cost at most (n+1)^m. From each such root, propagate C,D and their inverses simultaneously on the temporary and given physical sheets. This labels the entire original orbit by transitivity there. Any incompatible record may be discarded. For a record coming from a solution every physical sheet is assigned exactly once and the value of u on it is now determined. Even identical original orbit types need no additional permutation factor.

The total exponent is m+v₁+m=v₀+m, as claimed. Summing over m costs at most n+1, absorbed into Aⁿ. For the fixed plane-meridian-pair equation w²t=cw of the two-string tangle, c is a full d-cycle, so the bound specializes to Aᵈ(d+1)^{ind(t)} for each named pair. This leaves open the case of linear meridian index.

## Low-genus sources in the full five-column model

In the [three-parameter unpadded model](five-column-cyclic-hall-covers.md#handlebody-topology-for-all-three-independent-permutations), let s be the named n-cycle on the row indices. The source is a handlebody. Its genus h is the sum of the indices of P,Q,H,W minus n−1, where W=(PQH)⁻¹s. An ordered factorization PQHW=s can be recorded by a connected rotation system. Make one black vertex per sheet, with four incidence positions in the fixed order P,Q,H,W. Each position joins a vertex of the corresponding colour for that permutation cycle, with the rotation given by the cycle. The graph has 4n edges and n+c(P)+c(Q)+c(H)+c(W) vertices. It is connected since the product is transitive, and its cycle rank is exactly h. Mark the black vertex of the least physical sheet, or equivalently its incident P-edge. The bounded-colour rotation-system estimate gives at most A₁ⁿ(n+1)^h records. They recover actual named factors: walking the computed product from the marked black vertex assigns the physical labels in succession around s.

For each such record put D=PQ. A Hall root β solves β²D=Hβ, and determines the other parameters by σ=P⁻¹ and α=βD⁻¹. The parameter e for H,D is at most h. Indeed the three nonnegative triangle-inequality defects in the successive partial products PQ, (PQ)H, (PQH)W sum to h; the middle defect equals ind D+ind H−ind(HD). It follows that at genus h there are at most A₂ⁿ(n+1)^{3h} actual row subgroups. The same exponential bound applies at h≤b after replacing 3h by 3b and enlarging the constant. In particular, rational first Betti number O(n/log(n+1)) leaves only exponentially many among these (n!)³ inputs. This uses the fixed row model and its genus theorem, with no conclusion about all sphere triangulations.

## The four-site family satisfies the same genus bound

For the [degree-4m family](four-site-row-handlebodies.md) put J=αβα⁻¹, λ=βα, T=τα, and D=τβ⁻¹, so T=Dλ. Let κ=sJλ. The four factors satisfy
$$κT^{-1}DJ^{-1}=s.$$
Their total index minus m−1 is exactly the source handlebody genus h, since c(J)=c(β) and c(D)=c(β⁻¹τ). The same rotation-system encoding gives at most A₃^m(m+1)^h possible named quadruples.

For each quadruple λ⁻¹=T⁻¹D is known, and α satisfies
$$α^2λ^{-1}=J^{-1}α.$$
The fixed-pair defect ind(J⁻¹)+ind(λ⁻¹)−ind(J⁻¹λ⁻¹) is at most h. To see this, group the consecutive factors T⁻¹,D,J⁻¹: the triangle-inequality defects in forming T⁻¹D, then (T⁻¹D)J⁻¹, then its product with κ sum to h, and the middle defect is the one in question because reversing two factors preserves their cycle count. The quadratic bound gives at most A₄^m(m+1)^{2h} choices for α. Finally β=λα⁻¹ and τ=Tα⁻¹. Thus this whole family also has at most A₅^m(m+1)^{3h} actual subgroups of source genus h. The exponential conclusion for h=O(m/log(m+1)) follows.
## Internal review

On 5 December 2026 the project lead and two independent reviewers checked the component-merging bound, the spanning-tree encoding, recovery of the physical sheet labels, and the exponent \(3h\) in the five-column application. The lead and an independent reviewer also checked the four-site factorization and its direct \(3h\) corollary.
