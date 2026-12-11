# Lower counts for unrestricted one-vertex spheres from three marked edge degrees

Let \(a_n\) count all one-vertex sphere triangulations with an ordered tetrahedron flag. The following estimate uses each positive size, including spheres with self-paired tetrahedra and folded faces. For \(N=n+2\), \(n\ge5\),
\[
          a_N\ \ge\ a_{N-1}+\left(27-\frac{15}{n}\right)a_n.       \tag{1}
\]
In particular the census and symmetry lower counts through ten give
\(a_{11}\ge249019241164\), \(a_{12}\ge2636028505078\), and \(a_{13}\ge9019976324010\). These are lower estimates at the indicated sizes. Substituting the new stock in the [recursive core construction](recursive-stellar-cores-and-the-sphere-growth-rate.md) gives the unrestricted growth bound
\[
                     \lim_{N\to\infty} S_N^{1/N}>8.89521489 .
\]

## Counting inverse marks

Use unrooted decorated tables with weight equal to the reciprocal order of their stabilizer. The mass of undecorated tables of size \(n\) is \(a_n/(24n)\). A Pachner 2–3 move can be made at any face whose parameter banks belong to different tetrahedra. The two tetrahedra form a parameter bipyramid. Its six exterior facets retain their original identifications after the replacement, including identifications among themselves. Its equatorial inverse is determined by the new central edge of degree three, whose three incident tetrahedra are different. There are at least \(n\) such faces in a connected table of size \(n\ge2\): each tetrahedron has at most one loop in the dual, since two loops would isolate it. [Pachner and lune moves](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html)

On an old physical edge \(e\) of degree \(d_e\), its link circle contains \(d_e\) positions, each naming a physical triangle and a side in its parameter triangle. Choose any unordered pair of positions **with repetition**. A native 0–2 move fattens the two positions to two tetrahedra surrounding a fresh degree-two edge. The move is defined on every such pair in a closed manifold, including two occurrences on the same triangle or the same occurrence twice. With the fresh degree-two edge marked, flattening its two incident tetrahedra recovers the old triangulation. At each of the two pairs of flattened facets follow the parameter side opposite the marked edge, transporting it by the affine maps through the flattenings to an exterior bank. The restored face and its transported parameter side specify one original position. The two positions can be recorded without ordering.

In particular, when just one physical triangle was opened there are two old exterior banks. The two flattenings concatenate through a remaining face identification of the new tetrahedra into a path between those banks. Transporting the opposite side of each flattening along that path recovers both original *parameter* sides on the same restored triangle. For different sides on a common triangle there can be several outputs. One representative per unrooted decorated input suffices: recovering the input from the mark ensures different inputs have disjoint images. An automorphism fixing this marked edge induces an automorphism of the restored table and pair. The kernel is trivial since it fixes the surviving parameter tetrahedra, hence a parameter flag, in the connected output. The output stabilizer therefore has order at most the input stabilizer. This proves the inequality for masses without assuming equivariance of a tie-breaking rule.

There is a second inverse mark when both positions are the same. The zero-length interval between them becomes a private degree-one edge in one lune tetrahedron. Its parameter edge opposite that degree-one edge is exactly the central degree-two edge. Thus the degree-one mark alone recovers the previous inverse, including the original side. There are \(6n\) coincident-site choices. Marking either degree gives disjoint marked outputs. The degree-three marks from the Pachner move are disjoint from both. The [native check](verify_all_vertex_preserving_move_counts.py) compares the forward and reverse counts with the symmetry factors on individual tables.

## The stock inequality and certificate

Every one-vertex sphere of size \(N\) has \(N+1\) physical edges and \(6N\) tetrahedron-edge incidences. For \(N>1\) at least one edge has degree greater than three. Hence at most \(N\) edges can be used as inverse marks. At input size \(n=N-2\) the lune contributions sum to
\[
 \sum_e\binom{d_e+1}{2}+6n=\tfrac12\sum_e d_e^2+9n.
\]
The minimum sum of squares of \(n+1\) integer degrees of total \(6n\) is attained when they differ by at most one. At \(n\ge5\) its value is \(36n-30\). The output mass multiplied by \(N\) therefore covers the size-\(N-1\) mass multiplied by at least \(N-1\), and the size-\(n\) mass multiplied by at least \(27n-15\). Multiplication by 24 proves (1).

The [rational certificate](verify_unrestricted_child_sphere_rate.py) takes the ceiling in (1) and the maximum with the existing unequal-size connected-sum estimates at each size through 75. The core operator still uses eight stellar generations. At \(z=1/8.89521489\), outward-rounded evaluations at \(u=0.56310405+j\cdot0.00000075\), \(j=-2,-1,1,2\), produce the same two affine lower supports as in the earlier proof, with minimum margin above \(5.36\cdot10^{-9}\). The positive gap gives the stated strict growth bound. The census-derived counts at sizes eight through ten and the extrapolation above ten enter only as lower bounds.

## Carrying the inverse marks into the next size

The inputs at the next step already contain some of the small-degree edges created at earlier steps. Their degrees give extra forward insertions through the second moment. Write \(w_n=a_n/n\), which is 24 times the unrooted mass. Let \(D_{i,n}\) denote 24 times the mass of all size-\(n\) one-vertex spheres with a marked degree-\(i\) edge. We use lower bounds \(c_{i,n}\le D_{i,n}\) and \(\underline a_n\le a_n\). The degree-one and degree-three moves give \(c_{1,n}=6\underline a_{n-2}\) at \(n\ge3\) and \(c_{3,n}=\underline a_{n-1}\) at \(n\ge3\). Use zero when there is no such source.

For any positive integer \(k\), \(g_k(d)=(d-k)(d-k-1)\ge0\) at all integer degrees. In each size-\(n\) input,
\[
 \sum_e d_e^2=(2k+1)6n-k(k+1)(n+1)+\sum_e g_k(d_e).
\]
Keep the surpluses for the three marked degrees. Since each unordered lune pair with repetition yields a degree-two mark, it follows that
\[
 2c_{2,n+2}
 =\max_k\left(C_{k,n}\,\underline a_n/n+\sum_{i=1}^3 g_k(i)c_{i,n}\right),
 \qquad C_{k,n}=(2k+1)6n-k(k+1)(n+1)+6n
\]
is a valid recursively computable lower bound after dividing the right side by two. Here the maximum is over the tested \(1\le k\le12\) with \(C_{k,n}\ge0\), so it is legitimate to insert the lower count for the source. All missing initial mark counts are taken as zero. At every size \(N\ge3\), \(a_N\ge c_{1,N}+c_{2,N}+c_{3,N}\) by the same mark budget. The certificate compares this lower bound against (1) and the word constructions, retaining the strongest at each size. Its lower counts at sizes eleven through fourteen are \(255426668895,2739655715793,15292020738060,159701942467011\), respectively. This refinement needs no additional census.
