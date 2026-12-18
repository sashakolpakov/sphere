# A single native return bounds all suppressions of the registered mother action

Use the mother \(M=\langle e,r,t\mid e^2=t^2=1,\ trt=r^{-1}\rangle\) and its right coset actions. For an action in which \(e\) acts freely and \(t\) exchanges the \(r\)-orbits in distinct pairs, let \(W\) be the group on those pairs presented by the signed \(te\)-cycle words. When \(\langle e,r\rangle\) is transitive and \(c(e)+c(r)+c(re)=d+2\), this is the quotient \(Q\) of the point stabilizer by all based first returns of \(r,er,te\). [First-return presentation](adding-corner-returns-in-the-modular-schreier-action.md)

**Theorem.** From any registrations and any sets of \(t\)-pairs suppressed in their degree-\(182k\) mother actions, the connected planar \(e,r\)-charts with \(Q=1\) give at most \(C^d\) simultaneous-conjugacy classes in surviving degree \(d\), for an absolute constant \(C\). The sets may vary independently at every owner and may include the distinguished darts. The estimate is uniform in the original degree.

**Quotient formula.** Suppress a union of complete paired \(r\)-orbits. The word group afterwards is exactly \(W/\langle\!\langle x:x\text{ is a suppressed orbit pair}\rangle\!\rangle\).

Indeed \(r,t\) restrict to the survivors and \(e'\) follows the alternating path through deleted darts to the next survivor. Hence \(te'\) is the first return of \(te\). Every surviving row is precisely the old row with the deleted letters erased, and a wholly erased row is empty. This is the presentation of the displayed quotient. In the degree-\(182k\) family, \(W=F(A_0,\ldots,A_{k-1})\). Deleting a full orbit pair with image \(A_i^{\pm1}\) for every \(i\) therefore gives \(W'=1\). The new \(e,r\)-orbits and their Euler count decide whether the identity transfers to \(Q'\). [Free-basis table](detaching-a-pair-of-darts-in-the-three-involution-mother.md) · [Suppression as first return](suppressing-trivial-letters-in-the-registered-mother-action.md)

### Marked edges in a mother action

Let \(e,r\) act transitively on \(d\) darts, with \(e,t\) fixed-point-free. Mark \(m\) undirected \(e\)-edges. Write \(c_A\) for the number of components after retaining all \(r\)-steps and only the unmarked \(e\)-edges. Write \(c_G\) for their number after additionally retaining all \(t\)-edges. Let \(h\) be the number of alternating \(e,t\)-circuits containing any marked edge, counting the two opposite traversals once.

**Component inequality.** If \(Q=1\), then

\[
                   c_A-c_G\le h .
\]

Orient the marked edges arbitrarily. Assign an independent free generator to each oriented marked edge and its inverse to the reverse traversal. Give every other transition identity displacement. This assignment respects \(e^2=t^2=1\) and \(trtr=1\), so displacements of loops define a homomorphism from the mother point stabilizer to a free group. Its image \(\Gamma\) is the group of displacements of closed walks in the full dart graph. The subgroup \(A\) uses only \(e,r\)-walks.

Contract each component of identity-displacement edges in the full graph. The resulting connected multigraph has \(c_G\) vertices and \(m\) edges. Every walk downstairs can be lifted by choosing paths inside the contracted components. The displacement map on the resulting graph's fundamental group is injective because different undirected edges have different names. Consequently \(\operatorname{rk}\Gamma=m-c_G+1\). The same calculation inside the connected \(e,r\)-graph gives \(\operatorname{rk}A=m-c_A+1\).

The first returns normally generate the point stabilizer when \(Q=1\), so their displacement images generate \(\Gamma^{\mathrm{ab}}\) after abelianizing. The paths basing the \(r,er\)-returns can be chosen entirely in the transitive \(e,r\)-graph, hence their images belong to the image of \(A\). An alternating circuit avoiding marked edges has identity displacement. The two \(te\)-traversals of a remaining circuit give conjugate inverse words after basing. Thus \(\operatorname{rk}\Gamma\le\operatorname{rk}A+h\). Substituting the two ranks proves the inequality.

**Counting consequence.** Fix \(D\). Consider the degree-\(d\) actions with \(Q=1\) and connected planar \(e,r\)-chart admitting such a marking with all \(c_A\) components of size at most \(D\). If the marking uses at most \(h\) alternating circuits, the number up to simultaneous conjugacy is at most

\[
                   C_D^d\, d^{O_D(h)} .
\]

Encode a rooted plane \(e,r\)-map and a subset of its \(e\)-edges. This costs exponentially many choices in \(d\). For example, a plane spanning tree, the counts of extra half-edges in its successive corners and their noncrossing matching outside the tree encode the map. The marked edges require one bit each. The marked map determines all \(c_A\) components. A final component that joins \(b\ge2\) of them uses \(b-1\) of the at most \(h\) mergers. Summing \(b\le 2(b-1)\) shows at most \(2h\) original components participate in any merger. Choose them in at most \(d^{O(h)}\) ways. They contain at most \(2Dh\) darts, so specifying \(t\) there uses at most \(d^{2Dh}\) choices. On every remaining component \(t\) must act internally, which costs at most \((D!)^d\) choices overall. This bounds all outputs even if an output admits several such markings. In particular, fixed \(D\) and \(h=O(d/\log d)\) suffice for an exponential bound.

### Application to the registered action

Owner \(i\) consists of pivot \(i\) and the packed visit at \(\pi(i)\), including the fourteen darts appended for \(P_i,Q_i\). Each owner contains 182 darts. All \(r\)- and \(t\)-steps stay within one owner. The only native \(e\)-edges that can change owner use the two exterior transitions between one physical interval and the next, namely \(\bar D_i\to B_i\) and \(\bar B_i\to D_{i+1}\) in the \(u\)-order. In fact \(e\) uses the identity, \(p\), and \(pu^{-1}\) in its three colour classes. Only \(u^{-1}\) uses these transitions. Every added \(e\)-pair belongs to its own \(P_i\) or \(Q_i\) walk. The displayed twelve-entry pivot segment and three-entry packed segment of the native \(te\)-row concatenate around the clock and use both boundary edges at each physical position. Thus **every inter-owner \(e\)-edge lies on one alternating \(e,t\)-circuit**. Fixed points of the registration may make some of these transitions internal to their owner. [Row and insertion formulas](detaching-a-pair-of-darts-in-the-three-involution-mother.md) · [Physical interval ends](suppressing-trivial-letters-in-the-registered-mother-action.md)

Suppress any union of \(t\)-pairs. The resulting \(r'\) is first return on the old rotations, \(t'\) is the restriction, and each new \(e'\)-edge traverses an alternating path beginning and ending with an old \(e\)-edge. Mark a new edge exactly when its path traverses an old inter-owner \(e\)-edge. Every unmarked edge, every \(r'\)-step and every \(t'\)-step remains within an original owner. Hence all components counted by \(c_A\) have at most 182 darts. All marked \(e'\)-edges are on the first return of the one old alternating circuit, so \(h\le1\). If there are any mergers, the component inequality permits only a single pair of the bounded components to merge. The counting consequence now proves the theorem with \(D=182\) in the actual surviving degree \(d\).
