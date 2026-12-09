# Random face priorities and edge stars

Let a connected generalized triangulation of a closed 3-manifold have \(N\) tetrahedra, \(2N\) paired triangular faces, and \(E=N+V\) primal edges, with \(V\) vertices. Both orientabilities are allowed. For the family of simplicial complexes the following estimate holds uniformly in \(V\).

\[
U^{\rm simp}_{N,V}\ \le\ e^{O(N)}N^{(16N-19V)/35}.
\]

There is a computable extension to generalized triangulations. Write \(S_e\) for the set of triangular faces incident to a primal edge \(e\), counting distinct faces in this set. For a triangular face \(f\), let \(I_f\) contain its primal edges that occur exactly once among its three sides. Define

\[
K(T)=\sum_f\ \sum_{\varnothing\ne J\subseteq I_f}
\frac{(-1)^{|J|+1}}{|\bigcup_{e\in J} S_e|}.
\]

The number of unlabelled triangulations with \(K(T)\ge k\) is at most \(e^{O(N)}N^{N-k}\). The statistic accounts for arbitrary overlaps between the edge stars and for repeated face incidences.

## Counting by the order of the gluings

For a fixed complete labelled gluing, order its \(2N\) face pairs uniformly at random. If \(f\) occurs last among the faces of \(S_e\) for an \(e\in I_f\), then the other gluings have already connected the two occurrences of \(f\) by the path of already identified tetrahedral edge occurrences belonging to \(e\). This follows by cutting the cyclic edge track at its unique transition through \(f\). Thus the two occurrences of \(f\) are adjacent in the partial boundary multigraph \(H\) of [the exposure argument](upper-bound.md). The last-face event for all \(e\in J\) holds exactly when \(f\) is last in \(\bigcup_{e\in J} S_e\). Inclusion–exclusion gives the displayed statistic as the expected number of faces witnessing at least one last-face event. In particular, the expected number \(Z\) of steps with distance-one partner is at least \(K(T)\).

To use the same exposure rule across complete gluings, randomly permute all \(4N\) labelled face occurrences in advance. Always expose the first remaining occurrence. Its partner is then removed with it. For each fixed complete gluing this induces a uniform order on its \(2N\) face pairs by exchangeability. If \(\mathbb E Z\ge k\) and \(m=\lfloor k\rfloor\ge1\), then

\[
\Pr(Z\ge m)\ge \frac{k-(m-1)}{2N-m+1}\ge \frac1{2N}.
\]

For each fixed priority order, a designated distance-one step has at most three partner choices. At the other steps there are at most \(4N\) choices, and each face map has at most six choices. Marking \(m\) steps and averaging over the priority orders gives at most \(2N\,2^{2N}3^m(4N)^{2N-m}6^{2N}\) labelled triangulations with \(K(T)\ge k\). The number of labelled presentations of a connected class is at least \(24^NN!/(24N)\), since a complete flag has trivial stabilizer. Dividing and absorbing rounding losses gives the stated estimate, also when \(m=0\).

## Faces with independent edge-star events

Call \(f\) clean if it contains three distinct edges and \(S_e\cap S_{e'}=\{f\}\) for each pair of them. Give the face pairs independent uniform priorities on \([0,1]\), with smaller values exposed first. Conditional on the priority \(x\) of a clean face \(f\), the three last-face events are independent and their probabilities are \(p_e=x^{|S_e|-1}\). The arithmetic–geometric mean inequality gives

\[
1-\prod_{e\subset f}(1-p_e)
\ \ge\ \frac13\sum_{e\subset f}\left[1-(1-p_e)^3\right].
\]

Let \(d_e\) be the total number of edge corners in the cyclic star of \(e\), equivalently the total number of face transitions along its circuit, with multiplicity. Since \(|S_e|\le d_e\), substituting \(x^{d_e-1}\) for \(p_e\) gives a lower bound. After integration, the contribution from \(e\) is at least \(R(d_e)/d_e\), where

\[
R(d)=1-\frac{d}{2d-1}+\frac{d}{3(3d-2)}.
\]

Every face of a simplicial 3-manifold is clean. In a simplicial complex, two edges of a triangular face determine its three vertices and thereby determine that face. Each edge link is a simplicial circle, so \(d_e\ge3\), and each edge occurs in \(d_e\) distinct faces. On \([3,\infty)\), \(R'(d)=(2d-1)^{-2}-2/[3(3d-2)^2]>0\). As \(R(3)=19/35\), summation gives \(K(T)\ge19E/35\). Applying the counting estimate and \(E=N+V\) proves the bound.

For a generalized triangulation put

\[
D(T)=E-\sum_{e:\,d_e\ge3}
\frac{\#\{f\in S_e:\ f\text{ clean}\}}{d_e}.
\]

The same calculation gives \(K(T)\ge(19/35)(N+V-D(T))\). For every fixed \(\epsilon>0\), the family with \(D(T)\le V+(3/38-\epsilon)N\) therefore has exponent at most \(1/2-19\epsilon/35\). A bound of this form for every generalized gluing would require further control of repeated edge incidences or of their contribution at nonclean faces.
