# Stopping a permutation fill with unspent banks

Suppose a partial [reference-path filling](shortening-reference-paths-on-a-compressed-permutation-link.md) of a bulk permutation has reached an $N$-tetrahedron table with $m$ fresh labels. Its two exterior registers extend to a triangulated $S^3$ of size

\[
                         O\bigl(N+m\log(m+1)\bigr).
\]

In particular, for a factorial-sized stock on $n$ letters, it suffices to reach $N=o(n\log n)$ with $m=o(n)$. The remaining lookup paths need no length bound. The result applies both to a reference chosen among the labels and to the separately guarded reference stock.

## The meridians on the actual boundary

Let $M$ be the compact core obtained by truncating the working vertex. Its boundary $K$ is connected of genus $m$. The reference-path construction gives $\pi_1(M)=F_m$, with one generator for each fresh label. Write $a_i,b_i$ for the two edges of label $i$ in $K$. They have common endpoints $h_i,d_i$. At both endpoints the retained darts occur in the same consecutive order $a_i,b_i$, with a protected interval free of the reference graph. The intervals for different labels have disjoint interiors.

Use the simple boundary loop $a_i b_i^{-1}$. Resolve its two corners in its protected intervals to give a curve $M_i$ missing the working vertices and the reference edges. More explicitly, follow a narrow strip about each bank, entering the protected corner sector prescribed at either end. These sectors lie on opposite sides of that bank, since the same ray is outgoing from $h_i$ and incoming at $d_i$. Cross the bank once in its interior. Connect the resulting strands by an arc inside each of the two protected sectors. This produces pairwise disjoint meridians $M_i$. Each crosses its own $a_i$ transversely once and misses all other labels. The triangulated chart for all of them has size $O(N)$. Charge a crossing in a corner sector to its triangle corner. The interiors of the sectors are disjoint, and each selected bank has two sides.

For every $j$, choose a reference path from $d_j$ to $h_j$, which exists by the processed-graph invariant. The closed walk that first takes $a_j$ and then this path has algebraic intersection $\pm1$ with $M_j$ and zero with every other $M_i$. Thus the disjoint meridians are homologically independent. Cutting $K$ along all of them leaves a connected surface: a disconnected cut gives a nonempty signed boundary relation by taking a component with an incident edge to another component in the dual graph. Since their number equals the genus, capping the cut surface gives one sphere.

Both banks project in $M$ to the same oriented material side $e_i$, so $M_i$ is null-homotopic. By Dehn's lemma it bounds a proper embedded disk. The disks may be chosen disjoint by innermost-circle surgery, since their boundaries are disjoint. The cut core $M_0$ is connected and has sphere boundary. Indeed its boundary is the connected compressed surface just calculated, and each cut component meets that boundary. Restoring the $m$ disk handles gives $\pi_1(M)=\pi_1(M_0)*F_m$. The first factor is a subgroup of a free group, hence free, and its abelianization is trivial by the ranks. Thus $M_0$ is simply connected. Filling its sphere boundary and applying the Poincaré and Schoenflies theorems shows that $M_0$ is a ball. In particular $M$ is a handlebody with the specified complete meridian system.

## The relative cap

Apply the [compatible multicurve cap](linear-pivot-cancellations-and-compatible-multicurve-caps.md) to the actual boundary chart with the $M_i$ marked. The compressed surface has one spherical component and the dual graph has cycle rank $m$. The bound there gives a sphere with a Heegaard surface identified with $K$, size $O(N+m\log(m+1))$, and copies of the $M_i$ bounding disks on one side. Those curves form a complete meridian system on that side. The prescribed surface identification extends to a homeomorphism from $M$ to this handlebody: extend across the disks and then across the resulting ball. We can therefore retain the other side and attach the original truncated table along its actual marked boundary. Matching the listed collar subdivisions costs $O(N)$. This avoids any assumption on the triangulated areas of disks inside $M$.

The two exterior reads are disjoint from the truncated corner and persist in the retained chart. Their original flags can be marked through a fixed local truncation and refinement, with at most exponentially many inverse records in the constructed size. For $m=0$ the same argument just fills a sphere boundary by a ball.
