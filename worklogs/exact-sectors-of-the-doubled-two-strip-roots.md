# How many registered two-strip roots have a given input defect?

Fix a rooted \(n\)-cycle \(\gamma\) for \(n\ge3\). The [doubled construction](two-bridge-ports-and-doubled-cyclic-graph-hosts.md) accepts every \(n\)-cycle \(c\), even when no full-cycle conjugator from \(\gamma\) to \(c\) on the original \(n\) sites has been supplied. Put \(q=|\gamma^{-1}c|\), in transposition length. The rooted inputs lift to distinct decodable marked roots. Their number at specified \(q\) is
\[
 E(n,q)=\frac{2}{n(n+1)}{n+1\brack n-q}
 \qquad(0\le q\le n-1,\ q\text{ even}),
\]
and zero for odd \(q\). Brackets are unsigned Stirling numbers of the first kind. This is the Zagier–Stanley long-cycle formula applied before doubling. The new geometric content is that each of these inputs has its own recoverable sphere filling with a primitive two-strip surface of genus between \(q\) and \(q+3\). The formula counts inputs with their rooted record. Bare triangulations are subject to the marking loss. [Stanley, Corollary 3.4](https://math.mit.edu/~rstan/papers/cycles.pdf#page=9)

## The exact effect of doubling on transposition length

Let \(p\) be the unique permutation fixing \(0\) such that \(p^{-1}\gamma p=c\), and \(d=p\gamma p^{-1}\). On two copies \(L,R\) of the site set, write \(D=\gamma\sqcup\gamma\) and \(a=(0_L\,0_R)\). The actual full cycles used in the construction are
\[
 \Gamma=Da,\qquad
 \tau(i_L)=(pi)_R,\quad \tau(i_R)=(\gamma p^{-1}i)_L,\qquad
 C=\tau^{-1}\Gamma\tau.
\]
We claim
\[
 |\Gamma^{-1}C|=2q+2\,{\bf1}
 \{0,\gamma^{-1}0\text{ belong to different cycles of }c^{-1}\gamma\}.
\]
Indeed \(\tau^{-1}D\tau=c\sqcup d\). The permutation \(A=D^{-1}(\tau^{-1}D\tau)\) preserves the two layers. Its restrictions are \(\gamma^{-1}c\) and \(\gamma^{-1}d\), the latter conjugate to \(c^{-1}\gamma\). Hence \(|A|=2q\). Set \(s_R=(d^{-1}0)_R\) and \(b=\tau^{-1}a\tau=(0_L\,s_R)\). The product \(\Gamma^{-1}C=aAb\) has the same cycle counts as \(baA\). The first swap \(a\) joins the two cycles at the respective roots. Then \(b\) splits that joined cycle precisely when \(s_R\) was already in the \(0_R\) cycle of \(A\), and otherwise joins another cycle. Relabel \(R\) by \(p^{-1}\) to get the stated indicator.

The aligned bottom page is planar. On the top, the [exact genus formula](transposition-length-and-sphere-cost-of-two-transverse-pages.md) adds at most one to \(|\Gamma^{-1}C|/2\). The second connecting strip adds at most one more. This gives the three-handle window and a sphere cost \(O(n+q\log(2+q))\) for every input. If the three-matching graph \(G(\gamma,c)\) is supplied as a subcomplex of an actual \(T\)-tetrahedron sphere, the spatial construction instead costs \(O(n+T)\) regardless of \(q\).

## An entropy threshold with explicit inputs

Set \(k=q+1\). The cycle-count generating polynomial gives \({n+1\brack n-q}=e_k(1,\ldots,n)\). For \(1\le k\le n/4\), its upper bound \((n(n+1)/2)^k/k!\) and the contribution from \(k\) distinct indices in the upper half of the range give
\[
 \log E(n,q)=k\log(n^2/k)-2\log n+O(k)
\]
for permitted even \(q\), uniformly. In the lower estimate one may use \((n/2)^k\binom{\lfloor n/2\rfloor}{k}\).

For example, let \(q\) be the nearest even integer to \(n/\sqrt{\log n}\). There are \(\exp((1+o(1))n\sqrt{\log n})\) rooted inputs at this single defect. A common upper bound \(o(n\sqrt{\log n})\) on the spatial host sizes for even \(\exp(\Omega(n\sqrt{\log n}))\) of them would establish superexponential growth of bare sphere triangulations. The inverse loses at most an exponential in the output size and pigeonholing by that size costs only a polynomial. The genus-based construction currently pays \(O(n\sqrt{\log n})\) on this sector. It leaves exactly the spatial saving to be proved.

## A linear-genus sector already carries the full sphere problem

Every unlabelled \(N\)-tetrahedron \(S^3\) can be encoded in this same two-strip family in \(O(N)\) tetrahedra, with fixed input parameters
\[
                      n=24N+9,\qquad q=16N+6 .
\]
The [Euler encoding](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md#preserving-expansion-with-an-injective-euler-tour-recording) supplies two full cycles \(Q,R\) on \(n\) slots and recovers the whole face table from them up to simultaneous relabelling. The cycles of \(Q^{-1}R\) are \(8N+1\) triples, one five-cycle and one singleton. This gives the displayed \(q\) by summing the lengths minus one. Use the intrinsic root in the [five-cycle tag](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md#a-bounded-local-change-and-an-intrinsic-origin) to identify \(Q\) with standard \(\gamma\), and set \(c=R\) in the same coordinates.

The two cycles already have physical port rims joined by tubes, with total material chart size \(O(N)\). Follow both rims between successive tube feet. In a small ball about each tube core and its two feet there are four resulting rim germs. Replace the interior by a trivalent tree with two vertices, putting the two incoming germs on \(A_i\) and the outgoing ones on \(B_i\), and joining \(A_i\) to \(B_i\). Each is a four-port operation in its own ball. Together the balls, tubes and remaining rim segments have \(O(N)\) cells, and give exactly the graph with edges \(A_iB_i,B_iA_{\gamma i},B_iA_{ci}\). The one parallel pair is allowed. Edge colours and shore roles recover both cycles. [Physical two-rim host and its triangulation](free-permutation-tangles-with-three-crossings-per-strand.md#two-full-branch-cycles-with-a-certified-complementary-handlebody)

Apply the doubled host theorem with this material graph. The final marked sphere recovers the original input sphere by first recovering \(c\) in its \(\gamma\) frame and then decoding the Euler record. There are at least \(S_N\) distinct rooted inputs with these exact \(n,q\) and with a spatial host of size \(O(N)\), regardless of which growth rate \(S_N\) has. In particular, the genus of the primitive surface can grow linearly while the entire sphere costs \(O(N)\). For this explicit sector, unbounded logarithmic count per site of linearly hosted inputs is equivalent to superexponential sphere growth: the forward implication follows from the finite marking bound on the output, and the converse from the encoding just given. This provides coverage of arbitrary input spheres within the two-strip family. It leaves the independent lower count on that sector open.
