# Counting registrations by their mixed-face permutation

Take the [connected planar chart form](registering-two-connected-planar-return-charts.md) on \(t\ge2\) vertices with \(d\) total darts. For each vertex, mark the corners at which the cyclic order of red darts is interrupted by a blue block, and similarly on blue. Let \(s\) be the total number of marked red corners, equal to the total number of blue ones. Each vertex has at least one because both connected charts span it. Fix the two rooted maps and their separate marks. On their two port sets take \(P,Q\) to be the next marked corner on each oriented red or blue face. Pure facial walks without a mark do not contribute.

Each red mark has a red segment ending at it and a red segment starting there; the two were consecutive on the red chart alone. Define \(h\) to send the end mark of a red run to the start mark of the blue run that follows it in the mixed boundary. Define \(g\) in the reverse colour direction in the same manner. To compute the product at each vertex, write its rotation as
\[
       R_1 B_1 R_2 B_2\cdots R_l B_l .
\]
Name red mark \(i\) between \(R_i,R_{i+1}\), blue mark \(i\) between \(B_{i-1},B_i\). Using the facial turn that advances along the vertex rotation, \(h\) maps red \(i\) to blue \(i\), and \(g\) maps blue \(i\) to red \(i-1\). Thus \(gh=\sigma_R\), the predecessor on the red marks at each vertex. Likewise \(hg=\sigma_B\), the predecessor on the blue marks. In particular \(h\sigma_Rh^{-1}=\sigma_B\). Given a bijection with this property the vertex matching and the whole interleaving are recovered by alternating the corresponding blocks.

On the starting red ports the mixed-face return map is
\[
             M=gQhP=\sigma_R h^{-1} Q h P.
\]
One full cycle of \(M\) supplies a relator: each of its blue runs contributes the letter at its initial vertex followed by the inverse at its terminal vertex. These are all the relators on the \(t-1\) independent vertex letters.

For a successful registration the graph of blue runs on the \(t\) vertices must be connected. Its edges join the vertex of \(j\) to that of \(Qj\) for each blue mark. All of the exponent vectors of the relators are sums of these edge differences, so full rank implies this connectivity. Hence \(\langle \sigma_B,Q\rangle\) is transitive on the \(s\) blue marks. Fixing \(M\) prescribes both conjugations
\[
h\sigma_Rh^{-1}=\sigma_B,\qquad
h(\sigma_R^{-1}MP^{-1})h^{-1}=Q .
\]
If there are solutions they form a coset of the common centralizer on the blue side, of order at most \(s\) by transitivity. Thus the passage from a successful \(h\) to \(M\) loses at most a linear factor even if the small cycles of \(P,Q\) occur with high multiplicity.

## Which pairs of permutations can be prescribed?

Exactly the connected bipartite plane maps may be used as the port data on each side of a successful input. The two maps must have equal white degree profiles. For necessity, mark the given corners in the vertex–face incidence graph of a donor chart and delete the unmarked incidence edges, discarding isolated face vertices. Its white vertices are the original vertices, its black vertices the faces with marks, and its edges the \(s\) marked corners. The predecessor rotation \(\sigma\) at white and the next-mark facial walk at black read the two vertex rotations in the same orientation: when the facial turn takes the successor in positive vertex order, the face is on the right. The blue incidence graph is connected by the preceding binary rank argument. Reading words in the opposite hub spanning tree, or exchanging the two colours, proves the same for red. In permutation terms one can impose transitivity and \(c(\sigma)+c(P)+c(\sigma P)=s+2\), and the analogous tests on the blue side. Here \(c\) counts all cycles. The equality follows by reading boundary walks of the bipartite rotation system.

For sufficiency, build the chart directly from the permutations on two copies \(i,\bar i\) of the ports. Its positive vertex rotation \(R\) and dart reversal \(\alpha\) are
\[
 R(i)=\bar i,\qquad R(\bar i)=\sigma^{-1}i,\qquad
                 \alpha(\bar i)=Pi,\qquad \alpha(Pi)=\bar i .
\]
Mark the corner immediately after each \(i\) in the positive vertex rotation. The marked predecessor at each vertex is \(\sigma\). The facial map on corner ends is \(\alpha R\); it sends \(i\) to \(Pi\) and \(\bar i\) to \(\overline{(\sigma P)^{-1}i}\). Thus the number of vertices minus edges plus faces is \(c(\sigma)-s+c(P)+c(\sigma P)=2\). The chart is connected since \(\sigma,P\) generate a transitive group; dart reversal is a fixed-point-free involution by construction. This gives a connected planar donor with exactly the requested marks using \(s\) edges. Any two transitive pairs satisfying the two cycle-count equalities can therefore be registered by any bijection \(h\) conjugating the white rotations, giving the stated last-word test at total chart size \(2s\) edges.

The sum of the \(c(M)\) relator exponent vectors is zero, since every blue port is used at both ends once. Full rank on \(t-1\) generators gives \(c(M)\ge t\), or \(|M|=s-c(M)\le s-t\). Since a permutation of length at most \(s-t\) is a product of at most that many transpositions, at most \(s^{2(s-t)+O(1)}\) successful registrations can occur at fixed marks. The choice of maps and marked corners costs exponentially in \(d\). When \(s=t\), all blue and red darts form just one block of each colour at each vertex. Then \(M=1\) is necessary and the relators are the separate equalities along the cycles of \(Q\). Thus the precise count at fixed marks is \(t\) when \(P,Q\) are both full cycles and zero otherwise. All \(t\) conjugators in that case give a genuine trivial group. For general \(s\), the test \(M=1\) also suffices when the blue-run graph is connected.

More generally, if the single-run mixed faces alone kill all vertex letters, the number of such registrations is still at most \(s2^s\) at fixed marks. Specify their starting red marks \(I\). On \(I\) the data prescribe the partial conjugacy \(QhP(i)=h\sigma_R^{-1}(i)\) as well as the full vertex cycles \(h\sigma_R=\sigma_B h\). The known red pairs \(P(i),\sigma_R^{-1}(i)\) correspond exactly to the edges of the single-run equalities on the registered vertices. When they connect all vertices, alternating them with the \(\sigma_R\) steps connects every red mark. Choose one root image and propagate the two prescribed steps in either direction to recover all \(h\). Therefore a superexponential inventory must use collective relations from faces with multiple runs; leaving many unlabeled singleton equalities available does not itself provide such an inventory.

The [port checker](verify_mixed_face_port_maps.py) constructs both donor rotations, joins them at the marked corners, and compares the two-step mixed return with the conjugate of \(M\) on *ending* red ports. It checked 1,257 connected cases, including positive-genus donor pairs for which the permutation identities also hold.
