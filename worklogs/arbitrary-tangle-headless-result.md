**The tube construction has a linear-size chart, but its cheap closure is not a ball.** This failure persists after dropping the page-tangle isotopy requirement.

Let \(T\) be a compatible sparse triangulation of \(\partial(D\times I)\), with \(O(n+k)\) triangles. Retain each endpoint and its product framing using a bounded-size disk neighbourhood. No unused station levels need cross other ports.

Start with the collar
\[
C=(\partial(D\times I))\times[0,1].
\]
For each prescribed pair, attach a separate 1-handle \(D^2\times[0,1]\) to the two endpoint disks on the inner boundary. Its core, extended radially through the collar, gives the required proper arc. Specify each foot map using the endpoint’s product coordinates. These are explicit disk attachments; the handles and collar admit \(O(n+k)\) tetrahedra containing all the arcs as edge subcomplexes.

Call the result \(H\). Its outer boundary is the required marked sphere, its inner boundary is a genus-\(n\) surface, and
\[
\pi_1(H)=F_n.
\]
Thus far this is a fully paid chart, but not the requested ambient block.

The tempting constant-cost closure is particularly easy to audit. On each handle take its belt circle
\[
\mu_a=\partial D^2\times\{1/2\}.
\]
Attach a 2-handle along a small annular neighbourhood of each \(\mu_a\), using the surface product coordinates. Compressing along all these circles makes the inner boundary a sphere, which can be capped at linear cost.

**Nevertheless, the resulting manifold is not a ball.** Every \(\mu_a\) already bounds the cocore disk in \(H\). Consequently these 2-handles impose trivial relations:
\[
\pi_1\bigl(H\cup_{\mu_1,\ldots,\mu_n}\text{2-handles}\cup B^3\bigr)=F_n.
\]
In particular, its first homology is \(\mathbb Z^n\). Having made the remaining boundary spherical did not cancel the handles.

There is a precise repair, with a precisely identifiable unpaid cost. On the inner sphere before attaching the 1-handles, choose mutually disjoint bridge arcs \(\beta_a\) joining the paired foot boundaries and avoiding every other foot. Such bridges exist: successively cutting a punctured sphere along an arc joining two distinct boundary components keeps it connected. Combine each bridge with one longitudinal passage over its handle to obtain an attaching circle \(\lambda_a\). These circles satisfy
\[
|\lambda_a\cap\mu_b|=\delta_{ab}.
\]
Attaching along their surface annuli gives genuine geometric 1–2 handle cancellations. Capping the remaining inner sphere therefore produces a ball, with the prescribed outer attachment maps unchanged. The retained core arcs need not represent the original page tangle.

Let \(X\) count crossings of the bridge traces with the inner copy of \(T^{(1)}\), in transverse position. Subdivide at those crossings and triangulate the resulting planar regions. The collar, handles, attaching annuli and final cap then have total cost
\[
O(n+k+X).
\]
This includes the complement and all attachment refinements.

The missing step in this candidate is therefore **a choice of disjoint cancellation bridges whose paid overlay satisfies**
\[
X\le \varepsilon(k)n+B(k),
\qquad \varepsilon(k)=o(\log k).
\]
Their mere existence does not give this estimate. Nor can \(B(k)\) absorb an unbounded cost per additional station: amortization requires the displayed bound uniformly as \(n\to\infty\) for fixed \(k\).

This is an obstruction to the cheap belt-circle closure, not to arbitrary knotted or braided ball tangles. I have not proved the required bridge estimate or another sublogarithmic chart. **No gain and no counterexample follows.** No project files were modified.