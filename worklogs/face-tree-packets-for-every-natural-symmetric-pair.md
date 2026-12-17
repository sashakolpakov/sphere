# A uniform lower rate on every planar symmetric-generating pair

Fix three matchings \(I,A,B\) on \(d\) named sites. Assume their three-colour anchor is connected and planar. The fourth matching is \(X\). If \(A,B\) generate \(S_d\), \(d\ge3\), every such \(X\) determines a different simultaneous conjugate of the two retained permutations and contributes zero or one to the natural symmetric sphere sum. The following lower bounds count actual successful conjugates at this original pair. They also count named sphere partners for any connected planar anchor. [Exact conjugate weighting](symmetric-generating-retained-pairs-with-sublinear-overhead.md)

Write \(K_l=\operatorname{Cat}_l\), \(W_l=K_l+K_{l-1}\) for \(l\ge1\). Pick one of the three retained colours as reference, and call the other two normalized matchings \(A,B\). Set \(C=A^{-1}B\). Choose a total order on the cycles \(Z\) of \(C\), and let \(k_Z\) count the sites \(i\in Z\) for which \(Ai\) belongs to a strictly earlier cycle. There is an injectively encoded sphere family of size exactly
\[
                \prod_{Z}\bigl(K_{|Z|}+k_Z K_{|Z|-1}\bigr).             \tag{1}
\]
One can always choose the order to make \(k_Z\ge1\) away from one root cycle. Let \(H\) be the sum of \(\big||Z|-3\big|\) over **all** cycles of the three differences \(A,B,A^{-1}B\). Uniformly in the anchor, the number \(U\) of its sphere partners satisfies
\[
 \log U\ \ge\ \frac d3\log 7+
               \frac{\log(57/49)}6 H-O(1).                              \tag{2}
\]
In particular the three fixed points \(I,A,B\) in the transposition metric always yield an exponential positive contribution even when every difference has linearly many cycles. This lower bound is exponential per site.

## Permutations on a face tree

If \(q\) lies on the transposition geodesic from \(I\) to \(C\), the cycles of \(q\) independently give noncrossing partitions oriented on each \(C\)-cycle. Indeed, a minimal factorization of \(C\) only merges cycles and restricts to a minimal factorization on each final cycle. Conversely a noncrossing partition on a single cycle is obtainable by cutting off successive cyclic intervals, then reversing those transpositions. Thus there are exactly \(\prod_Z K_{|Z|}\) geodesic partners \(X=Aq\).

All these are spheres. Write \(c\) for cycle count, \(o(a,x)\) for the number of joint orbits, and \(g(a,x)\) for the sum of the genera of the orientable permutation maps. Their Euler formula is \(c(a)+c(x)+c(a^{-1}x)=d+2o(a,x)-2g(a,x)\). The two banks \((I,A,X)\) and \((I,B,X)\) meet along one disk per \(X\)-cycle. Their component incidence is connected by transitivity of the anchor. Its cycle rank is \(r=c(X)-o(A,X)-o(B,X)+1\). Add the two bank Euler formulas and use \(c(A)+c(B)+c(C)=d+2\) to obtain
\[
 \tfrac12\left(\operatorname{dist}(A,X)+\operatorname{dist}(X,B)
                  -\operatorname{dist}(A,B)\right)
             =r+g(A,X)+g(B,X).
\]
For a geodesic partner both banks are planar and their incidence is a tree. The union of their return complexes is simply connected. The remaining disks preserve triviality, which gives a sphere by the native criterion. [Two-bank group calculation](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

Independently on each \(C\)-cycle \(Z\), either make no selection or designate one descending transition \(i\to Ai\). In the second case choose \(q\) noncrossing on \(Z\) with \(q(i)=i\). There are \(K_{|Z|-1}\) choices, since deletion of the singleton leaves an arbitrary noncrossing partition. This gives the product in (1).

The chosen transitions between cycles of \(C\) form a forest. Each vertex has outdegree at most one and every arrow strictly descends. An undirected circuit with this outdegree bound would be a directed circuit, also excluding a cycle of parallel edges. On the sites the chosen transitions therefore consist of disjoint directed paths. Start with \(X=Aq\). On a path, process the chosen transitions in reverse path order. For transition \(i\to j=Ai\), replace \(X\) by \(X(ij)\). Just before this switch \(X(i)=j\). Initially this follows from the singleton. All prior switches leave the still unprocessed source \(i\) alone. At this stage the components of \(\langle C,A^{-1}X\rangle\) are exactly the connected components of the forest edges processed so far, expanded to their full \(C\)-cycles. This holds initially. A switch between different old components merges them: its two old \(A^{-1}X\)-cycles join into one while the \(C\)-arrows stay fixed. No other component changes. The forest condition guarantees the two components are different at each step.

The moving edges at \(i,j\) consequently share their \(X\)-return and belong to different \((A,B,X)\)-residues. In particular they share neither of the two remaining bicoloured returns. The reverse \(\rho_2\) test therefore supplies an actual manifold-preserving switch at every step. [Native reverse-switch test](one-colour-sphere-switch-action.md#local-reverse-test) · [Bandieri–Gagliardi, Theorem 8](https://arxiv.org/pdf/1105.0507#page=13)

For the inverse, write a maximal chosen path as \(i_0,i_1,\ldots,i_m\). The switching permutation on the right sends \(i_j\) to \(i_{j-1}\) for \(j>0\) and sends \(i_0\) to \(i_m\). The final \(X\) fixes all \(i_j\) with \(j>0\). At \(i_0\) its normalized value \(A^{-1}X(i_0)=q(i_m)\) lies in a strictly earlier \(C\)-cycle; at an unused site that normalized value stays in its own cycle. A descending candidate \(i\to Ai=j\) was selected **exactly when** the final \(X(j)=j\). In fact \(A^{-1}j=i\) would otherwise lie in the same or an earlier cycle than \(j\), contrary to descent. Hence the final connector gives every selected edge, and cancelling its path switches recovers \(q\). This proves literal injectivity even if several transitions lead to the same earlier cycle.

The directed graph of the cycles of \(C\) has one arrow \(Z(i)\to Z(Ai)\) per site. It is balanced at every vertex and weakly connected since \(A,C\) act transitively. Thus it is strongly connected. Choose an arborescence directed toward one root, order by increasing tree distance to the root, and allow just that one parent transition at each nonroot. On that restriction the exact inventory is \(K_{|Z_0|}\prod_{Z\ne Z_0}W_{|Z|}\). The root loses a factor at most two. Rotation of the three retained colours makes each one of the three difference profiles serve as \(C\), up to inversion or relabelling, with the same named partner count.

## The uniform exponent and near equality

Catalan numbers have increasing successive ratios \(K_l/K_{l-1}=(4l-2)/(l+1)\). The sum of two positive log-convex sequences is log-convex by Cauchy–Schwarz, so \(W_l\) is log-convex on \(l\ge1\). Put \(s=\tfrac12\log(19/3)\) and \(c=\tfrac12\log(57/49)>0\). The neighbouring ratios \(W_3/W_2=7/3\) and \(W_4/W_3=19/7\) give, at every \(l\ge1\),
\[
                   \log W_l\ \ge\ \log7+s(l-3)+c|l-3|.
\]
There are \(d+2\) cycles across the three profiles and they have total length \(3d\). Average the logarithms of the three arborescence counts, applying the last inequality and losing at most \(\log2\) from the root. This proves (2). Conversely if \(H=o(d)\), then the maximum of the three arborescence counts is \(7^{d/3+o(d)}\), since the step ratios of \(W\) are bounded by four and every profile has \(d/3+o(d)\) cycles. This sharpness statement concerns the arborescence restrictions in the three references. Additional descending transitions in (1) can raise their rate.

There are explicit sharp profiles even under full-symmetric promotion. For \(m\) coprime to three use the \(d=m^2\) sites of \(\mathbb Z[\omega]/(m)\), \(\omega^2+\omega+1=0\), with
\[
                       A(z)=\omega z,\qquad B(z)=\omega^2z+1 .
\]
The product \(BA\) translates by 1, and its conjugate by \(A\) translates by \(\omega\). These translations give transitivity. Each of \(A,B,A^{-1}B\) has order three and exactly one fixed site, since \(1-\omega\) has norm three and is invertible modulo \(m\). The three cycle counts sum to \(d+2\); the anchor is planar. Every geodesic packet here has size \(5^{(d-1)/3}\). The arborescence packet has size \(7^{(d-1)/3}\) when rooted at the singleton and differs from this by a bounded factor for another root. The [symmetric-pair promotion](symmetric-generating-retained-pairs-with-sublinear-overhead.md) can use the prime five with no repairs on the old \(A\)-cycles. At most seven insertions suffice including its parity correction. Each insertion extends one cycle by one or adds a singleton in each profile, so \(H=O(1)\) at the promoted \(S_{d+O(1)}\) pair as well.

## Sharpness after optimizing the ranking

One sequence attains the rate \(7^{d/3+O(1)}\) for the maximum of **all** individual products (1), with every possible order, reference and direction available. Use \(d=3k-1\) sites \(a_i,b_i\) for \(0\le i<k\) and \(c_i\) for \(0\le i<k-1\). Set
\[
 A_i=(c_{i-1},a_i,b_i),\qquad C_i=(a_i,b_i,c_i),\qquad B=AC ,
\]
omitting \(c_{-1},c_{k-1}\). These cycles make \(\langle A,C\rangle\) transitive. The \(B\)-cycles are \((a_i,c_{i-1},b_{i-1})\) for \(1\le i<k\) together with the singletons \(a_0,b_{k-1}\). Thus \(k+k+(k+1)=d+2\), and the anchor is planar.

On the \(C\)-cycles the transitions of \(A\) make one arrow in each direction across every edge of a path, with all other arrows loops. Across the edge from \(C_{i-1}\) to \(C_i\) these arrows are \(c_{i-1}\to a_i\) and \(b_i\to c_{i-1}\). On the \(B\)-cycles, number the beginning singleton 0, the displayed triples \(1,\ldots,k-1\), and the ending singleton \(k\). The \(C\)-arrows \(a_i\to b_i\) go one place forward, and the returns from \(c_i\) or the terminal \(b_{k-1}\) to \(a_i\) go back. On the \(A\)-cycles the \(B^{-1}\)-arrows from \(c_{i-1}\) to \(a_i\) stay put, and \(a_i\to b_{i-1}\to c_{i-1}\) goes one step back and then forward. These are the three normalized references, up to inversion of a cycle row. Swapping the two other retained colours replaces the transition row \(A\) by \(B=AC\) on the cycles of \(C^{-1}\), the same multiset of intercycle arrows.

Hence every order has \(\sum_Z k_Z=c(C)-1\) in the corresponding normalized reference, and \(0\le k_Z\le2\). All but at most two lengths are three. By concavity of \(\log(5+2x)\), the product over the length-three cycles is at most \(7^{k+O(1)}\), and the other factors are bounded. The arborescence lower bound attains this rate. The maximum over orders bounds each packet separately; overlapping or combining packets with different orders is a different count.

For symmetric generation, promote this chain anchor using prime five in the preceding marker construction. At each of the boundedly many single-site insertions, each difference cycle either gains the new site in one cycle or gains one singleton. On the old sheets the extensions preserve the original named cycles under deletion. Each comparison changes only a bounded number of transition arrows, apart from adding the new sheet. Thus in every reference all but \(O(1)\) of the old oppositely directed neighbour pairs still contribute exactly one descending arrow in every ranking. The old transition degrees are bounded, and only \(O(1)\) exceptional cycles change sizes. The concavity bound and the lower rate continue to hold at the symmetric-generating pair.

## Exact overlap before the switches

For a metric interval write \([U,V]\) for all permutations on a geodesic between its endpoints. The three sides \([I,A],[I,B],[A,B]\) have respective sizes given by the three products of Catalan numbers. The intersection of the first two has size
\[
               \prod_{Y\in\operatorname{cyc}(A),\,Z\in\operatorname{cyc}(B)}
                       K_{|Y\cap Z|}.
\]
View each sheet as an edge of the connected planar bipartite map with rotations \(A,B^{-1}\). In any common geodesic lower bound each cycle lies in one parallel edge bundle. Around a black vertex the slots for different white neighbours cannot interlace: the two white stars give disjoint connecting arcs in the disk outside a small neighbourhood of that black vertex. The same argument holds on the white side. Within a bundle, edge orders at its two ends are opposite in the orientable map and hence identical for \(A,B\). Independent noncrossing partitions on the bundles therefore give exactly the common lower bounds. Left translating by the inverse of either other retained colour gives the other two pairwise intersections.

The three intervals have one common point exactly when suppressing parallel edges in this bipartite map gives a tree. Otherwise their common intersection is empty. Let \(s\) be the number of nonempty bundles. Every common lower bound has transposition length at most \(d-s\), with equality only when each whole bundle is one cycle. Triple membership requires length
\[
 \tfrac12\big(\operatorname{dist}(I,A)+\operatorname{dist}(I,B)
                   -\operatorname{dist}(A,B)\big)
                  =d-c(A)-c(B)+1 .
\]
Connectedness gives \(s\ge c(A)+c(B)-1\). At equality the unique unsplit-bundle permutation lies on all three geodesics by the same distance identity. These intersection sizes give the exact union by inclusion-exclusion on any planar anchor.

The [independent verifier](verify_face_tree_conjugate_packets.py) exhausts all partners through five sites for representatives of the first retained cycle type and every second matching giving a connected planar anchor. It checks all three intersections, both forest products, every switch and the literal inverse. Through four sites it also runs Regina sphere recognition directly on the resulting triangulations.
