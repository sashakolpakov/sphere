# A degree-one edge after restoring a common rail

Let $ma$ be a true edge in a closed triangulated PL three-manifold. Take distinct angular flags with opposite material vertices $X,Y$ in its circular link. Assume $m,a,X,Y$ are pairwise distinct. The construction records the pair with a genuine edge of degree one. The original $ma$ is again a single true edge and has its original cyclic sequence of sectors. The added number of tetrahedra is exactly the degree of the intermediate rail chosen for subdivision. The operation applies even when a different edge already connects $X$ and $Y$.

## Construction and cost

Make a $0$–$2$ move on the two flagged triangles $maX,maY$ about their common true $ma$. This adds two tetrahedra around a fresh edge $XY$ and divides $ma$ into two true edges with the same end materials. Keep the daughter carrying a chosen guard flag. Write $d$ for the degree of the other daughter, including its new $maXY$ tetrahedron. If its original interval had $k$ tetrahedral sectors, then $d=k+1$.

Subdivide that daughter at a new material vertex $r$, adding $d$ tetrahedra. The new $XY$ now has three incident tetrahedra with words $maXY$, $mrXY$ and $raXY$. The first uses the kept daughter. Perform a $2$–$3$ move on the shared face $mXY$ of the first two tetrahedra. Its opposite corners are $a,r$. The resulting true $ar$ is fresh; the half of the subdivided rail with these same end materials is exterior to it.

The new $ar$ has three incident tetrahedra and its equatorial circle is $m,X,Y$. Its star is the three-tetrahedron ball $ar*(mXY)$, where $(mXY)$ denotes the three-edge circle. Flatten this ball onto the disk obtained by identifying its $a$ and $r$ hemispheres with matching equatorial labels. A collar of that disk recovers the ball, so the replacement preserves the ambient PL manifold. This step requires an embedded ball with its two hemispheres distinct up to their shared equator. It holds in the displayed local chart with five distinct materials and the fresh Pachner edge. For generalized tables we require that the initial stellar subdivision is a genuine edge subdivision and that the indicated local moves and equatorial flags have these incidences.

The equatorial vertex $m$ ensures that $mr$ merges with the kept $ma$. In the link of $m$ the construction replaces the original vertex by two interval fans, flips their shared $XY$ diagonal, and collapses the transverse edge joining the two fan vertices. Their intervals return in their original order. The exterior $raXY$ tetrahedron survives. Its $rXY$ and $aXY$ faces weld to one another, leaving a degree-one $XY$ in a tetrahedron with material word $aaXY$. The original $ra$ half becomes a loop at $a$. The tetrahedron count changes by $2+d+1-3=d$.

The loop has a visible cost outside the restored rail. For an interior angular letter $z$ of the subdivided interval, the old $az$ as seen from the exterior can differ from the $az$ seen through the restored $maz$ triangle. A second receiver that demands the same true $az$ must account for that distinction. The equality of the two end materials alone does not establish the required incidence.

The [native replay](verify_degree_one_chronological_edges.py) charges the actual intermediate degree, tracks true-edge indices through both Pachner moves, tests the three-tetrahedron flattening, and recognizes the resulting spheres. On the join of a triangle with a $13$-cycle, it records six mutually interleaved pairs at a total cost of $42$ tetrahedra, taking the sphere from $39$ to $81$. All six records remain genuine degree-one edges simultaneously.

## Reading a chronological path

Suppose each donor contributes two distinct private material tips $p_i,t_i$ and the numerical register recovers the ordered pairs $(p_i,t_i)$ in numerical slot order. Mark a seed tip $p_0$. At write $j$ record an edge from the preceding packet's $p$ tip to the current packet's $t$ tip. If these edges survive, following the marked records from $p_0$ recovers the complete sequence of packets. The two tips have different roles, so the readout determines the direction of each step.

For counting unmarked triangulations it suffices to exhibit this inverse with finitely many colours on the vertices, edges and tetrahedra, and a bounded number of rooted flags. With $N$ tetrahedra the number of resulting decorations is at most $C^N N^{O(1)}$. For instance the two tip roles and the printed edges can be marked separately; consecutiveness on a rooted true numerical register then pairs the two tips of each packet. This argument requires distinct tips, the stated numerical register and survival of all archived edges. It by itself supplies no size bound on repeated writes. If the construction uses it for factorially many numerical schedules, the sum of the intervening $d$'s and receiver repairs must still be $o(n\log n)$ to yield a superexponential lower bound.

## Sharing a subdivision across a noncrossing batch

Suppose the $ma$ rail has degree $d$, and choose $h$ chords between distinct angular flags, with all $2h$ endpoints different. Suppose their chords in the angular polygon are pairwise noncrossing. Assume the pure local charts used above and distinguishable material tips at the ends of each chord. Perform all $h$ initial $0$–$2$ moves first. Every unused chord still has both endpoints in a single daughter. The $h+1$ daughter rails are indexed by the polygon regions, and their adjacency across the printed chords is a tree.

Keep one root region, and subdivide every other daughter once at its own midpoint $r_C$. Write $r_{\mathrm{root}}=a$. For each child $C$ with parent $P$, process their common chord $XY$ after $P$ has been processed. At its $mXY$ face the opposite corners are now $a$ and $r_C$. Flip there and flatten the fresh three-tetrahedron ball as above, merging $r_C$ with $a$. Chords with other endpoint pairs have separate record tetrahedra; their $mXY$ faces are still present when reached. An interval fan around the rail rejoins its parent in its original order at each flattening. At completion there is one $ma$, with the original cyclic order.

Each chord at the root leaves one exterior $aaXY$ tetrahedron and gives a degree-one record. At an edge joining two originally subdivided daughters, each side contributed an exterior tetrahedron before flattening. Both survive, giving a true degree-two $XY$. All these record tetrahedra lie outside the restored $ma$ star. Thus subsequent noncrossing batches on the same rail may cross the chords of any completed batch and preserve their records, subject to the same local chart hypotheses. An edge whose two tips already had another true edge can still be marked as the fresh record.

Each nonroot region also leaves its own true loop, the old half-edge $ar_C$. All exterior $aaXY$ tetrahedra contributed by that region use this same loop. The fresh-edge flattenings weld at equatorial vertices $m,X,Y$ and never identify two such old half-edges. Thus the recorded edge and loop incidences recover the region tree with the incidence at its root omitted. For a nested batch this recovers a connected path of region loops, even after a second batch crosses the first.

Let $d_C$ be the daughter degree following all $0$–$2$ moves. The net number of tetrahedra added is exactly
\[
\sum_{C\ne\mathrm{root}} d_C
  = d+2h-d_{\mathrm{root}}.
\]
Each record creation, flip and three-tetrahedron flattening contributes $2+1-3=0$ to this sum. Only the stellar subdivisions are charged. For nested chords this can save an entire sum of overlapping interval lengths. One independently chosen planar matching of $2h$ ordered flags has at most $\mathrm{Cat}_h$ choices; that entropy alone is linear in $h$.

The [batch replay](verify_batched_degree_one_records.py) executes two nested matchings on alternating subsets of one $25$-flag rail. Chords from the different batches cross. Each batch of six chords costs $33$ tetrahedra. The final $141$-tetrahedron sphere retains all twelve predicted edge degrees and the original angular order.
