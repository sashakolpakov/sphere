# Removing both passive arcs after an original-site write

A single pair write on a working edge of degree $D$ used to cost $D+30$ tetrahedra. Both long intervals can be removed. Rejoining their working edges leaves one ideal vertex. A filling along a simple $L$-edge circle in its link then gives the exact net cost

$$40+2L.$$

This separates the size of the unused reserve from the cost of closing the sphere. The two may differ substantially. Two crossing pairs at arbitrary separation in the initial circle have fillings of lengths 4 and 7. The construction below also includes an explicit sequence of four overlapping writes. We have no uniform sublogarithmic mean-length estimate for a factorial family.

## The two intervals

Start from the [original-site construction](renewing-the-entire-axis-while-switching-original-sites.md). Write $mK$ for the working edge, and subdivide it at $r$. Prepare and join the two ear tips, then cap at the front and rear as in that construction. This adds $D+30$ tetrahedra and identifies the chosen tip materials. Their original positions can still be read on the distinct numerical edge $uk$. The new working edge $mr$ has the cyclic word obtained by deleting those two tips.

Delete the two tips from the old cyclic list, keeping the two complementary lists separate. The first and last vertices of each list are guards. If the lists have $d_1,d_2$ **edges**, then $d_1+d_2=D-4$. Each list $I=[a,\ldots,b]$ still carries the two-layer ball $I*(K,r,m)$, where $(K,r,m)$ denotes the path with those two edges. Its triangulation used $2d_i$ tetrahedra. Pulling this ball from the boundary vertex $K$ replaces it, relative to its triangulated boundary, with the $d_i$ tetrahedra $Km*e$ and the two endpoint tetrahedra $Krma,Krmb$. The saving is $d_i-2$. The two replacements have disjoint interiors. The net increment is now 38. The true $Km$ edge in each replacement sees its own list and the extra letter $r$.

The two true $Kmr$ triangles, one at each working edge, share their $mr$ edge. Their $Km$ and $Kr$ sides are distinct. Cross their two oriented face pairings. This joins the two $Km$ circles and drills a tube at $K$. The resulting working circle has two occurrences of $r$, one at each join. A $2\to3$ move on each seam triangle bypasses that occurrence using the neighboring guards. The net increment is 40. The single remaining working edge $mK$ has the surviving sites in their original cyclic order. These moves leave the tetrahedra around $uk$ in place.

## The restoring slope

Before the switch the two triangles make a disk with two nonadjacent boundary corners identified at $K$. No other points of its parameter disk are identified in the original-site chart. An oriented regular neighborhood is a solid torus. A small ball about the doubled corner meets a thickening of the rest of the disk in two disjoint disks. This description fixes the local pair up to oriented PL equivalence, including the incident sides of the shared edge.

The [parameterised tube verifier](verify_two_face_pool_drilling.py) builds this pair in a 72-tetrahedron solid torus. It switches the two faces and verifies that the drilled neighborhood is $T^2\times I$. Take the two sides of one original face. After the switch they give distinct seam triangles and hence the two edges of a bigon in the ideal link. Filling this bigon adds four tetrahedra. Flattening either of the two new degree-two edges and then the degree-two center recovers the **original numbered tetrahedra and original face gluings**, with all 16 exterior triangles fixed. This identifies the restoring slope relative to the exterior even if the tube is knotted in the ambient sphere. The two subsequent Pachner moves transport the slope by their link flips.

For use as another working sphere, choose a simple link polygon whose cap produces $S^3$ and avoids the working direction at $K$. A representative of the restoring slope suffices. The doubled cone on an $L$-gon has $2L$ tetrahedra. For the counts here the polygon also avoids either triangle incidence that could subdivide the $uk$ readout. One can alternatively certify a specific other slope by exact sphere recognition. In particular, the short words below use sphere recognition and do not presume that different slopes represent the restoring meridian.

## A constant-cost crossing

Number the sites from zero and let $q_{3i},q_{3i+1},q_{3i+2}$ be the guards and tip at site $i$, with the tip in the middle. For $i<j<k<l$, join $(j,l)$ first and $(i,k)$ second. In the two ideal links use the following cyclic material words. The symbol $r$ always denotes the fresh subdivision point of that row.

| Pair | Link polygon |
| --- | --- |
| $(j,l)$ | $r,q_{3j},u,q_{3l}$ |
| $(i,k)$ | $u,q_{3k},r,q_{3i+2},u,q_{3j},q_{3j+2}$ |

The two occurrences of $u$ on the second polygon use different true directions. The [replay](verify_two_arc_ear_renewal.py) searches actual face flags with the indicated materials, checks embeddedness in the link, recognizes each filled sphere and rereads the numerical edge. The four-site instance uses $72+102=174$ tetrahedra. Inserting an unused site between successive original sites subdivides the intersite rim edge into four edges. Before each pull this just extends the two passive layers in that interval. Afterwards each extra edge again carries one $Km$ tetrahedron. No cap side uses an intersite rim edge and the two local ear charts are unchanged. Thus the same pair of fillings extends across arbitrary gaps. With $b$ sites the final sphere has $18b+102$ tetrahedra.

The replay's four-write case uses ten sites and the pairs $(2,6),(0,4),(3,5),(1,7)$. Its lengths are $4,7,5,6$, giving $180+4\cdot40+2(4+7+5+6)=384$ tetrahedra. It verifies the working rim and the complete equality pattern on the numerical edge after each filling.

## What size estimate would suffice

Suppose, on $O(p)$ sites, at least $\exp(\delta p\log p)$ different final matching words can be made by $O(p)$ such writes, for a constant $\delta>0$. If their total filling lengths are uniformly $o(p\log p)$, their final sizes are $o(p\log p)$. Pigeonholing the size and forgetting the flag cost at most a polynomial factor in that size. The resulting subsequence would therefore have $\log S_N/N$ unbounded. The two-arc replacement proves the displayed cost; estimating the filling lengths over such a family is the outstanding hypothesis.
