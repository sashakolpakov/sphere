# Entropy retained by online first-hit restrictions

This lemma concerns the number of admissible query orders. It gives no routing-cost estimate. In particular, an expectation proved for uniform unrestricted orders cannot be reused under the distribution below without a further argument.

Let an online process maintain an ordered rooted tree whose live leaves are the unqueried keys. A payload containing several keys may be expanded into leaves for this statement. At selected times the process places a first-hit constraint at a currently unconstrained node. Its allowed set is a union of whole immediate child subtrees, of total mass at least an alpha fraction of the node's live mass, where 0 < alpha <= 1. Multiple constraints may be pending at distinct nested nodes. Require:

* Until a constrained node is first queried, its entire subtree and its allowed child subtrees remain intact. An outside update may move this whole subtree.
* A query through a constrained node satisfies and clears its constraint. Further constraints are chosen using only revealed history.
* At every history at most b constraints are born in total. The pending constraints are actual nodes of the current tree, with at most one per node.

Starting from m unqueried keys, there are at least m! alpha^b orders satisfying every constraint, even when births and allowed sets depend on the earlier queries.

To prove this, define a distribution on admissible executions. Descend from the root. At an unconstrained node choose a child with probability equal to its mass divided by the node's mass. At a constrained node use the same weights restricted and renormalized to its allowed children. Continue recursively, applying any pending descendant constraint in the same way. Every permitted child has a nonempty admissible continuation: an ancestor chooses an entire child subtree, and constraints strictly inside it only restrict the subsequent descent. Thus this procedure defines a probability distribution at every history.

If M keys remain and the selected key is x, the ordinary mass factors telescope to 1/M. The modifications give exactly

    P(next key = x | history)
      = (1/M) product_{u pending on the path to x} mass(u)/allowed_mass(u).

Each factor is at most 1/alpha. Every constraint in this product is cleared by this query, so a constraint contributes at most once over the full execution. Consequently each complete order has probability at most alpha^(-b)/m!. Summing these probabilities over the support proves the count. This proof also allows constraint-dependent fractions alpha_u, provided the product of their reciprocals has a deterministic bound along every execution.

## Application available for the sparse sentinel policy

The [sparse sentinel policy](sparse-sentinel-cohort-retirement.md) creates at most 10k frozen lineages. At a lineage's birth the copy is unique. A query missing it leaves its entire subtree intact until the first hit. The new lineage can contain older pending subtrees, but cannot cut inside one before its first query. Thus the tree supplies the laminarity required above.

For example, require the first query in each new frozen lineage to lie in one of its designated children or its native payload. Include all inherited spinal children, the largest 1+floor(d/8) untagged children (or all of them at small degree), and the entire payload when present. The selected side children contain at least one eighth of the total side-child mass; the other two contributions are wholly allowed. This allowed set therefore has at least one eighth of the lineage's total mass. Every such first-hit rule can be imposed while retaining at least

    (k-1)! 8^(-10k)

orders of the ordinary keys, with the maximum sentinel queried last. The deterministic linear chord bound remains valid because it holds for every order. The first-hit restriction alone does not control later unmarked daughters: after a designated cohort leaves a parent, other surviving copies may have no designated cohort left. A parent anchor at this first hit likewise affects the current copy and does not retroactively remove previously separated copies. Further routing analysis must address those later visits.

The union-of-whole-children assumption is essential to the proof. Arbitrary overlapping allowed subsets at an ancestor and a descendant can be incompatible even when each has substantial mass separately.

## The cost estimate still sufficient under this distribution

The proof supplies more than a support-size bound: each order has probability at most exp(O(k))/(k-1)!. Therefore if a routing policy obeying these first-hit constraints has expected fan traffic q(k), Markov's inequality leaves probability at least one half on orders with traffic at most 2q(k). Those orders number at least (k-1)! exp(-O(k)), regardless of how uneven their individual probabilities are.

Combine this with the sparse policy's deterministic S=O(k) chord count and the bounded-multiplicity archive estimate. That subset has realizations with

    N(k) = O(k + sqrt(k q(k)))

tetrahedra. The existing permanent matching readout loses only exp(O(N(k))) possibilities after forgetting its finite decoration. Thus a bound q(k)=o(k log^2 k) under the newly defined distribution would prove superexponential growth just as it would under uniform orders. This conclusion needs an actual expectation estimate for that distribution; the counting lemma does not provide it.

For example, the still-hypothetical bound q(k)=O(k log^2 k / L(k)), with L(k) tending to infinity and L(k)<=log^2 k, would give N(k)=O(k log k / sqrt(L(k))). The logarithm of the number of recovered uncoloured spheres per tetrahedron would then grow at least on the order of sqrt(L(k)), up to the construction's absolute constants. Even a very slowly increasing L would suffice. This states the required gain without assuming a polynomial saving in the logarithm.
