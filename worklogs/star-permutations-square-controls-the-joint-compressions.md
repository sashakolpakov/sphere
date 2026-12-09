# Squaring the permutation gives the face test for simultaneous handle compressions

Fix a rooted directed circle of \(m\) sites and a permutation \(T\) of the sites. At site \(i\) the long second-shore return \(U\) reads \(s_i,x_i,y_i\), followed by the next site's sentinel. Its second return has one cycle at each site \(i\), namely

    V_i = (s_i, y_p, x_p),    p = T^{-1}(i).

The rooted source with constant marks for the three roles determines \(T\). Read the sites along \(U\) from the root and read the destination of the packet \(x_i,y_i\) on its \(V\)-cycle. The construction uses the genuine suspension table and the \(m\) opposite-shore compressions of the [star first-bank theorem](star-sentinel-first-bank-and-reciprocal-two-handle-spheres.md). The resulting group is free on \(t_1,\ldots,t_m\), with \(w_{s_i}=1, w_{x_i}=t_i, w_{y_i}=t_i^{-1}\). In particular distinct rooted permutations remain recoverable by separate first return to the marked original slots. Rooting and orientation incur at most a dihedral factor on forgetting them before the finite-colour conversion.

## A criterion and a presentation for any selected set of cuts

Write \(q_i=s_{i+1}\) with cyclic indices. Put \(Q=VU^{-1}\). Reading \(Q\) from \(q_h\) to \(s_h\) gives the block

    q_h, x_h, y_{T^{-1}(h)}, s_h.

The terminal sentinel of one block is the initial sentinel of the next. Thus \(Q\) is one circle, in reverse site order. For a selected set \(I\) of sites take the triangle at site \(i\) to have starts and pivot

    a_i = y_i,       b_i = x_p,       d_i = s_i,       p = T^{-1}(i).

Draw its chord between the gaps just after \(a_i\) and just after \(q_p\) in this original \(Q\)-circle. All marked gaps are distinct. The chord starts and ends in the two blocks at \(T(i)\) and \(p\), respectively. Reindexing by \(p\), the directed block pairs are precisely \(p\longmapsto T^2(p)\). The order of the two possible feet within a block is fixed by the displayed block. Keep this order at coincident block addresses.

**Joint-cut criterion.** The prescribed triangles for \(I\) are cofacial in succession if and only if their chords are noncrossing. In that case every order works and the exact group after these moves is

\[
\langle t_1,\ldots,t_m\mid t_i=t_{T^{-1}(i)}^{-1}\quad(i\in I)\rangle.
\]

To prove it, a cut splits \(U\) into a private two-cycle \((z_i,x_i)\) and a long cycle in which the site now reads \(s_i,y_i\). It splits \(V_i\) into \((x_p,s_i)\) and \((z_i,y_p)\). The other \(V\)-cycles stay intact. Before its own cut, the interval \(U[y_i,s_i]\) runs once round the long circle, omitting \(x_i\). All intervening entire sites have product one. Consequently its value is \(t_i^{-1}\). The interval \(V_i[x_p,s_i]\) has value \(t_p\). The [one-slot insertion formula](one-slot-insertion-as-a-boundary-compression.md) imposes the displayed relation, sets \(w_{z_i}=t_i^{-1}\) and changes \(w_{s_i}\) to \(t_i\). Thus the surviving big-cycle site \(s_i,y_i\) again has product one. This induction is valid in the full nonabelian quotient.

For \(Q\), use \(Q'=(b_i\ z_i)Q(a_i\ z_i)\). It splits the current circle immediately after \(a_i\) and immediately before \(b_i\), the latter initially immediately after \(q_p\). No other chord uses either gap, and no other cut changes the successor of its marked \(q_p\). The original cut points for all remaining chords therefore track through each surgery. A first cut separates another chord's ends exactly when they alternate. Splitting circles cannot reunite separated ends. This proves the criterion, including necessity regardless of processing order.

For any such \(I\) whose selected edges \(p\to i\) form a forest in the undirected multigraph of permutation cycles, each cut eliminates one independent free generator. In particular all the cuts in a forest are genuine nonseparating compressions. A path component leaves one free generator. An entire even permutation cycle contributes a free generator and an entire odd cycle contributes a generator of order two, directly by substitution. For this last observation the circle criterion is still required. Completing a whole cycle need not be a rank-dropping compression at its final step.

## Every fixed-point-free involution admits three quarters of the required compressions

For a perfect matching \(T\) on \(m=2s\) ordered sites choose one representative of each pair. Here \(T^2=1\), so each chosen chord lies inside its own block and all are simultaneously legal. The \(s\) relations pair off distinct free generators. The first \(2s\) cuts and these \(s\) cuts reduce the two boundary genera from \((2s,2s)\) to \((0,s)\) and leave precisely \(F_s\). Each insertion costs two tetrahedra. The initial table has \(12m\) tetrahedra, giving \(30s\) total after the \(3s\) cuts. There are \((2s-1)!!\) rooted inputs, all recoverable with the original slots marked. The table with positive boundary genus at this stage is a partial filling. Its factorial count becomes a sphere count only after the remaining boundary has been filled with a controlled cost.

The square test explains the interaction between the geometry and the group count. The face sees only the square once chords are named by their source block, while the group relation still sees the unsquared permutation. For example, all the matchings have the same squared block data and give different rooted sources. There is also a precise accounting of the available square-root multiplicity. For a fixed permutation \(P\) with \(c_d\) cycles of length \(d\), a root \(T\) of \(P\) pairs equal-length cycles or, for odd \(d\), leaves some single. On a pair there are \(d\) possible interleavings into a \(2d\)-cycle, while a single odd cycle has a unique cyclic square root. Thus the number with exactly \(k_d\) paired blocks of length \(d\) is

\[
\prod_d \frac{c_d!\,d^{k_d}}{(c_d-2k_d)!\,2^{k_d}k_d!}.
\]

Here \(2k_d=c_d\) is required for even \(d\). Indeed \(T\) commutes with its square, induces an involution on its equal-length cycles, and is determined on a paired orbit by the image of one chosen base point. This gives a way to count sources that face tests treat identically. The number of residual free generators for forest cuts depends on the number of cycles of the root and on the chosen forest.

## Closing every joint cut identifies the manifold and the surviving information

There are exactly \(C_m=\binom{2m}{m}/(m+1)\) possible squared permutations \(P\) passing the full noncrossing test **before** imposing the existence of a square root. Indeed each block contributes one outgoing gap and one incoming gap. The types alternate in the circular order. Every noncrossing perfect matching on these \(2m\) gaps matches opposite types, since the number of enclosed feet is even. It therefore defines a unique such \(P\), and conversely. For an actual root \(T\), perform all \(m\) joint cuts whenever \(P=T^2\) passes this test.

The terminal E surface is connected. Every connected component must contain either the main \(U\)-cycle or some private \(U\)-cycle \((z_i,x_i)\). That private cycle is joined via \(V_{T(i)}\) to \(s_{T(i)}\) on the main cycle. Its Euler characteristic has gone up by \(2m\), from \(2-2m\) to 2. Hence it is a sphere. The opposite shore and the three-colour residues containing the identity are also spherical. This gives an actual closed orientable manifold with \(16m\) tetrahedra. If the root \(T\) has \(e\) even cycles and \(o\) odd cycles, its fundamental group is

\[
 F_e * \underbrace{(\mathbb Z/2)*\cdots*(\mathbb Z/2)}_{o}.
\]

In particular **every perfect matching** gives a closed triangulation of \(\#^s(S^2\times S^1)\) on \(32s\) tetrahedra. Free product decomposition is realized by connected sum, the orientable closed prime with infinite cyclic group is \(S^2\times S^1\), and simply connected closed factors are spheres. [Free product and sphere recognition](https://www.numdam.org/item/10.5802/wbln.22.pdf) · [Hatcher on primes with cyclic group](https://www.maths.gla.ac.uk/~mpowell/Hatcher-3-mflds-classn-survey.pdf#page=4).

The count also locates the information that survives this choice of surgery. Across all passing squares \(P\), the rooted inputs with exactly \(e\) even cycles in \(T\) number at most \(C^m(2e-1)!!\), for an absolute \(C\), with the value one for the double factorial when \(e=0\). Choose the \(P\)-cycles which are paired, at a cost of at most \(2^m\), and then choose their matching at a cost of at most \((2e-1)!!\). The interleavings contribute \(\prod_d d^{k_d}\le \exp(m)\), since \(2\sum_d d k_d\le m\). Every factorial degree of freedom in this particular closed construction can therefore be charged to pairing the cycles which contribute the surviving infinite cyclic factors. Perfect matchings realize the full double-factorial term. Distinct marked inputs can be recovered even at the closed stage. For the matching family, forgetting a fixed finite set of marks costs \(\exp(O(s))\), leaving \(\exp(s\log s-O(s))\) different uncoloured triangulations of the indicated connected sum. Its homeomorphism type varies with \(s\).

For the other choice of final cuts, a [two-page matching has an explicit sphere certificate](star-sentinel-residual-two-page-sphere-certificates.md) at the same size. That proof also applies to any two-page submatching while leaving the other generators free.
