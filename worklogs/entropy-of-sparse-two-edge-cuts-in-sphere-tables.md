# Entropy from a sparse set of dual two-edge cuts

For a flagged one-vertex sphere let \(k\) be the number of classes of tetrahedra under inseparability by a dual two-edge cut. A dual with \(k=1\) is four-edge-connected. Write \(q_n\) for its flagged count and \(\Lambda=\limsup q_n^{1/n}\). Let \(a_n(\eta)\) count all flagged one-vertex spheres with \(k-1\le\eta n\), and put \(A(\eta)=\limsup a_n(\eta)^{1/n}\). In the finite-growth alternative, as \(\eta\downarrow0\),
\[
        \log A(\eta)=\log\Lambda+\eta\log(1/\eta)+O(\eta).       \tag{1}
\]
The coefficient of the logarithmic gain is one. The lower bound counts actual triangulations with independent choices of attachment faces. The upper bound accounts for the ambiguity of undoing every repair move. All sizes count original tetrahedra.

## Creating a prescribed number of classes

On a flagged four-edge-connected one-vertex parent of size \(n\), choose any \(j\) distinct physical faces out of its \(2n\) faces. Open each face and insert the fixed slit of a three-vertex four-edge-connected sphere of size four on an embedded triangular face containing all three vertices. Its two boundary triangles are ordered and it has no interior vertex; the flagged parent supplies canonical bank and corner orders. Insertion is a relative ball replacement in the parameter tetrahedron even if the host face is folded. The sphere still has one true vertex. [Folded-face insertion proof](closed-sphere-cores-and-unrestricted-triangular-insertions.md#insertions-on-folded-faces-of-highly-connected-dual-graphs) · [Four-tetrahedron donor](closing-a-chain-of-sphere-blocks-by-one-lune.md#two-choices-in-a-single-host)

Every inserted piece attaches across exactly two dual edges. Internally its dual is the donor dual with one edge removed, so every internal cut has at least three crossings. The old tetrahedra are still mutually inseparable by a two-cut: any three edge-disjoint paths between original vertices lift, using one separate inserted piece for each replaced path edge. Thus the classes are precisely the parent and the \(j\) donors. The root flag identifies the parent class. Unpair each donor at its two exterior banks; its boundary chart on three distinct vertices determines the old host pairing. The entire subset of chosen faces is recovered. This gives at least
\[
                         q_n {2n\choose j}
\]
flagged one-vertex spheres at size \(n+4j\) with exactly \(j+1\) classes.

For small fixed \(\eta>0\) take \(j=\lfloor \eta n/(1-4\eta)\rfloor\). The constraint \(j\le\eta(n+4j)\) holds. Taking roots along sizes approaching the block rate gives
\[
 \log A(\eta)\ge (1-4\eta)\log\Lambda
  +2(1-4\eta)\,H\!\left(\frac{\eta}{2(1-4\eta)}\right),
\]
where \(H(p)=-p\log p-(1-p)\log(1-p)\). The right side has the expansion in (1).

## Undoing all repairs at their actual locations

The [lune promotion](promoting-duals-by-vertex-preserving-pachner-moves.md#one-lune-per-merger-and-a-direct-simultaneous-inverse) makes the dual four-edge-connected using \(j\le k-1\) lunes, without removing any original tetrahedron or changing the old vertex count. Let \(m=n+2j\) and mark the \(2j\) added tetrahedra. Their induced dual subgraph has at most \(j\) connected components. At birth the two tetrahedra of each lune are joined. If a later lune opens a face of a path through marked tetrahedra, its two new tetrahedra replace that old dual edge by a path all of whose internal vertices are marked. Every former marked component remains connected by marked paths.

Given a flagged output with \(m\) tetrahedra, mark one tetrahedron in each of these components. Since \(j<m/2\), the number of possible root sets is at most \((j+1)\binom m j\). From these roots the union of the marked components can be described at further cost \(C^j\). For example, scan component roots in the order of the rooted table and specify a subset of the four adjacent facet occurrences at each discovered chamber as the next breadth-first discoveries. There are \(2j\) discovered chambers. For each marked tetrahedron record the two local routes and the two triangle maps of the simultaneous inverse. This needs a fixed alphabet per marked tetrahedron. Following the routes from old face banks recovers the original tetrahedra, pairings and flag. The parent and all its slots can thus be read at once. For some absolute \(C\), the count of inputs at size \(n\) with \(k-1\le\eta n\) is bounded by
\[
             \sum_{0\le j\le \eta n}q_{n+2j}C^j\binom{n+2j}{j}.
\]
For \(L>\Lambda\), \(q_m\le K_LL^m\). Taking roots, bounding the binomial by its entropy bound, and letting \(L\downarrow\Lambda\) gives
\[
 \log A(\eta)\le (1+2\eta)\log\Lambda
   +\eta\log C+(1+2\eta)H\!\left(\frac{\eta}{1+2\eta}\right).
\]
This proves (1). In particular, if the one-vertex rate is finite, the full one-vertex rate strictly exceeds \(\Lambda\), and families with \(k-1=o(n)\) have rate at most \(\Lambda\). The unrestricted exponential alternative remains equivalent to that for the four-edge-connected one-vertex blocks.

## A quantitative target for the lower bound

One can now state precisely how much inverse ambiguity a different promotion would need to save. Suppose that for every sufficiently small fixed \(\eta>0\) the attached family in the first construction can itself be promoted to flagged one-vertex blocks with \(n+O(j)\) tetrahedra. Assume the implicit size constant is uniform in \(\eta\) and that, given an output, the number of ordered original inputs (flagged parent and subset of \(j\) faces) is at most
\[
       \exp\!\left((1-\gamma)j\log(n/j)+O(j)+o(n)\right)
\]
for a fixed \(\gamma>0\), where \(j=\lfloor\eta n\rfloor\), the constant in \(O(j)\) is uniform, and \(o(n)\) may depend on fixed \(\eta\). Then the unrestricted sphere count is superexponential. Indeed at a finite \(\Lambda\) the number of possible outputs across these sizes is at most \(\exp((n+O(j))\log L+o(n))\) for any \(L>\Lambda\). Comparing to \(q_n\binom{2n}{j}\) along the block limsup and then letting \(L\downarrow\Lambda\) forces \(\gamma\eta\log(1/\eta)\le O(\eta)\) for every small \(\eta\), which is impossible. More generally, if the inverse bound is \(\exp(j\log(n/j)-j\,g(n/j)+O(j)+o(n))\), *any* function \(g(x)\to\infty\) suffices by the same comparison. A saving of \(j\log^*(n/j)\) would suffice. The available promotion proves the estimate with the full positional term; an unbounded saving per occupied site has not been established.
