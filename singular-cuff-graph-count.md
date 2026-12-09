# Counting singular graphs from the occurrences of their cuff walks

Let a connected simple subcubic graph on \(n\) vertices admit an independent family of simple circuits over a field \(K\), of codimension at most \(r\) in its cycle space. Let \(q\) bound \(\sum_C (|C|-6)_+\). The number of unlabelled graphs with such a witness is at most
\[
 C^n(r+1)^r(q+1)^{\kappa q},\qquad
 \kappa=\begin{cases}1/7&\text{if all lengths are at most seven},\\3/20&\text{if all lengths are at most eight}.\end{cases}
\]
The constant is absolute and independent of \(K\). For full span, the strongest coefficients of \(q\) are \(\kappa_7^*=3/8-5/(8\sqrt7)\) and \(\kappa_8^*=1/4-1/(4\sqrt6)\). In particular \(t_7(n)\le C^n n^{\kappa_7^*n/2}\) and \(t_8(n)\le C^n n^{\kappa_8^*n}\) for the normally generated cubic graph classes, since \(q\le(L-6)(n/2+1)\). These powers are on the cubic graph's vertex scale. The recoverable sphere reduction at cutoff seven has a linear change of size. [Full-span proof](#full-span-on-the-three-edge-connected-pieces) · [Previous bound with exponent \(q/6\)](branched-short-cycle-basis-count.md) · [Universal sphere reduction](seven-cycle-sphere-encoding.md)

## A quotient of the actual group

Use the peeled disk complex \(X_i\), its singular graph \(S\) of edges with multiplicity \(m_e\ge3\), and its normalized compact surface regions as in the previous bound. Each cuff of a region maps by a closed walk \(\gamma\) to one connected component \(S_c\). Form
\[
 Q_c=\pi_1(S_c)/\langle\!\langle\gamma:\gamma\text{ a cuff on }S_c\rangle\!\rangle.
\]
There is a surjection \(\pi_1(X_i)\twoheadrightarrow *_{c} Q_c\). Map the singular components to a wedge of presentation complexes for their respective quotients, contracting their spanning trees to its basepoint. Realize the cuff gluings by cylinders, which preserves homotopy type since the boundary inclusions in the regions are cofibrations. Based null homotopies of the cuff words extend the maps across their cylinders to the basepoint; map each remaining region constantly there. Base paths through the singular trees, the regions and the chosen vertical paths in the cuff cylinders map constantly, so the image contains each factor. [Surface normalization and recovery of \(X_i\)](branched-short-cycle-basis-count.md#counting-the-identifications-with-surface-regions-over-any-field)

For a simply connected disk witness the actual cuffs therefore normally generate each individual singular graph. For any witness, let \(\delta_c=\dim_K H_1(Q_c;K)\), the codimension of its cuff span. Then \(\sum_c\delta_c\le r_i=b_1(X_i;K)\). In the native seven-cycle construction a simply connected independent witness is available on sphere inputs. For each original meridian dual to a primal spanning-tree edge, omit the interior of one small face strictly inside that meridian disk. Before subdivision, deleting those original meridian disks gives a spine of the complement of an open ball. A punctured subdivided meridian disk retracts onto its outer boundary. Contracting the tetrahedron-splitting edges, subdividing the graph and refining disks preserve the homotopy type. Thus the resulting complex is acyclic and simply connected, and its short disk boundaries are independent over every field. Peeling and splitting the remaining disk components along unused graph edges preserve triviality of their groups by van Kampen. [Native cotree spine](native-cuff-free-product.md) · [Refined meridian disks](seven-cycle-sphere-encoding.md#assembly-size-and-inverse)

Decompose each oriented cuff walk into simple circuits by splitting repeated vertices and erasing backtracks. This can enlarge the span and uses each original occurrence at most once. In \(S_c\) select independent resulting circuits of number at least \(\beta(S_c)-\delta_c\). Each edge \(e\) occurs in at most \(m_e\) selected circuits, since every disk occurrence becomes exactly one cuff occurrence.

## Recovering a singular graph

In a cyclic component set \(b=\beta(S_c)-1\), \(D_c=\sum_{e\in S_c}(m_e-2)\) and \(E=|E(S_c)|\). Subcubic degree gives \(E\ge3b\). A spanning tree leaves at most half the total weight on its cotree for weights \(m_e-3\). Indeed, every subset of edges has size at most twice its graphic rank: in a connected component on \(v\ge4\) vertices use \(3v/2\le2(v-1)\); for \(v\le3\) use simplicity. A maximum-weight greedy tree takes a maximal forest at every positive weight level, so summing gives the assertion. The \(b+1\) cotree edges have total load at most
\[
          3(b+1)+(D_c-E)/2\le a_c+3,\qquad a_c=(D_c+3b)/2 .
\]

Restriction to the cotree is injective on the cycle space. A nonzero minor matches each of \(h\ge b+1-\delta_c\) independent selected circuits to a distinct cotree edge on it. Place the tree first and order the cotree uniformly at random. Each matched edge is last on its circuit with probability the reciprocal of the number of cotree edges on that circuit. The sum of these denominators is at most \(a_c+3\) by the per-edge bound. For \(h>0\) some order gives at least \(h^2/(a_c+3)\) successful matches. Install all other cotree edges as seeds. In increasing order each successful edge now has a path via the rest of its circuit. The total length of those circuits is at most \(\sum_{e\in S_c}m_e\le3D_c\). The decoder does not require storage of the long circuits. [Representative-edge argument](short-cycle-cubic.md#choosing-representative-edges-outside-a-spanning-tree) · [Variable-length queue](dual-cycle-basis-length-count.md#encoding-unlabelled-gluings)

The rooted plane tree, ports and marked seed ends cost \(C^{|V(S_c)|}\). Pairing \(2s\) marked ends costs at most \((2s)^s\), with value one at zero. Since \(s\le b+1\), the base of the seed power can be \(b+1\). All restorations cost \(\exp(O(|V(S_c)|+D_c))\) by the variable-length queue for bounded-degree graphs.

Let \(B=\sum_c b\) over cyclic components and \(D=D_i=\sum_{e\in G_i}(m_e-2)\). If \(\delta_c\le b\), set \(h_0=b-\delta_c\). For \(a_c>0\) we have \((h_0+1)^2/(a_c+3)\ge h_0^2/a_c\), since \(a_c\ge3b\). Use zero saving if \(\delta_c>b\) or \(a_c=0\). Cauchy–Schwarz, \(\sum\delta_c\le r_i\) and \(\sum a_c\le(D+3B)/2\) give combined saving at least \(2(B-r_i)_+^2/(D+3B)\), interpreted as zero at zero denominator. The extra seed power of one per component stays in its own local base, costing only \(C^{|V(S_c)|}\). Tree components are exponentially enumerable. Thus the combined cost for \(S\) is at most \(\exp(O(v_i+D))(B+1)^{P_2}\), where \(v_i=|V(G_i)|\) and
\[
                   P_2=B-\frac{2(B-r_i)_+^2}{D+3B}.
\]
The ordered sizes, seed counts and local budgets can be written in unary with total length \(O(v_i+D)\). For the fixed lengths at hand \(D=O(v_i)\).

## Combining the bounds

The earlier proof bounds the same records by \(\exp(O(v_i))(B+1)^{P_1}\), with
\[
 P_1\le\alpha B+(1-\alpha)(D/2+r_i-2B),\qquad\alpha=(L-6)/4 .
\]
This follows from its internal short-cycle codimension estimate \(4B+2U\le D+2r_i\). Also \(4B\le D\) and \(Q=D+6r_i\le q_i+6\), with \(q_i\) the surviving excess on this component. [Internal short-cycle estimates](branched-short-cycle-basis-count.md#short-cycles-inside-the-singular-graph)

Put \(X=B+r_i\). Then \(P_1\le (1-\alpha)Q/2-(2-3\alpha)X\) and \(P_2\le X-2X^2/(Q+3X)\). For the second inequality fix \(X,Q\) and increase \(y\) from zero to \(r_i\) with \(B=X-y,\ D=Q-6y\). While \(X>2y\), the derivative of \(P_2\) is \(-1+8u-18u^2\le-1/9\) for \(u=(X-2y)/(Q+3X-9y)\). Thereafter \(P_2=X-y\) also decreases. The zero-denominator endpoint follows by continuity.

When \(Q>0\), write \(x=X/Q\). The second expression divided by \(Q\) is the increasing function \(f(x)=x(1+x)/(1+3x)\). For \(L=7\) the first expression is \(3/8-5x/4\), equalling \(1/7\) at \(x=13/70\), where \(f(x)=1079/7630<1/7\). For \(L=8\) it is \(1/4-x/2\), meeting \(f(x)\) at \(x=1/5\) and value \(3/20\). Hence \(\min(P_1,P_2)\le\kappa Q\). The \(Q=0\) case has \(B=0\).

Since \(B\le D/4\) and \(Q\le q_i+6\), replacing the local base by \(q_i+1\) and dropping the additive six from the exponent costs \(\exp(O(v_i))\). Restore the region maps, their cuff paths, the incidence edges, unused connectors and initial collapses as in the previous proof; their combined cost is \(C^n(r+1)^r\). Multiplication and \(\sum_i q_i\le q\) prove the claim. The saving uses the cuff occurrence constraint already visible over a field. An exponential upper bound for all sphere inputs remains open.

## Full span on the three-edge-connected pieces

For \(r=0\) the coefficients of \(q\) can be replaced by
\[
 \kappa_7^*=\frac38-\frac{5}{8\sqrt7},\qquad
 \kappa_8^*=\frac14-\frac1{4\sqrt6}.
\]
The resulting whole-graph bounds are \(C^n n^{\kappa_7^*n/2}\) at seven and \(C^n n^{\kappa_8^*n}\) at eight. Every peeled \(X_i\) has \(r_i=0\), so the circuits selected from cuffs span the cycle space of each singular component.

Delete the bridges of \(S\), keep pure-cycle components separately and suppress the paths of degree-two vertices in the other bridgeless components. Assign each suppressed path's edge the minimum load of its constituents. A simple circuit uses the entire path whenever it uses any of it, so projected circuits respect the new loads and span. Closed loops in a bridgeless cubic core with more than one vertex are impossible since the third direction at such a loop is a bridge. The total of the excesses \(m_e-2\) cannot increase. Bridge attachments, path lengths and pure-cycle components have an exponential inverse by marking ports and using the bridge tree. Inside the original subcubic \(S\), distinguish the actual bridge ports from any degree-two subdivision sites which have no bridge. These are binary marks on the sites. [Bridge and series decomposition and its inverse](short-cycle-cubic.md#series-classes-in-a-bridgeless-cubic-graph)

Split a nontrivial maximal series class of \(s\) edges in a bridgeless cubic graph into its polygon of \(s\) components, closing each with a virtual edge. A parent simple cycle internal to a component stays there. A simple cycle using one series edge uses all of them once and projects to a simple cycle through the virtual edge in each child. The induced cycle-space projection onto each individual child is surjective, since a cycle using its virtual edge can be expanded around the polygon via paths in the other components. Full span therefore passes to every child. Assign to every new virtual edge the minimum load among the deleted series edges. Its projected cycle occurrences are bounded by that minimum, and replacing \(s\) old edges by \(s\) virtual edges cannot increase total excess. Select a full independent subset of the projections in each terminal atom. Its occurrences at each edge still obey the inherited load.

Writing \(b_A=\beta(A)-1\) in a terminal cubic atom, we have \(\sum_A b_A\le B\). Bridge deletion preserves the sum of cycle ranks and may create several cyclic blocks. Within a series split the atom orders add exactly and \(b_A=|V(A)|/2\) for cubic graphs, so it introduces no increase. Write \(D_A=\sum_{e\in A}(m_e-2)\); the preceding projection gives \(\sum_A D_A\le D\). The known inverse marks a tree of atoms and polygons, with the virtual ports distinguished inside each atom, and reads a cyclic order at each polygon starting at its parent. Its total cost beyond the unlabelled atom records and the restored bridge trees is exponential. The number of virtual ports and the sum of atom sizes are linear. [Detailed inverse](short-cycle-cubic.md#series-classes-in-a-bridgeless-cubic-graph)

For a three-edge-connected cubic atom with \(2b\) vertices (\(b=b_A\ge1\)), some distribution on spanning trees contains each edge with probability \((2b-1)/(3b)\). Indeed the corresponding constant vector has total weight \(2b-1\), and the three-edge cut condition bounds the internal edge count of every nonempty proper vertex set \(W\) by \(3(|W|-1)/2\); apply the spanning-tree polytope theorem. This also holds for the triple-edge atom. The full basis of \(b+1\) circuits in this atom has total length at most \(D_A+6b\). Some tree has total cotree occurrences at most \((b+1)(D_A+6b)/(3b)\). Matching its circuits to distinct cotree edges and taking a random order as before saves at least \(3b(b+1)/(D_A+6b)\) edges. Restorations charge at most \(D_A+6b\) in total length. The variable-length decoder therefore costs, up to a factor exponential in \(b+D_A\), at most
\[
                 (b+1)^{b-3b^2/(D_A+6b)} .
\]
Here the one extra power from the cotree size stays in the local base. The sum of these exponents is at most \(B-3B^2/(D+6B)\): apply Cauchy–Schwarz with \(\sum D_A\le D\), then use that \(z-3z^2/(D+6z)\) is increasing in \(z\ge0\). The zero case uses the continuous convention.

In the preceding comparison with \(P_1\), set \(x=B/D\) when \(D>0\). The new increasing curve is \(x(1+3x)/(1+6x)\). For \(L=7\) it meets \(3/8-5x/4\) at \(x=1/\sqrt{28}\); for \(L=8\) it meets \(1/4-x/2\) at \(x=1/\sqrt{24}\). Substitution gives the asserted constants. The proof uses full span on \(S\) before projecting onto the individual atoms.
