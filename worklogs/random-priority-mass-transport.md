# A factorial bound for one-pass mass transport

Let V be a finite vertex set with fixed initial nonnegative masses m_v and a fixed nonnegative weighted directed graph a_vw. Assume every weighted outgoing degree is at most b. Process the vertices once in a uniformly random order. At its turn, a vertex may be skipped; otherwise its work is at most its current mass, and it can send at most a_vw times that mass to each w. Mass sent to a previously processed vertex creates no further work. Deletions and smaller transfers are allowed. These choices can depend on everything already seen, provided the fixed transfer bounds hold.

Writing M=sum_v m_v and T for total work, one has

    E T ≤ M sum_{ell≥0} b^ell/(ell+1)!
        = M (exp(b)-1)/b,

with the continuous value M at b=0. No bound on incoming degrees or individual initial masses is needed.

For a fixed processing order, expand each current mass into its initial ancestors. A contribution from v_0 to work at v_ell is bounded by

    m_{v_0} a_{v_0 v_1} ... a_{v_(ell-1) v_ell}

along a path whose ell+1 vertices occur in strictly increasing processing order. Repeated vertices cannot occur in such a path. For any fixed distinct-vertex path the probability of that order is 1/(ell+1)!. The sum of weights of all length-ell walks from a fixed starting vertex is at most b^ell. Enlarging the sum from distinct-vertex paths to all walks proves the estimate. This majorization is pointwise, so permitted adaptive skipping and transfer choices do not require independence.

If total new material created at a turn is at most c times the work there, some ordering has total work and new material O_{b,c}(M). This is an existence statement; it supplies no short code for arbitrary input graphs or for the chosen order. A counting application still needs its own endpoint reconstruction, such as a proved local-rewrite bound.

## Why fixing the possible transfers matters

The hypothesis is a bound on a fixed envelope a_vw, not merely on the outdegree of the graph eventually selected after seeing priorities. Adaptive choice among D different three-target pivots can require a fixed envelope with outgoing degree as large as 3D. Preselecting one pivot per row, or assigning distinct fixed pivots by a matching, gives the degree-three envelope needed for a uniform constant. This is the point of the forest/Hall decomposition in the short-return elimination search.

For degree three the factor is (exp(3)-1)/3. The suppression comes from the factorial probability of increasing priorities along an ancestry path. It is independent of any interval-pairing or continuous-potential theorem.
