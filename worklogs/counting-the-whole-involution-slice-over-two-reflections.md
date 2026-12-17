# All involutions over a retained reflection pair

Fix \(a(i)=-i,\ b(i)=1-i\) on \(q=2m+1\) sites. Let both conjugates vary. The number of sphere completions \((1,a,b,x)\) for involutions \(x\) with \(2t+1\) fixed points is
\[
 B_{m,t}=\frac{t+1}{m+1}\binom{2m+2}{m-t},\qquad
 \sum_t B_{m,t}=\binom{2m+1}{m}.
\]
These are simultaneous isomorphism classes with colours and shores retained. Only shifts centralize the full shift \(ab\), and only the identity shift commutes with \(a\) in odd degree. Thus every connector gives its own pair of conjugates.

Write \(C(g)\) for the cycle count. In the two-colour graph of \(u,v\), each alternating path gives one cycle of \(uv\) and each alternating circuit gives two. The number of paths, including singletons, is half the sum of the fixed-point counts. Counting vertices, edges and triangles of the associated connected surface gives \(\chi=(C(ab)+C(ax)+C(bx)-q)/2\). The fixed-side contributions cancel. This surface has boundary, and its fundamental group is the six-return group. A disk gives spherical links and trivial group in the closed four-colour table. Conversely the trivial group of a sphere forces the surface to be a disk. Thus the sphere condition is exactly \(\chi=1\). [Six-return surface presentation](when-the-six-return-diagram-reduces-to-a-surface.md)

It follows that \(y=ax\) is oriented noncrossing in the cyclic order \(ab\). Involutivity requires \(aya=y^{-1}\). Since \(a\) reflects the order, the resulting partitions are precisely the reflection-invariant noncrossing partitions. Their total count is classical. [Callan and Smiley, *Noncrossing Partitions Under Rotation and Reflection*](https://math.uaa.alaska.edu/~smiley/ncprr/NCPRR.pdf)

The invariant block through 0 contributes one fixed point to \(ay\). Every other invariant block contributes two, since composing the fixed-point-free reflection on its even cycle with one cycle step yields a reflection with two fixed vertices. Interchanged blocks contribute zero. Mark the \(s\) sites of the positive half belonging to invariant blocks, in order away from 0. In the marked subsequence the invariant blocks occupy consecutive intervals, the possibly empty first interval belonging to the block through 0. Otherwise a mark and its reflection separate two sites of another invariant block. The division between the initial interval and \(t\) further nonempty intervals gives \(\binom{s}{t}\) choices. Asymmetric blocks lie entirely on one open half, since a convex hull meeting the axis meets its reflected hull. They lie in single gaps between marks by the same separation argument. Independent noncrossing partitions in the \(s+1\) positive gaps determine the rest.

Writing \(C=1+zC^2\) for the Catalan series gives
\[
 \sum_m B_{m,t} z^m=C\sum_{s\ge t}\binom{s}{t}(zC)^s=z^t C^{2t+2}.
\]
Coefficient extraction gives the displayed formula. Its equivalent difference \(\binom{2m+1}{m-t}-\binom{2m+1}{m-t-1}\) telescopes over \(t\).

## Full symmetric image costs at most a polynomial factor

The number with natural image \(S_{2m+1}\) has logarithm \(m\log4+O(\log m)\), even restricting to one connector fixed point at odd \(m\), or three at even \(m\).

By Bertrand's postulate take an odd prime \(p=2h+1\) between \(L=\lceil\log_2(2m+2)\rceil\) and \(2L\) for sufficiently large \(m\). Prescribe the invariant block \(-h,\ldots,0,\ldots,h\) of \(y\). For even \(m\) also prescribe \(\{-m,m\}\) as a block. On the remaining \(k=m-h-\mathbf1_{2\mid m}\) positive sites take every noncrossing partition with all block sizes less than \(p\), and reflect it. This gives the required fixed points.

At least half the \(\operatorname{Cat}_k\) partitions qualify. The total number of blocks of size \(d\) among noncrossing partitions on \(k\) sites is \(\binom{2k-d-1}{k-1}\). Indeed marking such blocks with \(u\) in the root-block decomposition gives \(P=z((1-P)^{-1}+(u-1)P^d)\), where \(P=zC\) at \(u=1\). Apply Lagrange inversion to the coefficient of degree \(k+1\) and differentiate at \(u=1\). The expected number of blocks of size at least \(p\) is therefore \(\binom{2k-p}{k}/\operatorname{Cat}_k\le(k+1)2^{-p}\) for \(k\ge p\), and zero otherwise. [Arizmendi, *Statistics of Blocks in k-Divisible Non-Crossing Partitions*](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i2p47)

Raising \(y\) to the least common multiple of \(1,\ldots,p-1\) kills all other cycles and leaves a generator of the consecutive \(p\)-cycle \(c\). Multiplying \(c\) by the inverse of its one-step translate yields a three-cycle whose support contains two consecutive sites. Its cyclic translates have connected union of supports since they cover every consecutive pair. Such three-cycles generate the alternating group. In the induction, a triple meeting the old union in two points adjoins the new point by conjugation and inversion. For a triple meeting it in only \(u\), conjugate \((u,v,w)\) to \((u',v,w)\) with another old \(u'\). Their quotient has two old points and one new point. After adjoining that new point, the original cycle adjoins the other. Finally \(a\) is odd for odd \(m\), and \(x\) has \(m-1\) transpositions and is odd for even \(m\). Thus the image is \(S_q\). Since \(k=m-O(\log m)\), this lower count is within a polynomial factor of \(4^m\).

The exact total pertains to one retained pair on \(2q\) tetrahedra. The [universal retained pair](the-inverse-conjugate-slice-contains-every-sphere.md) has a different cycle structure. The [verifier](verify_reflection_sphere_slice.py) exhausts all involutions through 13 sheets and recognizes every table through seven sheets with Regina.
