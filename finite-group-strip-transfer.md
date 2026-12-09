# Counting finite-group representations over every pairing of a planar strip

Fix a plane cubic support \(P\) with \(2g\) named spots, their cyclic orders and a vertex order of cutwidth at most four. Such an order comes with every [path-stacked support](dual-hamiltonian-subdivision.md). A completion \(\theta\) consists of a perfect matching of the spots and one of the three cyclic-order-reversing halfedge bijections at each matched pair. Let \(c_\theta\) be the number of resulting blue circuits. Read each circuit as a word in the \(g\) oriented seams and set \(\Pi_\theta=F_g/\langle\!\langle\text{blue words}\rangle\!\rangle\). Thus \(\Pi_\theta\) is the actual group of the compact source before capping spherical boundary. All \(3^g(2g-1)!!\) completions are included. A matching may cross an ordering cut arbitrarily many times.

For a finite group \(H\) of order \(h\) and a positive integer \(l\), the recurrence below computes exactly
\[
 Z_P(H,l)=\sum_\theta (lh)^{c_\theta}
                     |\operatorname{Hom}(\Pi_\theta,H)|.
\]
It takes polynomial time in \(g\) for each fixed \(H,l\). The same transfer computes weighted sums of actual index-\(d\) subgroups and gives an upper bound on the number of successful pairings using absence of small-index subgroups.

## Triple types and the recurrence

Assign to each physical support edge a letter in \(\mathcal A=[l]\times H\), with \(H\) acting freely by right translation on its second coordinate. There is one letter per edge, including an edge returning to the same spot. Read the three letters around each spot in its prescribed cyclic order. For a fixed completion orient each seam arbitrarily. A colouring is compatible if across every seam the matched triples differ by a single common right translation. The translation is then unique. Along a blue circuit its product, using inverse translations at backwards crossings, must equal the identity. Conversely, any homomorphism from \(\Pi_\theta\) determines the translations on all seams. An initial letter on each blue circuit uniquely propagates to its other edges, returning consistently because the full blue word holds in \(H\). These independent initial letters give exactly \((lh)^{c_\theta}\) colourings per homomorphism. This counts actual homomorphisms and retains the order of all noncommuting factors.

The spot type is the orbit of its triple under diagonal right translation and cyclic permutation of the slots. Let \(\mathcal T\) be the type set. Reversing the cyclic order induces an involution \(\tau\mapsto\tau^*\). For a representative of \(\tau\), let \(s_\tau\) be the number of cyclic slot permutations which take it to a simultaneous translate of itself. It is 1 or 3, and equals \(s_{\tau^*}\). Two spots can be mated precisely when their types are \(\tau,\tau^*\). If so there are \(s_\tau\) compatible reversing bijections, since these bijections form a coset of the cyclic stabilizer modulo simultaneous translation.

For a colouring with \(n_\tau\) spots of each type, its number of compatible completions is
\[
 K(n)=
 \prod_{\tau=\tau^*}\mathbf1_{2\mid n_\tau}
                  (n_\tau-1)!!\,s_\tau^{n_\tau/2}
 \ \prod_{\{\tau,\sigma\}:\ \sigma=\tau^*\ne\tau}
          \mathbf1_{n_\tau=n_\sigma}\ n_\tau!\,s_\tau^{n_\tau}.
\]
The second product runs once over each unordered pair of distinct types. An impossible histogram contributes zero, and the empty factors have value one. The double factorial pairs the named spots of a self-dual type. The factorial chooses a bijection between the named spots of two different types.

Process the vertices of \(P\) in the given order. A state consists of the letters on edges crossing the current cut and the type histogram of all processed spots. Start with empty data of weight one. At a new vertex use all incoming letters, assign its newly encountered edges all possible letters, and add one to the resulting cyclic type. For a loop choose its letter once for both incident slots. Forget the edges with no further endpoint and add multiplicities of identical new states. At the end the histogram multiplicity \(D_P(n)\) counts edge colourings with that histogram. Interchanging the colouring and pairing sums proves \(Z_P(H,l)=\sum_nD_P(n)K(n)\).

Write \(B=lh\). There are at most \(T=B^3/h\) types since diagonal translation acts freely. There are at most \(B^4\binom{2g+T}{T}\) states at a cut and at most \(B^3\) outgoing assignments per state. Types and stabilizer counts are obtained from the supplied multiplication table. Thus, with straightforward histogram operations, the bit running time is \(B^7\binom{2g+T}{T}\operatorname{poly}(g,B)\). Intermediate colouring counts and the final positive sum are bounded by \(B^{3g}3^g(2g-1)!!\), of bit length \(O(g\log((g+1)(B+1)))\). As a check, for the theta graph with opposite rotations, the three gluings give respectively three singleton words \(x\), or one word \(x^3\) in each of two cases. Thus \(Z=B^3+2B\,|\{a\in H:a^3=1\}|\).

## Actual subgroups and normal-quotient sieves

For \(d\ge2\), write \(a_d(\Pi)\) for the number of actual subgroups of index \(d\). For a set partition \(\pi\) of \([d]\), let \(Y_\pi=\prod_{A\in\pi}S_A\) be its Young subgroup and put \(\mu(\pi)=(-1)^{|\pi|-1}(|\pi|-1)!\). A permutation representation lies in \(Y_\pi\) exactly when its orbit partition refines \(\pi\). Möbius inversion on the partition lattice counts transitive representations. Each actual subgroup gives \((d-1)!\) labelings with its own coset labelled 1, since a transitive permutation action has no nonidentity automorphism fixing 1. Consequently for every positive multiple \(B\) of \(d!\),
\[
 \boxed{\quad
 \sum_\theta B^{c_\theta}a_d(\Pi_\theta)
    ={1\over(d-1)!}\sum_{\pi\vdash[d]}
                  \mu(\pi)\, Z_P(Y_\pi,B/|Y_\pi|).
 \quad}
\]
The sum ranges over set partitions. The passive letters \(B/|Y_\pi|\) make the circuit weight the same in every term. The subgroups in \(a_d\) may be nonnormal. For example \(a_2=h_{C_2}-1\), where \(h_J=|\operatorname{Hom}(\Pi,J)|\).

Put \(e_D(\Pi)=\sum_{d=2}^D a_d(\Pi)\). Fix a positive truncation order \(k\) and take \(B=(D!)^k\). For \(j\le k\) compute
\[
             M_j=\sum_\theta B^{c_\theta}\binom{e_D(\Pi_\theta)}j
\]
by expanding the binomial polynomial into products of the pointwise Young-subgroup formulas. A product \(\prod_i h_{Y_i}\) equals \(h_{\prod_iY_i}\), and \(|\prod_iY_i|\) divides \(B\) because there are at most \(k\) factors. Evaluate each term by \(Z_P(\prod_iY_i,B/|\prod_iY_i|)\), including the trivial target in the constant term. All these calculations are polynomial in \(g\) for fixed \(D,k\).

The alternating sum \(\sum_{j=0}^k(-1)^j M_j\) through an even \(k\) bounds from above the weighted number with \(e_D=0\); an odd truncation bounds it from below. The inequalities hold separately on every pairing by the ordinary binomial identity. Every successful pairing has \(e_D=0\), and its blue words span the rank-\(g\) abelianization of the seam free group, forcing \(c_\theta\ge g\). Dividing the even upper bound by \(B^g\) therefore gives a computable upper bound on the **unweighted** number of successful pairings on this fixed support. A nontrivial group can have \(e_D=0\) at a prescribed finite \(D\). The estimate also keeps the alternating-truncation error. On the aggregate of all universal strips, an explicit family of free-group covers proves that these unfiltered scalar polynomial majorants remain factorially large through a linear degree range. Further conditioning or another majorant is needed for an exponential sphere bound. [Construction and precise scope](subgroup-strip-moment-bound.md#positive-first-betti-number-forces-a-factorial-lower-bound-on-this-majorant)

A second probe uses a fixed nonabelian finite simple group \(S\). Let \(u(\Pi)\) be the number of distinct kernels of epimorphisms \(\Pi\to S\). Then
\[
       \binom{u(\Pi)}j=
            \frac{|\operatorname{Epi}(\Pi,S^j)|}
                 {j!\,|\operatorname{Aut}S|^j}.
\]
Indeed, coordinate epimorphisms with distinct kernels give the full product. Inductively a proper subdirect subgroup of \(S^{j-1}\times S\) projecting onto each side would yield a surjection \(S^{j-1}\to S\) identifying the last coordinate with an earlier one up to automorphism, by Goursat's lemma. Such a surjection uses just one factor since commuting normal images in nonabelian simple \(S\) cannot both be nontrivial. Epimorphisms are counted by Möbius inversion in the finite subgroup lattice of \(S^j\). With \(B=|S|^k\), each subgroup \(J\le S^j,\ j\le k\), uses the transfer \(Z_P(J,B/|J|)\). This gives the same even/odd bounds on the weighted zero-kernel count. For cyclic simple targets the independence claim for distinct kernels fails; the actual-subgroup sieve above needs no simplicity assumption.

## Relation to map and group-model enumeration

Boulatov's finite-group amplitudes impose all face equations on a single assignment of group elements and recover the based fundamental-group homomorphism count after gauge normalization. Here the additional calculation sums over arbitrary spot pairings of a fixed strip and evaluates the sum by a bounded-frontier type histogram. Multi-arch meander enumeration instead requires nonintersecting arches on each side of its river, a constraint absent from these pairings. [Boulatov, §3, equations (35)–(38)](https://arxiv.org/pdf/hep-th/9202074#page=10) · [Earlier finite-target comparison](shared-return-targets.md#primary-source-scope-of-the-shared-relations) · [Di Francesco–Golinelli–Guitter, *Meanders: A Direct Enumeration Approach*, §2](https://arxiv.org/pdf/hep-th/9607039)

Ooguri's equation (34) recurs on a triangulated boundary equipped with meridian data under the nondegeneracy hypotheses of §§4–5. Section 6 proposes supplementary conditions at pinched surfaces. The conclusion in §5.2 that a complementary \(T\) in a gluing \(H\cup(-T)\cong S^3\) must itself be a handlebody cannot be used for this count: a knotted solid torus and its trefoil exterior give such a gluing. A Heegaard splitting requires both pieces to be handlebodies. This example addresses that particular inference. The transfer above verifies the word relations on every completion, including the non-handlebody exterior cases. [Ooguri, eq. (34), §§5.2 and 6](https://arxiv.org/pdf/hep-th/9210028#page=20)
