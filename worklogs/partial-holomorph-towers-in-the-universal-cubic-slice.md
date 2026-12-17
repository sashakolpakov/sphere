# Imprimitive contributions to the universal cubic conjugacy count

Let \(\Gamma=V_4*_{C_2}A_4\) act transitively on \(d=12k\) sheets with regular local Klein and tetrahedral charts. The universal symmetric count promotes a marked sheet from this action to degree \(12k+1\). Its number of successful marked classes is at most \(d\) times the number of unmarked transitive actions in the original sector. The bounds below therefore apply also where a cubic conjugate has unique completion and trivial simultaneous centralizer. [Universal count and promotion](one-return-over-two-fixed-klein-and-tetrahedral-charts.md) · [Rigid cubic conjugates](unique-cubic-conjugates-for-the-unrestricted-sphere-count.md)

## Any relative fibre, including natural symmetric monodromy

Suppose the unpromoted action has a block system of block size \(b\); put \(a=d/b\). Let \(X=K\backslash\mathcal T\) be the graph of groups for the based top action's stabilizer \(K\), where \(\mathcal T\) is the Bass–Serre tree for the displayed amalgam. Vertices come from the two factors, ordinary unoriented edges from their common order-two subgroup. The inclusions act without edge inversions, and all local groups \(K_z\) are the actual intersections with conjugates of the corresponding finite groups. The sum below runs over all relative degree-\(b\) fibre actions up to \(K\)-equivariant bijection, including disconnected ones, for which every sheet stabilizer is torsion-free. If some vertex-group order fails to divide \(b\), the mass is zero. Otherwise it is exactly
\[
 \sum_Y \frac1{|\operatorname{Aut}_K(Y)|}=
 \frac{\prod_{e\in E(X)} c_b(K_e)}
      {\prod_{v\in V(X)} c_b(K_v)},\qquad
 c_b(J)=|J|^{b/|J|}(b/|J|)! .
\]

Indeed a finite subgroup of a group acting without inversions on a tree fixes a vertex, by taking the centre of its finite orbit subtree. A torsion-free stabilizer is therefore equivalent to a free local fibre action at every vertex. At each vertex there is, up to a bijection, just one free \(K_v\)-set of size \(b\); its centralizer has order \(c_b(K_v)\). An edge attaches the restrictions of two free local sets by a \(K_e\)-equivariant bijection, with \(c_b(K_e)\) choices. Give each unoriented edge one chosen direction, its opposite using the inverse bijection. The product of the vertex centralizers changes these choices by coordinate changes at the vertices. Gluing along a maximal tree identifies the vertex fibres and recovers the usual group action from the remaining stable letters; conversely a \(K\)-action supplies those local sets and transporting maps. Thus these orbits are exactly the required isomorphism classes and their stabilizers are the equivariant automorphisms, proving the mass formula. Torsion-free stabilizers here give exactly regular local charts on inducing to \(\Gamma\).

The weighted edge and vertex counts can be read on the \(a\) top sheets. For any local factor of order \(j\), the sum of inverse stabilizer orders on its orbits is \(a/j\). Consequently
\[
    \sum_e |K_e|^{-1}-\sum_v |K_v|^{-1}=a(1/2-1/4-1/12)=a/6 .
\]
All groups have order at most twelve, and the number of edges and vertices is \(O(a)\). The logarithm of the displayed mass is
\[
             \frac{ab}{6}(\log b-1)+O(a\log(2b)).
\]
An equivariant map on a connected fibre is determined by the image of one of its \(b\) sheets, so there are at most \(b\) times the mass many connected relative classes. Forgetting the map to the chosen top action can only reduce their count. The rooted Bass–Serre graph code for the \(a\)-sheet quotient, allowing any finite local stabilizers, gives at most \(e^{O(a)}a^{a/6}\) top actions. Thus the total \(U_k(b)\) of marked classes in the universal sector with this block size, even before applying its sphere test, satisfies
\[
 U_k(b)\le e^{O(k)}(12k/b)^{2k/b} b^{2k}.
\]
In particular \(b\asymp\log k\) gives \(\log U_k(b)=O(k\log\log k)\), and \(b\to\infty\) with \(\log b=o(\log k)\) gives \(o(k\log k)\). For the one-sheet top the mass is exactly \((6k)!/((3k)!12^k k!)\), recovering the direct local chart inventory. For a torsion-free top every local group in the formula is trivial and the mass is \((b!)^{a/6}\), agreeing with the free stabilizer of rank \(1+a/6\). [Top action count and direct local inventory](one-return-over-two-fixed-klein-and-tetrahedral-charts.md)

As a check with singular local groups, take the three-sheet top with \(u=1\), \(x=(012)\), \(v=(01)\), and \(b=4\). The three edge stabilizers have order two; the vertex stabilizers have orders two, four and four. The mass is \(8^3/(8\cdot4^2)=4\). Enumerating the 120 one-cube matchings and, for each, the three \(A_4\)-equivariant maps to this named top gives exactly 48 commuting maps. Dividing by the 12 relabellings of the one-cube chart independently gives four. [One-cube matching generator](verify_klein_tetrahedral_amalgam.py)

## Partial towers of regular or holomorph type

Suppose the bottom layers of a tower have successive fibre sizes \(b_1,\ldots,b_l\ge2\). Put \(B=\prod b_j\). At each such step assume the stabilizer of one parent on its children normalizes a regular permutation group. The global deck group and the remaining top are arbitrary. The number of marked classes admitting any such tower of this product is at most
\[
                       e^{O(k)}(12k/B)^{2k/B}.
\]
Summing over \(B\ge c\log(2+k)\) for any fixed \(c>0\) gives exponential total contribution.

For one level with \(a'\) parents and \(b'\) children per parent, let \(R\) be the normalized regular permutation group at a chosen parent \(P\). At any other parent \(P'\) transport this subgroup by a group element taking \(P\) to \(P'\). Changing the transport multiplies it on the right by an element of the original stabilizer, so the transported subgroup is independent of that choice. Choose one identification at \(P\) with the abstract left regular \(R\)-set and transport those coordinates to all fibres. Every generator arrow now normalizes that same regular permutation group in the common coordinates. It belongs to \(\operatorname{Hol}(R)\): after composing with a translation that fixes the image of the identity back at the identity, the resulting permutation induces and equals an automorphism of \(R\).

Thus choosing the abstract group and the \(3a'\) arrow maps specifies one representative of the lift. Fibre names and transport paths need no transmission. A group of order \(b'\) has a generating list of size at most \(\log_2 b'\), giving \(|\operatorname{Hol}(R)|\le(b')^{1+\log_2 b'}\). The number of isomorphism types of groups of order \(b'\) is \(\exp(O(\log^3(2b')))\). This level costs \(O(a'b')\) bits uniformly. [Finite group enumeration, p. 810](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n2-p04-p.pdf#page=42)

Decode from the coarsest action downwards. The sum of the child-set sizes across all levels is at most \(2d\) by geometric decrease in reverse. The sequence of fibre sizes costs \(O(\log^2(2d))\) bits; multiple towers for one input do not prevent the existence of one description. Applying the unrestricted top count to the \(d/B\) remaining sheets proves the bound. In particular, the top may have unbounded nonsolvable monodromy and the fibre groups may be affine with nonsolvable linear parts.

A bottom layer can also be extracted from any invariant block system whose block stabilizer has centralizer of order \(b'\) on its fibre. Transitivity makes that centralizer semiregular. Transport it to all fibres and refine each into its orbits. Its image on each new block is regular, normalized by that block's stabilizer. This applies even when the whole action has trivial centralizer.

The same tower bound allows interspersed primitive steps omitting their natural alternating group. Select a representative \(L\) of the primitive fibre image's conjugacy class and transport coordinates from one parent as above. Each coordinate arrow is in \(L\), since composing it with the source transport and inverse destination transport gives an element of the original parent stabilizer. There are at most \((b')^{O(\log b')}\) image types, and \(|L|\le4^{b'}\) when \(L\) omits \(A_{b'}\). The step again costs \(O(a'b')\) bits. This single-step estimate was already used for other flag towers. The partial-tower bound here retains the unrestricted cubic top exponent \((d/B)/6\). [Pyber–Shalev](https://www.sciencedirect.com/science/article/pii/S0021869396968180) · [Primitive group orders](https://www.renyi.hu/~maroti/primitive.pdf) · [Earlier primitive-step bound](a-two-colour-return-on-the-blocks-of-the-universal-mother.md)
