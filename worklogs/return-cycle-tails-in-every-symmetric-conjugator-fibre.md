# A uniform factorial saving inside each conjugator fibre

Use the marked retained pair \(Y_n=(u,v)\) on \(d=12n+1\) sheets. Fix any conjugate \(Y'\) in the [fixed-pair sum](one-marked-sheet-and-one-conjugated-matching.md) that allows the marked sheet to stay fixed, and any one conjugator \(x_0\) in that fibre. Choose \(x=cx_0\) with \(c\) uniform in the simultaneous centralizer of \(Y_n\). Write \(C(p)\) for the number of cycles including fixed points. Uniformly in \(Y'\),
\[
 \Pr[\text{sphere}\mid Y']\le \Pr[(1,v,x)\text{ has all planar components}\mid Y']\le n^{-n/3}\exp(O(n)). \tag{1}
\]
Consequently **any** set of at most \(n^{n/3}\exp(O(n))\) named conjugates in this universal sum has at most exponential total sphere weight. For a partial sum the set need not be invariant. For instance, word descriptions with at most \(t\) exceptional arrow values cost \(\exp(O(n))t!\) when the words or paths have linear total length. This permits up to \(\lfloor n/3\rfloor\) exceptional arrows.

## Exposing the permutation of the components

Fix any retained pair \(Y\), a fibre representative \(x_0\), and \(h\ge1\) fixed permutations \(j\) preserving each connected component of \(Y\). Include the identity if desired. Split the components by isomorphism type as named two-permutation tables. A type of size \(s\) and multiplicity \(m\) has its components uniformly permuted by a random \(c\in C(Y)\), with independent uniform internal isomorphisms. For \(z\ge1\),
\[
 \mathbb E\,z^{\sum_j C(j^{-1}cx_0)}\le\prod_{(s,m)}\prod_{k=1}^m\left(1+\frac{z^{hs}-1}{k}\right). \tag{2}
\]
There is a factor for each type, including types of equal size. The expected sum is at most \(h\sum_{(s,m)}sH_m\), where \(H_m=\sum_{k=1}^m1/k\).

Reveal the image of one source component \(A\) of \(c\) at a time, together with its internal isomorphism. If \(k\) target components of that type are unused, each has probability \(1/k\). In the partial permutation \(j^{-1}cx_0\) the new sources are the \(s\) positions \(i\in x_0^{-1}A\). For each, trace backwards to the start of the old directed path ending at \(i\), including an isolated site as a path of length zero. These starts are distinct for fixed \(j\). Every newly closed cycle uses such a path, and the start of that path must belong to the chosen target component, since every new arrow ends there. Different new cycles use distinct starts. Summed over candidate target components, the maximum cycle increment for each target over its internal isomorphisms therefore totals at most \(hs\). A cycle may use several new arrows.

The increment \(W\) over all \(j\) thus satisfies \(0\le W\le hs\) and \(\mathbb E(W\mid\text{past})\le hs/k\). Convexity gives \(z^W\le1+(W/(hs))(z^{hs}-1)\). Multiplying the conditional estimates proves (2). Summing the expected increments gives the mean bound directly.

## The marked universal pair

There is one component on 13 sheets and one repeated type with \(n-1\) components of size 12. The permutation \(v\) has a fixed sheet \(e\) and \(4n\) three-cycles. Take \(j=1,v\). For planar components the retained-map Euler equality is
\[
 C(x)+C(v^{-1}x)=d-C(v)+2\,\#\operatorname{Orb}(v,x)\ge 8n+4,
\]
since \(x,v\) fix \(e\). Every sphere satisfies this condition. Formula (2) with \(z=n^{1/24}\) bounds its probability by
\[
 n^{(26-8n-4)/24}\prod_{k=1}^{n-1}\left(1+\frac{n-1}{k}\right)
 =n^{(22-8n)/24}\binom{2n-2}{n-1}.
\]
Taking the minimum with one covers the small sizes. This proves (1).

There is also a bound using only the binary first-return matrix. Contract the simply connected \((1,u,v)\) return complexes. On a transitive completion this leaves a connected graph with \(n\) vertices and \(d\) moving edges. Each of the three cycle families \(x,u^{-1}x,v^{-1}x\) contributes one binary incidence row per cycle. Within each family the rows sum to the all-ones vector, giving two independent dependencies among the formal rows. For \(b=\dim H_1(Q;\mathbb F_2)\) and total cycle count \(L\), this gives \(b\ge d-n+3-L=11n+4-L\). With \(h=3\), (2) gives the mean bound \(39+36H_{n-1}\) for \(L\), with \(H_0=0\). For any \(B\ge0\), Markov's inequality at \(z=n^{1/36}\) gives
\[
 \Pr[\text{transitive and } b\le B\mid Y']\le
 \min\left(1,\,n^{(35+B-11n)/36}\binom{2n-2}{n-1}\right).
\]
The full fixed-pair sum has \((12n)!/[12^{n-1}(n-1)!]=n^{11n}\exp(O(n))\) candidate terms. The bound (1) is uniform over those terms. An exponential upper bound for their entire sum requires further information. Within the native subclass the [two exact difference profiles](the-connected-native-transversal-in-the-symmetric-conjugate-sum.md) determine at most one connected native member per fibre.

## Keeping only one of the two conjugates

Write \(w=x_0^{-1}vx_0\), \(A(w)=|C_{S_d}(v,w)|\), and \(J=C_{S_d}(u,v)\). One has a bound on a whole sum of fibres
\[
  \sum_{Y':\,(Y')_2=w}\Pr[\text{sphere}\mid Y']\le K^d A(w)/|J|. \tag{3}
\]
Each admissible named \(x\) contributes \(1/|J|\). Its pair \((v,x)\) is a disjoint union of planar hypermaps. There are at most \(K^d\) unlabelled possibilities by ordering and rooting the components and using the exponential enumeration of rooted planar maps with a linear total number of edges. For each such pair its associated pair \((v,v^x)\) is intrinsic. If the latter is isomorphic to the prescribed named pair \((v,w)\), there are exactly \(A(w)\) isomorphisms onto it, each recovering at most one \(x\). This counts all choices of \(x^{-1}ux\) together.

Choose a uniform named conjugate allowing \(x(e)=e\), equivalently a uniform permutation fixing \(e\), since all full-pair fibres have the same size. Off \(e\) each of \(v,w\) has \(N=4n\) cycles of length three. Make these the two vertex sets of a bipartite graph, joining the two cycles containing each sheet. This has the distribution of two sets of \(N\) three-port vertices with a uniform registration of the \(3N\) ports. Its components are the orbits on the ordinary sheets. The disconnection probability is at most
\[
  \sum_{i=1}^{\lfloor N/2\rfloor}\frac{\binom Ni^2}{\binom{3N}{3i}}\le\sum_{i=1}^{\lfloor N/2\rfloor}\binom Ni^{-1}=O(1/N).
\]
In the connected case an automorphism is determined by the image of one ordinary sheet, and \(e\) is fixed. Hence (3) is \(n^{-n}\exp(O(n))\) or smaller, even after summing over every compatible first conjugate. This holds for \(1-O(1/n)\) of the named conjugates, in addition to (1) for all of them.

There is a sharp factorial moment estimate for the exceptional cases:
\[
                            \mathbb E A(w)^2\le\exp(O(n)). \tag{4}
\]
Let \(t\) be the number of ordinary components. Permuting components costs at most \(t!\); fixing them setwise costs at most the product of their sizes, bounded by \(2^{3N}\). To bound \(\mathbb E(t!)^2\), sum over ordered decompositions into \(k\) nonempty registered pieces and weight each by \(k!\). Taking the actual components in each order gives at least \((t!)^2\). For an ordered composition \(N=b_1+\cdots+b_k\), the expected number of such decompositions equals
\[
 \binom{N}{b_1,\ldots,b_k}^{2}\big/\binom{3N}{3b_1,\ldots,3b_k}\le\binom{N}{b_1,\ldots,b_k}^{-1}.
\]
The denominator majorizes the cube of the smaller multinomial by partitioning three distinguished copies independently. The smaller multinomial is at least \(k!\). Summing over the \(2^{N-1}\) compositions proves (4). Every moment of order \(2+\eta\), fixed \(\eta>0\), instead grows superexponentially: on \(w=v\), of probability \(3^N N!/(3N)!\), the centralizer has order \(3^N N!\). For any fixed \(\epsilon>0\), outside a fraction at most \(n^{-2\epsilon n}\exp(O(n))\) one has \(A(w)\le n^{\epsilon n}\), and (3) is at most \(n^{-(1-\epsilon)n}\exp(O(n))\). These proportions use the uniform measure on named candidates. Sphere weight can be concentrated on an exceptional set.

The [finite check](verify_symmetric_fibre_cycle_tails.py) compared 430 complete small fibres at three choices of moving returns against (2). The one-return inequality is an equality for the pure permutations of identical rigid components at the identity representative. The sharper typical estimate coexists with a universal rare case: [every original sphere occurs with exactly the second conjugate \(v^{-1}\)](the-inverse-conjugate-slice-contains-every-sphere.md).
