# Exactly $(d-1)!$ completions of a planar link at $3d+1$ tetrahedra

For every $d\ge2$, the explicit planar link $L_d$ has exactly $(d-1)!$ distinct connected orientable realizations with $3d+1$ tetrahedra. These realizations remain distinct when orientation is forgotten and all have underlying space $\#^{d-1}(S^2\times S^1)$.

Use the tetrahedra and six face rows in [verify_branched_base.py](verify_branched_base.py). Sheets belong to $\mathbb Z/d$, with $d\ge2$. Put $X(i)=i+1$ and $Y=hXh^{-1}$ for a permutation $h$ fixing $1$. Use $X$ as transport across row 1 and $Y$ across row 5. In sheet zero insert the arch on face zero of tetrahedron $A$, joining corners 1 and 2. Write $D$ for the new tetrahedron and $L_d$ for the oriented vertex link when $Y=X$. In the notation $A_i02$ the dart runs from corner 0 to corner 2 of tetrahedron $A$ in sheet $i$.

## Realising every bijection

An isomorphism from the two reference links before the arch to the corresponding links for $Y$ preserves the base corner and changes its sheet by the following permutation.

| Base corner | Sheet map from reference to new |
|---|---|
| $A0,B0,B1,C2,C3$ | $h$ |
| $A1,B3,C1$ | $X^{-1}hX$ |
| $A2,A3,B2$ | identity |
| $C0$ | $YX^{-1}$ |

On row 1 the relation at $A1\to A0$ is $hX=X(X^{-1}hX)$, while $A2,A3$ use the identity. On row 5 the relation at $B0,B1$ is $hX=Yh$, and at $B2$ it is $(YX^{-1})X=Y$. Rows 2, 3, 4 and 6 preserve their listed corner maps. The marked corners $A1,A2,A3$ on sheet zero are fixed since $h(1)=1$. Thus the link isomorphism extends across the arch.

For $i\ne1$ write $U_i$ for the width-nine cusp based at $A_i02$ in $L_d$, and $V_i$ for the one based at $A_i20$. The displayed isomorphism takes the first base dart to $A_{h(i)}02$ and the base dart of $V_{h(i)}$ to $A_{h(i)}20$. They are opposite ends of the same tetrahedral edge occurrence. Consequently the realization gives the matching $U_i\leftrightarrow V_{h(i)}$ with reversing offset zero when the lists are based as stated. The matching determines $h$, so we have $(d-1)!$ different completions on fixed darts. They all give $\#^{d-1}(S^2\times S^1)$ by the [cover calculation](cover-enumeration.md) and the topology-preserving arch move.

## Recovery from width-nine pairs

For each realised bijection its width-nine pairs alone recover the full matching by [triangle propagation](sphere-seeds.md). In the new triangulation write $E_i=A_i02$ for $i\ne1$, and $E_1=H$ for the exceptional edge containing every $A_i23$. Put $F_i=A_i01$, $G=B_i01$ (independent of $i$), $J_i=C_i01$ and $J_*=D01$. The degrees are $9$ (ordinary $E_i$), $d+14$ ($H$), $5$ ($F_i$), $2d$ ($G$), and $1$ ($J_i,J_*$). Tracing the six face maps gives these undirected edge occurrences.

| Edge in tetrahedron | Class |
|---|---|
| $A_i02,A_i03,B_i02,B_i12$ | $E_i$ |
| $A_i12,A_i13,B_i23$ | $E_{i+1}$ |
| $C_j02,C_j03$ | $E_{Y^{-1}(j)}$ |
| $A_i01,B_i03,B_i13,C_i12,C_i13$ | $F_i$ |
| $A_i23$, every edge of $D$ except $D01$ | $H$ |
| $B_i01,C_i23$ | $G$ |

Together with $J_i,J_*$ these are all $3d+2$ classes. The exceptional edge joins the $d$ old $A_i23$ occurrences, nine occurrences in the previous $E_1$, and five in $D$. For any $i\ne1$, triangle $023$ in $A_i$ still exists and has sides $E_i,E_i,H$. Triangle $012$ in $A_i$ then gives $F_i$ from $E_i,E_{i+1}$. In $B_i$ it gives $G$ from two occurrences of $E_i$. In $C_j$ it gives $J_j$ from $F_j,E_{Y^{-1}(j)}$. In $D$ it gives $J_*$ from two occurrences of $H$. Each step forces the whole new pair, including its reversing offset.

## Fixed darts and oriented isomorphism

The only corner triangles incident to two degree-five edges are $B_i3$ and $C_i1$. Their third edges are $E_{i+1}$ and $J_i$, respectively. The new tetrahedron has no degree-five edges. Thus the cyclic width triple $(5,5,d+14)$ occurs only at $B_03$, and its widest dart is fixed by every orientation-preserving link automorphism. Commutation with the transitive link generators forces that automorphism to be the identity. Consequently counts on fixed darts equal numbers of oriented isomorphism classes of realizations inducing $L_d$, even when $d=14$.

### Forgetting orientation

The link has no orientation-reversing automorphism. Write a dart as (tetrahedron, corner, opposite face) and let \(w\) be its width for \(p=b^{-1}t\). Reversing \(b\) changes the width at \(x\) to \(w(b^{-1}x)\), since \(bt=b(b^{-1}t)^{-1}b^{-1}\). An orientation-reversing automorphism must preserve the unique triangle with widths \(5,5,d+14\). It therefore sends its widest dart \(r=(B_0,3,1)\) to \(br=(B_0,3,0)\). Such an automorphism commutes with \(t\) and inverts \(b\).

Apply \(b,t,b,t,b,t,b\) to \(r\), in the listed order. The successive darts are \((B_0,3,0),(A_0,1,2),(A_0,1,0),(D,3,0),(D,3,2),(D,2,3),(D,2,0)\). Applying the corresponding word with \(b^{-1}\) to \(br\) instead gives \((B_0,3,1),(A_0,1,3),(A_0,1,0),(D,3,0),(D,3,1),(A_1,0,1),(A_1,0,3)\). The first final dart has width \(d+14\). The second has width \(w(A_1,0,2)=5\) in the reversed rotation. These paths use only the specified face maps and the fixed shift from \(A_0\) to \(A_1\). This contradicts width preservation. An orientation-reversing isomorphism between two realizations would induce such an isomorphism of \(L_d\), so forgetting orientation identifies no two distinct oriented realizations in this family.

## Every completion determines a bijection

In the reference link the cusp permutation is $p=b^{-1}t$. Tracing the two directed base darts gives these cyclic lists for $i\ne1$.
$$
\begin{aligned}
U_i={}&(A_i02,B_i02,C_{i+1}30,C_{i+1}20,B_i12,A_i03,A_{i-1}13,B_{i-1}32,A_{i-1}12),\\
V_i={}&(A_i20,A_{i-1}21,B_{i-1}23,A_{i-1}31,A_i30,B_i21,C_{i+1}02,C_{i+1}03,B_i20).
\end{aligned}
$$
They are all $2(d-1)$ width-nine cusps. For $d\ne14$, the degree $2d$ distinguishes $G$ from the exceptional degree $d+14$. Coarsen $d+14$ to the symbol 9 and denote $2d$ by the symbol $G$. The edge table then gives the symbols below in order $01,02,03,12,13,23$. $A=(5,9,9,9,9,9)$, $B=(G,9,5,9,5,9)$, $C=(1,9,9,5,5,G)$. Every cusp pair respects these coarser symbols.

The corner triangles visited by $U_i,U_j$ are disjoint for $i\ne j$. Those visited by $U_i,V_j$ are disjoint for all $i,j$. Inspect the base tetrahedron, sheet index and first corner in the two lists. Within a list the repeated corners are preserved exactly by its relative sheet labels $-1,0,1$, even when $d=2$, since the entries at $+1$ use $C$ whereas those at $-1$ use $A,B$. Thus each proposed pair type can be checked on the same two finite templates independently of the sheet names and of $d$.

Pair position $r$ of the first list with position $s-r$ of the second for $s=0,\ldots,8$. In each component of the graph of corner triangles joined by the nine prescribed matches, place one dart at directed edge $0\to1$ of a model oriented tetrahedron and its two rotations at $0\to2,0\to3$. Crossing a prescribed match reverses its directed edge. The two remaining neighbors around its end have reversed order compared with the two around its start, so the next corner placement is forced. Reject inconsistent placements and distinct corners sent to the same model vertex. Every model edge represented at both ends in the placed corners forces its two darts to match. Reject a difference in their symbols. Each rejection is necessary in a true realization.

| Proposed partner of $U_i$ | Surviving reversing offsets $s$ |
|---|---|
| $U_j$ | none |
| $V_j$ | $0$ |

For $U$ against $U$, the component placement fails at offsets $2,5,8$ and each other offset forces a $5$ opposite a $G$. For $U$ against $V$, the placement fails at $2,3,4,5,6,7$; offsets $1,8$ force a coarsened $9$ opposite a $G$. The [finite local certificate](link_arch_certificate.py) performs all 18 cases. For $d=14$ the four degree-28 cusps require a separate check. The same placement test on the finite reference link, checking actual widths and prohibiting a match within a single cusp, gives respectively $1,0,0$ possible offsets from the $H$ end at $A_012$ to the other $H$ end and to the two $G$ ends. Hence the two $H$ ends pair together, as do the two $G$ ends. This justifies distinguishing $G$ from $H$ before coarsening $H$ to 9 as above. Both checks run with the following command.
~~~sh
python3 -B link_arch_certificate.py
~~~

The $d-1$ cusps $U_i$ now choose distinct partners among the $d-1$ cusps $V_j$, always at offset zero. Every bijection occurs by the sheet isomorphisms, and each determines the full realization by triangle propagation. Thus **both the set of realizations on the labelled link and the set of oriented isomorphism classes have cardinality $(d-1)!$ for all $d\ge2$**. Every realization has the stated connected-sum topology and first Betti number $d-1$. In particular the $S^3$ fibre over $L_d$ is empty at all these degrees.
