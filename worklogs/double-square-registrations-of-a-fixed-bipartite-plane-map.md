# Two square rows per dart and positive words on vertex labels

Let \(\alpha,\beta,\sigma\) permute \(m\) indices. Use columns \(A_i,B_i\) and two frozen rows per index, in the order \((p_0,p_1,p_2,p_3)\),
\[
  (B_i,A_{\alpha i},B_{\beta i},A_i),\qquad
  (A_{\alpha i},B_{\sigma i},A_i,B_{\beta\sigma i}).
\]
These are four bijections, with no cancellation provided \(\alpha,\beta\) have no fixed points; the formulas below also permit fixed points and then allow direct cancellation. There are \(8m\) tetrahedra in the native table. Use the [multi-rim sphere criterion](independent-planar-caps-for-signed-square-systems.md), imposing transitivity on the table. Transitivity of \(\langle\alpha,\beta,\sigma\rangle\) is sufficient: the layer-identified index actions include the blue moves \(\alpha\) on A and \(\beta\) on B and swap layers via red moves. More explicitly, using the red map's A-to-B move \(A_j\mapsto B_{\sigma\alpha^{-1}j}\), the A indices can also move by \(\alpha\sigma\alpha^{-1}\) and \(\alpha\sigma^{-1}\beta\sigma\alpha^{-1}\). Together with \(\alpha\) these generate \(\alpha,\beta,\sigma\) on A indices. The two copies called A and B here are column types, distinct from the final native layers.

Put \(Z_i=A_i^{-1}A_{\alpha i}\). The first row sets it equal to \(B_{\beta i}^{-1}B_i\), the second to \(B_{\beta\sigma i}^{-1}B_{\sigma i}\). In the all-column presentation, Tietze elimination gives exactly
\[
 F_{c(\alpha)+c(\beta)} * G,\qquad
 G=\langle z_C\ (C\text{ a }\sigma\text{-cycle})\mid
             \text{forward }\alpha\text{-cycle words, reverse }\beta\text{-cycle words}\rangle.
\]
Each word writes \(z_{[i]}\) for its consecutive indices. Indeed the A differences telescope forwards, while the **inverses** of the B differences telescope forwards. Keep one independent A or B base generator per corresponding cycle.

The blue map rotations are inverse on both A and B indices, with cycles of \(\alpha\) on A and \(\beta\) on B. Thus its \(c(\alpha)+c(\beta)\) components are planar. The red rotations on the columns are
\[
 a(B_i)=A_{\alpha i},\quad a(A_i)=B_{\sigma\alpha^{-1}i},
 \qquad b(A_i)=B_{\beta i},\quad b(B_i)=A_{\sigma^{-1}\beta^{-1}i}.
\]
For a red map with \(v\) components its planarity condition is exactly
\[
   2c(\sigma)+c(\beta\alpha)+c(\sigma^{-1}\beta^{-1}\sigma\alpha^{-1})=2m+2v .
\]
When it is planar, a connected table is a sphere precisely when \(G\) is free of rank \(v-1\). Indeed the raw group also splits as the actual quotient free-product a free factor of rank \(v+c(\alpha)+c(\beta)-1\). Necessity and sufficiency follow by free subgroups and abelianization when either free-rank test holds, without requiring any cancellation theorem for nonfree free products.

## A factorial stock passing both planar checks

Set \(\beta=\alpha^{-1}\). Now the reverse \(\beta\)-words duplicate the forward \(\alpha\)-words, leaving only **one positive cyclic word per \(\alpha\)-cycle**. Put \(\tau=\alpha\sigma\alpha^{-1}\). The red components are exactly the orbits of \(\sigma,\tau\) on the indices, doubled: for instance the A-restrictions of \(a^2,b^2,ba\) are \(\tau,\sigma^{-1},\sigma^{-1}\tau\). Its Euler formula becomes
\[
               c(\sigma)+c(\tau)+c(\sigma^{-1}\tau)=m+2v .
\]
Thus choose **any connected bipartite plane map** with the same multiset of degrees on its two shores, with rotations \(\sigma,\tau^{-1}\). Use its fixed named darts for the indices. Every conjugator \(\alpha\) sending \(\sigma\) to \(\tau\) passes both planar checks. Here \(v=1\), so the remaining criterion is that the positive cyclic words of \(\alpha\), read in black-vertex names, present the trivial group.

If both shores are cubic with \(n\) vertices each, there are exactly \(3^n n!\) named registries on this fixed map. Double-square source equivalences preserving the finite A/B column and row labels amount to simultaneous conjugacy of \(\alpha,\sigma\): the first row's \(A_i,B_i\) positions identify the two index sets. An automorphism of the fixed red map is determined by one dart, so its order is at most \(3n\). Forgetting the labels and the native polygon parities costs at most \(\exp(O(n))\). The logarithm of the stock before the positive-word test is at least \(n\log n-O(n)\), after sheet conjugacy. This count includes arbitrary nonadjacent pairings of the two vertex sets.

Every perfect matching of a *simple* cubic parent gives a positive registry: pair its incident vertices and choose the unique cyclic shift that fixes their common dart. Each black name then has a singleton relator. The positive stock also includes vertex pairings with no imposed adjacency. For example, use three colour matchings from black index \(i\) to white \(s_j(i)\), with \(s_0=1\), \(s_1=r\) a full cycle, and \(s_2\) any oriented noncrossing order in \(r\). Give each black vertex cyclic colour order \(012\), each white the reverse. The plane map Euler count is \(c(r)+c(s_2)+c(r^{-1}s_2)=n+2\), and transitivity follows from \(r\). For each vertex registry \(\pi\) use the cyclic identification preserving the edge colours at the paired vertices. Its three positive word families read the cycles of \(\pi,r^{-1}\pi,s_2^{-1}\pi\) on the black vertex names. All \(\mathrm{Cat}_n\) choices of \(\pi\) noncrossing in \(r\) give spheres on this one fixed parent. Indeed the incidence graph of the first two word families is connected, since their permutations generate a group containing the full-cycle conjugate of \(r\). Each index is one edge. The cycle-count equality gives exactly one more node than edge, so it is a tree. A leaf supplies a unit relator after its descendants have been eliminated. This kills the entire group without the third family. This count is an exponential number inside the factorial stock, and does not control the remaining registries.

The [checker](verify_double_square_registrations.py) compares the two-sheet formulas and positive-word quotient with native recognition and verifies the fixed-parent noncrossing family.
