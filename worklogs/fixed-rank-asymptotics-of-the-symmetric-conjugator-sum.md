# The symmetric conjugator sum at fixed graph rank

In the [universal inverse-conjugate slice](the-inverse-conjugate-slice-contains-every-sphere.md), let \(B_{n,r}\) be the number of connected sphere connectors on \(n\) tetrahedral components of graph rank \(r\), divided by the exact simultaneous relabelling factor \(12^{n-1}(n-1)!\). Let \(D_{n,r}\) include all connected planar connectors at that rank, before the final group test, with the same division. For each **fixed** \(r\ge0\),
\[
 B_{n,r}=\Theta_r\!\left((243/4)^n n^{r-3/2}\right),
 \qquad
 \frac{B_{n,r}}{D_{n,r}}=\Theta_r(n^{-r/2}).
 \tag{1}
\]
The source size here is \(n\). Forgetting the marking and colours gives triangulations with \(24n+2\) tetrahedra. The rank is the number of generators before the return words are imposed.

## An exact positive contribution uniform in both indices

Take a tree on \(n\ge2\) named tetrahedra. Choose \(r\) vertices and pair two spare faces at each in the unique phase giving a one-step return on that loop. Fold the other unused faces. All cotree letters now have individual singleton relators, independently of the tree and of every other phase. Conversely the paired loops and the labelled tree are intrinsic to each diagram in this stock. Its exact contribution for \(0\le r\le n\) is
\[
 M_{n,r}=\frac{36\,9^n}{n-1}\,3^{-r}\binom nr\binom{3n-2r}{n-2}.
 \tag{2}
\]
To see this, a vertex of tree degree \(d=j+1\) contributes \((4)_d\) face assignments. There are \(\binom{4-d}{2}\) ways to select faces for a loop there. In the Prüfer word the vertex occurs \(j\) times. Its factor, with \(t\) marking loops and \(x\) counting these occurrences, is
\[
 \sum_{j=0}^3\frac{(4)_{j+1}}{j!}x^j\left(1+t\binom{3-j}{2}\right)
 =4\left((1+x)^3+3t(1+x)\right).
\]
Extract \((n-2)![x^{n-2}t^r]\) in the product over the \(n\) vertices, multiply by \(3^{3n+1-2r}\) for the \(n-1\) tree edges and the \(2n+2-2r\) folded faces, and divide by the relabelling factor. At \(r=0\) this reproduces the full rank-zero sum. At each fixed \(r\),
\[
 \frac{M_{n,r}}{M_{n,0}}\sim\frac{1}{r!}\left(\frac{4n}{27}\right)^r .
\]
Stirling's formula on \(M_{n,0}\) now gives the lower half of the first estimate in (1).

Summing (2) over every rank gives \(\frac{36\,9^n}{n-1}[x^{n-2}]P(x)^n\), with \(P(x)=(1+x)^3+(1+x)/3\). The exponential rate of this subfamily per source tetrahedron is
\[
 9P(s)/s=69.3663737416756\ldots,\qquad 6s^3+9s^2=4,\qquad s>0 .
\]
Indeed \(sP'(s)=P(s)\). For probabilities \([x^j]P(x)s^j/P(s)\) on \(j=0,1,2,3\), the mean is one and the variance is positive. The lattice local central limit theorem gives order \(n^{-1/2}\) for the probability that the sum of \(n\) independent samples equals \(n-2\). Thus this rank summation, including ranks proportional to \(n\), has a finite base. The factor \(n^r\) has a concrete source and its prefactor matters when changing ranks.

## Why all sphere connectors obey the matching upper estimate

Use the unmarked groupoid generating function with coefficient \(B_{n,r}/(12n)\), equivalently divide the named count by \(12^n n!\). Marking restores precisely \(12n\). On the graph of tetrahedron components prune pendant trees and suppress degree-two vertices. For \(r\ge2\) the resulting connected kernel has degrees three and four, at most \(2r-2\) vertices, and at most \(3r-3\) edges. At fixed \(r\) it takes only finitely many values. Face and halfedge choices on this fixed kernel cost a constant depending on \(r\).

A planted decoration of one face can be one of three folds or a tetrahedron reached by that face with three independent planted decorations. Its generating function is \(A=3+zA^3\). The factor at a new tetrahedron is \(4\cdot3/12=1\) for its incoming face and registration. For a suppressed edge path there are initially three gluing phases. Each interior tetrahedron has two ordered path faces and two planted sides. Its enumerator including its outgoing phase is \(W=3z A^2\), since there are \(4\cdot3\) ordered path faces and twelve local relabellings. Thus an unrestricted edge path gives \(3/(1-W)\). At the dominant singularity \(\rho=4/243\), one has \(A(\rho)=9/2\), \(W(\rho)=1\), and \(1-W\) has a simple zero in \(\sqrt{1-z/\rho}\). This follows by expanding \(z=(A-3)/A^3\) at its quadratic maximum. The coefficients of \(A\) are positive at every size. The algebraic branch extends across the rest of the circle \(|z|=\rho\).

On a nonbridge kernel edge at least one strand must pass all the way along the subdivided path. Otherwise choose a spanning tree avoiding that edge. All closed return words have zero exponent sum on the corresponding cotree letter, since every entry comes back to the same end. The filled group maps onto \(\mathbb Z\). This necessary condition gives a *coefficientwise* bound on the generating function of a nonbridge path. Among the \(27^2\) ordered pairs of successive path steps with bare folds on their four side faces, 90 have zero through strands. Such a pair anywhere prevents all passage across the entire edge. In particular constrain consecutive disjoint pairs of steps from the start of each path. A majorant is
\[
 P_{\rm live}(z)=\frac{3(1+W)}{1-(W^2-90z^2)} .
 \tag{3}
\]
The subtraction removes 90 actual positive terms. At \(\rho\), the series \(W^2-90z^2\) is nonnegative coefficientwise and has value \(1-90\rho^2<1\). Hence (3) is finite there and analytic in the local square-root parameter. The [literal finite check](verify_fixed_rank_inverse_slice.py) traces the strand pairs and verifies the monogon phase used in (2).

If the kernel has \(b\) bridges, its sphere contribution is bounded coefficientwise by a constant times a product of its fixed vertex and planted factors, \(b\) unrestricted path factors, and (3) on all other edges. The bound is algebraic with no other singularities on the circle. For \(b\ge1\) the binomial coefficient estimate for its leading term \((1-z/\rho)^{-b/2}\) bounds the \(n\)th coefficient by \(O_r(\rho^{-n}n^{b/2-1})\). At \(b=0\) it is \(O_r(\rho^{-n}n^{-3/2})\) by its convergent square-root expansion. These estimates precede multiplication by \(12n\).

Delete all bridges of the kernel, and let \(p\) be the number of remaining connected components of positive rank. Their ranks sum to \(r\). On contracting these components, all other vertices of the resulting tree have degree at least three. For \(p\ge2\) there are at most \(p-2\) such vertices, so \(b\le2p-3\le2r-3\). If \(p=1\), a tree with any edge would have a leaf outside the positive-rank component, which is impossible. Hence \(b=0\). This proves the sphere upper bound for \(r\ge2\), and more precisely the bound
\[
 B_{n,r,p}=O_r\!\left(\rho^{-n} n^{p-3/2}\right) \quad(p\ge1).
 \tag{4}
\]
At fixed \(r\ge2\) the diagrams with a bridge-deleted component of rank at least two account for only \(O_r(1/n)\) of the sphere sum, by (1) and (4).

For \(r=1\) the core is a cycle of path steps, including loops and double edges. Distinguish a start and direction to upper-bound the unmarked series. Cutting there gives a sequence that must have a through strand for its sole generator to die. The same disjoint-pair bound (3) applies, up to a constant for the seam. Marking gives \(O(\rho^{-n}n^{-1/2})\). Rank zero follows directly from (2).

For the denominator of (1) the strand constraint is absent. For \(r\ge2\) each path gives \(3/(1-W)\). Connected cubic kernels attain \(3r-3\) edges at every such rank, for example a trivalent tree with a loop at each leaf. Any one contributes a positive constant multiple of the product of its vertex and path factors, with its fixed automorphism divisor. After marking, \(D_{n,r}=\Theta_r(\rho^{-n} n^{(3r-3)/2})\). For \(r=1\) the unmarked groupoid sum is \(\sum_{k\ge1}W^k/(2k)\) by distinguishing a start and direction in a \(k\)-cycle. Its logarithmic singularity gives \(D_{n,1}=\Theta(\rho^{-n})\) after marking. At rank zero every connector passes.

Equation (4) identifies where the fixed-rank estimate loses uniformity. A positive construction seeking an unbounded rate from the general sum must control the number of different successful cyclic components as their ranks increase. The exact tree stock (2) accounts for the entire order of growth separately at every fixed rank.
