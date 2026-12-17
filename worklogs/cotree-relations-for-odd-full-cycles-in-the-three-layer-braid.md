# Reducing an odd full cycle to its cotree generators

Use the [three-layer permutation action](three-layer-factorial-inverses-of-a-planar-braid-comparison.md), with \(R\) the full order on \(m\) indices. This note treats odd \(m\), planar comparison, and the case that \(\delta=\mu F\) is a full cycle, where \(F=KR^{-1}\). Permutations compose rightmost first. Write \(\tau=\delta^{(m+1)/2}\), so \(\tau^2=\delta\) and \(\pi=R^{-1}\tau R\). Indeed \(R\pi R^{-1}\) commutes with its square \(\delta\), whose centralizer is cyclic. The odd cycle has a unique square root on these indices.

Contract each cycle of \(F\) to a vertex and draw an edge for each two-site orbit of \(\mu\), ignoring fixed sites. The graph is connected since \(\delta\) is transitive. Its number of edges outside a spanning tree is
\[
                      e=|\mu|-c(F)+1=2g,
\]
where \(|\mu|\) is the number of transpositions. The sign of the full odd cycle gives even \(e\); equivalently \(g\) is the genus of the one-face permutation map. There is an exact group test on \(2g+1\) generators and \(2g+1\) relations for every candidate that passes the forest test below. The words retain the voltages of every one of the \(2g\) omitted edges.

## Two consequences of the planar comparison

The chords \(1_i\leftrightarrow0_{Ki}\) alone are noncrossing. Hence the bipartite incidence graph with one edge per site between its \(F\)- and \(K\)-cycles is a tree. For example, contract the complementary regions on the two sides of these chords; equivalently use connectedness from \(F^{-1}K=R\) and \(c(F)+c(K)=m+1\) from the noncrossing permutation. The region containing a site \(2_i\) has its other such sites in the orbit of \(K^{-1}R\) through \(i\): the boundary passes \(0_{Ri}\), then \(1_{K^{-1}Ri}\). After shifting all indices by \(R\), the inverse boundary order is \(F\). Consequently, for every \(j\),
\[
                 \tau Rj\quad\text{and}\quad \tau R\mu j
                   \quad\text{belong to the same }F\text{-cycle}.
\]
Indeed the chord of \(\rho=\pi\mu\pi^{-1}\) at \(\pi j\) stays in one region, and \(R\pi=\tau R\).

## Integrating the actual return words

Write \(q_j=g_{R^{-1}j}\) in the signed triangle equations of the three-layer construction. Set \(s_j=q_{\tau^{-1}j}q_{\delta^{-1}j}\). The equations say exactly
\[
              s_j=q_{Rj}^{-1}q_{R\mu j}.
\]
In particular \(s_{\mu j}=s_j^{-1}\) and \(s_j=1\) at a fixed site. First give each undirected \(\mu\)-edge an independent oriented letter \(s_j\) with these conventions. Choose a spanning tree in the graph of \(F\)-cycles. There is an invertible free change of generators
\[
                 s_j=w_j h_j w_{\mu j}^{-1}.
\]
Here \(w_j\) is constant on each \(F\)-cycle, with one root potential equal to one. Integrate the \(s\)-letters along the tree; then each remaining edge gives its own letter \(h_j=h_{\mu j}^{-1}\). At tree edges and fixed sites \(h_j=1\).

Put \(z_i=w_{\tau i}^{-1}q_i w_i\). Since \(\delta^{-1}j=F^{-1}\mu j\), the definitions of \(s\) now become
\[
                     z_i z_{\tau^{-1}i}=h_{\tau i}.
\]
Choose \(z_0\) as one generator and solve in order around \(\tau\). The last step gives one return relation. For each site put \(v_j=w_{Rj}^{-1}w_j=w_{Kj}^{-1}w_j\). The two endpoints \(\tau Rj,\tau R\mu j\) lie in the same \(F\)-cycle, so their potentials cancel in \(q_{Rj}^{-1}q_{R\mu j}\). The other equations become
\[
         v_j h_j v_{\mu j}^{-1}= z_{Rj}^{-1}z_{R\mu j}.
\]
On the incidence tree of \(K,F\), the potentials are equivalent to the \(v_j\) subject only to one product around every \(K\)-cycle, read in reverse cyclic order. Delete one arrow per cycle and integrate on the resulting tree of \(F\)-vertices to verify this free change.

## The forest test and the remaining relations

Quotient by the \(2g\) letters \(h\). All \(z_i\) then equal one involution because \(\tau\) is an odd cycle. The resulting quotient is exactly \(C_2*D(K,\mu)\), where \(D\) has one letter per \(\mu\)-orbit and one positive relation around each \(K\)-cycle. A finite native group therefore requires \(D=1\).

On one orbit of \(K,\mu\) draw one vertex per \(K\)-cycle, one edge per transposition, and one leg per \(\mu\)-fixed site. This graph is connected. If its numbers of edges, vertices and legs are \(E,V,f\), the binary rank of \(D\) on it is \(E-V+1+\max(0,f-1)\). A row dependence is constant on vertices joined by an edge and vanishes at any leg. Thus the rank vanishes precisely for a tree with at most one leg. Conversely in such a tree eliminate leaves; the last relation either kills the unique leg or is empty. This proves the exact forest test. Summing \(c(K)-c(\mu)=2g\) shows that exactly \(2g\) of these trees have no leg.

Keep the actual \(h\)'s. For each transposition \((j,k)\) substitute
\[
                v_k=z_{Rk}^{-1} z_{Rj}\,v_j h_j .
\]
Now the \(K\)-relations have the same occurrences of the surviving \(v\)-letters as in the forest test, with explicit \(h,z\) coefficients. Eliminate a leaf towards the root. Every tree with a leg eliminates all its \(v\)-letters and rows. A tree without a leg contributes one residual word after its final edge is eliminated. Together with the single \(\tau\)-return this gives the claimed square presentation on \(z_0\) and the \(2g\) independent cotree letters. In particular, proving those cotree letters trivial in this presentation proves that the original group is exactly \(C_2\), for which the degree-two kernel gives a sphere. Imposing their triviality as extra relations only computes the quotient.

## Where non-exponential counts can occur in this model

For a fixed conjugacy class of the pair \((F,\mu)\), there are at most exponentially many possible finite inputs. The planar chords of \(R\rho R^{-1}\) match sites within the known \(F\)-cycles in their cyclic orders, so there are at most \(C^m\) choices. This specifies \(R\mu R^{-1}\) by conjugating back by \(\tau\), and then \(\eta=K\mu K^{-1}\) by conjugating by \(F\).

On each tree of the forest test the two involutions \(\mu,\eta\) act together transitively. With one leg they form an alternating path, without a leg one alternating cycle. For a leaf dart \(v\) at a vertex with no leg, \(K(v)=v\). Its neighbour dart \(u=\mu v\) and \(v\) subdivide an alternating path through that edge: deleting \(u,v\) replaces an \(\eta,\mu,\eta\) path by one \(\eta\) edge. If its predecessor around the neighbour vertex was the fixed leg, the deletion just shortens the endpoint. The bases of the induction are the one leg and the single unplanted edge. Thus \((\mu,\eta)\) fixes the support of each \((K,\mu)\) tree. A rooted plane tree records its cyclic orders at exponential cost, and one dart image suffices to align its two transitive involutions on that support. The product of the alignment costs is at most exponential in the total support. Now \(K\) and \(F\) determine \(R\). When \(g=0\), \((F,\mu)\) itself is a plane tree with possibly many single legs, also of exponential inventory. Superexponential entropy within this full-cycle model would therefore have to survive among distinct positive-genus \((F,\mu)\) maps.

The [verifier](verify_cotree_relations_in_the_three_layer_braid.py) checks the reduced presentation against the original three first-return words for every planar candidate passing the forest test through seven indices of odd degree. In genus zero it confirms 1, 1, 16 and 120 rooted inputs with exact \(C_2\) at degrees 1, 3, 5 and 7. The five positive-genus candidates at degree 5 and the 77 at degree 7 all have binary rank three. The underlying three-layer action uses three sites per index before the fixed imprimitive transfer.
