# Subgroup-counting bounds with a rational Betti number restriction

For a finitely generated group \(G\) let \(B_G(n,k)\) count actual subgroups of index \(n\) with rational first Betti number at most \(k\). Suppose there is a constant \(C_G\) such that \(B_G(n,k)\le C_G^n n^k\) for all \(n\ge1,\ k\ge0\). This bound is preserved by finite direct products, fundamental groups of finite connected graphs of such groups with finite edge groups, passage to finite-index subgroups, and extensions with finite kernel. For the zero-Betti statement alone the same operations preserve \(B_G(n,0)\le C_G^n\) assuming only this latter bound for the input groups. The assertions concern actual subgroups, hence also give upper bounds on conjugacy classes. [Homology-filtered subgroup growth and the manifold problem](finitely-presented-homology-growth.md)

## Direct products

For \(H\le A\times B\) of index \(n\), denote its projections by \(A'\), \(B'\) and their respective indices by \(a,b\). Put \(K_A=\{x:(x,1)\in H\}\) and \(K_B=\{y:(1,y)\in H\}\). These are normal subgroups of the projections, and Goursat's lemma describes \(H\) as a fibre product of epimorphisms \(A'\to Q\), \(B'\to Q\), where \(A'/K_A\cong Q\cong B'/K_B\). Write \(q=|Q|\); counting cosets gives \(n=abq\). For prescribed actual projections and \(q\), the exact number is
\[
       \sum_{\substack{[Q]\\|Q|=q}}
         \frac{|\operatorname{Epi}(A',Q)|\,|\operatorname{Epi}(B',Q)|}
              {|\operatorname{Aut}(Q)|}.
\]
Pairs define the same fibre product precisely when related by the same target automorphism on both maps, and this action on epimorphism pairs is free.

In the extension \(K_A\times K_B\to H\to Q\), rational homology in degrees above zero vanishes for the finite quotient with any rational coefficient module. Hence
\[
 H_1(H;\mathbb Q)
 =\bigl(H_1(K_A;\mathbb Q)\oplus H_1(K_B;\mathbb Q)\bigr)_Q
 \cong H_1(A';\mathbb Q)\oplus H_1(B';\mathbb Q).
\]
The two actions on the direct summands are exactly those arising from the two projection extensions. Thus the displayed counting formula can be summed over precisely the projections satisfying \(b_1(A')+b_1(B')\le k\).

Schreier's bound supplies \(d(A')\le c_A a\), \(d(B')\le c_B b\). The number of \(d\)-generated isomorphism types of groups of order \(q\ge2\) is at most \(q^{2(d+1)\lambda(q)}\), where \(\lambda(q)\) counts prime factors with multiplicity and is at most \(\log_2q\). Each epimorphism count is at most \(q\) to the corresponding generator number. Using the bound on generated group types with \(d=d(A')\), the sum for fixed projections is at most
\[
                  \exp\{O(a(\log q)^2+b\log q)\}
                           \le \exp(O(abq)).
\]
For \(q=1\) the sum is one. [Lubotzky–Segal, Chapter 2, Lemma 2.5 and Theorem 2.6](https://math.huji.ac.il/~alexlub/BOOKS/subgroup%20growth/subgroup%20growth.pdf#page=52)

For projection ranks \(i+j\le k\), the two projection counts multiply to at most \(C_A^a C_B^b a^i b^j\le \exp(O(n))n^k\). Summing over \(abq=n\) and the possible ranks changes the exponential constant only, since the ranks are bounded by \(c_A a,c_B b\). This proves the assertion for products; induction gives any fixed finite product.

## Finite graphs of groups with finite edge groups

Let \(G=\pi_1(\mathcal G)\) for a fixed finite connected graph of groups, its vertex groups finitely generated and its edge groups finite. An index-\(n\) subgroup acts on the Bass–Serre tree. Let \(Y\) be its connected finite quotient graph, \(\beta=|E(Y)|-|V(Y)|+1\). A vertex \(y\) above a base vertex \(v\) corresponds to an orbit of the base vertex group on its \(n\)-point fibre; write \(j_y\) for its size and \(L_y\) for its stabilizer in \(G_v\), of index \(j_y\). Thus \(\sum_{y\mapsto v}j_y=n\). Rational abelianization of the subgroup's Bass–Serre presentation gives
\[
                b_1(H)=\beta+\sum_y b_1(L_y).
\]
All edge stabilizers are finite, so their images impose zero rational abelian relations. Write \(k_y=b_1(L_y)\).

The number of vertices and edges of \(Y\) is \(O(n)\). Record a rooted plane spanning tree of \(Y\), base types and the sizes \(j_y\). Lists of positive sizes of total \(|V(\mathcal G)|n\) cost \(\exp(O(n))\). Record a based transitive local \(G_v\)-action on each orbit via its subgroup \(L_y\). The possible choices at the prescribed ranks cost at most \(\prod_y C_v^{j_y}j_y^{k_y}\). The rank list also costs \(\exp(O(n))\), since \(k_y=O(j_y)\) by Schreier.

For each incident base half-edge decompose this local orbit under the corresponding finite edge group. Its separate orbits are the attachment positions at \(y\). Order them deterministically by the fixed base half-edge order and the numbering in the based local action, obtained by traversal in fixed generators. The total number of such positions throughout the graph is \(O(n)\). Designate the \(2\beta\) positions paired away from the tree and pair them, at cost at most \(\exp(O(n))n^\beta\), allowing loops and repetitions of endpoint vertices. At each nonroot tree vertex choose its position leading to its parent; the product of the numbers of choices is exponential because each is at most a fixed constant times \(j_y\). Order the children by the remaining attachment positions at their parent. This reconstructs all tree incidences without allowing an arbitrary permutation at a high-degree vertex. At each paired incidence prescribe an equivariant identification between the two transitive finite edge-group orbits, with at most the order of that edge group in choices. The resulting local actions and identifications reconstruct the action of the base graph-of-groups fundamental groupoid; choosing a base sheet costs at most \(n\). This bounds the actual subgroups even if different choices of local roots and spanning trees encode the same one.

Finally \(n^\beta\prod_y j_y^{k_y}\le n^{\beta+\sum_y k_y}\le n^k\). Thus \(B_G(n,k)\le C_G^n n^k\). For \(k=0\), \(Y\) is a tree and each local stabilizer has rational Betti number zero. The same proof then needs only the vertex groups' zero-Betti bounds.

## Arbitrary edge groups when the vertex groups have exponential total counts

There is another extension with no finiteness assumption on the edge groups. Let \(\mathcal G\) be a fixed finite connected graph of finitely generated groups with injective edge maps. Suppose each vertex group has at most \(C_v^j\) actual subgroups of index \(j\), without a homology restriction. Then, for every field \(F\),
\[
 \#\{H\le\pi_1(\mathcal G):[\pi_1(\mathcal G):H]=n,\
                     b_1(H;F)\le k\}\le C_{\mathcal G}^n n^k.
\]
This applies, in particular, to any fixed finite graph of finitely generated virtually polycyclic groups with finitely generated edge groups. It permits infinite edge groups, non-surjective edge embeddings, amalgams and HNN extensions. Its constants depend on the fixed graph of groups.

Use the same local-action and named-port encoding as above. The underlying graph \(Y\) of the subgroup's Bass–Serre quotient has cycle rank \(\beta\le b_1(H;F)\): kill all vertex groups to obtain an epimorphism onto \(\pi_1(Y)\). Local actions now cost only \(\prod_y C_v^{j_y}=\exp(O(n))\), so their intrinsic Betti numbers need not be charged.

An orbit of an infinite edge group is still a finite transitive action. If its degree is \(l\), an equivariant identification with another such orbit is determined by one sheet's image and has at most \(l\) possibilities. Above each base geometric edge the sum of these degrees is exactly \(n\). Consequently all gluing identifications cost at most
\[
                \prod_{\text{lifted edges }e}l_e
                 \le \exp\!\left(\sum_e l_e\right)
                 =\exp(|E(\mathcal G)|n).
\]
The tree and its named ports have the preceding exponential encoding. Pairing the remaining \(\beta\) ports costs \(n^\beta\) up to an exponential factor, absorbed by the Betti cutoff. A marked sheet gives the actual subgroup. This proves the claim and also the reciprocal estimate \(\sum_{[G:H]=n}q^{-b_1(H;F)}\le e^{Cn}\) for \(q\ge n\), since Schreier bounds the possible Betti numbers by \(O(n)\).

The hypothesis here concerns total vertex-group counts; the earlier finite-edge result needs only the homology-restricted counts. Neither theorem justifies replacing its hypothesis by the other one when both vertex and edge groups have unrestricted factorial subgroup growth.

## Finite-index subgroups and finite kernels

If \(A\le G\) has finite index \(d\), every index-\(n\) subgroup of \(A\) is an index-\(dn\) subgroup of \(G\) with the same intrinsic Betti number. Consequently \(B_A(n,k)\le B_G(dn,k)\). Set \(k'=\min(k,c_A n)\) using Schreier's bound for subgroups of \(A\). Then \(B_A(n,k)=B_A(n,k')\le C_G^{dn}d^{k'}n^{k'}\le C_A^n n^k\). This proves passage to the finite-index subgroup; the reverse passage to arbitrary finite-index supergroups would require a separate argument.

For \(1\to K\to G\stackrel{\pi}{\to}\bar G\to1\) with \(K\) finite and \(\bar G\) satisfying the bound, \(G\) is finitely generated. For \(H\le G\) of index \(n\), set \(B=\pi(H)\), \(b=[\bar G:B]\) and \(P=\pi^{-1}(B)\). Then \(n=b[P:H]\), with \([P:H]=[K:K\cap H]\le|K|\). The extension of \(B\) by the finite group \(H\cap K\) gives \(b_1(H)=b_1(B)\) over \(\mathbb Q\). For each \(B\), the group \(P\) has \(O(b)\) generators by Schreier, so all its subgroups of index at most \(|K|\) together number at most \(\exp(O(b))\), by counting their based actions on sets of bounded size. Sum over \(b\mid n\) and use \(B_{\bar G}(b,k)\le C_{\bar G}^b b^k\). This proves \(B_G(n,k)\le C_G^n n^k\), including its zero-Betti version.

The arguments use standard group theory to produce these counting comparisons. They do not establish an exponential bound for the finite-abelianization stratum of the specific hyperbolic Coxeter quotient used in the three-manifold reduction.
