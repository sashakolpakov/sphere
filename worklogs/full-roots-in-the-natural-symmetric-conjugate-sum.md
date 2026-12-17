# Full roots in a fixed natural symmetric conjugate sum

Let \(q=dj\), \(d\ge2\), \(q\ge3\). On the numerical circle fix \(K=(0,\ldots,q-1)\) and \(b=(0\,1)\). They generate \(S_q\) and their common centralizer is trivial. Each partner \(x\) thus gives a different pair of conjugates \((x^{-1}Kx,x^{-1}bx)\) of weight zero or one in the [natural symmetric sphere sum](a-two-colour-return-on-the-blocks-of-the-universal-mother.md). In the native table \(I,K,b,x\), its weight is one exactly when \(x\) is noncrossing on \(K\). [Two-residue criterion](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

Put \(S=K^j\). Fix any \(E\) commuting with \(S\), and take the \((j-1)!d^{j-1}\) candidates for which \(E^{-1}x\) is a full cycle with \(j\)-th power \(S\). Number the sites \((s,i)=sj+i\). Write \(e\) for the permutation induced by \(E\) on the \(j\) orbits, \(t\) for the sum of its additive shifts modulo \(d\), and \(D=(0,\ldots,j-1)\). The exact contribution is
\[
 \sum_{\substack{P\ \mathrm{noncrossing\ on}\ D\\ e^{-1}P\ \mathrm{full}}}
  \begin{cases}
       c(P) & t=0,\\
       c(P^{-1}D) & t=-1,\\
       0 & \text{otherwise}.
  \end{cases}                                                    \tag{1}
\]
When \(j=\ell n\), \(e\) cycles each of \(n\) consecutive intervals of length \(\ell\) in ascending order, and \(t=0\), the count is \(\ell^{n-1}\binom{\ell n}{n}\). For consecutive pairs at \(j=2,4,6,8\) the counts are \(2,12,80,560\) for every \(d\ge2\). Each count gives at least its value divided by 48 in distinct unmarked triangulations on \(2dj\) tetrahedra. The four roles and shore determine the marked chart because the fixed pair has trivial centralizer.

## Determine every allowable lift

The commuting partner \(x\) is specified by a base permutation \(P\) and shifts \(\phi_i\in\mathbb Z/d\). The full-root test is precisely \(e^{-1}P\) full and \(\sum_i\phi_i=t+1\). Iterating a full base cycle \(j\) times advances each fibre by the sum of its shifts, and these sums are additive under composition.

Put \(Q=P^{-1}D\). Every base cycle of \(P\) or \(Q\) lifts to \(\gcd(d,w)\) cycles, where \(w\) is its net shift. Write \(\eta_i\) for the shift of \(K\), zero except for one numerical wrap. On a \(P\)-cycle \(Z\) the shift is \(\sum_Z\phi_i\). On a \(Q\)-cycle \(Z\) it is \(\sum_Z(\eta_i-\phi_i)\), since the negative shifts are indexed by \(Q(i)\) around this cycle.

The required equality is \(c(x)+c(x^{-1}K)=dj+1\). Downstairs \(c(P)+c(Q)\le j+1\), with equality precisely for noncrossing \(P\). Any smaller value cannot reach the upstairs target. At equality the sum of deficits \(d-\gcd(d,w)\) must be \(d-1\). Each nonzero shift costs at least \(d/2\), so precisely one cycle has nonzero shift. Its shift is 1 since the sum over the two families is 1. This exceptional cycle belongs to \(P\) when \(t=0\), and to \(Q\) when \(t=-1\).

Each possible exceptional cycle gives exactly one vector \(\phi\). Make the bipartite graph on the cycles of \(P,Q\), with one edge \(i\) at its two cycle vertices. It is connected since \(PQ=D\) is transitive. It has \(j\) edges and \(j+1\) vertices, hence is a tree. Prescribing the vertex voltages specifies the sum of the edge variables at each vertex (subtract its voltage from the sum of the \(\eta_i\) at a \(Q\)-vertex). Leaf elimination determines all edge variables over \(\mathbb Z/d\). The final equation holds because the total prescribed on the two shores agrees. This proves (1).

## Evaluate the interval orders and their union

For noncrossing \(P,e\), draw their blocks on opposite sides of the numerical circle. The bipartite incidence graph with one edge per site has rotations \(P,e^{-1}\). Its face circuits are the cycles of \(e^{-1}P\). A full face forces connectivity and, by the spherical Euler relation, \(c(P)=j+1-c(e)\). When \(e\) is the equal-interval permutation, the accepted \(P\) are exactly its meandric partners. Proposition 1.6 gives their number as \(\ell^{n-1}\binom{\ell n}{n}/((\ell-1)n+1)\). Multiplication by \(c(P)=(\ell-1)n+1\) gives the claimed count. [Goulden, Nica and Puder, Proposition 1.6](https://arxiv.org/pdf/1708.05188)

Allow intervals of arbitrary sizes and take their union with \(t=0\), counting each successful partner once. Every noncrossing \(P\) occurs. Contract the blocks of \(P\) on the path of \(j\) consecutive sites. Choose a spanning tree of the resulting connected graph. On the original path its \(c(P)-1\) selected edges form interval components defining \(e\). The incidence graph for \(P,e\) is connected and has \(j+1\) vertices on \(j\) edges, so its face is full. The distinct partners thus number \(\sum_{P\in NC(j)}c(P)=\tfrac12\binom{2j}{j}\), by the bijection \(P\mapsto P^{-1}D\) under which the two cycle counts sum to \(j+1\). The sector \(t=-1\) supplies the other half by the same argument. In particular the number of all successful partners commuting with \(K^j\) is \(\binom{2j}{j}\). Formula (1) resolves this total by the allowed roots for each fixed offset, including nonplanar offsets.

[All-sphere transfer to growing powers](growing-common-power-roots-for-all-sphere-triangulations.md) · [Direct permutation and native recognition checks](verify_growing_common_power_roots.py)
