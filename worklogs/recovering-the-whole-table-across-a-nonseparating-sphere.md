# Recovering a triangulation across a nonseparating sphere

A single residual $S^1\times S^2$ suffices for a lower-bound construction if the handle is shared by all the writes and has a short triangulated reducing sphere. The printed edges can cross the cut in either direction. Two copies of the cut-open table retain **every face pairing** of the original manifold in an actual triangulation of $S^3$.

Suppose $T$ has $n$ tetrahedra and contains a two-sided embedded sphere $D$ made of $a$ distinct true triangles. Assume that cutting along $D$ gives $P\cong S^2\times I$. Take two copies of $P$. Glue the positive bank of the first to the negative bank of the second by the original face maps. Cone each exposed boundary sphere to a new vertex. The joined copies are again $S^2\times I$, so the result is $S^3$, with exactly $2n+2a$ tetrahedra. When a vertex splits on cutting, one copy of its negative bank and the other copy's positive bank now have the original identification at the internal seam.

## An inverse for unmarked face tables

Mark the two cap vertices, the $a$ faces of the internal seam, and a corresponding ordered tetrahedron in each copy. Removing the cap cones and opening the seam recovers the two copies. The ordered flags determine a unique isomorphism between them. Indeed a tetrahedron map propagates across each paired facet, and the dual graph of $P$ is connected. Transport the internal seam's face maps back to the first copy via this isomorphism and reglue. This recovers $T$, including its entire combinatorial structure. For fixed $a$ the number of such decorations of an $N$-tetrahedron output is polynomial in $N$. For varying $a$, the seam costs at most $2^{2N}$ choices and the other marks cost a polynomial. Any already-present finite colours on $T$ can be carried on the central copy at a further exponential cost.

Here is a native [face table](fixtures/four-face-zero-surgery.json) from the two switches of triangular faces at a numerical station. It contains 575 tetrahedra, a four-face reducing sphere, and an edge joining the previous station's $q_{43}$ flank to the new $q_8$ flank. The two endpoint witnesses in the fixture are on the same numerical edge. After cutting, the $q_{43}$ end of the print and its numerical occurrence are different true vertices. In the 1,158-tetrahedron closed sphere a single physical edge joins the $q_{43}$ readout on one copy's numerical edge to the $q_8$ readout on the other. The [verifier](verify_sphere_tree_of_cut_copies.py) checks these true incidences, runs sphere recognition, randomly relabels the output and reconstructs the original isomorphism signature using only tetrahedron roles and two ordered flags.

## Several residual handles

More generally let $D_1,\ldots,D_g$ be disjoint two-sided triangulated spheres with total area $A$. Assume cutting them produces a connected $P$ homeomorphic to a three-sphere minus $2g$ disjoint open balls, with the original two banks of each $D_i$ distinguished. Make one central copy and $g$ further copies of $P$. For each $i$, use the original gluing across $D_i$ between its positive bank in the centre and its negative bank in the $i$th outer copy. Joining punctured spheres along a single boundary sphere gives another punctured sphere, so all remaining boundaries can be coned to obtain $S^3$. The number of tetrahedra is exactly

$$
                     N=(g+1)n+2gA .
$$

For the inverse, give tetrahedra one of three roles (central, outer, cap), and give the corresponding ordered root flag in every copy. Removing cap tetrahedra and cutting at central-to-outer faces separates the copies. Each outer copy has just one interface with the centre and contains its own root. The root-preserving isomorphism to the centre transports the face maps on this interface to the correct original negative bank. Hence every paired bank recovers both its true partner and its internal vertex maps. There is no list of names or ordering of the $g$ outer copies to transmit. A fixed finite palette on tetrahedra encodes the three roles and optional ordered corner flags, so the total inverse multiplicity is at most $C^N$ for an absolute $C$.

In particular, consider $T_p$ distinct unmarked input tables, each of size $O(p)$, each with such a sphere system of total area $O(p)$ and rank at most $g(p)$. Size pigeonholing gives a sphere family of unbounded exponential base whenever
$$
          \frac{\log T_p}{p(1+g(p))}\longrightarrow\infty .
$$
For families with $\log T_p\ge\delta p\log p$, even $g(p)=o(\log p)$ is enough. For input entropy $\Omega(p\log^* p)$, fixed positive rank is enough. This transfer does not supply such an input family. In the fixed-knot matching family with one independent summand for each freely matched excess edge, the rank charge is still too large. [Matching entropy and topology](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md)
