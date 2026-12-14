# Reading a packet matching without the time poles

Two independently permuted banks of spatial packets can share one actual clock in a triangulated three-sphere. At every firing after the initial one, two new tetrahedra suffice to record the cross-bank target match by an edge. The resulting matching paths have five edges, are pairwise vertex-disjoint, and avoid every time pole. Their endpoints have fixed positions in the link of a common numerical edge. This gives a spatial invariant to protect if a subsequent operation on the clock splits its vertices. [Native construction, path decoder and sphere recognition](verify_synchronised_target_midpoints.py)

### Gluing the banks

Use the [adjacent packet bank](simultaneous-red-disks-for-permuted-adjacent-packets.md) with $p$ distinct packets and two independently prescribed firing orders. In each copy retain an untouched belt edge $xy$ between the last and first spatial guards. Its circular link has the distinct material directions $H,T_0,\ldots,T_p,k,u,v,m$ in cyclic order up to orientation. The reset inserts one new time direction into the unchanged sector at each step. None of the writes touches this gap. In particular its closed star is the embedded ball $xy * \operatorname{lk}(xy)$.

Remove the open star in each bank. Match the two boundary spheres by matching $x,y$ and the directions with the same names. This is a connected sum of two three-spheres. For each $j$ the incoming edge $T_{j-1}T_j$ now has the two angular intervals from the two banks in its actual circular link. The same operation joins the two numerical $uv$ links along their unused gaps. The two spatial lists occupy the two arcs between the seam guards in that link. Fixing the order of the seam guards and marking the first bank distinguishes the two directed lists.

### The five-edge paths

Write $a,b,c,d$ for the four guards of a packet, with target at $cd$. Before joining, apply the [boundary pull of the virgin prefix](a-packet-ball-with-all-order-data-and-a-collapsible-clock.md) to rows $j\ge2$. This confines the past part of the old target edge's link to $H,T_{j-1}$. The rest of its star comes from the local write and shave. In particular the incoming sector at $T_{j-1}T_j$ uses that old true edge. The target receipt vertex $W_j$ is also a direction of the old edge. One can see the latter in the old target triangle at the target side of the tip fold. The pull stops before the firing and preserves both of these incidences. Bisect the old true edge using a midpoint $M_j$. Its star has bounded size. The midpoint is now a direction on the incoming time edge and has a true edge to $W_j$. The old edge from $W_j$ to the target's numerical tip survives.

In the joined sphere perform a $0\to2$ move on the common incoming time edge, selecting the two angular occurrences $M_j^A,M_j^B$. They are distinct and belong to different banks. The move gives one new degree-two edge $M_j^AM_j^B$. No previous or subsequent job uses the same incoming edge. Writing $v_j^A,v_j^B$ for the numerical tips of the two targets fired at this time, the following is now a material path.

\[
v_j^A-W_j^A-M_j^A-M_j^B-W_j^B-v_j^B .
\]

Different rows have distinct tips, receipts and midpoints. Mark the path edges in three roles, namely tip-to-receipt, receipt-to-midpoint and cross-bank, and mark target directions on the numerical rail. Starting at a target in the first list and walking its marked path identifies its partner in the second list. The decoder uses neither a row index nor an order on the paths. It uses a fixed palette, without a different colour or a paired label for each job.

### What size is needed

Even with the initial job fixed in both banks there are $(p-1)!$ relative permutations. The present native sphere still uses $\Theta(p^2)$ tetrahedra. The large terms are already in the original reset layers. The two printers' midpoints have bounded cost per row after the pulls, and the cross-bank prints add exactly $2(p-1)$ tetrahedra. On independent orders at widths four and five the verifier reads respectively three disjoint matches in 1,626 tetrahedra and four in 2,094. Regina recognizes both outputs as spheres after simplification.

For a sufficient partial transfer, suppose every input admits a closed sphere of at most $T$ tetrahedra with the two target lists and at least $r$ correct pairs readable. The subset may depend on the permutation. An output with $r$ known pairs extends to at most $(p-1-r)!$ permutations once the fixed initial job is omitted. If the remaining finite markings and possible readings cost $\exp(O(T+p))$ in total, then
\[
\log\sum_{n\le T} S_n \ \ge\
\log\frac{(p-1)!}{(p-1-r)!}-O(T+p).
\]
For $T=O(p)$, any $r=\omega(p/\log p)$ suffices. The unresolved cost is preserving that many of these particular paths and their numerical endpoint order in the smaller sphere.

~~~sh
python worklogs/verify_synchronised_target_midpoints.py --width 4 --seeds 3 11 --recognise
python worklogs/verify_synchronised_target_midpoints.py --width 5 --seeds 1 3 --recognise
~~~
