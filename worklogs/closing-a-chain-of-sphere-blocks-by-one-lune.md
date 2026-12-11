# Closing a path of sphere blocks with two tetrahedra

Let a block be a generalized closed triangulation of the 3-sphere whose dual graph is 4-edge-connected. A one-vertex host and an ordered sequence of three-vertex blocks can be joined into a new one-vertex block. Each donor has two distinct embedded triangular faces, both containing its three true vertices and sharing a designated physical edge. Each interface is a single face substitution. After all substitutions, **one 0–2 lune move adds two tetrahedra and removes every dual two-edge cut**. The cost of closure is independent of the number or sizes of the blocks. A single marked primal edge recovers the interfaces in the inverse.

## Ports and topology

In a path, an internal module needs distinct incoming and outgoing physical faces with a specified occurrence of the same edge in each. To use a one-vertex host as the end module, choose a spare face on that edge for closing the path. A host in the middle can take one donor on each of two distinct faces incident to the edge. Its own faces may be folded.

Slit a donor along its incoming face. This is a PL ball by Schoenflies, with two triangular boundary disks, their three different rim vertices, and no interior vertices. Glue one bank into a chosen face of a host *parameter tetrahedron* before imposing the host face identifications. The tetrahedron with the attached ball is again a ball with the old four-triangle boundary, including the far bank in place of the chosen face. Its gluing to the other tetrahedra preserves the ambient manifold and the host vertex count. Align the designated donor edge with the specified occurrence of the host edge. The edge in the donor's outgoing face now represents that same physical edge. Repetition gives a one-vertex sphere, even when several rim edges are identified in the host.

For a uniform donor preparation, start with a one-vertex block with at least two tetrahedra. In place of a parameter tetrahedron insert the ball obtained by deleting one facet from the simplicial join of the boundaries of two triangles. This ball has eight tetrahedra, the four original boundary vertices and two interior vertices, say u,v, one from each factor. The net cost is seven. Its u–v edge link is a four-cycle. The four triangles through that edge have third vertices at the four old boundary corners. Any two distinct such faces remain distinct embedded disks after the old boundary vertices are identified. The dual of the join is the Cartesian product of two three-cycles, which has edge connectivity four. Indeed every partial row or column of its three-by-three grid contributes two crossing edges, and a nonconstant grid has at least two partial rows and columns counted together. Replacing the old chamber takes a four-edge vertex sum of two 4-edge-connected four-regular graphs. On a shore splitting the remainder of one summand, its internal crossing count is at least two: placing its deleted vertex on the better side gives an old cut of size at most that internal count plus two. If both summands split there are thus at least four crossings. If only one splits, placing its deleted vertex on the other summand's side gives the old four-edge bound directly. The prepared donor therefore remains a block.

## The return and its inverse

The first spare face and the last outgoing face are distinct and still contain the same edge. Make a 0–2 lune move at their two specified occurrences. Equivalently, open the two faces along the common edge and insert the pair of tetrahedra surrounding a new degree-two edge. This standard PL move is defined on a valid common edge, including a loop. It creates no vertex. Its new tetrahedra are joined across two faces. Each receives one old bank from each of the two opened faces. This is the usual local inverse of a 2–0 move. [Regina's dimension-three move documentation](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html)

Before the move, the dual is a path of modules linked by two cross edges at each interface. After the move it is a cycle of modules of this same type. The extra module is the two-vertex graph with four parallel edges, with two of those edges used for the connections to its neighbours. In every module exactly two distinct source edges are removed in the cycle. No simplicity or vertex-connectivity assumption on the source graphs is needed.

Consider a hypothetical dual two-edge cut. Each module split by the shore has at least two internal crossings, since restoring its two removed edges gives a cut in its original 4-edge-connected graph. Two split modules are already enough. If exactly one module splits, reaching two internal crossings requires both removed source edges to cross in that module. Each has both new banks wired to a whole neighbouring module, forcing at least one further crossing. Finally, if no module splits, a proper shore crosses at least two interfaces, hence four edges. This excludes a two-edge cut. All cuts in a four-regular graph have even size. The graph is connected, since each block stays connected after deleting at most two edges.

The same proof on the pre-lune path shows that its only two-edge bonds are the individual interfaces. An end module loses only one source edge, so splitting it costs at least three internal crossings. Mark the new degree-two primal edge and undo its lune. The two-edge bonds recover the path modules. Starting at a donor leaf, unpair the two interface faces and recap its boundary disks by their three different true vertices. This identifies the matching on the two outside host banks as well. Peeling successive leaves recovers every recapped block, including the original folded host. The unordered path has at most two orientations. In the uniform donor preparation the two extra vertices distinguish the inserted chart from the old vertex: each has degree six, whereas the single old vertex has degree greater than six. The tetrahedra incident to one of these two new vertices are exactly the eight added chart tetrahedra.

## Two choices in a single host

Write q_n for the number of flagged one-vertex blocks on n tetrahedra. Fix a single three-vertex donor of size s as above, with its incoming face and its outgoing face distinguished. In a flagged one-vertex host H choose a physical edge e and two unordered triangle-edge occurrences along e, belonging to distinct physical triangles. Denote the number of such pairs by p_H(e). Install copies of the donor at the two chosen faces, with the donor edge corresponding to the chosen occurrence. Close the resulting three-module path by a lune between the two donor exits. Keep the original host flag. Then, at \(N=n+2s+2\),
\[
       (N+1)q_N \ge \sum_{\substack{H\ \mathrm{flagged}\\ |H|=n}}\sum_e p_H(e),
       \qquad
       p_H(e)\ge\frac{d_e(d_e-3)}{2},
\]
where d_e is the degree of e. Indeed at most three occurrences come from any one triangle. Use a deterministic bank and order convention at every chosen host occurrence. In the inverse the old flag selects the middle block. The marked latest degree-two edge recovers the lune and its common edge, and the recovered u–v occurrences in the two donor rims specify the exact old host incidence even if a host face contains e more than once. The unordered pair requires no label on the two donors. There are exactly N+1 choices even if *every* physical edge is allowed for the auxiliary mark, by Euler characteristic for a closed one-vertex triangulation.

One can take \(s=4\), so the two-site inequality has the explicit increment \(N-n=10\). The sphere with Regina signature `eLPkbcdddacbff` has three vertices. In its canonical table triangles 0 and 4 both contain all three vertices and share edge 0. Its dual is \(K_4\) with one additional copy of each edge of a perfect matching, hence is four-edge-connected. Regina simplifies the table to the one-tetrahedron sphere `bkaagj`. For this donor the inverse reads the distinguished occurrence on the exit from the two tetrahedra of the marked lune, where it is opposite the marked edge. After detaching the donor, its exit and entry are embedded triangles: the recovered physical edge selects a unique parameter side on the entry. Thus this choice works also when two entry sides map to the same physical edge of the original host.

## An edge-degree moment criterion for superexponential growth

For a uniformly chosen flagged block of size n with q_n positive, write
\[
 M_n=\frac1n\mathbb E\!\left[\sum_e d_e^2\right].
\]
There is a permutation interpretation of this observable. Orient the link circle of each physical edge in either direction. Moving to the next tetrahedron sector in that circle permutes the \(6n\) tetrahedron-edge occurrences. A physical edge of degree \(d_e\) gives a cycle of length \(d_e\), and a uniform occurrence lies in that cycle with probability \(d_e/(6n)\). Thus \(M_n\) is six times the mean return-cycle length seen from a uniform occurrence in a uniform flagged block. Reversing any chosen circle orientation leaves the observable unchanged.

The degree sum is 6n. With c=2s+2, the preceding inequality gives
\[
 \frac{q_{n+c}}{q_n}\ge \frac{n}{2(n+c+1)}(M_n-18).
\]
Cauchy–Schwarz on the n+1 edges gives \(M_n\ge 36n/(n+1)\ge24\) for n≥2. Thus the right side is bounded below by a constant depending only on c times M_n. For any n₀≥2 with q_{n₀}>0 this also ensures positive counts throughout n₀+cj. If
\[
    \limsup_{k\to\infty}
       \left(\prod_{j=0}^{k-1} M_{n_0+cj}\right)^{1/k} = \infty ,
\]
then the product inequality gives unbounded exponential rate on that progression. These are flagged one-vertex spheres, and a sphere of size n has at most 24n flags. The [one-vertex joining inequality](supermultiplicativity-and-a-renewal-inequality-for-all-child-sizes.md) transfers arbitrarily large subsequential rates to all sufficiently large sizes. This criterion tests the mean over the actual block population; the construction alone does not establish divergence of the means.

With the four-tetrahedron donor this gives a finite-size estimate for the unflagged unrestricted count. For \(n_j=n_0+10j\), \(n_0\ge2\), one has \(M_{n_j}-18\ge M_{n_j}/4\) and \(n_j/(n_j+11)\ge 2/13\), hence
\[
 S_{n_k}\ \ge\ \frac{q_{n_0}}{24n_k}\,
                52^{-k}\prod_{j=0}^{k-1} M_{n_j}.
\]
For example the specific hypothesis \(M_{n_j}\ge\log^* n_j\) at all sufficiently large sizes in this progression would already give \(\log S_{n_k}/n_k\ge (\log\log^* n_k)/10-O(1)\). To see that the average has this lower bound, discard the first \(\sqrt{k}\) factors and use that \(\log^* n_j\) differs from \(\log^* n_k\) by at most a constant on the remaining interval. Here \(\log^*\) may be taken to base two. This states the size of the conditional gain; no growth assumption on \(M_n\) enters the finite-size product inequality.

## Choosing any fixed number of sites on one physical edge

For t≥2 let h_H(e) count distinct physical host faces through e, hence \(h_H(e)\ge\lceil d_e/3\rceil\). At size \(N=n+ts+2(t-1)\) the same fixed donor gives
\[
    (N+1)24^{t-2}q_N
    \ge \sum_{\substack{H\ \mathrm{flagged}\\ |H|=n}}\sum_e
          \binom{h_H(e)}{t}.
\]
Choose one link occurrence per physical face by the host flag, and use that flag to fix an orientation and start in the cyclic edge link. Put the chosen t occurrences in increasing order. Use the two-donor construction at the first two. The terminal cuts are inside short donor intervals that replaced the two chosen occurrences. The remaining original occurrences lie in the same cyclic order on the other daughter. More generally substitution at a folded face may replace up to three different occurrences by intervals; the old occurrences away from that face keep their cyclic order.

For the next site, put one donor into that original face on the remaining daughter. One of the two external faces of the latest lune tetrahedron on this daughter is at the *starting* end of the remaining ordered arc. Close a one-donor path by a new lune from that external face to the new donor exit. The daughter containing the remaining original sites now has a terminal lune face at the new starting end. This proves the ordered-arc assertion inductively. Each stage preserves four-edge connectivity by the same cyclic-module proof. The host flag stays on its original tetrahedron throughout.

Mark just the last new degree-two edge. Upon reversing its lune, the four former outside banks are exposed. One belongs to a tetrahedron of the previous lune, as the chosen return face was on that lune. At most 4 choices of bank and 6 choices of an edge of its tetrahedron specify the preceding inverse edge. Remove the latest donor using its unique two-edge interface before reversing the preceding lune. The parent flag identifies the host side. Earlier stages are then restored exactly. The first two donors are removed by the two-site inverse. Therefore a single physical edge and at most 24 choices per additional stage recover every input. In particular, for any fixed t, an unbounded geometric mean of the normalized expected sum of these binomial moments along one progression also forces a superexponential lower bound.

## How much active edge survives

With fixed-size donors, let d be the original host edge degree. Before closing the path, its degree is d+O(1) for the two-donor construction: all old edge incidences survive and at most 12s new ones have been introduced. The lune cuts the cyclic link at the two terminal occurrences. Its two daughter edges inherit the two complementary intervals of this link. Their degrees are the respective interval lengths plus O(1), accounting for the two new tetrahedra, including possible repeated corner incidences in folded faces. When neither terminal triangle has another occurrence of the common edge, each addition is exactly one. Selecting two adjacent occurrences in distinct host faces can therefore leave a daughter of degree d−O(1). Such choices can occur at many different positions in the cyclic link.

If one cut position is already fixed by the incoming flag and only the other is freely selectable on this circle, retaining just one daughter has a stronger restriction. For a specified number r of old link sectors in the discarded interval, there are only boundedly many choices (the two cyclic directions and bounded port conventions). Over t successive fixed-cost steps the total discarded sectors are at most the initial degree plus O(t). Compositions of this budget and the bounded local choices give at most exp(O(initial degree+t)) histories for this single active-edge rule. The two-free-position construction avoids that restriction by allowing the small interval to start anywhere. Its marked inverse still has the N+1 factor above. High-degree replenishment together with chronological recovery, or an independent gain that pays for forgetting that mark, is needed to deduce superexponential growth.

The size-four one-vertex sphere with signature `eLPkbcdddacvow` has four-edge-connected dual, so the progression starting at four is nonempty. Its degree-13 edge runs through eight distinct physical faces. The Regina check uses the size-four donor on three through eight of these sites. After each insertion it verifies the remaining sites on the chosen daughter, sphere recognition, the vertex count and four-edge connectivity. Reversing the closures and recapping recovers every donor and the original folded host. The general inequalities and their asymptotic consequences use the all-size inverse above. [Native verification of the path, lune and inverse](verify_one_lune_chain_closure.py)

## Ordered block words and the critical series

Write \(q_n\) for the number of one-vertex blocks with an ordered tetrahedron flag, and restrict the inputs in this section to \(n\ge2\). There is an injection from a flagged host followed by an arbitrary finite ordered word of flagged one-vertex blocks to a single flagged one-vertex block. For a host of size \(n\) and \(k\ge0\) donors of sizes \(m_1,\ldots,m_k\), its output size is
\[
                    n+2+\sum_{j=1}^k(m_j+7).
\]
The inverse reads both the word length and the individual sizes from its output.

Write the host flag as the four parameter corners \((v_0,v_1,v_2,v_3)\) of its tetrahedron. The carrier is its side \(v_0v_1\). Use the parameter face opposite \(v_2\) for the first attachment and the face opposite \(v_3\) as the spare terminal face. These are distinct physical triangles: in a four-edge-connected dual with at least two vertices a self-loop would leave its vertex cut of size at most two.

For each donor prepare the eight-tetrahedron relative chart described above in its flagged tetrahedron. Before restoring the old outer identifications, its four parameter boundary corners split into pairs \(a_1,a_2\) and \(b_1,b_2\) from the two join factors. The four triangles on the internal \(uv\) edge correspond to these four corners; the opposite pairs in its four-cycle link are precisely \(a_1,a_2\) and \(b_1,b_2\). Identify the four ordered corners of the donor flag with \((a_1,a_2,b_1,b_2)\), use the port at \(a_1\) as entrance and the port at \(b_1\) as exit. These ports fix a directed pair of adjacent link positions. Use fixed parameter gluing conventions and attach the donors in order.

Take the final lune between the host spare and the last donor exit. For an empty word take it directly between the two chosen host faces. Of its two new tetrahedra, exactly one abuts the bank in the old flagged host tetrahedron at the spare face: select that one as the output tetrahedron. Order its corners so the first two map to \(v_0,v_1\) in that order across this exterior facet, and its last corner lies outside the facet. These instructions specify an ordinary ordered tetrahedron flag.

Given only this output flag, undo the lune on the parameter edge opposite the side between its first two corners. The exterior facet opposite its last corner has already specified the surviving original host bank. The gluing across that facet transports the first two corners to the two ordered endpoints on this bank. Its third corner and the omitted parameter corner complete the original host flag. This uses a parameter side even when several sides of the same host triangle represent the same physical edge.

After the reversal, the interface bonds of size two are exactly those of the path proved above. Its host end is specified by that known old bank. Traverse away from it, retaining the two interface banks at each step, and detach and recap boundary disks as in the leaf inverse above. The interfaces identify the ordered entry and exit on each recapped donor, including the last exit read at the other opened terminal face. With zero bonds this gives the original host and the empty word. For a nonempty word the two degree-six vertices in each prepared donor identify its eight-tetrahedron chart; the old vertex has degree \(4m_j+16>6\). The four-cycle around \(uv\) gives the four *parameter* corners even though their images at the old vertex coincide. Indeed the chart restricted to its eight tetrahedra is the abstract relative ball: the original flagged tetrahedron had no face paired to itself. Its entrance gives \(a_1\), its exit gives \(b_1\), and the respective opposite positions identify \(a_2,b_2\). Collapse the chart to its original tetrahedron with these four ordered corners. This recovers the exact donor flag in each word position. No choices of path orientation, donor permutation, word length, source sizes or parameter labels are needed.

In particular for \(n,m\ge2\),
\[
                        q_{n+m+9}\ge q_n q_m.
\]
The known size-four host gives \(q_4>0\). Empty-word insertion adds two, yielding all even sizes from four. The displayed inequality gives \(q_{17}>0\); empty words then give all odd sizes from seventeen. Consequently the extended growth limit \(\Lambda=\lim_{n\to\infty}q_n^{1/n}\) exists, possibly infinite. Explicitly \(b_j=q_{j-9}\) is supermultiplicative on its indices \(j\ge11\) and is positive for all sufficiently large \(j\). For any fixed \(j\) with \(b_j>0\), write every large index as a multiple of \(j\) plus a remainder in a fixed interval of \(j\) consecutive positive indices. It follows that \(\liminf b_i^{1/i}\ge b_j^{1/j}\), giving the limit and \(q_n\le\Lambda^{n+9}\) for every \(n\ge2\) in the finite case.

Define \(Q(z)=\sum_{n\ge2}q_nz^n\), with radius \(R=1/\Lambda\). The full word injection, including the empty word and allowing the host size to vary, gives the coefficientwise inequality
\[
        Q(z)\ \succeq\ z^2 Q(z)\sum_{k\ge0}\bigl(z^7Q(z)\bigr)^k.
\]
If \(R>0\), take \(0<z<R\). Convergence and \(Q(z)>0\) force \(z^7Q(z)<1\), and dividing by \(Q(z)\) gives \(z^7Q(z)\le1-z^2\). Monotone convergence yields
\[
                 \sum_{n\ge2}q_nR^n=Q(R)\le R^{-7}(1-R^2).
\]
This also gives \(q_n=o(\Lambda^n)\) whenever \(\Lambda\) is finite. It does not determine the value of \(R\).
