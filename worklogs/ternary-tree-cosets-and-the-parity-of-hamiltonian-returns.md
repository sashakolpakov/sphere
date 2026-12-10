# Every ternary-tree coset meets the two-return condition in odd cardinality

Put $h=3^s$, $s\ge1$, and let $H\le S_h$ be the full automorphism group of the complete rooted ternary tree acting on its leaves. Write $C(g)=1$ when $g$ is a single $h$-cycle and zero otherwise. For **every** $\pi,\gamma\in S_h$,
$$
 \sum_{g\in H\pi} C(g) C(\gamma^{-1}g)\ \equiv\ C(\gamma)\pmod 2 .       \tag{1}
$$
In particular, for any prescribed full reference cycle and any input permutation $\pi$, some tree automorphism $a$ makes both $a\pi$ and $\gamma^{-1}a\pi$ full. Every such correction $a$ has an actual $O(h)$-tetrahedron permutation ball in tree leaf order. For the numerical reference circle this puts the cubic graph with matchings $1,\gamma,a\pi$ in the three-Hamiltonian-return family by a single correction from a fixed subgroup.

## Reducing the count to four colours

Work over $\mathbb F_2$ and write $V$ for the even-weight vectors on the leaves. With $h$ odd, at least one cycle of every $g$ is odd. Exactly half of the $2^{c(g)}$ unions of its cycles have even size, where $c(g)$ counts cycles. Thus $C(g)$ is the parity of the number of $g$-invariant even subsets.

Use $A,B\in V$ for the two invariant subsets in (1). Writing $g=a\pi$ with $a\in H$, the conditions say that $a$ must send the four-colouring $(\pi A,\pi B)$ to $(A,\gamma B)$. At each leaf the two membership bits give its colour in $\mathbb F_2^2$. The parity of the number of such movers is one exactly when the two colourings belong to the same orbit with odd stabilizer.

Here each odd stabilizer is trivial. At a leaf each of the four colours gives a free orbit. At an internal node an even stabilizer in a child extends to the whole subtree. Two children of the same orbit type also give an involution interchanging them. If all three child types are free and distinct, the new colouring is free. There are exactly four such orbit types, indexed by the missing member of $\mathbb F_2^2$. This missing colour is the sum of the three present colours. Induction shows that the type of a free colouring is the sum of all leaf colours, and that freeness requires three distinct child types at every internal node. Both colourings in our count have total type zero because $A,B$ are even. Consequently the left side of (1) modulo two is
$$
                  \sum_{A,B\in V} R(\pi A,\pi B)R(A,\gamma B),        \tag{2}
$$
where $R$ indicates freeness.

## The bilinear factors of the tree

The dot product is a nondegenerate alternating form on $V$. Its dimension is $h-1=2m$. At an internal node let $c_1,c_2,c_3$ be the indicators of its three sets of descendant leaves, and set $e=c_1+c_3$, $f=c_2+c_3$. Both belong to $V$ and $e\cdot f=1$ since the third subtree has odd size. The planes supplied by different nodes are orthogonal. Their supports are disjoint, or the upper vector is constant on the lower support and the lower vector has even weight. There are $m$ internal nodes, giving a symplectic basis $e_j,f_j$.

Three points of $\mathbb F_2^2$ are distinct exactly when their two differences from the third have nonzero determinant. Applied recursively to the raw subtree colour sums, this gives the Boolean polynomial
$$
 R(A,B)=\prod_{j=1}^m
 \left[(A\cdot e_j)(B\cdot f_j)+(A\cdot f_j)(B\cdot e_j)\right].
$$
If a lower subtree fails, its factor already makes the full product zero. The determinant test at higher nodes needs no assumption on the invalid subtree's type.

## Evaluating the parity

Use the dot product to identify $V$ with its dual. On $E=\bigwedge^m V$ let $[x,y]$ be the coefficient of the fixed volume element $e_1\wedge f_1\wedge\cdots\wedge e_m\wedge f_m$ in $x\wedge y$. For two products of $m$ linear forms on $V$, the sum over $A\in V$ of their ordinary product is the pairing of their exterior products. Indeed the sum of a degree-$2m$ polynomial over the Boolean cube retains precisely the monomial using every coordinate once. Its coefficient in a product of linear forms is their determinant in characteristic two.

Replace each homogeneous degree-$m$ monomial on the first and second inputs of $R$ by its exterior product. The resulting tensor is $K=\sum_t t\otimes\bar t$, where $t$ ranges over the monomials choosing exactly one of $e_j,f_j$ in every plane and $\bar t$ chooses the other vector in each plane. Identifying $u\otimes v$ with the operator $x\mapsto u[v,x]$ gives the projection $P$ keeping these transversal monomials and killing all other basis monomials. It is self-adjoint for $[\ ,\ ]$. Permutations preserve this pairing. With $\rho$ their exterior action, the tensors for $R(\pi A,\pi B)$ and $R(A,\gamma B)$ represent $P'=\rho(\pi)^{-1}P\rho(\pi)$ and $P\rho(\gamma)$ respectively. Pairing in both variables gives the trace of the first adjoint times the second operator, as is seen on rank-one tensors. Hence (2) equals
$$
                          \operatorname{tr}_E(P'P\rho(\gamma)).       \tag{3}
$$

On the full exterior algebra use the differential $d(x)=\omega\wedge x$, where $\omega=\sum_j e_j\wedge f_j$. This bivector represents the inverse symplectic form and is fixed by every leaf permutation. It has square zero in characteristic two. The complex is the tensor product of the $m$ plane complexes, with $1\mapsto e_j\wedge f_j$ and $e_j,f_j$ closed. Each plane is the direct sum of this contractible pair and its two-dimensional homology. The total homology is therefore represented by the transversal monomials, all in degree $m$. Extend $P$ by zero on the other degrees. It is a chain map inducing identity on homology. The same holds for $P'$, by conjugation with the chain map $\rho(\pi)$.

For any chain endomorphism the total trace modulo two equals its trace on homology. Indeed the contributions from boundaries and from their isomorphic quotient of the preceding chain space occur twice. Here the differential raises degree by two, so this argument can be applied separately to the even and odd degree sequences. The operator in (3) is zero on all degrees other than $m$ and induces $\rho(\gamma)$ on homology. Applying the same trace identity to $\rho(\gamma)$ itself gives
$$
 (3)=\sum_{j=0}^{2m}\operatorname{tr}(\textstyle\bigwedge^j\gamma|_V)
    =\det(I+\gamma|_V)=C(\gamma)\qquad\text{in }\mathbb F_2 .
$$
For the last equality, multiple cycles have a fixed vector in $V$ because $h$ is odd. A full cycle has characteristic polynomial $1+X+\cdots+X^{h-1}$ there, which evaluates to one at $X=1$. This proves (1).

## Geometric cost and scope of the count

A recursive construction realizes every tree automorphism at linear cost in leaf order. Keep an input path and an output path visiting the leaves of a subtree, together with the matching between corresponding sites. The two ends of each path are the only four external terminals of this ball. Join the three child balls in a fixed shell, concatenating their input paths in their original order and their output paths in the order of the local permutation. There are six constant-size shell types. They can be made from a ball with three round holes and disjoint polygonal connecting arcs, triangulated relative to four fixed terminals on each hole. At a leaf use two single-site paths with a matching edge and four terminal stubs. Total cost is $O(h)$ because each tree node occurs once. Close the two root paths to one rim visiting the two banks in their required orders. Remove a neighbourhood of the rim opened at one gap; the complementary sphere ball carries the matching as a registered tangle at the same linear cost. [Opening the spatial rim and fixing the banks](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port)

The group has $6^{(h-1)/2}$ elements. For full $\gamma$, (1) rules out an empty intersection in every coset. Parity alone gives a lower success probability of $1/|H|$ for a uniform tree multiplier. The unrestricted fraction is $2/[h(h+1)]$. A comparable polynomial lower probability in *every* coset would be stronger. The [shared positive integration rule](exact-positive-transfer-for-hamiltonian-return-fractions.md) separately attains the exact product of the unrestricted fractions when many rows share setup cost. Neither statement supplies a superexponential count of unmarked spheres.

Equivalently, given two actual matchings $p,q$ in fixed numerical banks with $p^{-1}q$ full, one can supply a third matching $a\in H$ at cost $O(h)$ while **keeping both original matchings**. Both $p^{-1}a$ and $q^{-1}a$ are full. Substitute $g=a p^{-1}$ and $\gamma=q p^{-1}$ in (1) and cyclically conjugate the products. Thus the third matching comes from the same fixed geometrically inexpensive subgroup for every Hamiltonian pair.

For the single full-cycle test the tree group gives an exact positive fraction already at this degree. Over the reals, let $U$ be the full permutation representation. In $\bigwedge^j U$ an invariant vector assigns oriented coefficients to the $j$-subsets. If $j\ge2$, every such subset has a stabilizer element acting on its letters by an odd permutation. Indeed choose a deepest node with at least two occupied children. Each occupied child then has exactly one selected leaf. Exchange two of those subtrees, using mutually inverse rooted isomorphisms taking their selected leaves to one another. This fixes every other selected leaf. Hence all the coefficients vanish in an invariant vector. Transitivity also gives no invariants on the real standard space in degree one. As its exterior powers are subrepresentations of those of $U$, the average of the $j$th standard exterior action over $H$ is zero for $j>0$. The real determinant formula for $C$ now gives $|H\pi\cap\{C=1\}|=|H|/h$ for every $\pi$. This supplies one common linear-cost multiplier meeting that exact fraction on any family for the single test. [Real determinant formula](exact-positive-transfer-for-hamiltonian-return-fractions.md#a-small-positive-integration-rule-on-the-symmetric-group)

The [standalone verifier](verify_ternary_tree_return_parity.py) exhausts $S_3$ for every reference and $S_9$ for five references. For the numerical nine-cycle the 280 coset counts range from 19 to 57 and are all odd. For the reference consisting of three disjoint 3-cycles they range from 18 to 90 and are all even. The verifier checks the exact single-cycle fraction in every coset as well.
