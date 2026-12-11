# Independent upper-corner trees and movable square heights on a cube

Write \(Q_r\) for the graph on subsets of \([r]\) with edges toggling one element. There are \(M=2^r\) vertices. A square has a unique largest vertex in the inclusion order. For every nonempty \(v\), independently choose a labelled tree \(L_v\) on the members of \(v\); a singleton has its one-vertex tree. Put in the square with top \(v\) and directions \(i,j\) exactly when \(ij\) is an edge of \(L_v\). Keep the entire cube graph.

## A large family with linear edge-cylinder cost

There are \(r2^{r-1}-2^r+1\) squares. Process vertices by decreasing cardinality. At \(v\), a leaf \(i\) of the current \(L_v\) gives a free edge \(v,v-\{i\}\) for the square of its incident tree edge. Squares owned by higher vertices have already gone. Remove the edge and square and prune the leaf. This leaves one descending edge at each nonempty \(v\). They form a spanning tree, so the square complex collapses to a point. All vertex-edge collapses can be postponed until the squares have gone.

The square set recovers every \(L_v\) in the original labelling. Cayley's formula gives exactly
\[
              \prod_{k=2}^r k^{(k-2)\binom rk}
\]
labelled square sets. Its logarithm is \((\tfrac12+o(1))Mr\log r\), by concentration of the binomial size around \(r/2\). Forgetting labels loses at most \(2^r r!\), the order of the cube graph automorphism group.

Let \(q_e\) be the number of squares using a physical edge. At least half of all these complexes satisfy \(\sum_e q_e^2\le 82|E(Q_r)|\). To see this, choose every \(L_v\) uniformly, and write \(v\) for the upper endpoint of edge \(e\) of direction \(j\), with \(k=|v|\). Its occupancy is \(X+Z\), where \(X\) is the degree of \(j\) in \(L_v\) and
\[
                  Z\sim\mathrm{Binomial}\bigl(r-k,2/(k+1)\bigr).
\]
Indeed the possible other owners are \(v+\{i\}\) for \(i\notin v\); the chance of tree edge \(ij\) there is \(2/(k+1)\). These trees are independent, including independence from \(L_v\). For \(k\ge2\) the Prüfer code gives \(X=1+\mathrm{Binomial}(k-2,1/k)\). Thus \(\mathbb EX\le2,\ \mathbb EX^2\le5\), also for \(k=1\) where \(X=0\).

For a uniform physical edge, \(C=k-1\) is binomial with parameters \(r-1,1/2\). Its binomial coefficients give
\[
    \mathbb E\frac1{(C+1)(C+2)}\le\frac4{r(r+1)} .
\]
The conditional mean \(\mu=2(r-k)/(k+1)\) of \(Z\) therefore satisfies \(\mathbb E\mu^2\le16\), \(\mathbb E\mu\le4\). In particular \(\mathbb EZ^2\le20\) and \(\mathbb E(X+Z)^2\le5+16+20=41\). Markov's inequality proves the claim. This keeps the full leading logarithmic count while paying only \(O(Mr)\) for all edge-cylinder strand permutations by the quadratic cylinder construction. The cost of realizing the vertex links remains a separate question. [Cylinder triangulations and the unmarked inverse](binomial-cube-scaffold-and-square-switches.md)

One structural constraint applies to any square scaffold \(X\) on \(Q_r\), \(r\ge2\). Its vertex links must all be connected if \(H_1(X)=0\). Remove a small open star of \(v\); the remainder is connected since it contains the connected graph \(Q_r-v\), and all truncated cells attach to it. The Mayer–Vietoris sequence for the remainder and the star maps \(H_1(X)\) onto \(\widetilde H_0(\mathrm{lk}_X v)\). The same proof works for any two-vertex-connected graph and a regular square complex on that graph.

## A spanning tree on the small cube for every large-cube edge

Split the coordinates into \(h\) hub directions and \(k\) other directions. A vertex is \((A,u)\in Q_h\times Q_k\). For each physical edge \(e\) of \(Q_k\), independently choose a spanning tree \(T_e\) of \(Q_h\). Use every cross-square \(f\times e\) for \(f\in T_e\). In each \(Q_h\) fibre over a base vertex take any square scaffold on the small cube whose squares collapse first to a spanning tree. Choose such a scaffold \(K\) on \(Q_k\), and for every \(s\in K\) of dimension two put exactly one copy at a hub address \(A_s\).

**Every choice of the heights \(A_s\), including choices made after seeing all the trees, gives a collapsible square complex.** Follow the square-collapse order of \(K\). When \(e\) is free for \(s\) in the remaining base, no other horizontal square still uses a copy of \(e\). Prune \(T_e\) towards \(A_s\): a leaf \(A\ne A_s\) allows the collapse of \(A\times e\) against the cross-square for its tree edge. Then collapse \(A_s\times e\) against the copy of \(s\). For the surviving base tree edges, prune their \(T_e\)'s towards arbitrary addresses. Remove the fibre squares by their own collapse orders. The remaining graph consists of a tree in each fibre with one joining edge for each edge of the base tree, so it too is a tree. The physical squares recover the individual \(T_e,K,A_s\) in the labelled product, and the same single cube automorphism bound applies to forgetting labels.

A convenient independent stock chooses the parent of each nonempty \(A\subseteq[h]\) by deleting any one member of \(A\). There are
\[
           B_h=\prod_{a=1}^h a^{\binom ha},\qquad
           \log B_h=(1+o(1))2^h\log h
\]
such monotone trees. If the base and fibre scaffolds are upper-corner scaffolds and all heights are empty, the product belongs to the first family. At a vertex with nonempty hub address, each downward nonhub direction attaches as a leaf to its selected downward hub; the downward hub directions carry the fibre tree. There are \(B_h^{k2^{k-1}}\) independent assignments, of logarithmic rate \((\tfrac12+o(1))\log h\) per \(2^{h+k}(h+k)\) when \(h\to\infty\) and \(k/h\to\infty\), before the cube automorphism loss.

At \(A\) of size \(a\), its degree in a uniform monotone \(T_e\) is \(\mathbf1_{a>0}+\mathrm{Binomial}(h-a,1/(a+1))\). For uniform \(A\) its second moment is bounded by an absolute constant: the same binomial-coefficient estimate gives \(\mathbb E[h^2/(a+1)^2]\le8\). The extra horizontal contributions at the copies of \(e\) have sum \(q_e(K)\), so their squares have sum at most \(q_e(K)^2\) for any height choices. Consequently a stock with linear total squared occupancy on the **nonhub** cylinders retains at least half the assignments if the base scaffold has linear total squared occupancy; apply Markov to the independent tree contribution before assigning any heights.

At a fixed base vertex \(u\) and nonhub direction \(j\), the complete pattern of cross-square incidences throughout the hub fibre is just the tree \(T_e\) of the one base edge in direction \(j\) through \(u\). Its pattern agrees at the other end of the same base edge. This permits common type orders on the ends of hub cylinders. If all horizontal squares use the empty address, each such fibre also has one chart containing the vertex link of \(K\). A generic stable grouping of its \(k\) direction sites by their complete tree types can cost \(O(k(1+\log B_h))\) at that chart. Although it occurs on a \(2^{-h}\) fraction of vertices, this displayed cost has the same scale as the data entropy. The flexible-height collapse removes the requirement to use that one chart; it does not yet price the resulting registrations below their entropy.

[Combinatorial collapse and incidence checker](verify_upper_corner_cube_trees.py)
