# Three-sheet square packets and the information in their two red rotations

In the [square action](two-planar-schreier-pairs-with-one-square-relation.md) take disjoint triples of sheets \((u_i,v_i,w_i)\), \(1\le i\le k\), with \(R=(u_i\ v_i)_i, S=(v_i\ w_i)_i\). Set \(P=XR\), \(C=(RS)^2=(u_i\ w_i\ v_i)_i\), \(B=PC\). Assume the four charts of the [two cyclic splittings](two-cyclic-splittings-of-the-square-return-group.md) are connected and planar with equal splitting rank. Their orbit conditions in these coordinates are connectivity of \((P,R),(P,T),(B,S),(B,T)\), with \(T=RSR=SRS=(u_i\ w_i)_i\). Write \(p=c(P)=c(B)\). The splitting rank is \(p-1\).

Keep red darts \(D=\{u_i,v_i\}_i\) with reversal \(\tau=(u_i\ v_i)_i\). Let \(\alpha\) be the first return of \(P\) there. Take the first return of \(B\) on \(\{v_i,w_i\}_i\) and carry it back to \(D\) by \(\phi(u_i)=v_i,\ \phi(v_i)=w_i\), giving \(\beta\). Each defines a connected plane map with edge reversal \(\tau\). For the first take the planar rotation pair \((P,R)\), which has the same Euler sum as \((X,R)\), and remove the \(R\)-fixed spikes. The second follows in the same way from \((B,S)\).

Define \(\Gamma=\tau\beta\alpha^{-1}\). Then
\[
 \operatorname{rank}_{\mathbb Q} H_1(\text{filled stabilizer})\ \ge\ h=\frac{c(\Gamma)-k}{2}\ \ge 0.
\]
For finite abelianization, \(h=0\). In that case the registered red rotations recover the action with at most \(4^k\) choices on the named darts. Their four-colour table \((1,\tau,\beta,\tau\alpha)\) is contracted with all four planar residues and has the same group.

Without the connected-chart restriction, every sphere with \(N\) tetrahedra has a recoverable chart on \(18N\) sites with the prescribed \(R,S\). The final section gives the group identification and the exact rooted counting formula.

## The information erased by first return

The raw rotations have common source arrows
\[
 P u_i=Bv_i,\qquad Pv_i=Bw_i,\qquad Pw_i=Bu_i .
\]
View the first two sources as leaves on \(D\), and the third as the outgoing arrow of internal node \(i\). A target \(u_i\) or \(w_i\) enters the left or right input of this node. A target \(v_j\) reaches a terminal root. Every component is a rooted ordered binary tree, or has a directed cycle with ordered trees attached. A monochromatic directed cycle would be an entire \(P\)-cycle of \(w\)'s or an entire \(B\)-cycle of \(u\)'s, contradicting connectedness of the corresponding red chart.

Name the split between the two inputs of node \(i\) by \(u_i\), and terminal \(j\) by \(v_j\). From a leaf \(x\) the first return in the \(P\) chart stops on its first left entry, or at a terminal, giving \(\alpha x\). The \(B\) chart stops on its first right entry or at a terminal, giving \(\tau\beta x\). Thus \(\Gamma\) goes from the first label to the second around each leaf. On a rooted tree these labels are the two consecutive split positions surrounding the leaf in its inorder, with both ends identified at the terminal. With left entry stopping in the primal traversal, the arrow goes from right boundary to left boundary. This gives one cycle containing its sole terminal. On a directed cycle with one remaining input leaf at each node, each leaf joins one split to the next on its own side: tracing successive equal-role entries passes precisely the intervening splits on the other side. Both sides feature splits since the cycle is mixed. Inserting an ordered binary tree in place of a leaf inserts its inorder list of splits in this same side. Thus each component without a terminal gives two cycles. With \(k\) terminals and \(h\) components of the second kind, \(c(\Gamma)=k+2h\).

If \(h=0\), each cycle tells us its list of internal node names from its unique terminal. An ordered binary tree with a fixed inorder is specified by its shape. The leaves occupy the gaps, and the leaf with first endpoint \(s\) is \(\alpha^{-1}s\). Tree shapes on \(n\) internal nodes have \(\mathrm{Cat}_n\le4^n\) choices. This recovers all raw arrows and hence \(P\).

## Rank lost by a closed component

The [common-forest matrix](common-rooted-forests-in-the-unrestricted-square-action.md) takes contributions only at sites \(v_i\), where both incidence vectors can be nonzero. On the red edges these are the incidence vectors of \(\alpha,\beta\), using the same end convention up to a global sign. Initially use \(\tau\alpha\) for the second rotation. Its vertex gradient space is orthogonal to the vertex gradients of \(\alpha\). Indeed its cycles are the faces, and at each face the signed sum of primal differences telescopes. In dart notation sum \(z_{[\tau x]_\alpha}-z_{[x]_\alpha}\) around a \(\tau\alpha\)-cycle, using \([\alpha x]_\alpha=[x]_\alpha\).

Transform \(\tau\alpha\) into \(\beta\) by left multiplying by \(|\tau\Gamma\tau|=k-2h\) transpositions, using minimum transposition length. Merging two rotation cycles restricts their vertex potentials to a subspace of the old one. Splitting a cycle adds at most one dimension to the edge-gradient space. The initial rotation has \(k+2-p\) cycles by primal planarity and the final one has \(p\). The number of splits is \(p-1-h\). Hence the rank of the pairing of the primal gradients with the final gradient space is at most \(p-1-h\). The native matrix has \(p-1\) columns, proving the bound.

## The four-colour table and its converse

For \(h=0\), on each tree the blue edges \((u_i,w_i)\) project in the \(P\)-chart from the split \(u_i\) to its first upper left-entry ancestor or its terminal. These links form a tree spanning the labels of the \(\Gamma\)-cycle, since the path always moves strictly toward the terminal. Thus the orbits of \((P,T)\) restrict to those of \((\alpha,\Gamma)\). In the \(B\)-chart the same argument with right entries, converting returned targets to the common labels by \(\tau\phi^{-1}\), gives the orbits of \((\tau\beta\tau,\Gamma)\). The red charts give the connected planar 012 and 013 residues of \((1,\tau,\beta,\tau\alpha)\). For 123 gauge the permutations to \(\tau\beta,\alpha\), generating \(\langle\Gamma,\alpha\rangle\). For 023 use \(\beta,\tau\alpha\); conjugating by \(\tau\) gives \(\tau\beta\tau,\alpha\tau\), with \((\tau\beta\tau)(\alpha\tau)^{-1}=\Gamma\). Thus these residues are connected. Each has Euler sum \(p+(k+2-p)+k=2k+2\) on \(2k\) darts, proving planarity.

In the square presentation write \(z_{[d]}\) for the \(\alpha\)-cycle potentials with one set to one. On triple \(i\) the factor in a \(B\)-return is the identity at \(u_i\), the difference \(z_{[v_i]}^{-1}z_{[u_i]}\) at \(v_i\), and its inverse at \(w_i\). The resulting product in \(\beta\)-rotation order is the [native 02 word](nonabelian-common-gradients-in-paired-plane-graphs.md) on the 13 generators. On both sides one redundant relator may be omitted.

In this connected sector every common rooted forest is an ordinary spanning tree on the red edges in both maps. A forest cannot contain \(u_i,w_i\) since one of their incidence arcs is a loop. For a unique common tree the [exponential count for native four-colour tables](acyclic-common-tree-sphere-charts-are-two-lc.md) applies. Naming the two ends of each unoriented red edge costs at most \(2^k\). Multiplying by the tree-shape inventory bounds this subclass of the original actions by \(\exp(O(k))\).

Conversely take a contracted manifold table \((1,\tau,\beta,\tau\alpha)\) with \(\tau\) a perfect matching. Suppose a subset meets each \(\tau\)-edge and each \(\Gamma\)-cycle exactly once. Declare the chosen darts terminal labels and their partners split labels. Any binary trees with the indicated cyclic inorders give a three-sheet action with the two prescribed red rotations. The native Euler equalities give \(c(\alpha)=c(\beta)\): subtract the 023 and 123 sums, and use the two planar red identities \(c(\tau\alpha)=k+2-c(\alpha)\) and \(c(\tau\beta)=k+2-c(\beta)\). The rooted decoding preserves those red cycle counts for \(P,B\). The blue orbit argument gives connectivity. Since \(CT=R\) and \(CS=T\), one has \(BT=PR\) and \(BS=PT\). The two connected blue rotation pairs therefore have the Euler sums of their opposite planar red pairs. This proves the converse including the native group. In particular dart selection always exists when \(\Gamma\) also consists of transpositions: take one part of the alternating even cycles of the two matchings, including pairs of parallel matching edges.

The [checker](verify_three_sheet_square_red_rotations.py) compares the integer rank with the hidden-cycle count, and checks the two red rotations and the compressed face table after reconstruction.

## An eighteen-site-per-tetrahedron inverse for all spherical residues

The rooted inverse and group identification work for a connected native manifold table whose three-colour residues have multiple components. Use the same subset meeting every red edge and every \(\Gamma\)-cycle once, with a rooted tree per cycle. The red rotation charts have the original 012 and 013 orbit counts and are planar after restoring spikes. The blue orbit calculation identifies the other two component counts. For the blue \((P,T)\) chart, the Euler sum after subtracting its \(3k\) sites is
\[
 c(P)+c(T)+c(PT)-3k=c(\alpha)+c(\tau\beta)-k .
\]
Here \(PT=BS\) and removing the \(S\)-fixed spikes gives \(c(BS)=c(\tau\beta)\). This is the native 123 sum after subtracting \(2k\), since \(c(\Gamma)=k\). Similarly the \((B,T)\) sum is the native 023 sum. Both totals are twice their respective component counts, so every component is planar. Joint transitivity follows since the equivalence generated by the red and blue orbits on \(D\) contains \(\tau,\alpha,\Gamma\), hence every permutation of the connected native table. Every added sheet is linked to a retained one.

For exact groups, contract colour 0 in the original bipartite chamber graph. This gives the Schreier group of three free letters \(\tau,\alpha,W=\tau\beta\), with the six two-colour returns filled. The \(\tau^2\) returns impose \(\tau^2=1\) throughout because the dart matching is free. Split the resulting mother as
\[
       \langle\tau,\alpha\rangle *_{\langle\alpha\rangle}
       \langle\alpha,W\rangle .
\]
Fill the three returns of each shore: on the first \(\tau,\alpha,\tau\alpha\); on the second \(\alpha,W,W^{-1}\alpha\). These are the five native return classes other than \(\beta\), up to conjugation and inversion. In particular \(W^{-1}\alpha=\beta^{-1}\tau\alpha\). The first planar vertex charts are the 013 residues, and the second the 123 residues. After killing the \(\alpha\)-returns, the vertex groups are trivial and their incidence graph has one edge per \(\alpha\)-cycle. Its two vertex sets are \(\langle\tau,\alpha\rangle\)- and \(\langle\Gamma,\alpha\rangle\)-orbits. The rooted decoder identifies this graph with the \(P\)-splitting of the triads, preserving every edge. The remaining return of \(\beta=\tau W\) switches chart twice per step. At the step ending at \(z\) it traverses the seam at \(\tau z\) then at \(z\), with word \(e_{[\tau z]}^{-1}e_{[z]}\). These are the three-sheet return factors above, reading the same \(\beta\)-cycle with the same incidence tree. This proves the group equality without contractedness or equality of the raw red vertex counts.

Every closed orientable triangulation with \(N\) tetrahedra therefore has a recoverable chart of this three-sheet type on \(18N\) sites, with its own fundamental group as the filled stabilizer. Use its \(24N\) rank flags with colour order \((0,2,1,3)\). The two opposite pairs are nonconsecutive rank changes and have four flags on every orbit, so \(\tau\) and the 23 dart permutation (conjugate to \(\Gamma^{-1}\)) are perfect matchings. There are \(2k=12N\) darts, giving \(3k=18N\) sites. The inverse uses one-split trees. The input's actual face pairings are recoverable, including self-identifications, by reading its recovered rank colours. [Rank-flag action and inverse](pure-triple-origamis-encode-sphere-triangulations.md) and [fixed opposite pairs](klein-four-free-product-sphere-reduction.md).

In a triad the middle site is uniquely moved by both \(R,S\), and its two neighbours are distinguished by which involution moves them. Hence the joint centralizer of \(R,S\) is exactly the diagonal \(S_k\) permuting whole triples. A class of \(P\) recovers its native table from its two first returns, so choosing one lift per input gives an injection on unmarked input triangulations. There is no forward counting loss. Let \(p_k\) be the probability that a uniform \(P\in S_{3k}\) gives a transitive passing chart, and let \(A_k\) count its unrooted classes modulo this diagonal \(S_k\). Orbit-stabilizer gives the exact number of rooted classes
\[
            A_k^{\rm root}=3k\frac{(3k)!}{k!}p_k.
\]
Indeed the centralizer of a transitive permutation tuple acts freely on sheets. Each unrooted class has between one and \(3k\) rooted lifts. In fact marking a sheet of the first role suffices, giving exactly \(k(3k)!p_k/k!\) classes with such a mark, and every unrooted class then has between one and \(k\) lifts. In particular
\[
 S_N\le A_{6N},\qquad \frac{(3k)!}{k!}p_k\le A_k\le k\frac{(3k)!}{k!}p_k .
\]

In the other direction the [four-tetrahedron transfer](four-tetrahedra-per-square-schreier-site.md) gives \(A_k\le96S_{12k}\), with an absolute reading bound even for disconnected charts. Thus unbounded logarithmic count per tetrahedron is equivalent to unbounded logarithmic count per triple in this single-permutation experiment. The rank obstruction above applies when all four charts are connected; the universal inverse uses the unrestricted experiment.

## Exact free products for arbitrary packet rotations

More generally require simultaneous transitivity and all four componentwise planar tests, allowing arbitrary splitting ranks. Reduce the two red rotations as above, deleting any whole \(P\)-cycle on \(w\)-sites and any whole \(B\)-cycle on \(u\)-sites. They are isolated in their respective red charts. Denote the two numbers of deleted cycles by \(n_P,n_B\). In the binary incidence description they are precisely the monochromatic closed components of the two types: the cycle itself has all outputs targeting the specified role. Let \(h\) count only the mixed directed cycles. Let \(c_0\) be the number of joint orbits of \(\tau,\alpha,\beta\) on the red darts. The native four-colour table splits into \(c_0\) closed manifold tables. Write their filled groups as \(K_1,\ldots,K_{c_0}\). The original filled stabilizer is
\[
                  K_1*\cdots*K_{c_0}*F_{h-c_0+1}.
\]
Thus for a sphere the mixed pairings join the native components in a tree and the individual native groups are trivial.

Indeed a monochromatic cycle has one nonempty side in the split-label contour description; attached ordered subtrees insert labels in that same contour. Thus \(c(\Gamma)=k+2h+n_P+n_B\). Each mixed cycle has two contours. Its blue \(P\)-links connect their union: start at any split label and follow its hidden outgoing arrow to the first left-entry ancestor. On the cycle this passes to the next cycle node receiving a left entry, so the nonempty subsequence of all such nodes is one directed cycle. All other labels lead to it. On a monochromatic component with no left-entry node the same procedure leads to its invisible \(P\)-vertex instead; adding that vertex still produces a connected part for the single nonempty contour. If there are left-entry nodes but no right-entry nodes there is also only one contour. The analogous argument applies to blue \(B\) links. On rooted trees the earlier orbit proof is unchanged.

Consequently the original blue \(P\)-orbit partition on visible darts is obtained from the native 123 components by joining the two contours of each mixed cycle. Write \(b_0,b\) for the original native 123 count and the resulting blue orbit count. Every blue orbit meets visible darts, so \(b_0\le b+h\). The native 123 Euler sum minus its dart count is
\[
 c(\alpha)+c(\tau\beta)+c(\Gamma)-2k=2b+2h .
\]
To see this, replace \(c(\alpha)=c(P)-n_P\), \(c(\tau\beta)=c(BS)-n_B=c(PT)-n_B\) and use blue planarity. Every permutation pair on \(b_0\) orbits has Euler sum minus dart count at most \(2b_0\). Equality throughout follows. All 123 components are planar, and the \(h\) joins form a forest on those vertices. The same proof on the other side gives planar 023 components and a forest there. The two red pairs were already planar, including after omission of isolated components. This proves the assertion about the native tables.

Take the native seam graph for all \(c_0\) components together, along with all its \(\beta\)-cycle attaching words. On passing to the triad seam graph identify exactly the \(h\) pairs of blue vertices just found. Every invisible \(P\)-cycle adds one pendant edge at a new isolated red vertex; it occurs in none of the words, since neither \(u_i\) nor \(v_i\) belongs to its cycle. Every invisible \(B\)-cycle gives an identically empty word at \(u\)-sites. After these deletions the surviving rows are literally the old cyclic paths in the quotient graph, since the \(B\)-returns still reduce to their same two red factors. One may implement the vertex identifications by adding \(h\) auxiliary edges and contracting them: the forest assertion makes this a forest contraction even before any relator is imposed. At the level of groups, adding the edges to the disjoint components connects their \(c_0\) groups by a free product and contributes one free generator per edge outside a connecting tree. The quotient is connected by the original transitivity. This gives the formula.

Once a pair of mixed contours is assigned, the local hidden data on its incident labels have an exponential code. Mark the splits that are on the directed cycle. Their cyclic subsequences on its two sides are specified by the two contour orders, with their relative interleaving and phases costing at most an exponential in their combined length. At each remaining input on that directed cycle attach an ordered tree, distributing the contour's remaining splits in their own cyclic order. The same description on one contour handles a monochromatic cycle. Leaf names are prescribed by \(\alpha\). Thus the only unbounded registration operation across these components is the choice of which mixed contours to pair. The free-product condition restricts these pairs to a tree when the final group is trivial.

In the uniform permutation experiment above, Stirling's formula gives \(\big((3k)!/k!\big)^{1/k}\sim(27/e^2)k^2\). Therefore
\[
   \limsup_{N\to\infty}\frac{\log S_N}{N}=\infty
   \quad\Longleftrightarrow\quad
   \limsup_{k\to\infty} k^2 p_k^{1/k}=\infty .
\]
Any divergent multiplier at this scale suffices.
