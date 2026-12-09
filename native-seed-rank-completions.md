# Matrix completion and the number of planar disclosure seeds

Use a fully paired rank-\(r\) chart with the three connected plane maps on the same physical ports. The two classes of edges in a disclosed pair are installed together. A pair can be found without a seed if either of its edges has endpoints already connected in a disclosed target. In the joint rule one can use either target of a single known plane map. The counted physical inverse is \(C^r s!\) for data admitting \(s\) seeds. [Disclosure and its marked inverse](native-seeded-fold-count.md) · [The three plane maps](native-three-plane-map-resolutions.md)

## Minimal completion for one target

In one target let \([U,V]\) be its reduced incidence matrix over \(\mathbb F_2\), with the two columns of each pair in the corresponding positions of the two blocks. Assume \(U+V\) is nonsingular, as it is for sphere data. In the basis of pair sums its edges at label \(j\) have columns \(B_j\) and \(B_j+e_j\), where \(B=(U+V)^{-1}U\). Write \(\mathcal D\) for the disclosed labels. Their edge span is
\[
                 \langle e_i,B_i:i\in\mathcal D\rangle .
\]
For any graph an edge has its ends in one component of a disclosed subgraph exactly when its binary incidence vector lies in that subgraph's edge span. For \(j\notin\mathcal D\), either target edge may be used. Taking the quotient by the \(e_i\) for \(i\in\mathcal D\) and by the allowed correction \(e_j\) gives the exact free-disclosure test
\[
 B_{W,j}\in\operatorname{col} B_{W,\mathcal D},\qquad
              W=[r]\setminus(\mathcal D\cup\{j\}).
\]

Fix a label order \(\pi\). At each \(j\) let \(\mathcal D\) be the strictly earlier indices and \(W\) the strictly later ones. Form the set \(K_\pi(B)\) of positions failing the test. Its size is the least possible rank of a matrix agreeing with \(B\) strictly below the diagonal in this order. Indeed, if the test fails, every completion has a new independent column at \(j\), already on the prescribed later rows. If it passes, choose coefficients of a witnessing linear combination, and fill the unspecified entries of column \(j\) with that combination of the previously completed columns. This leaves every prescribed entry intact. At failing positions complete the column arbitrarily. The successive ranks of this one completion increase at exactly the positions of \(K_\pi(B)\).

Every paid position supplies its whole physical pair, so treating \(K_\pi(B)\) as the seed set realizes that order. Conversely put a successful seed set first and follow any legal completion order; only the seeded positions can fail the test. Thus the exact optimized one-target seed number is
\[
 s(B)=\min_\pi |K_\pi(B)|=\min_{\pi,T}\operatorname{rank}(B+T),
 \qquad T\text{ upper triangular in order }\pi .
\]
The corresponding transversal parameter \(\mu\) allows only diagonal \(T\), hence \(s(B)\le\mu\). Ordering the other edge first at a label changes only its diagonal entry. For the plane dual the normalized matrix is \(I+B^\mathsf T\). Transposition of a completion and reversal of the order preserve its rank, proving \(s_\pi(B)=s_{\mathrm{rev}(\pi)}(I+B^\mathsf T)\) and equality of the optimized primal and dual seed numbers. Here \(s_\pi=|K_\pi|\). The identity characterizes the optimization on a completed datum; finding an optimizing order is a separate problem.

A rank-\(d\) perturbation of a matrix that becomes upper triangular under a simultaneous permutation therefore gives at most \(C^r d!\) original charts. Another sufficient hypothesis uses the directed graph with an arc \(j\to k\) when \(k\ne j\) and \(B_{kj}\ne0\). If deleting \(f\) indices makes this graph acyclic, seed those indices and disclose the rest in sink-first order. All remaining columns then vanish on their strictly later rows. This gives \(C^r f!\), and an exponential count when either relevant parameter \(p\) satisfies \(p\log(p+1)=O(r)\).

The distinction from diagonal completion occurs on actual sphere charts. For \(r\ge3\) take a plane wheel with hub \(o\) and cyclic leaves \(v_i\). Pair red \(o\to v_{i+1}\) with blue \(v_i\to v_{i+1}\). The complementary map consists of the arms \(v_i\to o\) and pendant loops at \(v_{i+1}\), and is planar in the inherited rotations. Its potential relations kill every leaf potential. The first-curve crossing count is \(2r\). For the wheel target the pair sums are \(e_i\), with red columns \(e_{i+1}\), so \(B\) is a cyclic shift. Any diagonal addition has nullity at most one by propagating its kernel equations around the cycle; the all-ones diagonal attains one. Thus \(\mu=r-1\). Before seeding the wheel has no loops, and one seed connects \(o,v_i,v_{i+1}\), releasing successive spokes around the wheel. Its exact seed number is one, whereas the complementary target has seed number zero by its pendant loops. Optimized one-target seed numbers can therefore differ among the three plane types.

## Joint tests, hybrid genus and the full group

For one known \(F\), the targets are \(A=(\sigma,\alpha)\) and \(P=(\sigma\beta,\alpha\beta)\), with separately normalized matrices \(B_A,B_P\). Both use the same labels. The least seed count for the joint rule is
\[
           s_{\rm joint}=\min_\pi |K_\pi(B_A)\cap K_\pi(B_P)|.
\]
A position incurs a cost exactly when both late-row tests fail, and the same seeds-first argument proves the converse. No relative naming of spots or vertex bases is needed for the counted decoder: both target port systems come from \(F\) and its actual dual. With the dual of the same known \(F\), the two targets interchange. The three possible choices of known plane type therefore give at most three joint parameters, whose minimum is independent of which of the three types was presented first. The bound \(C^r s!\) applies to each and to their minimum. Separately optimizing the two orders in the displayed formula would change the definition.

There is a geometric interpretation of the cut ranks in these tests. On the original \(\sigma\)-vertices switch the edge pairing from \(\beta_i\) to \(\alpha_i\) exactly for \(i\in\mathcal D\). The resulting ribbon map is connected: the sums of the two edge incidences in each quartet are unchanged, so together they span all even vertex vectors. Its faces are the cycles of \((\sigma\beta)(\alpha\beta)_{\mathcal D}\), the boundary contours of the spanning subgraph of planar \(P\) with the two edges of each disclosed label. If \(d\) is the number of components of that subgraph, its boundary count is \(2d-(r+1)+2|\mathcal D|\). The switched map still has \(r+1\) vertices and \(2r\) edges, so its genus is \(r+1-d-|\mathcal D|\). The incidence span calculation above identifies this quantity with \(\operatorname{rank}(B_P)_{[r]\setminus\mathcal D,\mathcal D}\). Switching on the face vertices of \(F\) in the dual construction gives the corresponding cut rank of \(B_A\).

Finally, the full group is generated by the \(s\) labels of any successful joint seed set. For each newly disclosed internal edge, close it by a path of already installed edges of that target. The resulting cycle word uses the new generator once and otherwise only earlier labels. To combine the two targets in a common free label group, orient the \(A\)-edges \(B\to\bar B,\ \bar R\to R\) and the \(P\)-edges \(B\to R,\ \bar R\to\bar B\) in the local notation of the three-plane proof. Their facial permutations and their positive darts \(\{B,\bar R\}\) agree. Hence their actual signed facial words agree. Planarity of each map puts every based cycle from either target into the same facial normal subgroup. Each successive cycle thus expresses its new generator in the earlier ones in the full quotient. The argument applies whenever the two connected plane charts and this facial presentation are available. Zero seeds give the trivial group, and one seed gives a cyclic group. In the cyclic case vanishing integral first homology suffices for the native sphere criterion. No bound on the lengths of the substituted words is required.

Substitution can increase the total word length, so the bound \(s\le\lfloor r/2\rfloor\) on generators alone supplies neither an \(O(s)\)-size residual diagram or presentation nor an exponential recurrence in \(r\).
