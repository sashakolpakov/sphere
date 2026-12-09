# Counting finite actions close to a virtually polycyclic quotient

Let \(\Gamma\) be a fixed finitely generated group and \(w_1,\ldots,w_s\) fixed elements. Suppose \(V=\Gamma/\langle\!\langle w_1,\ldots,w_s\rangle\!\rangle\) is virtually polycyclic. For each actual index-\(n\) subgroup, let \(k(H)\) be the sum of the numbers of sheets moved by the \(w_i\) in its coset action. Then
\[
 \#\{H\le\Gamma:[\Gamma:H]=n,\ k(H)\le k\}
       \le \exp(Cn)\,(n+1)^{Ck}.
\]
The constant depends on the fixed groups, words and generating lists. No homology condition is required. In particular, \(k=O(n/\log(n+1))\) gives an exponential upper bound and \(k=o(n)\) gives growth \(\exp(o(n\log n))\). The proof counts approximately satisfied equations directly.

## Triangular conjugation relations

Fix generators \(X_1,\ldots,X_r\) and, for each \(i<j\), a word \(u_{ji}\) in the first \(j-1\) generators. For an \(r\)-tuple \(\alpha\) of permutations on \(n\) sheets, define its defect as the sum, over \(i<j\), of the numbers of entries in which
\[
  \alpha_j\alpha_i\alpha_j^{-1}\quad\text{and}\quad
           u_{ji}(\alpha_1,\ldots,\alpha_{j-1})
\]
differ. There is a constant \(c_r\) such that the number of simultaneous conjugacy classes of tuples of defect at most \(k\) is at most \(\exp(c_r n)(n+1)^k\). The number of labelled tuples is at most \(n!\exp(c_r n)(n+1)^k\).

Proceed by induction through the generator list. At rank zero there is one tuple up to conjugacy in each degree. Take a representative prefix \(\alpha\) of rank \(j-1\) and defect \(a\). It has \(n!/|Z(\alpha)|\) labellings, where \(Z(\alpha)\) is its simultaneous centralizer in \(S_n\). The fibre of
\[
 \sigma\longmapsto(\sigma\alpha_i\sigma^{-1})_{1\le i<j}
\]
over any attained target has exactly \(|Z(\alpha)|\) elements. To realize at most \(h\) additional discrepancies, its target differs from the one prescribed by \(u_{ji}(\alpha)\) in at most \(h\) entries. There are at most \(2^{(j-1)n}(n+1)^h\) targets, by specifying the changed entries and new values. Multiplying by the number of prefix labellings cancels the centralizer. Sum over \(a\le k\) using the induction bound for prefixes of defect \(a\), with \(h=k-a\). There are only \(O_j(n+1)\) attainable values of \(a\). This proves the labelled bound at rank \(j\).

For transitive \(j\)-tuples the centralizer acts freely on the sheets, so each simultaneous conjugacy class has at least \((n-1)!\) labelled tuples. The resulting unlabelled connected bound absorbs the factor \(n\) into the exponential. An arbitrary tuple is the disjoint union of its transitive restrictions. Defect is additive over the orbits, as all words act within each orbit. For an upper bound, order the orbit sizes \(n_1,\ldots,n_\ell\) and their defects \(k_1,\ldots,k_\ell\). There are at most \(2^n\) size compositions, and at most \(\exp(O_j(n))\) weak defect compositions, since \(\ell\le n\) and total attainable defect is at most \(\binom{j}{2}n\). Multiplying the connected bounds gives
\[
 \prod_a \exp(c n_a)(n_a+1)^{k_a}\le \exp(cn)(n+1)^k.
\]
This proves the unlabelled claim and completes the induction.

## Restriction to a normal subgroup

Choose a normal finite-index polycyclic subgroup \(A\) of \(V\) by taking the core of a finite-index polycyclic subgroup. Let \(R\) be its inverse image in \(\Gamma\), of fixed index \(b\). Choose a polycyclic sequence for \(A\) in ascending order. Each prefix generates a normal subgroup of the next prefix, with cyclic quotient. Thus there are words \(u_{ji}\) of the type just counted that express conjugation by generator \(j\) on all earlier generators. Fix lifts of the sequence to \(R\). Supplement these lifts by a fixed finite list \(S\) generating \(R\) together with them. Each element of \(S\) has image in \(A\) represented by a fixed word in the sequence.

In \(\Gamma\) every chosen conjugation relation, and every equality between an element of \(S\) and its chosen word, holds modulo \(\langle\!\langle w_1,\ldots,w_s\rangle\!\rangle\). Choose one finite product of conjugates of \(w_i^{\pm1}\) witnessing each equality. Conjugation invariance and subadditivity of support bound the total number of discrepant entries in all these equalities by \(C_0 k(H)\). The tuple estimate bounds the number of labelled restrictions on the polycyclic lifts by \(n!\exp(C_1n)(n+1)^{C_0k}\). Once these lifts are specified, the additional generator values differ from prescribed words on a total of at most \(C_0k\) entries. The same marked-entry count contributes at most \(\exp(C_2n)(n+1)^{C_0k}\). Relations specifying orders of finite polycyclic factors can be omitted in this upper estimate.

For any original restriction \(R\to S_n\) which extends transitively to \(\Gamma\), normality and index \(b\) give at most \(b\) orbits. A centralizing permutation permutes these orbits and is determined on each by the image of one sheet. Thus its centralizer has size at most \(b!n^b\). Each extra generator of \(\Gamma\) must intertwine this restriction with its conjugate by that generator. If intertwiners exist, they form a single coset of its centralizer. There are only polynomially many extensions for fixed \(\Gamma,b\). Finally divide the transitive labelled action count by \((n-1)!\), the number of labellings with distinguished coset fixed, to obtain the theorem.

## The Borromean group and comparison with stability

For the Borromean orbifold \((4,4,4)\), the quotient imposing the meridian-square relations is the Euclidean orbifold \((2,2,2)\) and has a finite-index translation group \(\mathbb Z^3\). If \(v\) is the total number of four-cycles of the three meridians, the support sum for these relations is exactly \(4v\). Hence all actions with \(v=O(n/\log n)\) already have at most exponential count, including natural alternating and symmetric monodromy and every topology of the canonical completion. The argument leaves open the homology or sphere count at larger \(v\). [Cooper–Hodgson–Kerckhoff, Example 2.32](https://web.math.ucsb.edu/~cooper/37.pdf#page=43) · [Comparison with the permutation-stability estimate](sparse-branching-stability-count.md)

Becker–Mosheiff prove polynomial stability in permutations for finitely generated abelian groups. That theorem produces a nearby exact action on the same sheets and gives the earlier \(n/(\log n)^D\) sufficient range. The counting proof above uses no repair map and implies no linear stability estimate. Lazarovich–Levit's Theorem A gives permutation stability of finitely generated virtually free groups. An arbitrary virtually free quotient can itself have factorially many subgroups even with \(k=0\), as the free group of rank two shows. Similarly a closed hyperbolic surface group has factorial subgroup growth already at zero defect. Stability alone cannot yield the same exponential estimate in these cases. [Becker–Mosheiff](https://doi.org/10.1093/imrn/rnaa017) · [Lazarovich–Levit](https://doi.org/10.4171/GGD/735) · [Liebeck–Shalev on Fuchsian subgroup growth](https://www.ma.imperial.ac.uk/~mwl/fuchs.pdf)

The scale \(n/\log n\) is sharp for the general theorem. Take \(\Gamma=F(x,y)\) and impose the commutator relation to obtain \(\mathbb Z^2\). Choose \(x\) to be an \(n\)-cycle and \(y\) a single \(t\)-cycle for \(2\le t\le n/2\). The action is transitive and the commutator moves at most \(2t\) sheets. There are exactly \(\binom nt(t-1)!\) actual subgroups represented by such actions, by the labelled count and division by \((n-1)!\). This number is at least \((n/2)^t/t\), so \(t\log n/n\to\infty\) gives superexponential counts. This sharpness example concerns the general theorem. It imposes no lower bound on the number of Borromean sphere covers.

At a fixed positive linear defect the exponent one on \(k\) in the tuple bound is also sharp. In the same free-group example keep \(x=(1\,2\,\cdots\,n)\) and let \(y\) be any permutation of \([1,\ell]\) fixing the complement, with \(\ell<n\). Then \(xyx^{-1}\) and \(y\) differ only on \([1,\ell+1]\). The \(\ell!\) different choices give distinct actual subgroups: a conjugacy between two such based actions must centralize \(x\) and fix sheet one and is therefore trivial. Taking \(\ell=k-1\) with \(k/n\) tending to a positive constant less than one gives \((n+1)^k\exp(-O(n))\) examples.

## Sharpness for all Borromean actions before imposing topology

Let \(n\) be even and \(1\le v\le n/4\). Killing one Borromean meridian leaves the two-component unlink, so its order-four orbifold group has a quotient \(C_4*C_4\). Use its two generators \(x,y\). We construct transitive actions in which \(x\) has exactly \(v\) four-cycles and \((n-4v)/2\) two-cycles, and \(y\) has \(n/2\) two-cycles. The third meridian fixes every sheet. There are at least
\[
                 \frac{(2v-1)!!}{v4^v}\ \ge\ v^v\exp(-O(v))
\]
unbased actions, hence at least as many actual subgroups, for every such \(n,v\).

First take \(n=4v\). Regard the cycles of one fixed \(x\) as \(v\) labelled vertices with four cyclically ordered half-edges each. Designate one outgoing and one incoming half-edge at each vertex. Choose a directed Hamiltonian cycle on the vertices, pairing each outgoing half-edge to the next incoming one. Pair all remaining \(2v\) half-edges arbitrarily. Distinct choices give distinct fixed-point-free involutions \(y\), and the Hamiltonian cycle ensures transitivity. There are \((v-1)!(2v-1)!!\) choices. Since the centralizer of \(x\) has size \(4^v v!\), simultaneous conjugation gives the stated lower bound. For \(n>4v\), subdivide any one of the paired edges by \((n-4v)/2\) vertices of degree two. Their two half-edges carry the unique cyclic order. Smoothing all the two-valent vertices recovers the original four-valent map, so this operation preserves the number of distinct unbased actions.

The fundamental group of every canonical branched completion in this family is free of rank \(1+v\). The Bass–Serre quotient for the sheet stabilizer in \(C_4*C_4\) has \(n\) edges and \(c(x)+c(y)=n-v\) vertices, with trivial edge stabilizers and finite cyclic vertex stabilizers. These stabilizers are precisely the residual local isotropy groups up to conjugacy: the effective base branch set is the two-component unlink, with no other singularities. Killing their normal closure to obtain the underlying covering manifold leaves the graph's free fundamental group. Consequently the \(n/\log n\) threshold for an exponential bound on **all** order-four Borromean actions cannot be enlarged by an unbounded factor, already at prescribed meridian profiles. This argument supplies no superexponential lower bound for sphere covers or rational homology sphere covers.

## Relation to classical subgroup growth

At \(k=0\) the entire coset action factors through \(V\). The exact number is therefore the ordinary index-\(n\) subgroup count of \(V\), which is polynomially bounded in \(n\) for fixed virtually polycyclic \(V\). This is an instance of the Lubotzky–Mann–Segal polynomial subgroup growth theorem: for finitely generated residually finite groups, polynomial subgroup growth is equivalent to being virtually solvable of finite rank. Virtually polycyclic groups satisfy these hypotheses. [Lubotzky–Mann–Segal, *Finitely generated groups of polynomial subgroup growth*](https://doi.org/10.1007/BF02808118) · [Lubotzky–Segal, *Subgroup Growth*, Theorem 5.1](https://math.huji.ac.il/~alexlub/BOOKS/subgroup%20growth/subgroup%20growth.pdf#page=110)

The transitive-action factor \((n-1)!\) and decomposition into transitive orbits are the classical link between permutation representations and index-\(n\) subgroups. Müller develops this correspondence for representations in finite wreath products. Here the positive-\(k\) estimate follows directly from the fibres of simultaneous conjugation, the number of possible changed entries and the finite-index restriction argument above. Neither an asymptotic for free subgroups of a virtually free group nor a numerical stability rate is an input to that estimate. [Müller, *Enumerating Representations in Finite Wreath Products*](https://www.sciencedirect.com/science/article/pii/S0001870898918850)
