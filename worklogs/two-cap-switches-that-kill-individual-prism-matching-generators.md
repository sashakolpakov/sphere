# Two cap switches kill individual matching generators on the corrected prism path

Use the [terminal-corrected path](a-terminal-that-deletes-the-cyclic-factor-of-the-prism-path.md) on \(h\) holes. Its free matching has \(h\) unused indices and its full residual is \(F_{h/2}\), with one generator per undirected matched pair. For any chosen collection of these pairs there is a cap replacement whose **signed group** kills exactly their own generators. The rotation system of the resulting ordinary chart must also pass its planar test. The planar replacement works simultaneously at disjoint pairs of successive internal holes. A separate terminal switch kills the last generator, giving genuine sphere actions on arbitrarily long paths.

Write one selected pair as \((l,j)\), with \(j=3H+2\) in a noninitial hole. Its incoming index is \(k=j-1\), and \(i=\pi k=j-5\) is the outgoing index at the preceding hole. Any matching can be oriented this way since only the last hole's index \(3h-3\) lacks this form. Switch the previously vertical square \(D_j\) to horizontal. Keep the bottom caps. Replace exactly two top caps
\[
(A_l,C_l),\ (C_i,D_k)
       \quad\longmapsto\quad
(A_l,D_k),\ (C_l,C_i).
\]
All other caps and the opposite direction \(j\) of the matched comparison stay in place.

The old fixed-square words at the two unused indices still give
\[
 a_l=a_j=1,\qquad b_j=c_l^{-1}P_l,\quad b_l=c_j^{-1}P_j,
 \qquad P_x=d_{\tau^{-1}x}.
\]
The retained \(j\) comparison gives \(c_j P_l^{-1}c_l=P_j\). Its equivalent rearrangement is \(c_l P_j^{-1}c_j=P_l\). In particular the through path from top \(C_l\) to bottom \(C_l\) still reads
\[
                    c_l b_l^{-1} a_l=P_l .
\]

Trace the two open paths after switching \(D_j\). The first goes from top \(A_l\) to top \(D_k\) with word \(a_l c_l d_k^{-1}\). The second goes from top \(C_i\) to bottom \(A_l\) with word \(c_i d_j^{-1}b_j\). These are obtained by alternating the actual registered corner edges and the square pairings. The new first cap gives \(c_l=d_k\). The new second top cap, together with the original lower \((C_l,A_l)\) cap, compares the second open word with the \(C_l\) through word. Consequently
\[
                c_i d_j^{-1}b_j=P_l
                \quad\Longleftrightarrow\quad
                c_i=d_kd_j.
\]
This last equality is precisely the displaced tree transfer since \(j=\tau k\). The removed direction \(l\) of the old matched comparison was already implied by its retained direction \(j\). Each switch thus leaves the entire old presentation with the single additional equation \(c_l=d_k\). The terminal calculation sets all \(d\)'s to one, so this kills exactly the generator \(v_l=P_l^{-1}c_l\).

Distinct selected matching pairs use distinct squares and disjoint cap endpoints. The affected open paths above for one pair do not use the modified square or cap of another pair: each has its own unused \(C_l,A_l\) ends and its own incoming edge \(i,k\). The same elimination works for any simultaneous selections and yields \(F_{h/2-t}\) for \(t\) switches, including the trivial signed group when every pair is selected.

## What the ordinary chart retains

Number the internal holes from \(1\) to \(h-2\) along the unchanged path. Pair holes \(1,2\), then \(3,4\), and so on, leaving the two unused indices of the last hole paired together. Switch all the \(h/2-1\) internal pairs, with the earlier hole as donor \(l\). The unchanged other copy of every tree edge keeps the ordinary chart connected.

For the rotation check let \(e\) be the top cap involution, taking a stub to itself, and let \(R\) be the boundary rotation. The new top caps replace \(e\) by \(e(A_l\ C_i)(C_l\ D_k)\). All private square switchings remain noncrossing in their own four-corner regions. The top permutation \(Re\) initially has \(C_l\) as a singleton. At an internal donor with outgoing index \(i=l-2\), its face through \(A_l\) reads
\[
 A_i, C_i, A_{i+4}, B_l, A_l, D_{i+1}, D_{i-1},
 C_{i+1}, D_i, B_i.
\]
Thus the first transposition splits this face, and the second merges the singleton with the face containing \(D_k\). The latter is the analogous face of the next hole. Disjoint consecutive donor-target pairs use disjoint touched faces. The total face count and Euler characteristic stay fixed, proving planarity and the claimed \(F_1\). For one isolated nonadjacent internal repair, the first transposition instead merges two different faces, giving genus one. An outer chart of this form contains the retained Hamiltonian path and a physical edge \(l,j\) for every repaired pair. If all pairs are repaired and the chart is planar, marking these bounded-degree edges recovers the matching from a planar map with linearly many sites and marks, an exponential inventory.

When the two free indices of the last hole are paired together, the final generator has a planar local repair even if the interior matching is otherwise arbitrary. Put \(s=3h-3\) and \(j=3h-1\), so that \(\pi s=j=\tau^{-1}s\). Switch \(D_s\) horizontally, retain the lower cap at \(j\), and replace the upper \((A_j,C_j)\) cap by \((A_j,D_j)\), leaving the freed \(C_j\) end a stub. This time the new top path goes from \(A_j\) to the previously unused \(D_j\) end in the **same** hole and reads \(a_jc_jd_j^{-1}\). The other changed open path has an unused end and contributes only its retraced word. The opposite \(s\) comparison still gives the old inverse law. There is no incoming-tree cap at \(D_j\) to displace. Thus the true change adds \(c_j=d_j\) after removal of the redundant orientation of the inverse comparison. The terminal rotation from \(D_j\) to \(A_j\) passes only the free \(B_j\) end. The new cap bounds a disk on that side of the top face and preserves planarity.

Applying this last repair to the disjoint consecutive interior pairs gives trivial full group **and** a connected planar ordinary chart for every even \(h\). Thus these are genuine sphere actions. The consecutive matching supplies one ordered registration per size. More generally this local terminal repair allows every matching of the \(h-2\) remaining internal free sites while leaving one free generator for each of the internal pairs that has not been repaired.

The [verifier](verify_prism_matching_cap_switch.py) constructs the original signed words and the interleaved ordinary rotation, then checks simultaneous full and partial replacements and the consecutive family.
