# Common spanning trees factor over the dependency blocks

Let P and Q be connected plane graphs on the same oriented edge set E, with |E|=|V(P)|+|V(Q)|-2. Suppose E=T disjoint-union S, where T is a spanning tree of P and S is a spanning tree of Q. Equivalently T is a common spanning tree of P and G=Q*. These are the two gradient graphs in the [native word-map construction](native-word-map-degree-and-common-tree-blocks.md).

Use based tree gradients as coordinates: x_i for i in T in P, and x_i for i in S in Q. Write P_0 for the signed S-by-T fundamental-path matrix in P and Q_0 for the signed T-by-S fundamental-path matrix in Q. A nonzero entry is plus or minus one. Draw the dependency arcs T-to-S from P_0 and S-to-T from Q_0, and partition E into strongly connected blocks I.

## The actual plane minor of a homogeneous block

For any subset I, contract every edge of T outside I in P, then delete every edge of S outside I. Call the result P_I. Contract S outside I and delete T outside I in Q to obtain Q_I. Each contraction is of a forest. The residual T intersect I is a spanning tree of P_I and S intersect I is a spanning tree of Q_I. Consequently both minors are connected plane graphs, including the possibility of one vertex and loops, and

    |I| = |V(P_I)| + |V(Q_I)| - 2.

The unique residual tree path between the ends of an edge is its old path with the contracted edges removed. Thus its signed path matrices are the corresponding restricted matrices P_0 and Q_0. Over an arbitrary group the same statement holds for the ordered words, with outside tree variables set to one. In particular for an SCC I this pair of plane minors represents exactly its homogeneous diagonal word system. Contracting only earlier variables would not establish this connected-minor assertion; all outside tree edges are contracted here.

## A polynomial factorization without sign assumptions

Give each edge an indeterminate t_i. In the tree-gradient coordinates the weighted difference matrix, with rows first T then S, is

    L(t) = [ diag(t_T)          -Q_0 ]
           [ diag(t_S) P_0       -I  ].

It is the matrix [diag(t) B^T, -C^T] after integral unimodular coordinate changes, where B,C are reduced incidence matrices of P,Q. By the complementary primal/dual incidence-minor identity and Cauchy--Binet,

    det L(t) = +/- sum_W epsilon(W) product_(i in W) t_i,

where W runs over common spanning trees of P and G, and each epsilon(W) is plus or minus one. Distinct trees give distinct monomials, so no cancellation can erase a monomial. This is a formal polynomial statement; evaluating every t_i at one can of course produce cancellation.

Order the SCCs topologically and simultaneously order pivot rows and tree-variable columns by those blocks. The dependency definition makes L(t) block triangular. Its I-diagonal block is precisely the weighted difference matrix for P_I,Q_I in their residual tree coordinates. Therefore, up to one global orientation sign,

    common-tree polynomial(P,G)
       = product_I common-tree polynomial(P_I,Q_I*).

Every factor uses a disjoint set of variables. It follows from the supports of these polynomials that restriction gives a bijection

    {common trees W of P,G}
       <--> product_I {common trees W_I of P_I,Q_I*},

with W the union of its W_I. In particular |W intersect I|=|T intersect I| for every W. The unsigned common-tree count is the product of the unsigned block counts. The signed total at t=1 is the product of the signed block totals. A unit native homology determinant therefore forces a unit signed total in every block, with no cancellation between different blocks needed to explain that unit.

## The one-variable side of a strong block

If a non-singleton SCC I has just one T edge a, strong connectivity forces every S edge to use a in P and every S edge to occur in the Q-tree path for a. Hence P_I is a dipole (two vertices joined by all its edges), while Q_I is a cycle (the S path closed by a), allowing the two-edge multigraph convention. The dual description holds with T and S exchanged. Substituting the S equations leaves a cyclic group whose defining exponent has absolute value equal to the block determinant. A unit determinant makes this group trivial. A block of size two has determinant zero or absolute value two and cannot occur in an integral homology sphere.

These assertions concern the registered paired graphs and their actual words. They do not determine the number of registrations, a native manifold realization for an arbitrary plane pair, or the cost of reassembling its block minors. In particular many singleton blocks do not by themselves furnish a linear description of how edges or blocks were registered across the two original charts.

## Independent review

The upper-bound agent independently checked the connected-minor proof, the weighted block matrix and common-tree product bijection, and the dipole/cycle consequence. For actual normalized manifold charts the separate [geometric spine theorem](geometric-common-tree-blocks-of-a-square-spine.md) supplies the missing interpretation of SCCs as capped connected-sum factors. It does not bound their registration or reassembly cost.

The [acyclic-sector theorem](acyclic-common-tree-sphere-charts-are-two-lc.md) does obtain an original-size exponential count when the common spanning tree is unique. It uses actual vertex-sharing native face gluings and a 2-LC count, including a finite-palette inverse; it does not infer the count from this polynomial alone. A shortest dependency cycle gives an alternative common tree, so uniqueness is exactly the acyclic case.
