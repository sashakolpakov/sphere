# Three signed registrations of the quaternion pencil

Consider the [two-face quaternion pencil](the-four-neighbour-group-of-the-two-face-quaternion-pencil.md) of packet degree \(n\). Products act rightmost first. Put
\[
 u=ab^{-1}a^{-1}b^{-1},\quad v=ba^{-1}b^{-1}a^{-1},\quad
 p=b^{-1}a,\quad T=a^{-2}b^{-2},\quad
 d=a^{-2}p^2,\quad e=(ab^{-1})^{-2}a^2 .
\]
The page condition says that \(vu\) is a full cycle and \(c(u)+c(v)=n+1\). The first condition also makes \(T\) a full cycle because it is cyclically conjugate to \(vu\).

For a choice \((\epsilon,\nu)\in\{1,-1\}^2\), denote by \((T_{\epsilon\nu},d_{\epsilon\nu},e_{\epsilon\nu})\) the words obtained by substituting \(a^\epsilon,b^\nu\) for \(a,b\). With all three permutations given at their original packet names, any three distinct signed triples determine the two transports up to at most \(n^2\) possibilities.

## The finite-index subgroup

In the free group \(F(a,b)\), send \(a,b\) to the quaternion generators \(i,j\). All twelve signed words lie in the kernel. Any three distinct triples generate the entire kernel, and their nine words are a free basis. For an explicit fold certificate, start with the bouquet of nine word loops and identify equally labelled outgoing edges whenever they have the same origin, including inverse edges. For each of the four choices of the omitted triple the resulting outgoing table in column order \(a,a^{-1},b,b^{-1}\) is

| vertex | \(a\) | \(a^{-1}\) | \(b\) | \(b^{-1}\) |
|---:|---:|---:|---:|---:|
|0|1|2|3|4|
|1|5|0|6|7|
|2|0|5|7|6|
|3|7|6|5|0|
|4|6|7|0|5|
|5|2|1|4|3|
|6|3|4|2|1|
|7|4|3|1|2|

Completeness gives index eight, equal to the index of the known containing kernel. The folded graph has rank nine. Since the initial bouquet also has rank nine, every elementary fold preserves rank and is a homotopy equivalence. Two triples can only generate an infinite-index subgroup, since they have at most six generators and a finite-index subgroup contained in this kernel would have rank at least nine. The [free-word checker](verify_raw_sign_subgroup_of_quaternion_pencil.py) performs the four folds.

Call the kernel \(K\). Its packet image is transitive since \(T\in K\). For a fixed registered action of \(K\), conjugation by each of \(a,b\) prescribes an automorphism of this action. Once the image of a single named packet under \(a\) is specified, equivariance determines its entire permutation by transitivity. The same holds for \(b\), proving the claimed extension count.

## Aligning the other page

Merely aligning the rotated baseline can discard the extra registration. Write \(\theta=(a^2p)^{-1}\). In the abstract free group one has
\[
 \theta T_{-+}\theta^{-1}=e^{-1}T^{-1}d,\qquad
 \theta d_{-+}\theta^{-1}=d,\qquad
 \theta e_{-+}\theta^{-1}=d^{-1}T e T^{-1}d.
\]
These are direct word reductions, also verified by the checker. Thus the aligned second triple lies inside the first subgroup \(\langle T,d,e\rangle\). Its folded based graph has six vertices and eight undirected edges, with missing outgoing labels, and consequently has rank three and infinite index. The finite-index reconstruction uses signed triples on the common original packet set.

## A counting consequence for sparse fourth powers

Let \(s=|\operatorname{supp}(a^4)|+|\operatorname{supp}(b^4)|\). The number of full planar pencils up to common conjugacy at fixed \(n,s\) is at most
\[
                              C^n(1+s)^{C(s+1)}
\]
for an absolute constant \(C\). In particular the whole range \(s=O(n/\log n)\) has exponential inventory before imposing the native finiteness test.

Fix the packet names by the cycle \(T\) and a marked origin. In the sign choices \(++,-+,+-\) the three baselines are \(T,a^4T,Tb^4\). Specifying both fourth powers on their named supports takes at most \(C^n(1+s)^s\) choices. All three baselines then have at most \(s+1\) cycles because multiplication by a permutation of support \(s'\) changes the number of cycles by at most \(s'\).

In each signed triple, the factorization \(d(d^{-1}T)=T\) has factors cyclically conjugate to the corresponding signed \(u,v\). For \(e(e^{-1}T^{-1})=T^{-1}\) they are cyclically conjugate to signed \(u^{-1},v^{-1}\). Inverting either input generator only changes each of the two original cycle types by conjugation or inversion. Consequently each factorization has defect sum \(n-1\), with \(\delta(w)=n-c(w)\), for all three triples.

Here is a uniform count at a fixed named baseline \(P\) with \(k\) cycles. If \(AB=P\) and \(\delta(A)+\delta(B)=n-1\), the orientable bipartite map of \((A,B)\) has \(o\) components, \(k\) faces, and total genus \(g\) satisfying \(2g+2(k-o)=k-1\). Its unlabelled maps of total size \(n\) can be recorded in \(C^n(4g-1)!!\) ways, including choices of component sizes. A tree and dual tree per component reduce the remaining edges to a pairing of \(4g\) ends, with exponential cost for all the plane forests and dart marks. The named face assignments cost at most \(k!\) and their cyclic origins at most the product of their lengths, which is exponential in \(n\). This determines the two factors on the original packet names. Hence the number of possible first factors is at most \(C^n(1+k)^{Ck}\). Apply this count to the six signed factorizations, then the \(n^2\) extension bound for the common registered kernel action. [Tree and dual-tree count](an-exponential-bound-near-involutive-full-cycle-barbell-readings.md#encoding-the-defects) · [Related sparse-square packet bound](three-packet-transports-over-the-quaternion-barbell.md#erasing-a-sparse-set-of-long-transport-cycles)
