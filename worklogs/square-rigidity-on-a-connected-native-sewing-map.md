# A native sewing is determined by its square and one edge image

Fix a connected bipartite rotation map on $m$ edges, with plus and minus rotations $A,B$. Its native sewings satisfy $sBs^{-1}=A^{-1}$. For every permutation $r$ of the edges,
$$
 \#\{s:sBs^{-1}=A^{-1},\ s^2=r\}
       \ \leq\ |C(A)\cap C(B)|\ \leq\ m .
$$
Indeed each such $s$ also satisfies $sAs^{-1}=rB^{-1}r^{-1}$. Two solutions therefore induce identical conjugations on both $A$ and $B$, so their quotient centralizes both. Connectedness says that $\langle A,B\rangle$ acts transitively on the edges. A commuting permutation is determined by the image of any specified edge. The bound applies to every relator group and allows arbitrary cycle lengths. [Native rotation and sewing convention](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition)

In particular suppose $s=w s_0$, where the seed exchanges the two coordinated bank actions by $s_0 w s_0^{-1}=w^{-1}$. Then $(w s_0)^2=s_0^2$. All such registrations on this fixed map together number at most $m$. More generally, for a fixed reference $r_0$ the number with $s^2$ differing from $r_0$ at exactly $L$ positions is at most
$$
             |C(A)\cap C(B)|\,\binom mL\, d_L ,
$$
where $d_L$ is the number of derangements of $L$ letters, with $d_0=1$. This counts the possible permutations $r_0^{-1}s^2$ by their exact support. Summing to $L$ gives at most $m(L+1)m^L$. Consequently $L=O(m/\log m)$ allows only an exponential number of registrations. A stock of size $\exp(\delta m\log m)$ with fixed $\delta>0$ requires some squares to differ from any prescribed reference on at least $(\delta-o(1))m$ positions. For $r_0=1$, these positions are exactly the slots in relator cycles longer than two. The earlier compression construction fixes the square of a separate site permutation while the underlying return maps vary. Its factorial family of square roots consequently does not satisfy this fixed-map hypothesis. [Square test in the varying compression construction](star-permutations-square-controls-the-joint-compressions.md)

A component bound can be sharper for a fixed exceptional set $D=\operatorname{supp}(s^2)$ of size $L>0$. Keep each directed $B$ step, and keep the directed $A$ steps with both endpoints outside $D$. Let $c$ be the number of components of this partial rotation system, forgetting directions to take components. Its target system keeps every $A^{-1}$ step and the $B^{-1}$ steps with both endpoints outside $D$. Since $s(D)=D$, the sewing is an isomorphism of these two partial systems with the two directed step labels exchanged. Indeed $sB=A^{-1}s$, and if $e\notin D$ then $s B^{-1}s(e)=Ae$. Hence $Ae\notin D$ exactly when $B^{-1}s(e)\notin D$, and in that case $s(Ae)=B^{-1}s(e)$.

Each component contains an element of $D$ or a good edge position whose outgoing $A$ step was deleted. To see this for a component disjoint from $D$, connectedness of the full system gives an incident deleted step. Follow its good run around the $A$ cycle to the last good position of the run. The analogous target positions form a set of at most $2L$ elements, comprising $D$ and the good positions stepping into $D$ under $B^{-1}$. Choose one such distinguished position in each source component. After assigning its target component, its image determines the rest by propagation along the two available step labels and their inverses. If the target components contain respectively $p_1,\ldots,p_c$ distinguished-position candidates, the number of sewings is at most
$$
                 c!\prod_{j=1}^c p_j\ \leq\ c!\,2^{2L-c}.
$$
Each $p_j$ is positive and $\sum_j p_j\leq 2L$. If the source and target have different component counts there are no sewings. For native valences two and three, splitting an $A$ star with $d$ slots, $j$ of them bad, adds at most $\min(j,d-1)$ components because its remaining good slots stay connected. Thus $c\le1+L$. Without distinguished positions one also has the direct bound $m^c$ for a specified $D$, giving $\binom mL m^{1+L}$ after choosing $D$. All these bounds concern registrations on one fixed map. They leave open the number of successful sphere registrations with extensively varying squares.
