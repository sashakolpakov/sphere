# Two-face gates and the protected-index four-face bridge

The two-face gate is a valid constant-cost local move. It retains both the requested \(xy\) edge and a transverse \(xh\) edge, while restoring one physical \(UV\) carrier. A protected external source index changes the pivot chart: a four-face split is then available, but its elementary \(4\to4\) cleanups do not restore that carrier.

## The genuine two-face gate

Begin with a single physical \(UV\). In its doubled tree contour, \(y\) is a leaf of \(h\), and a private degree-two vertex \(c\) lies between \(h\) and the source subtree rooted at \(x\). The subtree may continue past \(x\).

First perform the pillow on \(UV\) selecting \(x,y\). It adds \(xy\) and splits \(UV\) into two daughters. The physical \(Uy\) is unchanged and has the new \(x\) page and the old parent \(h\) page. A pillow on this \(Uy\), selecting \(x,h\), adds \(xh\). It splits \(Uy\), but does not change either \(UVc\) face.

Those two faces form the same bigon in \(\operatorname{lk}(c)\) as before: their \(cU,cV\) directions are common. Split \(c\) along that bigon and flatten the new degree-two bridge. This rejoins the two physical \(UV\) daughters. The new bridge cells have no \(x,y,h\) corner, so the \(xy,xh\) edges and the source chain beyond \(x\) survive. Other target leaves and their actual parent pages survive as well. The net addition is four tetrahedra.

There is a useful transverse readout. The side pillow changes the selected \(y\) station on the same physical \(Uh\) word by

\[
y\longmapsto y,x,y.
\]

The later \(c\)-split and bridge flatten do not touch this edge. Thus \(Uh\) retains the receipt \(x\). This is insertion at the selected target station, not a proof that the \(Uh\) order records source chronology.

The native fixture has a source continuation beyond \(x\) and another target leaf. It goes from 50 to 54 tetrahedra; \(UV\) and \(Uh\) are both singleton physical edges, and \(xy,xh\), the source continuation, and the other target incidence all survive.

## What the private pivot separates

Before the read, the two distinct \(UVc\) triangles share exactly the same three physical edges \(UV,Uc,Vc\), with three distinct true vertices. Their union is an embedded two-triangle \(S^2\): the local link at each of its vertices is the corresponding embedded two-edge circle. In the subdivided-tree chart the \(h\)-side and the \(x\)-subtree are on opposite sides.

Consequently a material path from outside this source ball to \(x\) must meet the boundary sphere. It cannot silently avoid \(U,V,c\). In particular, one cannot attach arbitrary shared class hubs below \(x\), regard them as exterior labels, and retain this same private-pivot hypothesis. An intact labelled subtree wholly inside the ball is different; its label complexity and its inverse must still be charged.

For a subdivided source chain, cutting successive private midpoints removes the old cross-midpoint connections. The new \(xh\) edges do not by themselves reconstruct their original pairing. A next-stage source-index protocol therefore needs a real retained index, rather than only the common transverse receipt rail.

## Preserving an old source-index edge

There is an exact way to retain an old \(hx\) edge while putting a midpoint into the contour. Suppose \(hx\) has the two-cell \(UV\) star. Stellarly subdivide the actual face \(Uhx\) at a fresh \(c\), at cost four tetrahedra. The old index edge \(hx\) remains in two cells disjoint from \(U\).

Use \(V_L,V_R\) for the two parameter occurrences of the same true vertex \(V\) on the two sides of that face. The six new cells are

\[
V_\epsilon cUh,\qquad V_\epsilon cUx,\qquad V_\epsilon chx,
\quad \epsilon=L,R.
\]

Now \(cU\) is one physical direction but \(cV_L,cV_R\) are distinct. The two \(UVc\) faces form the path \(V_L-U-V_R\) in \(\operatorname{lk}(c)\), not a bigon. This is precisely how the retained index avoids the preceding separating-sphere condition.

After the primary \(xy\) read and the side read, the four actual faces

\[
cUV_L,\ cUV_R,\ chV_L,\ chV_R
\]

give the embedded cycle

\[
U-V_L-h-V_R-U
\]

in the \(c\)-link. Splitting there preserves the actual index edge \(hx\) and actual data edge \(xy\), and creates a degree-four \(c_0c_1\) bridge. In the checked chart there are still two physical \(UV\) directions.

## The two \(4\to4\) choices

Both native \(4\to4\) moves on that bridge are legal.

- One replaces it by the physical \(V_LV_R\) loop, of degree four. Several neighbouring edges have degree three and legal \(3\to2\) moves; no immediate edge \(2\to0\) removes the loop.
- The other replaces it by a new physical \(Uh\) edge. This exposes two degree-two edges from \(V\) to the source-free \(c\)-daughter. Each initially has a legal \(2\to0\).

The last pair is not a two-step reset. Both degree-two pillows have the **same two opposite edges**: the old \(Uh\) and the new \(Uh\). Flattening either one coalesces these opposite edges. The second pillow then has the *same physical opposite edge on both sides*, so its \(2\to0\) predicate fails. The two physical \(UV\) directions remain. This is an exact occurrence obstruction to that particular paired cleanup; equality of true endpoint names is not the issue.

## Reproducible local audit

[verify_protected_index_gate_cleanup.py](verify_protected_index_gate_cleanup.py) builds these actual charts and checks the native moves. The completed output is [protected-index-gate-cleanup-verification.json](protected-index-gate-cleanup-verification.json).

The protected-index chart starts with 48 tetrahedra, reaches 52 after the face subdivision, 56 after the two reads, and 60 after the four-face split. The verifier records every edge incident to the new \(4\to4\) cells, including its degree, loop status and native \(2\to0/3\to2\) predicates. It also verifies directly that the first \(Uh\)-side flatten identifies the opposite edges and makes the second flatten illegal.

An additional bounded search keeps the outside of the actual midpoint star fixed. It permits edge/vertex \(2\to0\), edge \(3\to2\), and \(2\to3\) only on a face containing an actual loop. Both marked edges are transported through surviving tetrahedral embeddings and may not be removed. Through three further moves it checks 511 and 46 exact labelled states after the two respective \(4\to4\) choices; neither rejoins \(UV\).

This last search excludes moves requiring a larger support, other expansion moves, and moves whose entire marked-edge star is removed and reconstructed. It is not an impossibility theorem. The positive open target is a paid relative replacement which retains the old source-index edge and data edge while making one usable \(UV\) chart.

    PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_protected_index_gate_cleanup.py --depth 3 --output /tmp/protected-index-gate.json
