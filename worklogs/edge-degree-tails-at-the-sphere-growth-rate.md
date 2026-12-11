# Charging long edge returns to sphere growth

Let \(q_n\) count one-vertex triangulations of \(S^3\) equipped with an ordered tetrahedron and having four-edge-connected dual. Write \(\Lambda=\limsup q_n^{1/n}\). This stock has unbounded rate exactly when the unrestricted sphere stock does, by [vertex-preserving promotion](promoting-duals-by-vertex-preserving-pachner-moves.md) and the [one-vertex reduction](../sphere-reduction.md). We give a quantitative alternative for this same stock. In particular, a finite rate forces an exponential tail for the *fraction of tetrahedron-edge occurrences* on long returns in populations attaining that rate. Every estimate below is a count of combinatorial isomorphism classes.

## Forcing one linearly long return

Let \(q_n(\delta)\) count the above flags on tables with at least one physical edge of degree at least \(\delta n\); the flag need not touch that edge. Put \(\Lambda(\delta)=\limsup q_n(\delta)^{1/n}\). For every \(0<\delta<1\), an infinite \(\Lambda\) implies an infinite \(\Lambda(\delta)\). If \(\Lambda\) is finite, then
\[
 (1-\delta)\log\Lambda
 \ \le\ \log\Lambda(\delta)
 \ \le\ \log\Lambda-
       \frac{\delta}{3}\log\!\left(1+\frac{3}{\Lambda^2}\right). \tag{1}
\]
Thus in the finite alternative the loss in log growth rate from forcing a linear-degree edge is of exactly linear order in \(\delta\) as \(\delta\downarrow0\).

For the constructive inequality, start with a flagged tetrahedron with four parameter corners. Use two opposite diagonals that avoid the edge of its first two corners. Replace the tetrahedron by an ordered chain of \(2j+1\) copies, glued in succession along the two faces on one diagonal and then the two faces on the opposite diagonal, in alternation. The outer disks make the original four-triangle boundary. Successive disk attachments give a ball relative to this boundary. Each of the four cross-edges is the same boundary edge in all copies. Each boundary diagonal remains incident to at least one copy, so identifications of old edges can only increase the gain on the chosen edge. Its degree increases by at least \(2j\), and the size increases by exactly \(2j\). The flag on the first copy names all four parameter corners even on a folded input. For a fixed \(j\), its two internal face maps determine the next copy, then the next, and the entire original flagged tetrahedron is recovered by replacing the chain by one tetrahedron. [Relative chain of tetrahedra](../poincare-600-cell-proper-returns.md)

The dual replacement is a vertex sum of four-regular graphs: deleting a vertex from the cycle of length \(2j+2\) with each edge doubled leaves precisely the inserted path. That cycle is four-edge-connected. A four-edge vertex sum preserves four-edge-connectivity. If a cut splits both residues, each gives at least two internal crossings, by assigning its missing vertex to the better side of the old cut. If only one residue splits, place its missing vertex on the side containing the entire other residue. If neither splits, the junction itself has four crossings. There are no self-loops on a four-edge-connected four-regular dual of size at least two. Thus the outputs still belong to the same stock. Taking \(j=\lceil\delta n/(2(1-\delta))\rceil\) gives \(q_{n+2j}(\delta)\ge q_n\) and proves the constructive assertion at the original tetrahedron scale.

For the other direction let \(h_T(e)\) be the number of distinct physical faces incident to \(e\). Then \(h_T(e)\ge d_e/3\). There is a direct version of the [edge-site insertion](closing-a-chain-of-sphere-blocks-by-one-lune.md#choosing-any-fixed-number-of-sites-on-one-physical-edge) with no donor cost. In a four-edge-connected host a lune at two distinct physical faces always preserves four-edge-connectivity. If a two-cut separated the two new tetrahedra, their two internal edges would exhaust the cut and the selected old faces would have formed a two-edge cut. If both lie on one side, a nontrivial induced old cut has at least four crossings; the two old face edges have been replaced by connected paths. The new pair on its own also has four outgoing edges. The move preserves the one vertex and the underlying sphere.

On one edge select distinct physical faces and one occurrence in each. Order them cyclically from the original flag. Perform a lune at the first two sites. Its two new tetrahedra lie on the two daughters of the carrier, each contains one daughter opposite the new degree-two edge, and each has one exterior facet at either selected face. The later original sites in the chosen circular interval are on one daughter; use the exterior face of its new tetrahedron at the second selected occurrence as the gate for a lune to the third. Continue along the same ordered interval. Splitting the carrier changes its cyclic order into the two cut intervals, with one new sector closing each. If an opened physical triangle has further occurrences of the carrier among its sides, these other occurrences acquire short intervals at their previous positions. They leave the order of unused physical faces intact. The construction uses \(t-1\) lunes.

Choose the gate on the bank glued to the original sector immediately following the newest site. The newest active tetrahedron now has one exterior facet glued across this gate and the other exterior facet glued to the preceding active tetrahedron. The carrier side opposite its central edge maps to the preceding carrier side there. Mark only the final degree-two edge, which of its two tetrahedra is active, and which exterior facet is the gate. Following the other facet before flattening gives the preceding mark, and the gate facet reads the most recent original occurrence. Repetition to the prescribed length recovers every selected parameter side even when the host triangle repeats an edge. The [terminal-flag inverse](reversing-ordered-lune-insertions-with-one-flag.md) gives for all \(t\ge2\)
\[
 \sum_{T:\,|T|=n}\sum_e {h_T(e)\choose t}
       \le 4(n+2t-1)q_{n+2t-2}. \tag{2}
\]
Take \(L>\Lambda\), \(L>1\), put \(x=1/(L^2)\), and use \(q_m\le K_L L^m\). Multiply (2) by \(x^t\) and sum up to \(2n\). The missing constant and linear terms are at most \((n+1+6nx)q_n\). This gives
\[
 \sum_{T:\,|T|=n}\sum_e (1+x)^{h_T(e)}
              \le O_L((n+1)^2)L^n .
\]
To keep all side occurrences in this estimate, write \(r_{fe}\in\{0,1,2,3\}\) for the multiplicity of \(e\) in face \(f\). When selecting \(f\), choose any one of its \(r_{fe}\) parameter sides. The same inverse reads this choice, so (2) holds with the binomial replaced by \([y^t]\prod_f(1+r_{fe}y)\). The proof of the summed inequality then applies to this whole product at \(x\). Concavity on \([0,3]\) gives \(\log(1+r_{fe}x)\ge(r_{fe}/3)\log(1+3x)\). Each member of the concentrated stock contributes at least \((1+3x)^{\delta n/3}\) to the strengthened sum. Taking roots and then \(L\downarrow\Lambda\) proves (1). The construction and (1) also imply \(\Lambda>1\) when finite. Indeed positivity along an infinite progression gives \(\Lambda\ge1\), and substituting 1 into (1) gives a contradiction.

## Simultaneous insertions across different physical edges

On a flagged host assign each of its \(2n\) physical triangles to exactly one of its three edge occurrences. One can do this so the number \(p_e\) assigned to each edge is either \(\lfloor d_e/3\rfloor\) or \(\lceil d_e/3\rceil\). Indeed, the bipartite flow sends one unit from each face to incident edge vertices with the stated integer lower and upper capacities. Sending one third along each of the three occurrences is feasible even with repeated edges. Integral flow gives the desired assignment. Select a canonical such flow and occurrences using the flag. Each edge thus owns *distinct* physical faces, and lists belonging to different edges are disjoint.

Choose any collection of edges; on every chosen edge select at least two of its assigned faces. Let \(b\) be the number of chosen edges and \(t\) the total number of selected faces. Apply the one-edge bulk insertion separately to the selected lists, using direct lunes. The result is a flagged one-vertex sphere with four-edge-connected dual of size
\[
                           N=n+2t-2b .
\]
The operations for one edge only unpair original faces on its own list. After the first move each opening pairs the next original site with a gate on a new lune tetrahedron. Other lists use different underlying old faces even when their edges belong to a common tetrahedron. At an unselected old edge each affected face incidence is replaced by an interval, preserving the cyclic order of all its other original incidences. A lune splits only its specified carrier. Thus the ordered selections on another carrier stay available. More directly, in the final face table each list attaches a separate triangulated piece to its own old face banks. Its internal face maps and all maps on these banks can be chosen from the source flag and the old cyclic order. This gives the same table in any installation order and keeps the original flag. Angular orientation choices inside a list are transported from its old carrier; they need no convention depending on the other lists.

Mark the set of \(b\) last degree-two edges, one per list. The output has \(N+1\) edges. Order these marks canonically from the output flag and keep one of the four terminal orientations at each mark. For fixed \(b,t\), the ordered list lengths, all at least two, have \(\binom{t-b-1}{b-1}\) possibilities. Undo one list while treating all others as part of the host, which is still four-edge-connected since this list can be installed last. The terminal-flag inverse recovers its choices. Other lists' marks survive in their own tetrahedra. The complete inverse restores the host, its flag and the chosen original occurrences. Consequently for \(b\ge1\) the number of choices over the entire source stock for given \(n,t,b\) is at most
\[
                 q_{n+2t-2b}\binom{n+2t-2b+1}{b}
                     4^b\binom{t-b-1}{b-1}. \tag{3}
\]
The zero-list case gives \(q_n\). There is no cost per site for tracing a list of known length.

## An exponential tail at full growth

Let \(W_H(T)=\sum_{e:\,d_e\ge H}d_e\), and let \(q_n(H,\delta)\) count the flagged blocks with \(W_H(T)\ge\delta n\). A uniformly sampled tetrahedron-edge occurrence has probability \(W_H(T)/(6n)\) of belonging to such an edge. For finite \(\Lambda\) there are constants \(c,C>0\), depending only on \(\Lambda\), such that for every sufficiently large fixed integer \(H\) and \(C H e^{-cH}\le\delta\le6\),
\[
             \limsup_n q_n(H,\delta)^{1/n}
             \ \le\ \Lambda e^{-c\delta}.                         \tag{4}
\]
This includes high-degree mass spread among many edges, even when the maximum degree is sublinear.

Here are details of the constants and the summation that avoids charging for unused sites. Take \(L>\max(1,\Lambda)\), \(a=1/L^2\), \(u=\log(1+a)\), and \(q_m\le K_LL^m\). First fix the exact total \(D=W_H(T)\ge\delta n\). There are at most \(D/H\) high-degree edges. Together they own at least \(D/3-D/H\) faces. At each such edge allow an empty selection or a selection of at least two faces. Its selection polynomial at \(a\), with \(p=p_e\), is \((1+a)^p-pa\ge (1+a)^p/2\). For \(p\ge2\) this follows from \((1+a)^p\ge1+pa+\binom p2a^2\ge2pa\) by the quadratic discriminant; for \(p=1\) use \(a\le1\). Thus every host in this stratum contributes total weight at least \(\exp(uD/3-(u+\log 2)D/H)\).

On the other hand sum (3) with weights \(a^t\), over \(0\le t\le2n\) and \(0\le b\le D/H\), retaining valid indices. The size increment costs \(a^t L^{2t-2b}=L^{-2b}\le1\). The two binomials and four terminal orientations cost at most \((10\mathrm e n/b)^{2b}\) for \(b\ge1\), using \(N+1\le 6n\) and \(t\le2n\). For \(H\ge6\), monotonicity of \(b\log(10\mathrm e n/b)\) up to \(D/H\le n\) bounds their logarithm by \((2D/H)\log(10\mathrm e nH/D)\). The number of summation indices is polynomial in \(n\). Combining, the stratum count is at most a polynomial in \(n\) times
\[
 K_L L^n\exp\!\left[-D\left\{\frac u3-
          \frac{u+\log 2+2\log(10\mathrm e H/\delta)}{H}\right\}\right].
\]
For \(L\) sufficiently close to \(\Lambda\), \(u\) is bounded below by a positive constant \(u_0\). Take for instance \(c=u_0/12\) and choose absolute \(C\) large enough that \(\delta\ge C H e^{-cH}\) makes the braces at least \(c\). Sum over the at most \(6n+1\) values of \(D\), take roots, and let \(L\downarrow\Lambda\). This proves (4).

In particular, one route to superexponential growth is a degree distribution with tails heavier than every exponential on families attaining the full block rate. Under a finite rate, (4) rules this out even when all fixed moments have finite values. Neither the promotion nor the moment inequalities determine which degree distributions the full sphere population actually attains.

## A lower tail bound at full growth

The same finite-rate hypothesis forces a positive fraction of occurrences on edges of degree at least H, for every fixed integer H≥2. Let \(q_n^{\mathrm{low}}(H,\delta)\) count the flags with \(W_H(T)\le\delta n\). Put
\[
 K=2\lceil H/2\rceil,\qquad
 \delta_H=\frac{1}{480\,\mathrm e\,\Lambda^K},\qquad
 \varepsilon_H=\frac{\delta_H}{15K}.
\]
Then
\[
     \limsup_{n\to\infty} q_n^{\mathrm{low}}(H,\delta_H)^{1/n}
          \le \Lambda\,2^{-\varepsilon_H}<\Lambda.                 \tag{5}
\]

In the dual of a flagged input choose an independent set of \(m=\lceil n/5\rceil\) chambers. A greedy choice in an order determined by the flag suffices, since each choice excludes at most itself and four neighbours. At any t of these chambers apply the relative tetrahedron-chain replacement from the first section with \(2j=K\). Order its four parameter corners from the host flag and retain this order on the first copy. The designated cross-edge in this copy lies in all K+1 new tetrahedra, so it has degree at least H even on a folded host. The replacements preserve a single vertex, sphere topology and four-edge connectivity. Transport the original flag to the corresponding first copy if its chamber was selected.

There are \(\binom mt\) choices on each input. All boxes have disjoint tetrahedron interiors, and the independence condition also keeps their boundary face pairings separate. Mark their unordered set of first-copy chambers with the four parameter corners ordered at each mark. Starting at a mark, the prescribed alternating pairs of faces read its successive copies and their boundary corner maps. Replacing the recovered box by one chamber recovers its original location and, if needed, the parent flag. This reads all marked boxes even if they meet at an edge or vertex. The recovered host determines its canonical candidate set, so the input and its chosen subset are determined.

Write Y for the output. If the input has \(W_H(T)\le\delta n\), then
\[
 W_H(Y)\le \delta n+6Ht+6(K+1)t\le\delta n+15Kt .
\]
Indeed, count separately the incidences in surviving old tetrahedra and in the (K+1)t new ones. An old edge that newly reaches degree H must be a boundary edge of a selected old tetrahedron. At most 6t such edges occur, each with fewer than H original incidences. The remaining high old edges contributed at most \(\delta n\) in total. The relative replacement preserves all outside physical edge identifications. This accounting also allows several selected cross-edges to coincide.

Each marked first-copy chamber is incident to a high edge. Consequently there are at most \(W_H(Y)\) candidates for its underlying tetrahedron. Counting the choices of t distinct marks and at most 24 corner orders for each gives
\[
 q_n^{\mathrm{low}}(H,\delta)\binom mt
   \le q_{n+Kt} 24^t
        \binom{\lfloor \delta n+15Kt\rfloor}{t}.
\]
Take \(\delta=\delta_H\) and \(t=\lfloor\varepsilon_H n\rfloor\). For large n this lies between 1 and m. The estimates \(\binom mt\ge(m/t)^t\) and \(\binom Mt\le(\mathrm e M/t)^t\) bound the factor multiplying \(q_{n+Kt}\) after division by \([120\,\mathrm e (\delta_H+15Kt/n)]^t\). It is at most \((240\,\mathrm e\,\delta_H)^t=(2\Lambda^K)^{-t}\). Since \((n+Kt)/n\to 1+K\varepsilon_H\), taking upper limits of nth roots proves (5).

Together, (4) and (5) give two exponential scales in H for full-rate populations. The [ordered-word construction](closing-a-chain-of-sphere-blocks-by-one-lune.md#ordered-block-words-and-the-critical-series) gives \(q_n^{1/n}\to\Lambda\) along all sizes. Hence for each sufficiently large fixed H the probability that \(W_H(T)/n\) falls below \(\delta_H\) or exceeds \(CH e^{-cH}\) decays exponentially in n. The constants in these probability bounds can depend on H. The upper estimate uses the [simultaneous folded-face insertion and inverse](verify_simultaneous_lune_order.py).
