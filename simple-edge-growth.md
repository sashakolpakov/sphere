# Random priorities at simple edge circuits

Let \(T\) be a generalized triangulation of a connected closed 3-manifold with \(N\) tetrahedra. A primal edge is simple here if its cyclic walk in the dual multigraph visits each supporting tetrahedron once. Loops and length-two circuits consisting of distinct parallel dual edges are allowed. Write \(G\) for the number of simple primal edges and \(d_e\) for the length of the circuit of a simple edge \(e\).

For a paired face \(f\), let \(q_f\) be the probability that \(f\) is last on at least one simple edge circuit containing it, in a uniformly random ordering of the paired faces. Then
\[
 q_f\ge \frac12\sum_{e:\,f\text{ on the simple circuit of }e}\frac1{d_e}.
\]
If \(N>72\) and at least one of these simple edges has \(d_e\le12\), the right hand side can be increased by \(1/1100\).

## One-face inequality

Two simple edge circuits have no common turn at a tetrahedron since an unordered pair of its face occurrences determines exactly one local tetrahedral edge. For circuits of length at least two, their common face-pair edges therefore form a matching. A simple dual loop cannot share its face pairing with another simple primal edge. Each paired face meets at most three of the simple circuits.

For one incident circuit of length \(a\) the probability is \(1/a\). For two, write \(a\le b\). Their union has size at least \(b+a/2\). Inclusion–exclusion and
\[
 \frac1{b+a/2}\le\frac13(1/a+1/b)
\]
give \(q_f\ge (2/3)(1/a+1/b)\).

For three circuits, write their lengths as \(a\le b\le c\), let \(u_{ij}\) be pairwise union sizes, and let \(u\) be the triple union size. The difference between \(\sum_i1/d_i\) and the last-face probability is \(\sum_{i<j}1/u_{ij}-1/u\). It increases as any pair or triple intersection increases, along a line segment interpolating between attainable values and the proposed upper caps \(a/2,a/2,b/2,a/2\) for the three pair intersections and the triple intersection. Indeed, the pair derivatives are \(1/u_{ij}^2-1/u^2\), the triple derivative is \(1/u^2\), and \(u\ge u_{ij}\) throughout the segment since this holds at both endpoints.

Consequently the excess over \(\frac12(1/a+1/b+1/c)\) is at least
\[
\frac12(1/a+1/b+1/c)
-\frac2{a+2b}-\frac2{a+2c}-\frac2{b+2c}+\frac2{a+b+2c}.
\]
Multiply by \(2abc(a+2b)(a+2c)(b+2c)(a+b+2c)\) and put \(b=a+x,\ c=a+x+y\). The resulting polynomial has positive coefficients on its 24 nonzero monomials. Its terms include \(39a^5x+30a^5y\), and it vanishes at \(x=y=0\). Thus the excess is positive unless \(a=b=c\).

If the three lengths are equal, attaining the continuous triple cap requires an even common length \(a\) and a matching of size \(a/2\) in all three circuits. This matching covers every visited tetrahedron. At each of these tetrahedra the three cycles use one common face and three distinct other faces, by uniqueness of local turns. No dual edge can leave these tetrahedra. Thus equality is possible only if \(N=a\).

To get the stated margin when \(a\le12\), first consider \(c\ge6a\). The first two circuits already give excess at least \(1/(12a)\) over the three-circuit baseline. For \(c<6a\), use the integer caps \(\lfloor a/2\rfloor,\lfloor a/2\rfloor,\lfloor b/2\rfloor,\lfloor a/2\rfloor\). Decrease the last cap by one if \(a=b=c\) is even, by the connectedness argument and \(N>72\). The same derivative argument applies to these caps. The minimum excess with \(2\le a\le12,\ a\le b\le c<6a\) is \(217/222300>1/1100\). [Exact algebra and finite check](verify_simple_edge_growth.py)

## Summation and counting

The total lengths of all primal edge walks is \(6N\). At least \((G-6N/13)_+\) simple edges therefore have length at most 12. Choosing one incident face for each such edge marks at least a third as many faces. Summing the one-face bound yields
\[
 \sum_f q_f\ge K_*:=G/2+(G-6N/13)_+/3300 .
\]
These last-face witnesses have an open track connecting the two paired face occurrences in the partial boundary multigraph. They give distance-one choices. For any fixed priority order on labelled face occurrences, a designated distance-one step has at most three partner choices, and every other step has at most \(4N\). A random order of the \(4N\) occurrences induces a uniform order of the \(2N\) complete pairs by taking each pair's earlier occurrence. Since the mean number of distance-one steps is at least \(K_*\), at least a \(1/(2N+1)\) fraction of the priority orders give \(\lfloor K_*\rfloor\) or more such steps. Marking that many steps costs at most \(2^{2N}\). Face maps cost at most \(6^{2N}\). Finally a connected isomorphism class has at least \(24^N N!/(24N)\) labelled presentations.

It follows that the number of connected closed triangulations with \(N\) tetrahedra, \(V\) vertices and \(B=N+V-G\) nonsimple primal edges is at most
\[
 e^{O(N)}N^{\,N-G/2-(G-6N/13)_+/3300}.
\]
For \(B\le N/10000\) this is at most \(e^{O(N)}N^{(1/2-1/10000)N}\). The estimates use either orientability. For simplicial triangulations, independence at individual faces gives the stronger coefficient in [Random face priorities and edge stars](priority-exposure.md).
