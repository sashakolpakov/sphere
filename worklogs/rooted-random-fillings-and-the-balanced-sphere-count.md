# Counting spheres from the probability of filling one fixed tetrahedron

Take four colour classes of \(n\) vertices each. Fix the rainbow tetrahedron \(\sigma\). Leave it out and retain each other rainbow tetrahedron independently with probability \(p=n^{-2/7}/L\), where \(L=L(n)\to\infty\) and \(L=n^{o(1)}\). Lower-dimensional faces are available. A witness consists of a balanced simplicial 3-sphere with a distinguished tetrahedron mapping to \(\sigma\). Every other tetrahedron must map to a sampled tetrahedron, and all tetrahedron images, including \(\sigma\), must be distinct. Vertices of the same colour may have coincident images. Removing the distinguished tetrahedron gives an abstract PL ball with the prescribed boundary. The maps can identify triangles or edges in the host.

Write \(E\) for the event that a witness exists whose domain differs from the boundary of a single 4-cross-polytope. The following benchmark holds unconditionally on the lower side, and its upper side holds if the sphere count has finite exponential rate:
\[
 \liminf_{n\to\infty}\frac{\Pr(E)}{n^{-2/7}L^{-29}}\ \ge 15,\qquad
 \text{finite sphere rate}\ \Longrightarrow\
 \frac{\Pr(E)}{n^{-2/7}L^{-29}}\ \longrightarrow 15.
\]
Thus even a *fixed* excess above 15 along a subsequence would prove superexponential sphere growth. No assigned names, ordering of assembly steps, or uniqueness of the witness enter this implication. The probability lower bound above 15 is open. This formulation specializes the balanced first-moment argument of Newman and Pavelka to a fixed missing tetrahedron, permits vertex coincidences, and isolates the exact first nonsingle contribution. [Conditional Turán bound, Theorem 2 and Lemma 10](https://arxiv.org/abs/2403.05364)

## Weight of a sphere

A balanced simplicial sphere with \(v\) vertices and \(t\) tetrahedra satisfies
\[
 g=2t+24-7v\ge0.
\]
Equality characterizes connected sums of boundaries of 4-cross-polytopes. Indeed \(f_1=t+v\) by Euler and \(f_2=2t\). Thus \(2h_2-3h_1=2(f_1-3v+6)-3(v-4)=g\), the balanced lower-bound invariant in dimension three. The dual graph is bipartite by orientation and the proper vertex colouring. In particular \(t\) is even. [Balanced lower bound and its equality case](https://arxiv.org/abs/1409.5094)

Let \(S_t\) count ordinary uncoloured sphere triangulations, in any convention containing the simplicial ones. Choose a tetrahedron and its colour order in at most \(24t\) ways. The colouring propagates across the connected dual graph. The remaining \(v-4\) vertices have at most \(n^{v-4}\) assignments, even allowing coincidences. Tetrahedron-injectivity gives exactly \(t-1\) independently required samples. Consequently the total contribution at size \(t\) from spheres of defect at least \(g_0\) is at most
\[
 24t S_t\,n^{-(2+g_0)/7} L^{-(t-1)}. \tag{1}
\]
The left-hand event requires only one witness. Summing their probabilities gives (1) irrespective of overlap.

For \(t<30\) the only zero-defect sphere is the cross-polytope boundary. Every connected sum step adds four vertices and fourteen tetrahedra to the initial eight vertices and sixteen tetrahedra. Hence the finitely many other types below 30 contribute \(o(n^{-2/7}L^{-29})\). At \(t=30\) the only zero-defect type is the sum of two cross-polytope boundaries. Among its maps, assignments identifying any two same-colour vertices contribute \(O(n^7 p^{29})\), which is negligible. If \(S_t\le C^t\), summing (1) over \(t\ge31\) gives \(O_C(n^{-2/7}L^{-30})\). It remains to compute the contribution from genuinely embedded two-summand supports.

## Exact contribution of the first two summands

The root lies in one summand. Its four vertices are denoted \(A_i\). Choose their opposite vertices \(B_i\) in their respective colour classes and one of the 15 other facets \(s\) of this first cross-polytope as the seam. Choose four further vertices \(C_i\), distinct from \(A_i,B_i\) in colour \(i\), as the vertices opposite \(s\) in the second cross-polytope. In the first summand require all 14 facets other than the root and the seam. In the second require all 15 facets other than the seam. This yields
\[
 15[(n-1)(n-2)]^4 p^{29}\sim 15n^{-2/7}L^{-29}
\]
in expectation. The support determines these choices. Adding the root restores the sphere. The seam is its unique missing tetrahedron with all four boundary triangles present. Indeed the facets internal to either cross-polytope are all present except the seam, and two off-seam vertices from different summands share no edge. Cutting along the seam identifies the root summand and all four opposite pairs.

To see why the probability is asymptotic to this expectation, condition on one specified support being present. For a different support with \(j\) new first-summand vertices and \(k\) new second-summand vertices, there are \(O(n^{j+k})\) choices. If \(j>0\), at least \(15-2^{4-j}\ge 7j/2\) of its first-summand facets meet a new vertex. Among all 16 facets precisely \(16-2^{4-j}\) meet those vertices, the root meets none, and removal of the seam costs at most one. If \(k>0\), at least \(16-2^{4-k}\ge7k/2\) second-summand facets meet its new opposite vertices. These required sets are disjoint. If \(j+k>0\), their conditional expected contribution is \(O(L^{-7(j+k)/2})=o(1)\). If \(j=k=0\) there are boundedly many choices and each different support needs at least one extra facet. The conditional expected number of competitors is therefore \(o(1)\). The first two inclusion-exclusion terms prove the claimed probability. This calculation also gives a true lower bound for \(E\) at every scale in the statement. [Exact verification of supports and overlap costs](verify_rooted_balanced_trades.py)

## A less restrictive probability target after removing all stacked cross-polytopes

Let \(F\) require a witness whose domain is outside the entire equality class \(g=0\). Every such sphere has \(g\ge1\). Under a finite rate (1) gives
\[
 \Pr(F)=O_C(n^{-3/7} L^{-15}).
\]
Here \(t\ge16\) since each of the four colours has at least two vertices (every opposite triangle has two distinct incident tetrahedra), and the balanced lower bound gives \(t\ge16\). For example a lower bound \(n^{-3/7}\) on this event would suffice. This target discards all tree-like stacks while tolerating a factor polynomial in \(n\) below the basic filling scale. Classifying the smallest positive defects gives a sharper constant-six benchmark for this event. [Classification and exact first contribution](first-nonstacked-random-sphere-fillings.md)

## Testing a different vertex density

The fixed sampling exponent \(2/7\) favours spheres with small defect. There is a separate test for a proposed family of any density. Specify \(t,v\), sample at
\[
 p=n^{-(v-4)/(t-1)}/L,
\]
and let \(P_{t,v}\) be the probability of a witness with exactly these two face numbers. The same counting argument gives the finite-size bound
\[
 S_t\ge \frac{P_{t,v}L^{t-1}}{24t}.
\]
Thus any choice of \(n,t,v,L\) tending through admissible sizes with \(\log L + (\log P_{t,v})/(t-1)\to\infty\) suffices. For example, choosing \(\log L=2\log^*t\) would only require \(P_{t,v}\ge \exp(-t\log^*t)\) for an iterated-log gain in \((\log S_t)/t\). This does not require a typical filling or a fixed ratio \(v/t\). A proof must still supply this probability lower bound for an actual sphere domain. The constant-15 test and the profile test are sufficient conditions.

## How a signed trade supplies a candidate

Order the four vertices of each host tetrahedron by colour. Choose distinctly supported positive and negative tetrahedra, including the virtual root. At each projection obtained by forgetting one colour, insist that the two signs occur equally often. This is zero signed boundary. Pair each positive triangle with a negative one at the same projection. If both counts there are \(b\), that projection offers \(b!\) possible pairings. The resulting four face matchings give a coloured tetrahedron table and a map to the host. Test that the domain is a connected closed simplicial 3-sphere. Conversely orienting a witness produces exactly this kind of signed trade and triangle pairing. The test permits several triangles of the domain over the same host triangle and keeps their gluing data. A homology filling or a contractible map with repeated target tetrahedra would need a separate argument to supply this witness. Lubetzky and Peled study stacked fillings and bootstrap contractions of an ordinary simplex in a different random model. [Witness and sphere-recognition code](verify_rooted_balanced_trades.py) · [The threshold for stacked triangulations](https://arxiv.org/abs/2112.12780)

At the sampling density above, the root typically admits order \(np\) disjoint signed trades, and its four vertex links can simultaneously be filled inside a 62-tetrahedron collar. A spherical cap of sufficiently high probability remains to be found. [Trade abundance and embedded collars](disjoint-signed-trades-and-random-sphere-collars.md)
