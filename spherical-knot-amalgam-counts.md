# Counting sphere covers of connected sums of spherical knot orbifolds

Fix an oriented knot orbifold with underlying space $S^3$, singular knot $K$ of order $r$, and universal orbifold cover $S^3$. Write $F$ for its finite orbifold group and $C=\langle c\rangle\le F$ for its cyclic meridian subgroup of order $r$. Take a connected sum of $m$ copies of $K$, with $m$ fixed and the factors distinguished. The factors may also be different spherical knot orbifolds with the same meridian order, using the corresponding $F_i$ in the formulas.

A knot-group monodromy factors through
$$
               W=F *_C F *_C\cdots *_C F
$$
exactly when the permutation of a meridian satisfies $\rho(c)^r=1$. Indeed the orbifold quotient imposes the normal closure of the meridian's $r$-th power, and van Kampen for the meridional connected sum identifies the factors over that meridian. Equivalently, the length of each meridian cycle divides $r$. The theorem applies to each fixed trefoil index $r=2,3,4,5$, where the single-knot orbifold is spherical. [Trefoil group orders and primary references](trefoil-orbifold-groups.md) · [Involution specialization and explicit nonfactoring action](trefoil-involution-covers.md)

For a fixed list of factors, both the generating function by degree for actual subgroups giving sphere total space and that for their conjugacy classes are algebraic over $\mathbb Q(z)$. On explicit permutation tables, the topology test takes $O(md)$ operations on sheet indices for degree $d$ and fixed factor groups.

## The local manifolds and the incidence graph

For $H\le F$ put
$$
 N_H=\big\langle\!\big\langle H\cap gCg^{-1}\ :\ g\in F\big\rangle\!\big\rangle_H .
$$
A transitive local $F$-set $F/H$ corresponds to the capped single-knot piece $Y_H=|S^3/H|$. This is a closed oriented 3-manifold: the point stabilizers are cyclic rotation groups over the knot or trivial elsewhere. Its fundamental group is $H/N_H$. Indeed the nonidentity elements of $H$ with a fixed point in the universal space belong precisely to the displayed intersections, and Armstrong's theorem identifies the fundamental group of the orbit space with the quotient by their normal closure. Thus $Y_H$ is $S^3$ precisely when $H=N_H$, by Poincaré. Call those $H$ admissible. Everything in the test is finite multiplication-table data. [Armstrong's orbit-space theorem](https://wrap.warwick.ac.uk/id/eprint/74313/1/WRAP_Thesis_Armstrong_1966.pdf#page=5)

For a transitive $W$-set put a central vertex at each $C$-orbit and a factor vertex of colour $i$ at each transitive $F_i$-orbit. Join a central vertex once to its containing orbit of each colour. The graph is connected by transitivity. If $n$ is its number of central vertices and $p_i$ its number of factor vertices of colour $i$, its cycle rank is
$$
                     \beta=1+(m-1)n-\sum_i p_i .
$$
In the actual connected-sum splitting, each of the $m-1$ splitting spheres meets the knot in two points. Its lifts are $n$ spheres, one per meridian cycle, by covering the twice-punctured sphere and capping. Capping the lifted single-factor pieces by lifts of trivial one-string tangles uses balls and yields exactly the $Y_H$ for their orbit stabilizers $H$. Thus the topological gluing graph, with $\sum_i p_i$ vertices and $(m-1)n$ edges, has the same cycle rank. The total space is the oriented connected sum of these local manifolds and $\beta$ copies of $S^1\times S^2$. In particular it is a sphere if and only if **every stabilizer is admissible and the incidence graph is a tree**. Its fundamental group is the free product of those of the summands.

For fixed $F$, precompute its multiplication table, words for its elements in fixed generators, and its admissible subgroups. The $C$-orbits and each colour's $F_i$-orbits on the sheets are found by traversal. Test the stabilizer of one sheet of each orbit by the finitely many element words. Thus the local groups, transitivity and $\beta$ are checked in $O(md)$ operations for fixed factor groups. If validity has not been assumed, test the permutations and the fixed presentation relations in the same bound.

## Planted branches with a marked sheet

Each local $F$-set $F/H$ has a collection of ports, its $C$-orbits. A central vertex of type $h\mid r$ is a transitive $C$-set of size $h$. It has one incident factor of every colour, with an equivariant bijection to the port on that factor. Such decorated trees, up to isomorphisms of the local sets respecting all identifications, give exactly the sphere actions when the local $H$ are admissible. Take the disjoint central $C$-sets as the sheet set, and transfer the action of every factor to its incident central sets by the port bijections. This defines one action per colour agreeing on $C$. Conversely restriction of a global action provides those identifications. Isomorphisms in both directions are the same. Weight each central vertex by $z^h$ and each factor vertex by one, so the total exponent is the covering degree.

Let $A_{h,i,k}$ count planted branches at a central $h$-vertex with a distinguished sheet and the parent edge of colour $i$ omitted, fixed under moving the distinguished sheet forward $k$ steps by $c$. Let $B_{h,i,k}$ count the complementary branch at a factor of colour $i$ with a distinguished sheet on its incoming $h$-port. Its incoming central vertex is excluded. Here $k$ is taken modulo $h$. The value at $k=0$ counts all such marked branches. Fixed means isomorphic to the branch with its distinguished point moved.

A marked transitive $F$-set has an actual sheet stabilizer $H$, giving the model $F/H$ rooted at $H$. Its incoming orbit has size $[C:C\cap H]=h$. It admits an equivariant automorphism taking $H$ to $c^kH$ exactly when $c^k$ normalizes $H$. The automorphism is then uniquely
$$
                       f(gH)=g c^k H .
$$
It preserves the incoming port. Its order is exactly $u=h/\gcd(h,k)$, since its $j$-th power fixes the marked sheet exactly when $h\mid kj$, and an equivariant automorphism of a transitive set fixing a point is the identity.

For each orbit $O$ of $f$ on the other ports put $\ell_O=|O|$, choose one port $P$ in $O$ with $b_O=|P|$, and define $k_O\bmod b_O$ by $f^{\ell_O}y=c^{k_O}y$ on $P$. This is independent of the choice of $y\in P$ since $f$ commutes with $C$. The same translation occurs on each port of $O$. Then
$$
\begin{aligned}
 A_{h,i,k}(z)&=z^h\prod_{j\ne i}B_{h,j,k}(z),\\
 B_{h,i,k}(z)&=
 \sum_{\substack{H\le F_i\ {\rm admissible}\\{}[C:C\cap H]=h,\ c^k\in N_{F_i}(H)}}
       \prod_{O\ {\rm on\ other\ ports}}
              A_{b_O,i,k_O}(z^{\ell_O}) .
\end{aligned}
$$
Indeed a marked sheet determines the identification of its $C$-orbit. At a factor choose an arbitrary reference sheet on every outgoing port. The marked incoming factor set has trivial pointed automorphism group. Under the incoming rotation the decorations around one port orbit are determined by the decoration on its representative, with consistency exactly under the residual translation $k_O$. Repeating this decoration $\ell_O$ times substitutes $z^{\ell_O}$. The sum over actual incoming-sheet stabilizers needs no division. The series for actions with a distinguished sheet, equivalently actual subgroups of $W$, is
$$
                         R(z)=\sum_{h\mid r} z^h\prod_i B_{h,i,0}(z).
$$

## Burnside averaging and algebraicity

Write $D_H=\operatorname{Aut}_F(F/H)$, represented by right translations from the normalizer $N_F(H)$ modulo $H$. The series rooted at a central vertex, at a factor vertex of colour $i$, and at a central-to-factor incidence edge of colour $i$, respectively, are
$$
\begin{aligned}
 U_C&=\sum_{h\mid r}\frac{z^h}{h}\sum_{k=0}^{h-1}\prod_i B_{h,i,k}(z),\\
 U_{F_i}&=\sum_{[H]\ {\rm admissible}}\frac1{|D_H|}
 \sum_{f\in D_H}\prod_{O\ {\rm on\ all\ ports}}
                         A_{b_O,i,k_O}(z^{\ell_O}),\\
 U_{E_i}&=\sum_{h\mid r}\frac1h\sum_{k=0}^{h-1}A_{h,i,k}(z)B_{h,i,k}(z).
\end{aligned}
$$
For the middle line take one $H$ per conjugacy class and use the same return translation for each orbit of ports, allowing all the ports. Forgetting a distinguished central sheet averages over its $h$ rotations. At an incidence root the two marked sheets were identified, so the same rotation is used on both sides. Tree dissymmetry gives the ordinary series for conjugacy classes of subgroups
$$
                     U(z)=U_C+\sum_i U_{F_i}-\sum_i U_{E_i}.
$$
No automorphism inverts an incidence edge because its endpoint types differ. For each underlying decorated tree the quotient by its finite automorphism group is a tree, so the number of vertex-rooting orbits minus the number of edge-rooting orbits equals one.

The equations are finite but contain power substitutions. To establish algebraicity induct on the order $u$ of the incoming port rotation. In the planted equation $f$ has that exact order, so $\ell_O\mid u$. The order of the return translation divides $u/\ell_O$. If $\ell_O>1$, the series on that orbit therefore has smaller rotation order and is already algebraic; substituting $z^{\ell_O}$ preserves algebraicity. If a residual translation has order $u$, its port orbit has length one, so its argument is $z$ itself. With all smaller orders known, eliminate $B$ by its finite sums and products. The unknown $A$ of this order satisfy a finite polynomial system
$$
                        A_j=z^{h_j}P_j(A_1,\ldots,A_k)
$$
over the field generated over $\mathbb Q(z)$ by the known lower-order series and their needed power substitutions. All coefficients in these particular $P_j$ are regular at zero. This description includes order one, where all port orbits are singletons. Coefficients are uniquely determined recursively since $h_j\ge1$.

For clarity, algebraicity also follows directly from the Jacobian. Over the field of coefficients take the differentials of these polynomial equations in the field obtained by adjoining the unknown $A_j$. The Jacobian of $A_j-z^{h_j}P_j$ is the identity at $z=0$, hence it is invertible in that field. All $dA_j$ vanish. In characteristic zero a finitely generated field extension with zero module of differentials has transcendence degree zero, proving algebraicity; this is the algebraic implicit function theorem in this case. The induction proves all planted series algebraic. The factor-root Burnside sum can involve automorphisms of order greater than $r$, but its return translations are on ports of length dividing $r$, so every substituted planted series it uses has already been obtained. Both $R$ and $U$ are thus algebraic. Their coefficients are exponentially bounded for each fixed list of factors, also directly by ordering the incidence tree: it has at most $(m+1)d$ vertices and only finitely many local types, ports and cyclic identifications.

The specialization $r=2$ simplifies to the explicit three-equation model for the composite trefoil. The general equations count all indices dividing the chosen $r$; in particular order four includes order two. The degree exponent counts sheets, and every series concerns projections onto the specified base.

## Prime trefoil indices three and five

For a prime index $p$, discard the central vertices of type one and retain the central $p$-vertices, all incident factor vertices, and their mutual incidences. If $m\ge2$, each retained central vertex has degree $m$. If every admissible transitive local set with a moving $p$-orbit has at least two such orbits, each retained factor vertex has degree at least two. A nonempty finite graph of minimum degree two contains a cycle. Thus a sphere tree must have no moving $p$-orbit. The meridian normally generates the knot group, so the only transitive sphere action then has degree one.

At $p=3$ the local group has order 24, abelianization $C_3$ and cyclic-cover kernel $Q_8$. All involutions lie in $Q_8$, with its unique involution. A nontrivial admissible subgroup must be generated by elements of order three, so its order belongs to $\{3,6,12,24\}$. Index two is impossible by abelianization. An order-six subgroup has a unique involution and is cyclic, so is not generated by elements of order three. There are four Sylow three-subgroups: the only alternative is a unique normal one, impossible since the meridian normally generates the entire group. The admissible subgroups are therefore $1$, the conjugate order-three subgroups, and the whole group. Their transitive sets have respective port profiles $3^8$, $1^2 3^2$, and $1$. The middle set has eight sheets and $|N_F(C)|/|C|=2$ fixed sheets. The preceding tree obstruction applies.

At $p=5$ only the exclusion of a single moving five-cycle is needed. If a transitive local set has precisely one, its degree $d$ satisfies $5\le d\le9$: the two generating conjugate meridians act by five-cycles, and their supports must meet and cover the set. The cyclic-cover kernel is $\mathrm{SL}_2(5)$, with characteristic central involution. It is also central in the full group. In a transitive action this involution is either trivial or fixed-point-free. In the latter case it gives a transitive block system on $d/2\le4$ pairs. The meridian of order five acts trivially on the blocks, so all its conjugates do likewise, a contradiction. Hence the action factors through the quotient by this involution.

That quotient is $A_5\times C_5$. Indeed the kernel is now $A_5$, the meridian splits the cyclic quotient of order five, and its conjugation on $A_5$ is inner because $\operatorname{Out}(A_5)=C_2$. Write that conjugation as conjugation by $a\in A_5$; then $a^5=1$ by triviality of its centre, and $a^{-1}c$ generates a central complementary $C_5$. If the central $C_5$ acts nontrivially, it acts freely, so $d=5$. It is regular and its centralizer on the sheets is cyclic, making the entire action cyclic. The stabilizer is nontrivial and contains no nontrivial conjugate of a meridian power, so is inadmissible. If this $C_5$ acts trivially, the action factors through $A_5$. The degree divides $60$ and lies between five and nine, giving $d=5,6$. The point stabilizer in $A_5$ has order 12 or 10. The first has no element of order five and the second has a unique Sylow five-subgroup. Neither is generated by elements of order five. An admissible stabilizer upstairs would project to generators of precisely this kind (allowing identities), a contradiction. Thus the tree obstruction applies also at $p=5$.

Consequently the rooted and ordinary sphere series for composites of $m\ge2$ trefoils are both exactly $z$ when the meridian order divides three or when it divides five. This is a statement about the specified projection. It permits other covering degrees when the restriction on the meridian is changed. [Spherical groups and cyclic-cover kernels](trefoil-orbifold-groups.md)

## The fourth-power trefoil and exact meridian order

At $r=4$ the local group has an admissible $C_4^2$ stabilizer with two fixed meridian sheets and one meridian four-cycle. The finite local-stabilizer calculation also gives three explicit rooted branch polynomials for all fourth-power sphere covers. In particular a central four-cycle, with one such six-sheeted factor set of each colour and two private fixed sheets per colour, gives a sphere in degree $4+2m$. At every private singleton the unused colours receive trivial one-sheet factor sets. This is an actual order-four meridian, and the decorated incidence graph is a tree. The finite Burnside formulas above give the ordinary, unrooted series as well. [Fourth-power stabilizers, sphere example, and explicit rooted polynomials](trefoil-meridian-powers.md#composite-knots-and-the-fourth-power-rooted-enumeration)

For the fourth-power family the series restricted to meridians of exact order four is the fourth-power series minus the second-power series, for either rooting convention. This follows by viewing both sets as actions of the original knot group. In general, when the relevant divisors are considered, ordinary Möbius inversion on the divisibility lattice separates exact order from order dividing $r$.

The degree $4+2m$ is the minimum for exact order four when $m\ge2$. The $m$ factor sets incident to a chosen central four-cycle each have at least six sheets by the local table. Outside those four common sheets the sets are pairwise disjoint. Any additional shared sheet belongs to a second common meridian orbit, giving a cycle in the incidence graph. Thus there are at least $4+2m$ sheets. At equality every displayed factor set has the unique admissible six-sheet type with a four-cycle, namely $F_4/C_4^2$. They exhaust the sheets, with two private fixed sheets per factor. Every remaining factor vertex has just one central neighbour, since any two central vertices already lie in the connected displayed subtree. The central four-cycle already has its neighbour of each colour, so the remaining factor vertices are trivial one-sheet leaves.

There are exactly $2^{m-1}$ ordinary sphere projections with exact meridian order four in this degree. The stabilizer $H=C_4^2$ has three conjugates, so $|N_{F_4}(H)/H|=96/(3\cdot16)=2$. Its nonidentity equivariant automorphism preserves the unique four-cycle and acts freely on its sheets, hence acts there as a half-turn. Relative to a fixed sheet on the common four-cycle, each factor has two choices of cyclic identification modulo this half-turn. A global quarter-turn exchanges the two phases at every factor simultaneously. This gives $2^{m-1}$ orbits. Each has deck group $C_2$: the half-turn extends uniquely over all factor sets, and a quarter-turn changes each phase. An automorphism acting trivially on the central four-cycle fixes a sheet of the transitive action and hence is the identity. The number of actual subgroups in this minimal degree is consequently $(4+2m)2^{m-1}/2=(m+2)2^{m-1}$. The meridian profile has one four-cycle and $2m$ fixed sheets. [Local stabilizer classes and indices](trefoil-meridian-powers.md)
