# Chamber replacements with an intrinsic inverse

Let \(S_N\) count unlabelled generalized triangulations of \(S^3\) on \(N\) tetrahedra. The construction below gives
\[
                     \liminf_{N\to\infty} S_N^{1/N}>4.7195734814696.
\]
It counts an infinite family in which any chamber other than the root can be replaced, including chambers produced by earlier replacements. The final face table determines the original rooted table, each replacement and its position. The same inverse gives a strict growth-rate gap for forbidding even one specified ball on seven tetrahedra.

## Recognizing the ball after gluing

Use connected bipartite four-colour sphere tables, a black root and four named colours. An atom has no two-edge cut. It is four-edge-connected since all degrees are four and every cut has even size. Size in the generating functions is the number of black/white pairs. An odd four-edge cut separates shores with odd cardinalities. Counting black minus white on one shore shows that its four outgoing edges have one of each colour, with their four endpoints on that shore all black or all white.

A replacement is a sphere atom \(K\) of size \(s\ge2\) with a designated black chamber \(v\). Require that \(K\) has no odd four-edge cut with both shores larger than one, and that \(v\) has four distinct neighbours. Use \(K-v\) with its four coloured ports. To replace a chamber of an atom, remove it and join equal-colour ports of the two remainders, reversing the donor shore convention if the removed chamber is black. Each parameter tetrahedron in these ranked tables has four distinct vertices and six distinct edges, so this is a connected sum along tetrahedral balls. The result is a sphere with \(s-1\) more pairs. It remains an atom. In either summand punctured at a chamber, if a nontrivial split of the remainder places \(a\) of the four ports on one side, the internal cut size is at least \(\max(a,4-a)\) by applying four-edge connectivity in the closed summand to both sides. A cut splitting both remainders therefore costs at least four. For a cut splitting just one remainder the other supplies the connections of the missing chamber. [Vertex-sum connectivity proof](sphere-atomization-and-the-strict-radius-gap.md#an-actual-atomization-move)

In a rooted atom, recognize a set of chambers \(P\) away from the root if it has four outgoing edges and capping its ports gives a chosen \((K,v)\), with the new cap designated. In particular \(P\) has odd size. Its boundary cannot cross any other four-edge cut, where crossing means that all four intersections of the two pairs of shores are nonempty. In a four-edge-connected graph two crossing cuts of size four have all four quadrants of boundary size four. For example, submodularity bounds the sum of the cut sizes of the intersection and union by eight, and each costs at least four. Using the complementary shore gives the other two quadrants. The two quadrants inside \(P\) have the same cut sizes in its capped table as in the ambient graph. One has odd size, so it is a singleton by the hypothesis on \(K\). The even quadrant then has complement consisting of this singleton and the cap. For those two degree-four vertices to have boundary size four requires **two** edges between them, contrary to the four distinct neighbours at the cap.

All recognized sets away from the root are therefore disjoint or nested. Strict nesting is impossible even when the donors have different sizes. A recognized inner set would still have its odd cut of size four in the outer capped table, with both shores larger than one. Hence all currently recognizable balls are disjoint. Their port identifications recover their cap-rooted types exactly by colour propagation. When an arbitrary rooted sphere atom contains such a set, capping the exterior is legitimate as well. The interface is the tetrahedral boundary of the capped piece: its faces have distinct missing ranks, its edges have distinct rank pairs and its vertices have distinct ranks. No boundary simplices can be folded together in the ambient ranked manifold. This embedded two-sphere bounds a ball on the recognized side and its exterior caps to a sphere. Any two-edge cut in the capped exterior would lift to the old table with the ball on its cap's side.

## The inverse at arbitrary depth

Contract a recognized set to one chamber, keeping its four coloured connections. Each contraction reduces size. Simultaneously exposed sets are disjoint and their contractions commute with the four ports identified. In particular contracting one preserves the other as the same physical set until its contraction. Thus the reduction terminates in a unique rooted table with no recognized set away from the root. Keep the tree of deleted pieces at each surviving chamber. Uniqueness of these trees follows from the same commutations: two alternatives for a first reduction have disjoint supports and give identical contractions and records in either order. Induction on size compares any two sequences. The fixed cap and named colours rigidify the positions in every deleted piece.

Conversely, start from such a reduced table and substitute independently at each chamber except the black root. Within a donor every one of the \(2s-1\) surviving chambers is available. Performing these substitutions from the outside in produces exactly the specified inverse tree, since undoing them in reverse order is a legal reduction to the supplied reduced table. No construction order is counted. In particular one can use as host **any** atom with a Hamiltonian pair of colours if each donor has no such pair. A Hamiltonian bicoloured cycle crosses an odd four-edge cut exactly twice, in its two colours. On either shore its restriction becomes a Hamiltonian cycle when closed by a single cap. This rules out every such donor in the host. More generally all donors need only miss a specified Hamiltonian pair of the host if that pair is kept fixed.

For \(d_s\) distinct rooted donor types of size \(s\), let \(D(t)\) count the possible replacements at one chamber, including leaving it intact. Let \(B(t)\) count all rooted sphere atoms and \(B_0(t)\) count the rooted atoms with no exposed donor away from their root. Neither atom series includes the empty table. The inverse proves the exact positive identities
\[
 D=1+\sum_s d_s t^{s-1}D^{2s-1},\qquad
 B(t)=\sum_{m\ge1}[z^m]B_0(z)\,t^m D(t)^{2m-1}
      =\frac{B_0(tD(t)^2)}{D(t)}.
\]
For a finite library, \(D\) has positive radius by implicit inversion at the origin. The relations also hold coefficientwise for an infinite locally finite library with donors of size at least two. The [flag construction](flag-subdivision-gives-prime-chamber-replacements.md) supplies eligible donors at arbitrary sizes directly from generalized triangulations.

## A sufficient condition involving one seven-tetrahedron ball

Take just one of the size-four donors in the census below. An explicit example has rows \((0123,0231,1032,2301)\) in zero-based image notation and deleted black chamber 1. Let \(R\) be the radius of \(B\). If \(R>0\), then for \(0<t<R\) the one-pair host gives \(B(t)\ge tD(t)\). The positive decomposition gives
\[
              \operatorname{rad}(B_0)\ \ge\ R(1+R^3)^2>R .
\]
Here \(R\) is finite, for instance by the doubled-cycle sphere atoms at every size. Conversely a positive radius of \(B_0\) gives a positive radius of \(B\) by the local composition. Thus an encoding of every rooted atom on \(m\) pairs into one avoiding this *single* punctured donor away from the root, at most \(m+o(m)\) pairs and \(\exp(o(m))\) inputs per output, would force \(R=0\). The same holds for a subsequence of inputs attaining the upper exponential rate. Indeed if \(R>0\) the radius gap contradicts the bound obtained by summing the possible reduced outputs over their sizes. Each unmarked triangulation has at most \(48m\) rooted rank readings at \(2m\) tetrahedra, so \(R=0\) suffices for the superexponential sphere lower bound. The required encoding remains open. [Comparison with the criterion using all two-edge cuts](sphere-atomization-and-the-strict-radius-gap.md)

## Quantifying the inverse loss

For the single specified donor and a particular reduced rooted atom of size \(r\), the number of inverse records with exactly \(\ell\) deletions is
\[
 [y^\ell]F(y)^{2r-1}
 =\frac{2r-1}{2r-1+7\ell}\binom{2r-1+7\ell}{\ell},
 \qquad F=1+yF^7,\qquad m=r+3\ell .
\]
This follows by applying Lagrange inversion to \(F-1\). It counts the placements and their orientations in the actual rooted table, including nested occurrences. Simply discarding the list of positions can therefore lose much more than a fixed constant per deletion when \(\ell/r\) is small.

A recoding may nevertheless allow **2,579 choices per three saved pairs**. Write \(\lambda=1/R\) for the upper growth rate of all rooted atoms. The Hamiltonian host stock used below can be continued to every degree using \(3i_j-3\). Its radius is \(v_0=(16/\pi-4)^2/16\). The recursive host substitution (before the outer four-colour edge insertions) gives
\[
          \lambda\ \ge\ \frac1{v_0(1-q(v_0))^2},\qquad \lambda^3>2579 .
\]
Indeed \(v\mapsto v(1-q(v))^2\) is strictly increasing through \(v_0\), since \(q(v)+2vq'(v)<1\) even at \(v=3/40>v_0\). If the host substitution were analytic at its displayed positive boundary, the inverse parametrization there would continue the infinite host series past its radius. For a short rational check, \(l=746598/10^7<v_0<h=746599/10^7\) and \([h(1-q(l))^2]^{-3}>2579\). [Hamiltonian-stock radius](four-colour-meandric-atom-enrichment.md#evaluating-the-radius)

Suppose a set attaining the upper rate of \(B\) can be encoded into donor-free atoms on at most \(m-3\ell+o(m)\) pairs, with at most \(2579^\ell \exp(o(m))\) preimages at each \(m,\ell\), where \(0\le3\ell\le m\). If \(R>0\), let \(\lambda_0=1/\operatorname{rad}(B_0)<\lambda\). Along a subsequence attaining the rate, choose a largest class of \(\ell\) and pass to \(\ell/m\to a\). The size sum implies \(\lambda\le2579^a\max(1,\lambda_0)^{1-3a}\), impossible at both endpoints and throughout the interval. Thus this inverse budget would already give the desired superexponential lower bound.

In particular the exact erasure above meets the budget whenever \(r\le470\ell\): the binomial is at most \([e(7+2r/\ell)]^\ell<2579^\ell\). Hence it would suffice for inputs with at least \(m/473\) deleted copies to attain the upper rate of all atoms. The density here includes nested copies. No full-rate statement at this density has been proved.

## The census and the rate

The unrestricted six-pair census has **74,883** rooted sphere atoms. Of these 9,789 have a Hamiltonian colour pair. The remaining 65,094 are disjoint from that family. The previous [one-contour sample](four-colour-meandric-atom-enrichment.md#adding-the-six-sheet-atoms) contained 12,204 of them. For the replacement library we additionally test the cap and odd-cut conditions.

| Pairs | All rooted atoms without a Hamiltonian pair | Rooted donor types satisfying both additional tests |
| ---: | ---: | ---: |
| 3 | 0 | 0 |
| 4 | 110 | 8 |
| 5 | 2,910 | 96 |
| 6 | 65,094 | 2,340 |

Normalize the reference matching to the identity and enumerate all triples of other matchings up to simultaneous permutation conjugacy, taking the next matching up to the centralizer of those already fixed. The final centralizer acts freely on the black chambers of a connected table. Divide the number of eligible black caps by its order for the rooted count. For an odd cut, take the black-heavy side with \(k\) black and \(k-1\) white chambers. An odd four-edge cut exists there exactly when the four images of its black set have at least \(k-1\) white chambers in common. To exclude trivial shores it suffices to test \(2\le k<m\). The census independently checks two-edge connectivity, absence of all six possible Hamiltonian pairs, and sphere recognition in Regina. [Exhaustive census and physical-shore cross-check](verify_rigid_chamber_replacements.py) · [Nested graft and inverse checks](verify_nested_chamber_replacement.py)

For a numerical certificate use a finite Hamiltonian host polynomial \(J\) through degree 120. Its coefficients are \(1\) at one pair, the exact Hamiltonian atom counts through nine, and the lower counts \(3i_j-3\) thereafter, with \(i_j\) the irreducible meandric counts. [Hamiltonian host counts](hamiltonian-pair-atom-counts-and-interval-criterion.md) · [Positive stock and Catalan-square recurrence](four-colour-meandric-atom-enrichment.md#atom-stock)

Set \(v=tD^2\), \(q(v)=8v^3+96v^4+2340v^5\). The exact slot equation gives \(D=1/(1-q(v))\) and \(t=v(1-q(v))^2\). Hamiltonian hosts and all their descendants now supply \((1-q(v))J(v)\). Through size six, each non-Hamiltonian descendant has exactly one donor since two cost at least six extra pairs. The numbers so produced are 8, 168 and 4,044 at sizes four, five and six, from the factor \(2m-1\) at a host of size \(m\). Add all remaining non-Hamiltonian census atoms at those three sizes to obtain the disjoint stock
\[
 L(t)=(1-q(v))J(v)+102t^4+2742t^5+61050t^6 .
\]
The alternating appearance of its parametrization comes from solving for \(D\): every coefficient of the stock itself counts a disjoint set of graphs.

The [four-colour edge insertion decomposition](four-colour-sphere-atom-series-and-the-radius-gap.md) now gives \(W=1+L(zW^4)\). The growth rate per tetrahedron of this family is the minimum of \((1+L(t))^2/\sqrt t\) over positive \(t\) up to the radius of the stock. A bounded monotone iteration from 1 gives convergence at \(z=t/(1+L(t))^4\); any positive point of convergence gives such a parameter. Joining two records into ordered slots of the one-pair atom gives shifted supermultiplicativity, so the growth limit exists. Forgetting the root and colours loses at most \(48m\) at size \(2m\). One tetrahedral stellar subdivision takes the construction to odd sizes, with polynomial inverse multiplicity. These steps give the bound for every sufficiently large tetrahedron count. [Unmarking and parity](four-colour-meandric-atom-enrichment.md#evaluating-the-radius)

The optimum is interior and satisfies \(4tL'(t)=1+L(t)\). Its left side minus its right side increases strictly by nonnegativity of the stock coefficients in positive degrees. Exact rational inequalities bracket the root before the first parameter turning point. The resulting per-tetrahedron rates are as follows.

| Enrichment | Enclosure of the constructed rate |
| --- | --- |
| Full census at six and the previous infinite Hamiltonian stock | \([4.704227070286,4.704227070287]\) |
| At most one replacement layer on Hamiltonian hosts through 120, plus the census | \([4.71747848090209,4.71747848090210]\) |
| Arbitrarily nested replacements on the same hosts, plus the census | \([4.71957348146963,4.71957348146964]\) |

Run `python3 worklogs/verify_chamber_replacement_rate.py` for the two replacement rates and `python3 worklogs/verify_enriched_atom_growth.py 65094` for the census-only comparison. [Rational replacement-rate certificate](verify_chamber_replacement_rate.py)
