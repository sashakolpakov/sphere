# Counting native short-disk complexes by their heavy arcs

In the [native geometric class](native-seven-cycle-rotations.md), the bounds improve to
\[
 C^n(n+1)^{54n/1871}\quad(L=7),\qquad
 C^n(n+1)^{28n/403}\quad(L=8).
\]
Here a connected simple subcubic graph on $n$ vertices has a selected binary cycle basis of length at most $L$, its disk complex has an orientable three-dimensional thickening, and after free-edge peeling the used edge multiplicities are two, three or four. The four-sheet edges form a matching with endpoint multiplicities $(3,3,4)$. The same bounds hold under an $S^3$ embedding. That part of the class still contains recoverable linear-size encodings of every sphere. These graph-size estimates do not improve the bound in the original tetrahedron count by rescaling.

## Two counts of one component

Work in a peeled disk component $X_i$, with zero binary homology and independent disk boundaries. Let $S$ consist of the edges of multiplicity at least three. For a component $S_c$, let $t_c$ count its four-sheet edges, $s_c$ its vertices of used multiplicities $(3,3,2)$, and $u_c$ its vertices with just two used directions, both of multiplicity three. Put $D_c=\sum_{e\in S_c}(m_e-2)$, and let $U_c$ be the codimension of its internal cycles of length at most $L$.

There are no degree-one vertices of $S$. Its degree-three vertices are the $2t_c$ endpoints of four-sheet edges. Thus
\[
 \beta(S_c)=t_c+1,\quad E_3(S_c)=2t_c+s_c+u_c,\quad D_c=4t_c+s_c+u_c.
\]
If $t_c=0$, the component is a circle and has an exponential graph and three-track count. Assume $t_c>0$.

The [uniform short-cycle count](singular-cuff-graph-count.md), applied to an internal short family of rank $t_c+1-U_c$, gives
\[
 C^{|V(S_c)|}(t_c+1)^{\alpha_Lt_c+(1-\alpha_L)U_c},
 \qquad \alpha_7=1/7,\quad\alpha_8=3/10.
\]
The family's excess is at most $(L-6)(t_c+1-U_c)$. Constant extra powers remain in the local base and are absorbed exponentially. If $U_c=t_c+1$, use the tree-and-extra-edges code instead. The global region-incidence tree supplies cuff-start slots and walks at exponential total cost; their length on this component is at most $3D_c$.

An alternative count of the entire component and its unordered cuff walks is
\[
 \exp(O(D_c))(t_c+1)^{a t_c},\qquad a=6/19.
\]
Take a handlebody neighbourhood of $S_c$ and attach two-handles along all its actual cuffs, which are disjoint on that boundary. The resulting manifold $W_c$ has group a quotient of \(\pi_1(X_i)\), by killing all cuffs at this component and all other component groups. Thus $H_1(W_c;\mathbf F_2)=0$ and its boundary components are spheres. The graph with all cuff disks is its embedded spine, with at most $3D_c$ attaching occurrences.

Resolve the four-sheet edges by the native theorem's two local moves. The resulting simple polyhedron has zero first homology, although second homology need not vanish. Normalizing its regions and collapsing its singular components gives a quotient whose first homology contains the homology of the incidence graph and every capped region. Hence that incidence graph is a tree and all capped regions are spheres. A piece without singular locus has a planar-map code. Cap every cuff on each remaining singular component. Its compact orientable manifold again has zero first homology and spherical boundary. A component with $j>0$ true vertices gives a generalized homology-sphere triangulation with exactly $j$ tetrahedra; a circular component uses the three-track code. The sum of these $j$'s is at most $t_c$.

The bound $C^j(j+1)^{6j/19}$, followed by the ordered region-tree inverse, proves the alternative estimate. Original cuff identities, marked disk interiors, subdivisions and inverse resolutions have $O(D_c)$ cell occurrences and exponential marking cost. Products of the tetrahedron factors are bounded by $(t_c+1)^{a t_c}$. This argument includes a four-sheet resolution which splits the old singular component. Under an original $S^3$ embedding the local capped manifolds are spheres, but their weaker homology-sphere count suffices.

Mix the two encodings independently on different original $S_c$'s. A face-table record orders incidences by its numbered cuff list. A graph-only record uses ordered start slots at its numbered vertices and reads each walk from its paired region boundary. The other nodes are planar region maps. The rooted incidence tree and these local orders account for every pairing, including high-valence nodes, at linear total length. Thus the effective component exponent is
\[
 p_c=\min\{a t_c,\ \alpha_Lt_c+(1-\alpha_L)U_c\}.
\]

## Counting heavy segments of mixed disks

A disk lying entirely on $S_c$ is pure. Its boundary belongs to the internal short-cycle span, and the pure boundaries are independent. There are at most $t_c+1-U_c$ such disks, of total perimeter at most $L(t_c+1-U_c)$.

Every other passage along $S_c$ lies in a maximal segment of heavy edges. At each vertex counted by $s_c$, local turn counts are two between the heavy directions and one from each heavy direction to the double edge. Precisely two heavy-to-double transitions occur there, and none at the other vertices. The number of heavy segments of mixed disks on this component is therefore exactly $s_c$. Each has length at most $L-1$. Counting all heavy side occurrences gives
\[
 10t_c+3s_c+3u_c\le L(t_c+1-U_c)+(L-1)s_c.
\]
Consequently
\[
 D_c\ge5t_c+\tfrac73U_c+2u_c-\tfrac73\quad(L=7),
 \qquad
 D_c\ge\tfrac92t_c+2U_c+\tfrac74u_c-2\quad(L=8).
\]
A disk may have several heavy segments and meet several components; each segment is charged at its own endpoints.

## Optimization and recovery

At seven the two terms in $p_c/t_c$ meet at $U_c/t_c=23/114$. The ratio of their minimum to $5+(7/3)(U_c/t_c)$ increases up to that crossing and decreases thereafter. Its maximum is $108/1871$. At eight the crossing is $U_c/t_c=3/133$, and the ratio with denominator $9/2+2(U_c/t_c)$ has maximum $28/403$. Hence
\[
 p_c\le\tfrac{108}{1871}(D_c+7/3)\quad(L=7),\qquad
 p_c\le\tfrac{28}{403}(D_c+2)\quad(L=8).
\]
Absorb each additive constant as a fixed power of that component's own base $t_c+1$. Replace the remaining bases by $D_i+1$, where $D_i=\sum_cD_c\le q_i+6$ by the peeled curvature inequality. Absorb the additive six separately on each disk component. Region maps, unused bridges, inverse moves, selected short faces and reverse peeling have exponential total cost, as in the native theorem.

Finally \(\sum_iq_i\le(L-6)(n/2+1)\), proving the stated exponents. This improvement uses homology and geometric compatibility; it does not use a new estimate for normally generated groups.
