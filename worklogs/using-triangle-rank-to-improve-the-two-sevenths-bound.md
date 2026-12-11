# An upper bound below two sevenths from the rank of triangle boundaries

Let \(H_N\) count unlabelled generalized triangulations of closed rational homology three-spheres with \(N\) tetrahedra. The count \(S_N\) of triangulations of \(S^3\) is included. At the original tetrahedron size,
\[
  \log H_N\le \frac{187389}{655879}\,N\log N+O(N\log\log N),\qquad
  \frac{187389}{655879}=\frac27-\frac5{655879}.
\]
In particular \(S_N\le C^N N^{0.28571N}\) for an absolute \(C\). The improvement uses exactly the same triangle reconstruction as the [two-sevenths vertex-order bound](sharp-two-sevenths-planar-quotient-seed-bound.md). The choice of which pairings to supply can also depend on the rank of the triangle boundaries. The question whether \(S_N\le C^N\) remains open.

## The two ways to supply pairings

Use the [planar patches and their reconstruction](patch-potentials-and-external-bundles.md). Write \(g\) for the normalized genus, \(b\) for the number of exceptional circuits, \(G\) for the simple graph of bundles joining patches after their local graphs have been split into connected components, \(e\) for its edge count and \(W\le 2b\) for its vertex count. Each bundle is a class of spot pairs between the same two patches. Take one good triangle on each occupied triple of distinct patches. Write \(t\le g\) for their count. Their signed boundary columns on the \(e\) oriented edges of \(G\) have rank at least \(e-b\) over the rationals. Indeed the full projected meridian matrix has row rank \(e\), the exceptional columns number at most \(b\), and the retained good columns span all the good ones. Write \(\nu\) for the nullity on the \(t\) columns, so \(\nu\le t-e+b\).

At each vertex \(z\) of \(G\), its connected link graph \(H_z\) has one vertex for each incident bundle and one edge for each selected triangle through \(z\). Write \(d(x)\) for the number of selected triangles on a bundle \(x\). It is the degree at either of its ends in the respective link graphs. The graphs have \(2e\) vertices and \(3t\) edges in total. Let \(j\) be the smallest number of bundle pairings that suffice to reconstruct every pairing by repeatedly supplying the third edge of a triangle whose other two edges are known. The port charts identify the exact third pairing. The decoder can find all such implications by scanning the recorded turns. It only needs the seed ends and their pairing.

Choose in every \(H_z\) a maximum-weight spanning tree, giving a link edge \(xy\) weight \(\min(d(x),d(y))\). For each integer \(D\ge1\), call a bundle high if \(d(x)>D\), and write \(h_D\) for the number of high bundles. Let \(R_D\) count the non-tree link edges with at least one end of degree at most \(D\). The same trees work at every threshold. We claim
\[
                      R_D\ge j+W-h_D-3b.                       \tag{1}
\]

Let \(t_i\) count selected triangles with exactly \(i\) high sides, and let \(a\) count distinct low sides of triangles with two high sides. Register every bundle except these \(a\). Both high sides of each such triangle are registered, so \(j\le e-a\). The \(t_2+t_3\) columns in question are supported on at most \(h_D+a\) coordinates. Their nullity is at most \(\nu\), hence \(t_2+t_3\le h_D+a+\nu\).

Let \(V\) be the span of the all-high triangle boundaries. Its dimension is at least \(t_3-\nu\). Project it to the coordinates at each vertex \(z\) of \(G\). Orient the incident edges outward at \(z\) for this calculation. A triangle through \(z\) projects to a difference of two coordinate vectors, the incidence vector of its link edge. Thus the rank of this projection is at most the graphic rank of the high-induced subgraph of \(H_z\). Choose \(\dim V\) coordinate functionals giving a basis of \(V^*\). At each \(z\), the basis coordinates incident to it remain independent, and every chosen coordinate is incident to two distinct vertices. The sum of those graphic ranks is therefore at least \(2\dim V\). Kruskal's algorithm puts exactly that subgraph's graphic rank of high-high edges in the local spanning tree at every threshold. There are \(t_2+3t_3\) high-high turns altogether. At most
\[
            t_2+3t_3-2(t_3-\nu)\le h_D+a+3\nu
\]
of them are outside the trees. The total number of non-tree turns is \(3t-2e+W\). Subtract and use \(\nu\le t-e+b\) and \(e-a\ge j\) to obtain (1).

## Savings in a random order

Assign independent uniform priorities to the vertices of \(G\). At \(z\), a link vertex is active when its neighbouring patch precedes \(z\). The vertex-order construction registers one incident edge per active link component. Inducing on the vertex order reconstructs every bundle, so \(j\) is at most the expected sum of those component counts. The induced spanning forests alone have expected total \((e+W)/3\). Each of their \(2e\) vertices appears with probability \(1/2\), and each of their \(2e-W\) edges with probability \(1/3\).

Orient the non-tree edges of each link from lower to higher \(d\), breaking ties by a fixed total order. For a vertex \(x\) let \(k\) be its tree degree and \(m\) its number of outgoing non-tree edges. Count it on the event that it is active, all its tree neighbours are inactive, and at least one outgoing neighbour is active. Conditional on the priority \(p\) of \(z\), these are distinct neighbours of the simple graph \(G\), so the event has probability \(p(1-p)^k[1-(1-p)^m]\). Integrating gives
\[
  \frac1{(k+1)(k+2)}-\frac1{(k+m+1)(k+m+2)}
     \ \ge\ m w(d(x)),\qquad w(d)=\frac2{d(d+1)(d+2)}.
\]
This is telescoping, using \(k+m\le d(x)\). A counted vertex is a singleton in the active forest. Following an active outgoing edge from each counted vertex eventually reaches an uncounted active vertex, by the strict ordering. Thus a full active component containing \(l\) counted vertices merges at least \(l+1\) forest components if \(l>0\). Each counted vertex saves one seed against the forest expectation, even when the active choices share a target.

Each non-tree edge was oriented from an end of minimum degree. Its weight is \(\sum_{D\ge\min(d(x),d(y))}(w(D)-w(D+1))\). Writing \(\Delta_D=w(D)-w(D+1)\) gives the second bound
\[
                      j\le (e+W)/3-\sum_{D\ge1}\Delta_D R_D .    \tag{2}
\]
No vertex order, forest or degree threshold needs to be encoded for either choice of seeds.

## Returning to the tetrahedron count

At most \(b\) bundles have degree zero by the row rank. Hence \(\sum_{D\ge1}h_D\le3t-e+b\). Put \(v=\Delta_7=1/840\) and \(A=w(7)+6v=1/90\). The \(\Delta_D\) decrease. In the first six terms of (2) bound \(\Delta_D R_D\) from below by \(v R_D\), using \(R_D\ge0\). For the terms from seven onward use (1) and \(\Delta_D\le v\) on the cost of \(h_D\). This gives
\[
             j\le(e+W)/3-A(j+W-3b)+v(3t-e+b).                 \tag{3}
\]

We spell out the part of the two-sevenths estimate needed to use (3). Put \(\delta=(2g+5b)/7-j\ge0\). Let \(X\) count its first occurrences outside the degree-one peeling steps, excluding the initial roots. The [step inequalities in Theorem 1](sharp-two-sevenths-planar-quotient-seed-bound.md) give
\[
         X/1540+(t-e+b)/7\le\delta,\qquad 3t\le6g-4e+2X .
\]
The first charges each such occurrence and the surplus \(3t-3(e-b)\) of selected turns. For the second, each removed raw spot costs at most three raw edges. Each of the \(2e-W-X\) first occurrences of degree one saves two. There are at most \(2g-K\) removed spots, where the number of raw components satisfies \(K\ge W\). These bounds apply to \(j\) since it is no larger than the cost of the vertex sweep.

Writing \(z=t-e\ge-b\) gives \(7e+443z\le6g+3080\delta-440b\). In particular
\[
             e\le 6g/7+440\delta+O(b),\qquad
          3t-e\le 12g/7+880\delta+O(b).
\]
Insert these into (3), with \(W\le2b\). Since \(A=w(7)+6v\), collecting terms yields
\[
 \left(1+\frac{440}{3}+A+880v\right)\delta
       \ \ge\ \frac27 w(7)g-O(b),\qquad
 \frac{(2/7)w(7)}{1+440/3+A+880v}=\frac5{655879}.
\]
Thus \(j\le (187389/655879)g+O(b)\).

In the [original-size reconstruction](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale), take the meridian degree cap of order \(\log N\) and the patch size of order \((\log N)^6\). Then \(g=N+O(N/\log N)\), \(b=O(N/(\log N)^2)\), and the local records and the stabilization inverse cost \(O(N\log\log N)\) bits. Marking seed ends and pairing them costs at most \(j\log N+O(N)\) nats. The claimed bound follows, including unflagged inputs at every original size and all vertex counts. [Exact arithmetic and finite structural checks](verify_triangle_closure_chord_bound.py)
