# Sharp counting up to an exponential factor for uncoloured three-manifold triangulations

Let \(U_{N,V}\) count connected closed three-manifold triangulations with \(N\) tetrahedra and \(V\) quotient vertices, up to combinatorial isomorphism. Distinct face occurrences may be paired by arbitrary affine maps. Orientability is optional. There is an absolute constant \(C\) such that
\[
                 U_{N,V}\le C^N N^{(N-V)/3}.
\]
Consequently the total count satisfies \(\log U_N=(N/3)\log N+O(N)\), using the existing lower bound in every sufficiently large size. The upper bound now gives an exponentially small probability of \(V>A N/\log N\) for sufficiently large fixed \(A\) under the uniform unlabelled model. [Lower bound and vertex-tail comparison](planar-link-growth.md)

The issue in the earlier multiscale argument was the local cost of specifying the first level at which two corners of a tetrahedron lie in different clusters. Here the empirical frequencies of these patterns determine which colour bits to store. A face needing a shortened colour contains the whole set of corners described by that pattern. Its possible partners must therefore exhibit the same observable part of the pattern.

## Hierarchy and palettes

Use the [nested link partitions and palettes](multiscale-planar-links.md#link-partitions-at-nested-scales) of the previous proof. Their parameters have the following properties. Start at \(D_0=4N\), take \(D_{i+1}=\lceil(\log D_i)^4\rceil\) until \(D_L\) is bounded by a large fixed constant, and choose that constant so \(D_i\ge16D_{i+1}\) throughout. The level-\(i\) clusters are intervals in one common leaf order, have at most \(D_i\) corner triangles, and at most \(CN/\sqrt{D_i}\) face pairs have a matched pair of corner sides crossing clusters. Such a pair stays exceptional at every finer scale. Level zero is the partition into global vertices.

Write \(w_i=2^{\min(i,L-i)}\), \(B_i=D_iw_i\), \(h_i=\lceil(\log_2 B_i)/3\rceil\), \(q_i=2^{h_{i-1}-h_i}\) and \(Q=\prod_{i=1}^Lq_i=\Theta(N^{1/3})\). In particular
\[
              \prod_{i=s}^j q_i^{-3}\le8 B_j/B_{s-1}.
\]
We consider sufficiently large \(N\). Smaller sizes can be absorbed into \(C\). We have \(L=O(1+\log^*N)\) and \(\log_2 q_1\ge(\log_2 N)/4\) for sufficiently large \(N\). The first palette can therefore accommodate any \(O(\log(L+1))\) bits used below.

At each level \(i\ge1\), each cluster has slots numbered from one to its largest corner multiplicity in any tetrahedron. Give the slots independent uniform binary strings of length \(\log_2 q_i\). Sort the four corners of each tetrahedron by leaf order. Within each cluster part of size \(a\), use slots \(1,\ldots,a\) in that order. On a face where that part occurs \(b\) times, use its first \(b\) slots in order, irrespective of which corner was omitted. For faces nonexceptionally paired through level \(j\), their ordered cluster and slot lists agree at every level up to \(j\). This follows by sorting their identical multisets of clusters in the common order. In particular their ordered partitions into equal clusters also agree through level \(j\).

## Recording the hierarchy within the colour budget

For an ordered part of \(k\) corners belonging to one cluster at level one, its type \(\sigma\) is the sequence of its induced ordered partitions through level \(L\). Equivalently, for each of its \(k-1\) consecutive gaps record the first level \(2,\ldots,L\) of separation, or \(L+1\) if it never separates. Let \(\mathcal S_k\) be the set of these possible tuples, allowing all such tuples for an upper bound. It has size at most \((L+1)^{k-1}\). For \(j\ge1\), \(\pi_j\sigma\) retains only the pattern through level \(j\) by replacing every value \(>j\) by a common symbol. Each fibre of \(\pi_j\) has size at most \((L-j+1)^{k-1}\).

For \(k=2,3\) let \(n_{k,\sigma}\) count **all** face occurrences whose ordered level-one partition has a part of size \(k\) inducing \(\sigma\) on those \(k\) face corners. There is at most one such part on a triangular face. The count includes parts formed by restriction from a larger tetrahedron part. Record these two histograms first, using \(O((L+1)^2\log(N+1))=O(N)\) bits. If \(n_k=\sum_\sigma n_{k,\sigma}>0\), use
\[
           P_k(\sigma)=\tfrac12 n_{k,\sigma}/n_k
                           +\tfrac1{2|\mathcal S_k|}.
\]
If \(n_k=0\), use the uniform distribution. Choose a deterministic binary prefix code of lengths \(\ell_{k,\sigma}=\lceil-\log_2P_k(\sigma)\rceil\), available by Kraft's inequality. The lengths are \(O(\log(L+1))\). For types of positive frequency we have
\[
                    n_{k,\sigma}\,2^{\ell_{k,\sigma}}\le 4n_k\le16N.
\]

Record the corner permutation and the level-one partition of each tetrahedron, at constant cost. For each part of size two or three record its entire type in this prefix code and omit exactly the same number of final bits from the **level-one colour of its last slot**. If a part has size four, use a fixed-length type record of \(\lceil\log_2|\mathcal S_4|\rceil\) bits paid for by shortening its fourth slot. That slot is invisible on all faces. All other slot colours, including every digit at levels \(i\ge2\), are recorded in full. The code can put the prefix words before all colour strings, so the remaining lengths are known. Each tetrahedron uses exactly \(4\log_2 Q+O(1)\) bits including its hierarchy.

A level-one part of tetrahedral size \(k=2,3\) contributes a shortened slot to a face only if all \(k\) members occur in that face. Thus at most one slot of each ordered face triple is shortened. If two faces have the same level-one ordered partition and both contain a shortened slot, its position is the same on both sides: it is the last slot of the unique nonsingleton part of their triple. The shortened slots' prefix lengths may differ.

## The number of candidate matches

For \(j\ge1\), a candidate is an unordered pair of distinct face occurrences whose ordered face partitions agree through level \(j\) and whose ordered triples of colours agree at these levels on all commonly recorded bits. At level one compare each pair of strings up to the length of the shorter string. These conditions are computable from the records. Every face pair nonexceptional through \(j\) is a candidate. Let \(M_j\) be the number of candidates, and take \(M_0=\binom{4N}{2}\). We claim
\[
              \mathbb E M_j \le C N B_j(1+L-j)^2 .
\]

First consider pairs whose cluster sets are already disjoint at level one. At all subsequent levels they remain disjoint. Thus each level compares three independent pairs of independent uniform strings. Let \(d_f\) be the number of bits omitted from the visible shortened slot of occurrence \(f\), zero if there is none. On a pair compatible in ordered partitions through level \(j\), the probability of colour compatibility is
\[
                 2^{\max(d_f,d_{f'})}\prod_{i=1}^j q_i^{-3}.
\]
This uses alignment of the shortened positions when both exist. Bound the prefactor by one plus \(2^{d_f}\) for each side containing a shortened slot. The constant one costs \(O(N^2)\) when summed over candidate partners before colouring.

For the charge to a shortened side of type \(\sigma\) and size \(k\), the number of possible ordered sources is at most \(n_{k,\sigma}\). Its partner must have the same part size and its type must restrict to \(\pi_j\sigma\). Set \(n_{k,\tau}^{(j)}=\sum_{\pi_j\sigma'=\tau} n_{k,\sigma'}\). Dropping all other conditions gives
\[
 \begin{aligned}
   \sum_\sigma n_{k,\sigma}\,2^{\ell_{k,\sigma}}\,
                         n_{k,\pi_j\sigma}^{(j)}
     &\le 16N \sum_\tau |\pi_j^{-1}(\tau)|\,n_{k,\tau}^{(j)}\\
     &\le C N^2 (L-j+1)^{k-1}.
 \end{aligned}
\]
This includes partners whose slot was recorded in full. Sum over \(k=2,3\) and multiply by \(\prod_{i=1}^j q_i^{-3}\le8 B_j/D_0\) to get the claimed contribution.

Pairs sharing a level-\(j\) cluster cost \(O(ND_j)\) without any test. Otherwise, for pairs whose first disjoint level is \(s\in[2,j]\), there are \(O(ND_{s-1})\) choices because each face meets at most three clusters, and each corner triangle belongs to three face occurrences. At levels \(s,\ldots,j\) every recorded colour is full, so the chance of passing those tests is \(\prod_{i=s}^j q_i^{-3}\). Summing costs \(O(NB_j\sum_{s=2}^j1/w_{s-1})=O(NB_j)\). This proves the claim.

## Finishing the count

Markov's inequality and a union bound give at least half of all colourings with \(M_j\le C\,2^{L-j}N B_j(1+L-j)^2\) for every \(j\ge1\). In particular \(M_L=O(N)\). At \(j<L\) this is \(O(ND_j^4)\), since \(2^{L-j}, w_j\) and \((1+L-j)^2\) are each bounded by \(D_j\) by geometric decrease. The same coarse bound holds for \(j=0\).

Assign each true face pair the last level \(j\) through which it is nonexceptional. The pairs of depth \(L\) form a subset of an \(O(N)\)-entry list. For \(j<L\), at most \(CN/\sqrt{D_{j+1}}\) true matches occur at depth \(j\), drawn from a list of size \(O(ND_j^4)\). The bounded-subset encoding in the [multiscale proof](multiscale-planar-links.md#encoding-the-entire-matching) costs at most \(CN(1+\log D_j)/\sqrt{D_{j+1}}\) in logarithm. Changing the fixed power of \(D_j\) to four changes only the constant. The sum over \(j<L\) is \(O(N)\), using \(\log D_j=O(D_{j+1}^{1/4})\) and geometric decrease. The affine face identifications cost at most \(6^{2N}\) choices. Together these records recover the full labelled table.

For each fixed labelled table choose one hierarchy and order. At every level the first slot of every cluster is fully recorded somewhere. Distinct assignments to these slots give different tetrahedron records. At least half the assignments of **all** slots are good. The number of possible assignments to the other slots is independent of the first-slot values, so at least half of all first-slot assignments occur in good codes. There are at least \(V\) clusters per level. The fixed table therefore contributes at least \(Q^V/2\) distinct good codes. The histogram, tetrahedron records and matching choices give at most \(C^NQ^{4N}\) codes altogether. Finally each unlabelled connected table has at least \(24^N N!/(24N)\) labelled versions. Substituting \(Q=\Theta(N^{1/3})\) and applying Stirling proves the estimate.

The earlier independent-record obstruction allowed arbitrary slot colours and required recovering their exact face triples from each tetrahedron alone. This code discards specified colour bits and tests compatibility jointly using observable part types. The empirical frequencies are computed for the chosen hierarchy of a fixed input and transmitted to its decoder.

## Comparison with published counting results

Burton’s Theorem 4 gives \(\exp(\Theta(N\log N))\) isomorphism classes of closed three-manifold triangulations under arbitrary tetrahedral face pairings. Its statement does not specify the coefficient of \(N\log N\). Chapuy–Perarnau’s Corollary 2 gives coefficient \(1/6\) up to an \(O(N)\) error for **globally four-coloured orientable** triangulations, and their Theorem 3 proves the \(O(N/\log N)\) vertex tail in that model. Section 1.2 of their paper discusses the uncoloured model separately and proposes a quantitative improvement to its counting upper bound. The barycentric subdivision that imposes a global colouring multiplies the tetrahedron count by 24, so it preserves an exponential-versus-superexponential question without transferring a sharp factorial coefficient at the original size. The estimate above uses the original face pairs and allows either orientability. This comparison establishes the scope of these published results; historical priority for the uncoloured coefficient is not asserted. [Burton, Theorem 4 and Appendix](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-pachner-scg.pdf#page=14) · [Chapuy–Perarnau, Definition of the model, Corollary 2, Theorem 3 and §1.2](https://arxiv.org/pdf/1807.01022#page=3)
