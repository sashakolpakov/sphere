# Orthogonal-plane spindle links: entropy, interface cost and a volume obstruction

The pairwise-linking decoder is sound and gives factorially many unmarked
link types. A different choice of Heegaard splitting cannot give a uniform
sub-\(n\log n\) triangulation for **all the exact great-circle links**: an
explicit arithmetic subfamily already has complement volume
\(\Omega(n\log n)\). This does not rule out a large cheaper subfamily, or
different links realizing the same linking matrices.

## The direct pairwise invariant

Write \(\mathbb R^4=P\oplus Q\) as two oriented orthogonal planes. Choose
distinct line directions
\[
 u_i=(\cos\alpha_i,\sin\alpha_i)\in P,\qquad
 v_j=(\cos\beta_j,\sin\beta_j)\in Q,
\]
with both angle lists increasing in \([0,\pi)\). For a permutation \(\pi\),
take the great circles
\[
 L_i=S^3\cap\operatorname{span}(u_i,v_{\pi(i)}).
\]
They are disjoint: an intersection of their two-planes would separately
give an intersection of two distinct lines in each orthogonal summand.
Orient \(L_i\) by its displayed ordered basis. The oriented linking number
of complementary two-plane circles is the sign of their four-dimensional
determinant, up to the single global ambient-orientation convention.
Consequently
\[
 \operatorname{lk}(L_i,L_j)
   =\epsilon\,\operatorname{sgn}\bigl((i-j)(\pi(i)-\pi(j))\bigr),
       \qquad \epsilon\in\{1,-1\}.
\]
This agrees with the spindle crossing-matrix formula in
[Bacher--Garber, §6.1](https://arxiv.org/pdf/math/0205245).

Add a first station which is first in both orders, so the source permutation
is \(1\oplus\pi\). Its component links every other component with the same
sign. Given any unlabelled, unoriented link in this family, try each component
as a pivot and orient the others to have positive linking with it. The
negative pairs among the remaining components recover a graph. For the
specified pivot this is the permutation inversion graph, up to complementation
if the ambient orientation is reversed. There are at most \(2(n+1)\) graph
types from one link, not \(n!\) choices of names.

The bound for unlabelled permutation graphs in
[Tsakalidis, Wild and Zamaraev, Theorem 2.4](https://link.springer.com/article/10.1007/s00453-022-01039-2)
therefore supplies \(\exp(n\log n-O(n))\) unmarked link types here too.
No completeness theorem for spindle isotopy is needed for this lower count.

## Why two cheap solid-torus pieces do not yet give a cheap sphere

Split \(S^3\subset\mathbb C^2\) along the Clifford torus
\(T=\{|z|=|w|\}\). In the solid torus \(|z|\ge|w|\), each \(L_i\) contributes
two diameter arcs in the meridian disks with \(z\)-angles
\(\alpha_i,\alpha_i+\pi\). Their diameter direction in the disk is
\(\beta_{\pi(i)}\). The other solid torus exchanges these roles.

Each side separately admits an \(O(n)\) mesh. Use one meridian level at each
arc, with a fixed disk fan rotated to its required diameter. Between
successive levels rotate the disk fan continuously and triangulate its
product in these moving coordinates. A bounded number of sectors handles
each rotation, so each slab has bounded cost. The diameters are retained
as actual edges.

However, this construction leaves \(2n\) full meridian circles in the first
boundary mesh and \(2n\) full meridian circles of the other solid torus in
the second boundary mesh. Their slopes on \(T\) intersect once. A literal
common refinement therefore has at least \(4n^2\) intersection vertices.
This is already true for the identity permutation, whose link itself has a
much cheaper Hopf description. The quadratic statement is only about these
two retained level meshes.

Thus the separate \(O(n)\) fillings do not price their simultaneous marked
interface. One must remove or replace the full-level traces, change the
splitting, or supply another relative construction. Relabelling the two
boundary meshes independently would erase the very permutation being counted.

## An exact-link obstruction which survives every splitting

For coprime \(p,q\) with \(q\) odd, let
\[
 D_{p/q}=\bigcup_{j=0}^{q-1}
 \{(r e^{2\pi i j/q},s e^{2\pi i p j/q}):r,s\in\mathbb R,\ r^2+s^2=1\}.
\]
These are members of the orthogonal-plane family. Reducing line directions
modulo \(\pi\) and reindexing by \(i=2j\bmod q\) gives the permutation
\(\pi(i)=pi\bmod q\).

The complement of \(D_{p/q}\) is a \(2q\)-fold unbranched cover of the
two-bridge knot complement \(S^3\setminus k_{p/q}\).
[Walsh, Lemma 3.7 and the preceding branched-cover construction, pp. 36--37](https://genevieve.walsh.math.tufts.edu/dissertationfinal.pdf#page=39).
The covering mechanism can also be checked directly: the free order-\(q\)
rotation
\[
 \phi(z,w)=(e^{2\pi i/q}z,e^{2\pi ip/q}w)
\]
and complex conjugation generate a dihedral action. Its reflection axes
are exactly the circles above. The quotient of each solid torus by
conjugation is a ball with two standard branch arcs; the lens-space gluing
gives the two-bridge branch knot. Removing the axes removes all isotropy.
Hence hyperbolic volume, when defined, multiplies by \(2q\).

Now take
\[
 \frac{p_k}{q_k}=[0;\underbrace{2,2,\ldots,2}_{k}],
                       \qquad k\ \text{even}.
\]
The denominators satisfy
\[
 q_0=1,\quad q_1=2,\quad q_k=2q_{k-1}+q_{k-2},
 \qquad p_k=q_{k-1}.
\]
Thus \(q_k\) is odd for even \(k\), the fraction is reduced, and
\(\log q_k=\Theta(k)\). The standard prime alternating two-bridge diagram
has \(k\) twist regions, each containing two crossings; for \(k\ge4\) it
is hyperbolic. Lackenby's volume estimate gives
\[
 \operatorname{Vol}(S^3\setminus k_{p_k/q_k})
                  \ge \frac{v_3}{2}(k-2).
\]
[Lackenby, Theorem 1](https://arxiv.org/pdf/math/0012185#page=1).
Therefore
\[
 \operatorname{Vol}(S^3\setminus D_{p_k/q_k})
       \ge q_k v_3(k-2)=\Omega(q_k\log q_k).       \tag{1}
\]

If a triangulated sphere has \(t\) tetrahedra and contains the link as a
one-dimensional subcomplex, a bounded derived subdivision and removal of
its derived regular neighbourhood give a triangulation of the compact
exterior with at most \(c_0t\) tetrahedra, for an absolute \(c_0\).
The relative fundamental chain bounds its simplicial volume, so its
hyperbolic volume is at most \(c_0v_3t\). Equation (1) forces
\[
                              t=\Omega(q_k\log q_k).
\]
This concerns arbitrary PL sphere triangulations, not just geodesic meshes,
and is unaffected by changing the Heegaard splitting or introducing more
handles. The finite arithmetic check gives
\((p_k,q_k)=(2,5),(12,29),(70,169),(408,985),(2378,5741)\)
at even depths two through ten.

## Remaining positive scope

The obstruction is one explicit sequence of exact link types. It does not
bound the number of cheaper spindle permutations, so it does not establish
an exponential sphere upper bound or invalidate a selected factorial source.
More importantly, pairwise linking numbers do not determine the exterior
of an arbitrary link. Replacing a spindle by another link with the same
signed linking matrix is still a legitimate lower-bound strategy and is
not constrained by (1). No sub-\(n\log n\) construction for a
factorial-sized family of those alternative realizations is proved here.

## A degree-two quotient retaining a permutation-graph source

There is a concrete alternative geometric target inside the spindle family.
Use equal angle lists in \(P,Q\), and let \(\pi\) be a fixed-point-free
involution. The orientation-preserving involution
\[
                  \tau(z,w)=(w,z)
\]
has a fixed great circle and exchanges \(L_i,L_{\pi(i)}\). In coordinates
\(a=(z+w)/\sqrt2,\ b=(z-w)/\sqrt2\), its quotient map is
\[
             (a,b)\longmapsto (a,b^2/|b|),
\]
with the second coordinate zero at \(b=0\). The quotient is \(S^3\), with
branch unknot \(A=\{b=0\}\). Each matched pair becomes one embedded
component \(J_{\{i,j\}}\).

For a pair \(i<j\), orient its two lifts by \(L_i\) in the original basis
orientation and by \(L_j\) in the opposite orientation. Indeed
\(\tau L_i(t)=L_j(\pi/2-t)\), so these orientations descend consistently.
The component \(J_{\{i,j\}}\) has linking number of absolute value two
with \(A\). One way to check this is that the linear projection of \(L_i\)
onto the \(b\)-plane winds once around zero, while the quotient doubles
its angle.

For two pairs \(i<j,\ k<l\), the ordinary branched-cover linking formula
gives
\[
 \operatorname{lk}(J_{\{i,j\}},J_{\{k,l\}})
   =\operatorname{lk}(L_i,L_k)-\operatorname{lk}(L_i,L_l).
\]
This can be seen by lifting a Seifert surface of one quotient component:
its full lifted boundary consists of its two oriented lifts; intersection
with a chosen lift of the other component counts the downstairs
intersection number. The displayed determinant formula makes the answer
zero for disjoint or nested endpoint pairs and \(2\epsilon\) when they
interlace. Thus the absolute linking graph of the \(J\)'s is exactly the
circle graph of the matching.

Each \(J\) is unknotted. Holding the mean of \(\alpha_i,\alpha_j\) fixed,
deform their half-difference within \((-\pi/2,0)\) to \(-\pi/4\).
The two lifted circles remain distinct, so their quotient stays embedded.
At the last parameter its quotient lies on a Clifford torus with one
coordinate winding once and the other twice: it is a \((1,\pm2)\) torus
unknot. This check is componentwise and makes no claim that the full
quotient link is an unlink.

Take \(r\) endpoints in each of two consecutive blocks and match across
the blocks by an arbitrary permutation. Their interlacement graphs
include all permutation graphs (reversing the second block exchanges
the usual agreement/inversion convention). The quotient links therefore
have \(\exp(r\log r-O(r))\) unmarked types, allowing at most \(r+1\)
choices for the branch-axis component. The readout uses only which
pairwise absolute linking numbers are zero or two.

Any triangulation of such a quotient sphere retaining \(A\) and the
\(J\)'s lifts across the degree-two branched cover at constant-factor
cost after a bounded subdivision. This gives an actual reduction to
unknotted components whose nonzero pairwise linking numbers are all two.
It does **not** yet give a cheaper triangulation of that quotient pair.
