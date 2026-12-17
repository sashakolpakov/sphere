# Recursive recovery of face mates in a flag action

Use the mother group Γ = A₄ ∗_{C₃} S₃ with generators a,b,t and edge word p = b⁻¹t. In a transitive 12N-flag action free on both finite factors, the sphere condition is that the based first returns of p normally generate the point stabilizer H. Here it suffices that some of those returns have an exponent matrix of full column rank over a field. [Flag coordinates](mother-group-permutation-coordinates.md)

A rooted dual spanning tree exposes 2s = 2(N+1) triangular faces, called spots. Two mated spots represent the two signs of one free generator of H. Each spot has three ports. A known involution A joins ports adjacent on the tree boundary. The unknown involution P maps the three ports of each spot to those of its mate. Alternating circuits of A and P, traversed once with one orientation and signed at the P crossings, read the raw edge returns. The rooted tree and its ports take O(N) bits, using an ordered tree with finitely many labels per tetrahedron. [Return coordinates](../sphere-whitehead-presentations.md)

## Components visible before the mates are known

Select any stock of whole circuits whose signed rows have rank s. Mark their A-edges with a bitmap. Let K₀ be any set of installed true pairs. Start at a surviving selected port, follow A and, while at an installed spot, continue across P then A. Make the resulting strands the edges of a graph W on the remaining spots. Closed strands entirely on installed spots retire. W is computable using only the bitmap and installed port maps.

Let D have one vertex per generator, joining two distinct generators whenever they occur in the same selected raw return. Opposite-sign occurrences count. **For every K₀, the components of W are exactly the inverse images of the components of D − K₀ under the true two-spots-per-generator map.**

Indeed the remaining columns of the exponent matrix are independent. Give each W-component a scalar. Assign to each remaining generator the difference between the scalars of its spots in its positive crossing direction. On every projected return the differences telescope, since each intervening strand joins equal scalars. Full column rank makes every generator difference zero. Taking component indicators puts both spots of each pair in one component, in characteristic two as well. A projected return then puts all its surviving generators in that component. Conversely every surviving strand joins successive letters in such a return. This proves the equality, including singleton components, using the raw words before free reduction.

For any selected rows and any installed set, let d be the nullity on the remaining columns. Adjoining the true mate edges to W always gives the components of the projected row graph, by walking along each alternating return. The scalar-difference map above has kernel the functions constant on those enlarged components. Its image lies in the kernel of the projected exponent matrix. Rank-nullity therefore gives 0 ≤ c(W) − c(D − K₀) ≤ d, where c counts components.

For a fixed group with positive first Betti number, choose b generator pairs whose column deletion leaves independent columns, where b is the nullity of the full matrix. Mark their 2b spots in a bitmap, give their matching in at most (2b−1)!! ways and record their port maps. This costs O(N)+O(b log(2+b)) bits. Every subsequent projected component equality now holds exactly. The recursive estimate below thus applies after this one installation to any fixed first Betti number, over the chosen field.

## A recursive count

In each nonempty component with sᵥ remaining pairs choose kᵥ ≥ 1 of them and install their port maps. Recurse on the visible components that result. Different actions may use different trees, selected returns and choices of pairs. If the sum of kᵥ log₂(2+sᵥ) over the recursion is at most L, the unmarked outputs have count at most 2^{O(N+L)}. Visit components in order of their least original spot. At each node transmit the number removed in unary, then their pairs in local spot indices and one of at most six port bijections per pair. The component equality supplies every split of the remaining names.

Suppose the witness can remove at most K sᵥ^α generators so each child has size at most θ sᵥ, with fixed K, 0 ≤ α < 1 and 0 < θ < 1. This gives an exponential count. Distribute the node cost equally over its sᵥ pairs. Along the nested components containing a given pair there are boundedly many nodes in each dyadic size range. Their charges sum to O(Σ_{j≥0} (j+1)2^{-j(1−α)}). The same argument permits a size bound sᵥ h(sᵥ) whenever the sum of the dyadic suprema of (1+log s)h(s) converges.

## Using an imprimitive quotient

Fix a rooted quotient of the flag action with block stabilizer K. The quotient colours of the flags of the cut tree propagate from its root by a,b,t. Colour a spot by the orbit C of its three face flags under a downstairs. Its mate has the prescribed colour tC in left-action notation, since t normalizes ⟨a⟩. Equivalently use Ct for right actions.

In a node of a θ-balanced recursion, let nᵥ(C) count the **selected spots** of each orbit colour. The two counts agree for distinct paired colours. Conditional on the selected spots and their colours, the number of compatible spot matchings is
\[
 F_v=\prod_{\{C,C'\}:\ C'=tC\ne C} n_v(C)!\;
      \prod_{C:\,tC=C}(n_v(C)-1)!! .
\]
The first product takes unordered pairs once. In the second product the counts are even and (−1)!! = 1. Full flag compatibilities may reject some of these matchings.

At both spots of each pair removed at node v, store the integer jᵥ = ⌊log_{1/θ} sᵥ⌋. Every child has a strictly smaller integer. In the current component exactly the selected spots have its integer. A self-delimiting code for each tag takes O(1+log(1+jᵥ)) bits, using the unary length and binary digits of 1+jᵥ. Index the chosen matching among the Fᵥ possibilities and transmit the bounded port choices. For a specified rooted quotient the total bit cost is at most
\[
 O_\theta(N)+O_\theta\!\left(\sum_v k_v\log_2(2+\log(2+s_v))\right)
                   +\sum_v\log_2 F_v .
\]
A varying quotient must also be encoded. For a sphere, the same estimate may use the forced quotient with coset stabilizer R(K), the normal closure of the based p-returns in K. Indeed H = R(H) ≤ R(K) ≤ K, so this refinement is determined by the specified rooted quotient whenever a finite sphere lift exists. Each fibre then has size [R(K):H]. This can separate spots whose orbit colours coincide on the original quotient. [Forced coset refinement](normal-generation-over-an-intermediate-flag-stabilizer.md)

## A limit on the one-colour estimate

There are spheres for which every dual tree and every full-rank return stock have tw(D) = Ω(N). Use the one-vertex family in the [matched Whitehead separator theorem](../matched-whitehead-separators.md), built from the [expanding sphere family of Adiprasito, Lackenby, Souto and Yashfe](https://arxiv.org/abs/2509.06275). Its graph J on all spots with all boundary turns and all mate edges has linear treewidth for every dual tree. Euler characteristic gives exactly N+1 physical edge returns in a one-vertex sphere, the same as the free rank. Full rank therefore requires every return. Each turn in J either stays in a pair or joins two generators in a single return. Replacing each vertex of every bag of a tree decomposition of D by its two spots gives a decomposition of J. Hence tw(J)+1 ≤ 2(tw(D)+1).

For fixed θ, every balanced recursion on these examples contains a node with kᵥ = Ω(N). The ancestor separator sets, including the node itself, give bags for a tree decomposition of D. Some path has separator sizes summing to at least t = tw(D)+1. Once a component size drops below t/2 on this path, that portion contributes at most t/2. There are only O_θ(1) earlier nodes, since t = Ω(N) and the sizes decrease geometrically. At one of them the one-colour factor (2kᵥ−1)!! has logarithm Ω(N log N). This lower bound is on the cost of the unfiltered matching estimate. It counts candidate records before the remaining returns are enforced.

The [standalone check](verify_projected_return_components.py) tests component equality over full-rank return selections and all partial sets of installed mates in its fixtures. It also tests what fails when the matrix loses rank.
