# Large six-edge cuts preserve the short-cycle cutoff

Fix a cycle length cutoff \(L\). For counting connected simple cubic graphs whose cycles of length at most \(L\) normally generate the fundamental group, one may restrict to 3-edge-connected graphs with the following three properties.

* No cut of size at most four separates two cyclic sides.
* Every five-edge cut separating cyclic sides cuts off a pentagon.
* Every six-edge cut separating cyclic sides has a side on at most twelve vertices.

The exponential counting problem is equivalent on these two classes. More precisely, every input has a record consisting of an ordered list of terminal graphs of total order \(O(n)\) and \(O(n)\) bits. Graphs of bounded order may also occur in the list. All terminal graphs inherit the normal-generation condition. The same construction preserves spanning first homology over any chosen field. For either formulation, the new point is a length-nonincreasing closure of a six-edge cut with both sides large. The earlier [four- and five-edge cut proof](five-edge-cut-short-cycle-count.md) supplies the smaller cuts and the counting argument.

## The six-port metric

First perform the smaller reductions as needed. Suppose the current graph has the first two cut properties and a six-edge cut with both shores larger than twelve. Both shores are connected. Otherwise some cyclic component on a disconnected shore has at most three edges out, since a second component has at least three. Every shore of order greater than twelve has a cycle by the forest identity \(|\delta U|=|U|+2c(U)\). The six ports on a shore are distinct. Moving a vertex with two or more crossing edges across the cut gives a cut of size at most five with both sides larger than five and cyclic. Such a cut is impossible. Indeed a disconnected side with a cyclic component would have a cyclic cut of size at most two after accounting for a second component.

Let \(P\) be the six port vertices of one shore \(B\), and put \(W=B-P\). Each port has two edges within \(B\). Thus \(B[P]\) consists of \(h\) paths, counting isolated ports as paths. A cycle there would be an entire component of \(B\). Exactly \(2h\) edges go from \(W\) to \(P\). As \(|W|>6\), a boundary of size at most five around \(W\) is impossible. The same applies to \(W-w\) for each \(w\in W\), since \(|W-w|>5\) and the opposite shore remains on its other side. In particular \(h\ge3\). When \(h=3\), no \(w\) has two port neighbours, since then \(|\delta(W-w)|\le6+3-4=5\). When \(h=4\), no \(w\) has three port neighbours.

There is a four-vertex tree with six external ports, trivalent when those ports are included, and a map from \(B\) to the tree sending each external port to its assigned spot and every internal edge to an edge or a point. The assignment depends only on the following cases.

1. If every port path has at most two vertices, partition the ports into three pairs, keeping each adjacent pair together. Map each pair to a different leaf of the three-leaf star and map \(W\) to its centre.
2. If \(h=3\) and some port path is longer, concatenate the three path readings. Assign the six ports in consecutive groups of sizes \(2,1,1,2\) to the four vertices of a path in order. Adjacent ports have images at distance at most one. Two ports at distance two via another port have images at distance at most two by the same argument, and no two ports have a two-edge path through \(W\). This is a 1-Lipschitz map on the port set for the graph distance in \(B\).
3. The remaining port path sizes are \(3,1,1,1\). Name the long path \(x,y,z\). Send \(x,y\) to position zero and \(z\) to position one of a four-vertex path. The single neighbour of \(x\) in \(W\) meets at most one other port. Send that port to position two if it is a singleton, and otherwise choose any singleton for this position. Send the other two singletons to position three. No port at position zero is within distance two of a port at position three. Adjacent ports have images at distance at most one. Again the terminal assignment is 1-Lipschitz.

Each 1-Lipschitz assignment in a tree extends over all the vertices of \(B\). Given currently assigned \(p\), the allowed locations for a new \(v\) are the tree balls around their images with respective integer radii \(d_B(v,p)\). Any two balls intersect by the triangle inequality; pairwise intersecting subtrees of a tree have a common vertex. For the latter fact, root the tree and choose the deepest of the closest vertices of those subtrees to the root. This vertex belongs to every other subtree by considering a point of intersection. Extending one vertex at a time proves the assertion.

## Closure, reconstruction and the residual rank

Keep shore \(A\) and close it using the tree obtained from \(B\). The new graph is simple because the cut ends of \(A\) are distinct. It is cubic by the port counts. Every closed walk in the closure lifts up to homotopy by replacing each passage through the tree by a path in connected \(B\). The resulting surjection on fundamental groups takes walks to walks of no greater length. Repeat the construction independently for the other closure.

Both closures are 3-edge-connected. A cut of size at most two that leaves the entire tree on one side would lift to the same cut in the original graph. A nonempty cut side consisting entirely of tree vertices has at least three edges out. In the remaining case the tree is split. Choose its side with at most three assigned ports and let \(U\subset A\) be the nonempty old part of that side. At least one cut edge lies inside the tree, so in the original graph \(|\delta U|\le3+(2-1)=4\). Its complement contains the opposite cyclic shore. Hence \(U\) is a forest, necessarily on at most two vertices. Each of these vertices has at least two neighbours in \(A\). Since the graph is simple, at least two edges from \(U\) to \(A-U\) cross the closure cut. The internal crossing edge of the tree gives a contradiction.

At every node use the available smaller cyclic cuts first. If none is eligible, perform a six-cut just when both shores have more than twelve vertices. Stop at bounded order. For any of the cuts of size three through six, each child is smaller than its parent by at least two and the sum of child sizes increases by at most eight. The potential \((n-12)_+\) decreases by at least one across every split above twelve. Thus the number of splits and sum of terminal orders are \(O(n)\). Mark one distinct anchor on each four-vertex closing tree. The same tree of anchor pairs and bounded local reverse moves as for smaller cuts give exponential overhead, including the order in which later cuts of earlier trees must be undone. [Anchor reconstruction](five-edge-cut-short-cycle-count.md#reconstruction-with-linear-logarithmic-overhead)

For any field let \(r\) be the codimension of the short-cycle span of the input. The two closure cycle spaces restrict onto the same five-dimensional cut flow space. The joint image on ordinary cycle spaces has codimension five by equality of those flows, so after passing to residual spaces the two ranks satisfy \(r_A,r_B\le r\) and \(r_A+r_B\le r+5\). The corresponding bounds for the earlier smaller cuts give, over all terminal pieces,
\[
\sum_i (r_i-5)_+\le(r-5)_+ .
\]
This reduction applies also at cutoff eight, the [current comparison for sphere triangulations](short-cycle-core-reduction.md). The terminal six-edge interfaces on small shores are allowed in the target count.

## A small obstruction to metric tree closure

Consider the six-port shore given by a theta graph with three internally disjoint paths of lengths \(4,3,2\). Each internal path vertex has one external port. There is no length-nonincreasing closure by a trivalent four-vertex tree. In a star the three consecutive internal vertices of the longest path would all have to occupy the same leaf, which has only two slots. In a path the two ports at each extreme must give a \(K_{2,2}\) in the graph of terminal pairs at distance at least three. Writing \(p_1,p_2,p_3\) in order on the longest path, \(q_1,q_3\) on the middle path and \(q_2\) on the shortest, all oriented from the same theta endpoint, the only distant pairs are
\[
p_1q_3,\quad p_2q_1,\quad p_2q_2,\quad p_2q_3,\quad p_3q_1 .
\]
They form a tree. This is a local obstruction to extending the metric argument to all six-port pieces.
