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

## A single registration for cubic transports

When \(a^3=b^3=1\), the one-subgroup image \(H=\langle T,d,e\rangle\) has index six in \(C_3*C_3\). In the partial graph returned by the one-triple fold, the \(a\)-paths are \(3,1,0\) and \((5,2,4)\), the \(b\)-paths are \((0,2,3)\) and \((5,1,4)\). Complete each of these paths to a triangle. The missing edge spells the inverse of the two-edge path between the same vertices once the cubic laws are imposed, so no subgroup element is added by this completion. All transitions are now defined. The two permutations of the six cosets, in this certificate's path convention, are
\[
                         (0\ 3\ 1)(2\ 4\ 5),\qquad (0\ 2\ 3)(1\ 4\ 5).
\]
They satisfy both cubic laws and preserve the coset action of the three original words, proving exact index six.

For any subgroup \(H\) of finite index \(r\) in a two-generator mother group, a given action of \(H\) on \(n\) packets with \(o\) orbits has at most \(n^{2ro}\) extensions. For a mother generator \(x\), use \(H_x=H\cap x^{-1}Hx\). It has index at most \(r\) in \(H\), and hence at most \(ro\) packet orbits. Knowing the \(x\)-image of one representative per orbit specifies \(x\), because conjugation by \(x\) on \(H_x\) is a prescribed map into \(H\).

This remains effective for \(s_3=|\operatorname{supp}(a^3)|+|\operatorname{supp}(b^3)|\). First register the original full \(T\) and its two Catalan factors. Replace all generator cycles with length other than one or three by fixed points. This changes the values of the three fixed-length words at \(O(s_3)\) packets, using at most \(C^n(1+s_3)^{C(s_3+1)}\) choices for the three corrected permutations. The corrected \(T\) has at most \(1+O(s_3)\) cycles. Apply the index-six extension count to the corrected action and then restore the omitted cycles on their specified supports. The entire inventory is bounded by \(C^n(1+s_3)^{C(s_3+1)}\), since \(n^j\le e^n j^j\) for \(1\le j\le n\). Thus even sparse defects in both cubic laws permit only exponential growth when \(s_3=O(n/\log n)\).

## An order-four generator with a second transport of varying order

Let \(k_4(b)\) be the number of cycles of \(b\) with length divisible by four, counting each cycle once regardless of its length. Put \(s=|\operatorname{supp}(a^4)|+k_4(b)\). The full planar pencil has inventory at most \(C^n(1+s)^{C(s+1)}\), with an absolute \(C\).

Use the raw triples of signs \(++,-+\). Their folded joint graph has the following seven rows, again in column order \(a,a^{-1},b,b^{-1}\). A dash is a missing germ.

| vertex | \(a\) | \(a^{-1}\) | \(b\) | \(b^{-1}\) |
|---:|---:|---:|---:|---:|
|0|1|2|3|–|
|1|4|0|5|6|
|2|0|4|6|5|
|3|6|5|4|0|
|4|2|1|–|3|
|5|3|–|2|1|
|6|–|3|1|2|

The image of this subgroup has index at most four in \(\langle a,b\mid b^L=1\rangle\) for every \(L\) indivisible by four. Indeed the \(b\)-cycle \((1,5,2,6)\) has return length dividing \(\gcd(4,L)\) in the coset action. Consequently \(1=2\) and \(5=6\), and their \(a\)-transitions give \(0=4\). All four remaining classes have outgoing edges of all four labels. This proof applies for arbitrarily large \(L\).

On the original named sheets the two signed baselines are \(T\) and \(a^4T\). As above the four factors can be recorded in \(C^n(1+s)^{C(s+1)}\) ways. From each cycle of \(b\) counted by \(k_4(b)\) remove one point and fix it separately, shortening the remaining cycle to odd length. The new \(b'\) differs from \(b\) on at most \(2k_4(b)\) sites, and its order \(L\) is indivisible by four. Specify the changed values of the six word actions, at \(O(k_4(b))\) sites in each, and the order \(L\). The latter can be recorded by the cycle-length partition of \(n\) at exponential cost. The corrected original \(T\) still has at most \(1+O(k_4(b))\) cycles. The index-four extension count recovers \((a,b')\), and the sparse correction recovers \(b\), giving the asserted bound. In particular \(a^4=1\) is compatible with this exponential estimate even when \(b\) has unbounded order and \(O(n/\log n)\) long cycles divisible by four.

## Closure under arbitrary two-factor page readings

The obstruction to enlarging the first chart by aligning another page holds for *every* baseline word in the subgroup \(H=\langle T,d,e\rangle\). Suppose \(1\ne W\in H\) and \(W=XY\), where each of \(X,Y\) is an arbitrary \(F(a,b)\)-conjugate of a nonzero integer power of \(u\) or \(v\). Then \(X,Y\in H\). This also covers reversing the rotations of either colour in a known plane tree, whose product again gives a full clock, and reading a new two-factor page from it.

The eight-vertex graph of the quaternion kernel \(K\) in the table above is \(K_{4,4}\). Its shores are \(\{0,5,6,7\}\) and \(\{1,2,3,4\}\). The single-triple folded graph embeds as the full \(K_{2,4}\) on hubs 2 and 3 and all four opposite vertices, with root 0. This follows by following its six vertices from the root in the two fold tables. Collapsing this connected subgraph gives \(K/\langle\!\langle H\rangle\!\rangle_K=F_6\), and extending a spanning tree of the subgraph to the full graph exhibits \(H\) as a free factor of \(K\).

Name the oriented edges from hub 1 to vertices \(5,6,7\) by \(1,2,3\), and those from hub 4 to the same vertices by \(4,5,6\). Contract both edges to 0 from the remaining hubs. In this free quotient the eight cyclic lifts of each word have the following conjugacy classes, recorded up to inverse. Letters in a tuple multiply in path order. The empty word is shown as a dash.

| start | \(u\) | \(v\) |
|---:|---|---|
|0| \((-3)\) | \((-2)\) |
|1| \((-2,1)\) | \((-5,4,-1,2)\) |
|2| \((-6)\) | – |
|3| – | \((-3,1)\) |
|4| \((-5,2)\) | \((-5)\) |
|5| \((-5,4)\) | \((-6,4)\) |
|6| – | – |
|7| \((-6,4,-1,3)\) | \((-6,3)\) |

Each empty entry comes from a square entirely contained in the \(K_{2,4}\). The other twelve entries are distinct up to cyclic conjugacy and inversion, and each is a primitive element since some letter appears exactly once. The table reads off the eight-vertex transitions without a search for possible conjugators.

Now \(X,Y\in K\). If both have nontrivial images in the free quotient, their images multiply to the identity. Uniqueness of roots in a free group and the table imply they come from powers of the same oriented square with opposite exponents, up to conjugation in \(K\). Thus \(Y=gX^{-1}g^{-1}\) for some \(g\in K\). The group \(D=\langle X,g\rangle\) is nonabelian because its commutator \(W\) is nontrivial. It is free of rank two. The subgroup \(H\cap D\) is a free factor of \(D\), by restricting the free splitting of \(K\) to \(D\). It contains \(W=[X,g]\). A proper nontrivial free factor of a free group of rank two is generated by a primitive element, whose nontrivial powers have nonzero abelianization. This forces \(D\le H\).

In the remaining case \(X,Y\) both project trivially. Each is conjugate into \(H\) by the empty entries of the table. In the tree for the splitting \(K=H*F_6\), each fixes a unique vertex since edge stabilizers are trivial. Two elliptic elements with distinct fixed vertices have hyperbolic product, whereas \(XY=W\) fixes the vertex of \(H\). So both elements have the same fixed vertex, and it equals the vertex of \(H\) because \(W\ne1\). This proves the closure statement.
