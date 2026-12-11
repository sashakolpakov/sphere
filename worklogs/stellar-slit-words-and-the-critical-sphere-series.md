# A lower-bound test from sphere counts at different sizes

Let \(S_n\) count uncoloured, unoriented generalized triangulations of \(S^3\) with exactly \(n\) tetrahedra. Let \(b_n\) count the same objects with one tetrahedron and an ordering of its four parameter corners distinguished. Write \(B(z)=\sum_{n\ge1}b_nz^n\). Since \(S_n\le b_n\le24nS_n\), both series have the same radius \(R\). The extended growth constant \(\lambda=1/R\) exists in the exact-size convention. [Exact-size amplification](../sphere-growth-alternatives.md)

For each proposed base \(q>1\) there is a finite lower-bound certificate:
\[
 \lambda>q\quad\Longleftrightarrow\quad
 \text{for some }K,\qquad
 \sum_{n=1}^{K}\frac{b_n}{q^{n+9}}>1-q^{-9/2}.
\]
The equivalence also holds with \(S_n\) in the sum. Certified lower counts for any subfamilies may be used in the sufficient direction. The test adds contributions across sizes with no signs, no choice of a common block size and no inverse factor per letter. Unbounded growth requires certificates for arbitrarily large \(q\).

## A recoverable word in spheres

Take a flagged tetrahedron with ordered parameter corners \(A,B,C,D\). Stellar subdivide it at \(u\), subdivide the child \(uBCD\) at \(v\), and subdivide \(uvCD\) at \(w\). This adds nine tetrahedra. The triangle \(uvw\) is an embedded disk strictly inside the original parameter tetrahedron. It occurs exactly once on those three fresh vertices. Its adjacent tetrahedra are \(uvwC\) and \(uvwD\), even if \(C,D\) represent the same vertex of the original triangulation. Call these the entry and exit sides.

Slit each letter along its disk. The result is a ball with two boundary triangles sharing their entire rim. Indeed the slit disk has a standard ball neighbourhood inside the parameter cell. Cutting that neighbourhood along the disk introduces the doubled disk as an inner boundary sphere, equivalently removing an open regular neighbourhood of the disk. The complement in the ambient three-sphere is a ball. Given a nonempty ordered word, glue each exit to the next entry by the names \(u,v,w\), cyclically. The result is a three-sphere. For a word of length at least two the first balls joined along single disks make a ball with two triangular boundary disks. The last ball attaches by a homeomorphism of its whole boundary, since both maps agree on the rim. A one-letter word restores its prepared sphere. Mark the first entry tetrahedron with ordered corners \((u,v,w,C)\).

In the output the marked flag identifies the three rim vertices. **Every physical triangle with precisely those vertices is a seam.** Only rim vertices of different letters were identified, each with its own namesake. Within each letter the three vertices are fresh and there is only one triangular disk with those corners before cutting. Removing all seam face pairings therefore recovers the balls as connected components. The marked side starts their cyclic order. Each component has two boundary faces, so following the other face leads to the next component, including when there are only one or two components.

Reattach the two boundary triangles of each component by their vertex correspondence. Undo the three subdivisions in order \(w,v,u\), tracking parameter corners. The child chosen for \(v\) omits \(A\), the child chosen for \(w\) omits \(B\), and the entry side distinguishes \(C\) from \(D\). Equivalently one can propagate the fixed ten-tetrahedron template from the ordered entry flag, stopping at its four outer faces, then replace it by its original ordered tetrahedron. This reads the original flag even when old corners or outer faces were identified. In particular, isomorphism of marked outputs implies equality of the entire word of flagged isomorphism classes. No information identifying a subgroup presentation, cutting sequence or list of block sizes is used in this inverse.

## What happens at the exponential base

Each letter contributes \(n+9\) tetrahedra. The series of nonempty words is \(F/(1-F)\), where \(F=z^9 B\). Its coefficients count distinct rooted outputs. The remaining rooted spheres have a series \(E\) with nonnegative coefficients, giving the formal identity
\[
 B=E+\frac{z^9B}{1-z^9B}.
\]
If \(R>0\), then at each \(0<z<R\) we have \(F(z)<1\) by coefficient comparison and the geometric series. Differentiating there gives
\[
 B'(z)\left(1-\frac{z^9}{(1-F(z))^2}\right)
   = E'(z)+\frac{9z^8 B(z)}{(1-F(z))^2}>0 .
\]
Thus \(F(z)<1-z^{9/2}\). By monotone convergence,
\[
 R^9 B(R)\le 1-R^{9/2}.
\]
For \(q\ge\lambda\) this bound, or the strict interior bound at \(1/q\), excludes the displayed finite certificate. For \(q<\lambda\), the terms of either sphere series at \(1/q\) are unbounded along a subsequence, so a finite certificate exists. The latter implication also covers \(R=0\).

In particular, if \(\lambda\) is finite then \(\sum_n S_n/\lambda^n\) is finite and \(\log S_n-n\log\lambda\to-\infty\). For a *specified* base \(q>1\), a lower family of size \(q^n/(n\log n)\) at every sufficiently large \(n\) already forces \(\lambda>q\), because its normalized masses have divergent sum. More generally the same conclusion holds on any set of sizes whose certified normalized masses have divergent sum. Iterating strict improvements proves superexponential growth only if the bases reached are unbounded.

The [Regina check](verify_stellar_slit_words.py) uses all 26 flagged isomorphism classes from four sphere inputs, including one-vertex examples with face identifications. It verifies distinct prepared flag tables, every one- and two-letter word, and two longer words. It recognizes all 704 outputs as spheres, randomly relabels their tetrahedra and parameter corners, and recovers the ordered list of complete prepared flag tables from the output flag.
