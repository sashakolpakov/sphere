# Directed triangles and polynomial counting for a prescribed oriented vertex link

Use the prescribed oriented link permutations $b,t$ on $d=12N$ darts, and put $p=b^{-1}t$. The results below concern a single connected planar link. They also count gluings on several specified oriented links if the resulting triangulation is allowed to be disconnected. Connectedness for several links is an additional global constraint. [Permutation criterion](link-completion.md)

## Independent directed triangles covering every dart

A pairing option $i$ reversingly matches two distinct cusp cycles of the same width with a specified offset. Its source domain $D_i$ as a partial map $a_i=u_i b^{-1}$ consists of the images under $b$ of the darts of the two paired cusps. The option prescribes exactly one arrow $x\to a_i(x)$ at each $x\in D_i$. An ordered arrow determines its option uniquely, since its source specifies one cusp and its target specifies the other cusp and the offset. Two distinct options conflict if they use a common cusp. One can delete any option with a fixed arrow, since a genuine completion acts freely on the order-three factor. Any further sound eliminations of options can be performed first.

Form the directed graph of the allowed arrows. List every directed cycle $c=(x,y,z)$ on three distinct darts, identifying its three cyclic rotations. Retain the cycle only if the options on $x\to y$, $y\to z$ and $z\to x$ do not conflict; one option may supply several of these arrows. Write $\mathcal C(x)$ for the retained cycles containing $x$.

Introduce one variable per retained cycle. For every dart require that at least one cycle containing it is selected. Forbid selecting two different cycles that share a dart or use conflicting options. This system has exactly the realizations on fixed darts as its solutions.

Indeed a realization has a permutation $a=u b^{-1}$ whose cycles all have length three. Its selected cycles cover every dart exactly once and give consistent options. Conversely, any satisfying set covers every dart exactly once. Its options form a matching of cusps, since incompatible pairs were excluded. Every cusp occurs in this matching: take an outgoing arrow from the image under $b$ of any of its darts. The cusp matching is consequently perfect, including its offsets, and on every dart the induced $a$ has the selected outgoing arrow. Its cycles all have length three, as required. All other group conditions and single-link transitivity follow from the permutation criterion.

There are at most $O(d^3)$ cycle variables. All conflicts and all covering clauses can be formed in $O(d^6)$ elementary comparisons, or in polynomial bit time with explicit indices. This removes the two-antecedent Horn conditions in the pairing-option encoding in exchange for positive covering clauses and negative binary incompatibilities.

## A polynomial test and exact count

Suppose each dart belongs to at most two retained cycles. If a dart has no cycle there is no realization. Otherwise give each dart $x$ with two cycles one Boolean variable choosing its local cycle. A dart with just one has a forced local choice. Two sorts of equality impose exactly the remaining conditions.

1. For each retained directed triangle $c$, equate the indicators “my local choice is $c$” at its three darts. These indicators are literals or constants. The equalities ensure that the local choices partition all darts into complete directed triangles.
2. For every pairing option $i$ and every $x\in D_i$, let $I_{i,x}$ be the indicator that the outgoing arrow at $x$ in its locally chosen triangle is $x\to a_i(x)$. This predicate is a constant or a single signed literal: among the one or two states at $x$, none, one or all use the given arrow. Equate $I_{i,x}$ for all $x\in D_i$, for example to the value at one representative source.

A realization satisfies both sets of equalities. Conversely, call $i$ active if its common indicator is 1. On any dart exactly one outgoing arrow was locally chosen, and it determines one option. Thus every dart lies in an active option's domain and selects the arrow prescribed by that option. Two distinct active options cannot share a cusp: their domains would then share an entire nonempty $b$-image of that cusp, where they prescribe different outgoing arrows. All cusps are therefore paired once and the first set of equalities supplies a three-cycle decomposition for $a$. A valid fixed-dart realization determines every Boolean state uniquely.

All equations have the form $X=Y$, $X=1-Y$, or a fixed value, after evaluating constants. A signed graph traversal, or disjoint-set union with parity, decides consistency and counts its free connected components. If consistent there are precisely $2^k$ fixed-dart realizations, where $k$ counts components with no fixed value. This exploits the common-domain definition of cusp options; general negative binary clauses and two-term positive covering clauses would only reduce to 2-SAT.

The ordinary oriented count for one link is also polynomial-time computable. Construct the link automorphisms by propagating all at most $d$ possible images of one dart under $b,t$. For an automorphism $\sigma$, require the indicator for selecting $c$ at $x$ to agree with that for selecting $\sigma c$ at $\sigma x$. These are again signed equalities. An absent local state can be treated as false, even if prior sound pruning did not respect $\sigma$. These fixed-point counts, averaged over the link automorphisms, give the unrooted oriented count. All integers have polynomial bit length.

The criterion can be tested after iterative pruning. Remove a candidate triangle whenever, by fixing that triangle, some dart has no compatible remaining triangle (a selected triangle covers its own three darts). Remove an option with a source at which no remaining cycle uses its prescribed outgoing arrow. Remove cycles using deleted options and iterate. Each deletion is sound because a realization covers all darts with mutually compatible cycles. All iterations and the final size test are polynomial. The criterion bounds the number of locally viable three-cycles at a dart; it requires no bound on cusp widths, treewidth, or the number of Boolean choices before the equalities are solved.

Without optional pruning, listing cycles and checking all conflicts takes at most $O(d^6)$ operations on indices. In the two-cycle class there are only $O(d)$ retained cycles. There are at most $d^2$ pairs $(i,x)$ with $x\in D_i$, since at each $x$ the image identifies $i$. After listing the surviving cycles, signed-graph traversal requires $O(d^2)$ operations, also with each automorphism's fixed conditions. Thus $O(d^6+d^3)$ such operations suffice for the exact unrooted count, allowing an additional polynomial factor in $\log d$ for index operations and polynomially many bit operations on counts of $O(d+\log d)$ bits. Optional direct pruning examines at most $O(d^3)$ deletion rounds, each checkable by scans through the polynomial cycle and option lists.

For $V$ prescribed links and fixed darts, connectedness can be imposed in $\mathrm{Bell}(V)\operatorname{poly}(d)$ time in the same two-cycle class. For a set partition $\pi$ of the link components, set every option joining different parts to false. The corresponding indicator is again a literal or constant. Let $A_\pi$ be the number computed by the signed equalities with these extra conditions. Each realization contributes to $A_\pi$ precisely when its connected-component partition refines $\pi$. By Möbius inversion on set partitions the connected count is

$$
 \sum_\pi (-1)^{|\pi|-1} (|\pi|-1)!\, A_\pi .
$$

This formula concerns fixed darts. Enumerating the automorphisms of a multiset with many repeated link components can cost more than the $d$ choices for a single connected link.

## An infinite family and a local check

For the binary sphere links with $k$ blocks, the established polynomial local reductions fix the long cusp pairing, rule out cross-block width-ten matchings, and leave two phases at each block. Under either phase all remaining outgoing arrows in its block are forced by the local relations. Hence it is sound to discard all arrows outside the union of the two local phase permutations. These permutations act on the 48 darts within their own block. Their union has six darts on one possible directed triangle, and 42 darts on two, even before testing the compatibility of their cusp options. This single finite check proves that the two-state criterion applies for every $k$ after those sound reductions. The $2^k$ fixed-dart and binary-necklace ordinary counts agree with the independent geometric classification. [Local reductions and the two phases](sphere-chain-rigidity.md)

To check the finite assertion directly, evaluate the two phase maps using the existing verifier and form $S(x)=\{u_2(b^{-1}x),u_8(b^{-1}x)\}$. At each $x$ count pairs $(y,z)$ with $y\in S(x)$, $z\in S(y)$, $x\in S(z)$ and three distinct darts. The following uses the single template on 48 darts.

~~~python
from collections import Counter
from dessin_census import rotate
from sphere_chain_rigidity import force_phase

phases = [force_phase(s) for s in (2, 8)]
successors = [{u[rotate(x, -1)] for u in phases} for x in range(48)]
orbit_counts = [
    sum(x in successors[z] and len({x, y, z}) == 3
        for y in successors[x] for z in successors[y])
    for x in range(48)
]
assert Counter(orbit_counts) == {1: 6, 2: 42}
~~~

## Counting with an explicit list of allowed cusp partners

If the input also specifies allowed partners for some cusps, counting realizations on fixed darts is $\#\mathrm P$-complete under polynomial-time Turing reductions. Hardness already holds on the explicit planar links $L_{m+1}$ of the factorial family. For an $m$ by $m$ zero-one matrix $A$, prescribe that the width-nine cusp $U_i$ may pair with $V_j$ exactly when $A_{ij}=1$. All other choices retain their original domains. Each permutation $h$ of the $m$ ordinary sheets gives exactly one realization; its prescribed matching is $U_i\leftrightarrow V_{h(i)}$. Every realization is of this form, and the link has trivial orientation-preserving automorphism group. The count on fixed darts and the ordinary oriented count both equal $\operatorname{per}(A)$, by a direct count-preserving polynomial reduction. Every represented manifold on this family is $\#^m(S^2\times S^1)$. The fixed-dart list problem is in $\#\mathrm P$ by guessing the pairing and checking all equations. The family decision problem is ordinary bipartite perfect matching. [Factorial-link classification](link-arch-family.md) · [Valiant, Theorem 1](https://doi.org/10.1016/0304-3975(79)90044-6)

The matrix is an extra part of this input. For a single prescribed link without partner lists, an analogous reduction would have to construct the restrictions inside the planar link itself, with a controlled number of extensions. No such single-link construction is derived here. For unrestricted complete lists with multiple links, the later [covering construction](cover-forcing-subgroups.md#complexity-for-the-exact-complete-list) proves NP-completeness and parsimonious #P-completeness without extra partner restrictions.

## A second tractable class from binary cusp choices

Suppose that each cusp has at most two surviving pairing options, counting different offsets separately. The multigraph of options on cusps has degree at most two. An odd cycle or an odd-vertex path has no perfect matching. On every even-vertex path its matching is forced; remove unused edges. The remaining even cycles, including a pair of parallel edges, each have two alternating matchings. Choose one Boolean switch per even cycle. Each option, and hence every allowed directed arrow, now has a truth value that is a constant or a signed switch literal. For every assignment of the switches the selected arrows give a permutation $a$; discard entire options that contain a fixed arrow, and repeat matching simplification if needed.

At a dart $x$ let $Y$ be the possible successors and $Z$ the possible predecessors. Both have size at most two. Form a matrix with rows $y\in Y$, columns $z\in Z$, and an entry at $(y,z)$ if the middle arrow $y\to z$ exists. The local condition $a^3(x)=x$ requires the middle arrow in the row selected at $x$ and column selected into $x$. If there are at least three entries the matrix is $2$ by $2$. In a row or column with two entries their switch literals are complements: precisely one outgoing or incoming arrow is chosen there under every assignment. Consequently a complete square has one middle-arrow literal on its diagonal and its complement off the diagonal. Number rows and columns by 0 and 1, and let $I,K$ indicate the selected row and column. If $J$ is the common literal on the off-diagonal entries, the exact local law is
$$
                  J=I\mathbin{\mathrm{xor}}K .
$$

If exactly three entries exist, renumber so that the missing entry is $(1,1)$. The present entries form a three-edge path in the bipartite row-column graph. The literal $J$ at the central entry $(0,0)$ is the complement of each flanking literal. The exact local law is now
$$
                       I+K+J=1
$$
as an equality of ordinary integers. Switch literals may coincide or be complements; the substitutions are made before classifying a constraint. If zero entries exist the instance fails. If one or two entries exist the law is a disjunction of at most two conjunctions, one conjunction per candidate directed triangle specifying each of its three arrows. Distributing two conjunctions gives only binary clauses. With a single entry all three arrows are forced.

In particular, after simplifying equal literals, test each local truth table for affinity over $\mathbb F_2$. The variables involved are bounded in number, so this takes constant time per dart after the options are known. For an affine local law compute a system of linear equations with that truth table, for example by taking differences from one satisfying vector and computing its orthogonal complement. Empty tables reject. If all local laws are affine, Gaussian elimination computes the fixed-dart count, and for each link automorphism its fixed-point count follows by equating its option values. Sound asymmetric pruning can be accommodated by setting a deleted option's value to zero. This algorithm allows a dart to lie on four possible directed triangles.

More generally, if $k$ local laws are nonaffine, there are at most three candidate triangles at each such dart, since a full square is affine. For each of the at most $3^k$ combinations select one candidate triangle at each exceptional dart and impose its three arrows as signed unit conditions. All remaining constraints are affine. The cases are disjoint on complete switch assignments, because the selected permutation determines the unique triangle at each exceptional dart. Summing the sizes of the affine solution spaces gives an exact fixed-dart count in $3^k\operatorname{poly}(d)$ time. The same bound applies to the ordinary count for one link by the automorphism calculation. For the decision problem this is an FPT bound in the number of nonaffine local laws, independently of the total number of switches.

A three-entry matrix describes the one-in-three relation in the actual local language. A hardness proof for unadorned planar links would have to realize arbitrary assemblies of such constraints with shared switches and control the other dart constraints. The local truth table alone does not supply that reduction. For comparison, van Rooij, van Kooten Niekerk and Bodlaender prove NP-completeness of vertex partition into triangles for undirected graphs of maximum degree four. Their input permits general graphs; the present arrows carry whole cusp-option identifications. [Partition Into Triangles on Bounded Degree Graphs](https://doi.org/10.1007/s00224-012-9412-5)

## Running the two-cycle algorithm

The [implementation](binary_link_completion.py) accepts a single oriented planar link as the JSON list of its side involution on consecutive oriented triples of darts. It tests whole-option support to a fixed point: each arrow of an option must occur on some remaining compatible directed triangle. It returns one of three statuses. If the constraints decide the instance, the output gives both exact counts and, when positive, a witness involution. The separate outside-class status gives the residual cycle multiplicities. The program uses the Python standard library and local project modules.

Eight previously classified individual links test the implementation. On the two-block binary link it returns four fixed-dart realizations and three oriented classes. It proves nonexistence for each of the three recorded 48-dart obstructions. A 12-dart link with six fixed-dart realizations and the 12-gon bipyramid are both reported outside the binary class. The test checks each positive witness directly against cusp reversal and the cubic equation. The optional independent SAT comparison requires Python Z3. [Fixture verifier](verify_binary_link_completion.py)

~~~sh
python3 -B verify_binary_link_completion.py --sat
~~~
