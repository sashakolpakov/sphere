# Recording addresses at two poles of a sphere

The choice of a station in a large piece can survive a weld as the equality of two true vertices, one from each side. The following construction permits independent choices at two poles at the same time. The final section gives the multiplicity estimate that a repeated construction would need. It uses the number of original seed pieces and the size of each seed as separate parameters.

## A disk chart with two independent readouts

Start from the simplicial sphere \(C_3(a,b,V)*C_d(x_0,\ldots,x_{d-1})\). Write \(H=x_0\). Replace the ball \([a,b]*C_d\) by \(a*D\cup_D b*D\), where \(D\) is the triangulation of the polygon \(C_d\) by diagonals from \(H\). The two balls have exactly the same parametrized boundary. The seed now has \(2d+2(d-2)=4d-4\) tetrahedra. Every interior station \(x_i\), \(2\le i\le d-2\), lies on all four physical triangles \(Vax_i,Vbx_i,Hax_i,Hbx_i\).

Form a group of \(k\) seeds, of possibly different sizes, by opening the face \(VHx_1\) in each and cyclically sewing the resulting two-sided balls. One can perform the sewing as successive connected sums along the same triangular disk, so the group is a sphere. The edge \(VH\) is now common to the group. Around this edge the two directions for each seed, through its private \(a,b\), occur in a cyclic order independent of its unused station addresses.

For each seed take four different interior stations \(p_a,r_a,p_b,r_b\). For \(u=a,b\) use the three triangles
\[
               VHu,\qquad Vup_u,\qquad Hur_u .
\]
They form a disk with boundary \(VH r_u u p_u V\). In particular \(u\) is on the boundary and the two physical edges \(Vu,Hu\) are interior to the disk. Distinct disks meet just along the common boundary edge \(VH\). All chosen tips are private until the sewing. The union of the disks is collapsible, with a ball regular neighbourhood. Its slit complement is a ball in the sphere. More explicitly, away from the binding the cut is the ordinary cut along embedded disks; at the binding the circular link of the edge separates into sectors. At either endpoint the link of the pages is a tree in the vertex link, whose cut complement is a disk. This describes the native slit along existing faces without adding tetrahedra.

The boundary has two banks of each disk. They meet along the four-edge arc away from the binding, with consecutive banks connected in the rotation at \(VH\). This surface depends only on the ordered disks and their three-triangle parameterizations. Take two such groups with the same number of seeds and corresponding boundary order. Match their indexed pages and the corners \(V,H,u,p_u,r_u\). The result is a sphere of exactly the sum of the two input sizes. The sector order at the binding fixes which banks to identify. No equality between corresponding input seed sizes, distances to the tips, or distances between the two tips is required.

For a seed of degree \(d\ge7\), this allows \((d-3)(d-4)(d-5)(d-6)\) ordered address choices on **each** side. Distinct corresponding stations become one true vertex; each unused private station remains distinct. Only two output flags are needed to recover every address, even when the two groups have different lists of seed sizes.

In each group flag the original tetrahedron \(VaHx_1\) of its first seed. This orients the actual edge link at \(Vx_1\), starting on the \(H\) side of \(a\). The second weld misses \(x_1\). The contour still consists of blocks \(H,a_i,x_{i,2},b_i\), in the known cyclic bank convention of the first join. Thus the two flags recover both ordered lists of owners, the group-specific start vertex \(x_1\), and the first physical rim edge \(x_1x_{i,2}\) of each path. Identification of \(a_i,b_i\) across the two groups records which owners correspond.

Continue along the original rim from its current physical edge to its endpoint \(x\). An untouched station has one physical edge to each of its two owners \(a_i,b_i\). At a matched station, the edge to the owner of the page lies on its boundary and is identified across the weld. There are two separate edges to the other owner, one per donor. Thus the multiplicities are \(1,2\) in the order of the used and unused owner. Likewise \(Vx\) is single for \(p_u\) and double for \(r_u\), so the page role and the type of address are both recovered. These tests are applied only to \(x_2,\ldots,x_{d-1}\); the excluded fan ends never carry data.

Use the unused owner \(u'\) at a matched station and either owner at an unmatched one. The old triangle \(Vu'x\) in the correct donor is still intact. The incoming physical rim edge singles out its incident tetrahedron in that donor. Crossing the triangle gives the outgoing physical rim edge. This also works when consecutive matches produce parallel edges between the same true station vertices. Stop on returning to \(H\). Traversing each path reads its degree and its four offsets, and identifies the address pairs. In particular no mark is needed on any selected station, edge or seed after the weld. At total size \(N=\sum_{i=1}^{2k}(4d_i-4)\) and fixed ordered input lengths the unlabelled count is therefore at least
\[
        \frac{1}{(24N)^2}\prod_{i=1}^{2k}(d_i-3)(d_i-4)(d_i-5)(d_i-6).
\]
The two flags give the stated polynomial divisor. The geometric facts used by the inverse are the original edge-link blocks, the differently identified spokes, and an intact triangle leading to the next rim edge.

When \(p_u=r_u\) one instead obtains the disk \(u*\partial(VHp_u)\). Its centre \(u\) is interior and splits into two true vertices upon slitting. The asymmetric choice places \(u\) on the boundary and gives two independently readable stations on that page. The native check constructs both variants, cuts the actual face pairings, recognizes each open ball, matches every boundary triangle and its vertex order, and checks sphere recognition and the resulting station equalities. For the asymmetric case it also randomly relabels the tetrahedra and corners and decodes from the two flags alone. The asymmetric runs recover 4, 8 and 12 pairs at 84, 164 and 236 tetrahedra with unequal seed sizes. [Verifier](verify_two_pole_station_pages.py) · [Earlier change of pole](what-the-link-retains-in-a-capped-fan-weld.md)

## How much iteration suffices

Let \(B=2^J\) and give each of \(B\) indexed seed pieces \(d=4J\) cyclic addresses. Arrange the pieces as the leaves of a fixed balanced binary tree. Suppose the following geometric construction exists for unbounded \(J\).

1. The assembly and all rounds use at most \(K B J\) tetrahedra for a fixed \(K\). At the nodes of the tree there are altogether at least \(c B J\) writes for a fixed \(c>0\), each with at least \(h(J)\) distinguishable continuations given all earlier choices. For example, one independent choice per matched pair of bank centres at every level suffices if each level has at least a fixed positive multiple of \(B\) such centres.
2. In the final table one can recover the indexed station paths and the matched pairs from opposite children of each node, allowing at most \(\exp(C B J)\) different records per unmarked table. A fixed finite palette on all cells fits this allowance. Naming the \(B\) seed paths and choosing their cyclic origins and directions costs at most \(B!(2d)^B=\exp(O(BJ))\). The node of each pair is its two seed indices' least common ancestor. The order of the writes inside each node must be prescribed or recoverable within the same allowance.

These conditions imply
\[
 \max_{N\le KBJ} \log S_N
   \ \ge\ cBJ\log h(J)-O(BJ)-\log(KBJ+1).
\]
Indeed the continuation bound counts at least \(h(J)^{cBJ}\) completed records (or use the first \(\lceil cBJ\rceil\) decisions on each branch). Divide by the total inverse multiplicity and pigeonhole the size. Thus any \(h(J)\to\infty\) gives an infinite exponential growth rate. With \(h(J)\) of order \(J\), the count gives \(\log S_N/N=\Omega(\log\log N)\) along some sequence of sizes: use \(N\le KBJ\) and \(\log\log(KBJ)=O(\log J)\). A connector per seed at each level costs \(O(BJ)\) across the construction. An arbitrary forgotten permutation among \(2^j\) owners at each size-\(2^j\) node can instead cost \(\sum_{j=1}^J (B/2^j)\log((2^j)!)=\Theta(BJ^2)\). Also, if \(r\) left addresses and \(r\) right addresses come to share just one true vertex with no individually identified through-edges, there are up to \(r!\) compatible pairings at that node. The final vertex partition alone then need not determine the records.

The disk construction proves one such weld with many independent pairs. Each asymmetric page splits the two edges from its private pole to the common poles. Subsequent pages on those split edges need a common boundary chart and a way to identify which original stations they address. An all-depth construction with the stated budget and multiplicity is still missing.
