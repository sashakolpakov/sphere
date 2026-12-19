# Cyclic layers of positive returns in the cubic power comparison

Let \(L\ge2\). Fix permutations \(s_i\) of \(m\) names indexed by \(i\bmod L\). Assume the differences \(s_i^{-1}s_j\) generate a transitive group and
\[
                      \sum_i |s_{i-1}s_i^{-1}|=2m-2,
\]
where bars count transposition length. Choose arbitrary permutations \(H_i\) on the same names. Write \(W(P;z)\) for the positive words along all cycles of \(P\), starting an arrow at \(k\) with label \(z_k\). The following is a full native group of the [cubic power comparison](one-moving-edge-type-and-three-turns-in-the-cubic-mother.md), with \(m\) letters in each of \(L\) layers:
\[
 W(s_i H_i^{-1};z_i),\qquad W(s_{i-1}H_i^{-1};z_i),\qquad
 W(H_iH_{i+1}^{-1};z_i^{-1}z_{i+1}) .                              \tag{1}
\]
The product of label arrays in (1) is pointwise and ordered. The original cubic graph has \(6mL\) vertices. At a fixed anchor there are at most exponentially many readings per graph, uniformly in \(m,L\).

In particular **constant** \(H_i=H\) leaves only \(m\) letters, with systems \(W(s_iH^{-1};z)\) for all \(i\). The following construction realizes every full \(H\) by storing \(2m-2\) layers. Later we give an exact binary rank condition when grouping layers, which detects a cost of simultaneously performing some of the splits.

## The three-block cover

Use left-to-right path words in this section, taking ordinary function composition for arrays on the names throughout. On three blocks take \(d=(0\,1\,2), j=(1\,2)\). Choose identity transports on the first two forward \(d\)-arrows and \(A\) on the last. On \(j\) take a fixed-point-free involution \(C\) at 0 and \(B,B^{-1}\) on the \(1\leftrightarrow2\) branch. The fibre mother after choosing the two-edge tree is \(F(A,B)*\langle C\mid C^2=1\rangle\).

The vertex rotation \(\tau=j d^{-1}\) in path order has native returns \(B\) at 1 and \(C A^{-1} B^{-1}\) on its two-block circuit. The power comparison is \(\tau^2 d^3\) in the same convention. It fixes all base blocks, with words there equal to \(C A^{-1}B^{-1}A,\ B^2 A,\ B^{-1} C\), in block order. These five words give the entire list on the fibre. If the connected map with vertex cycles \(B\) and edge pairing \(C\) is planar, filling \(B,B^{-1}C\) makes its whole graph group trivial. Indeed after filling the \(B\)-cycles it is its ordinary graph, and \(B^{-1}C\) fills its face walks. A spanning tree and complementary face tree give successive eliminations. Consequently all \(B,C\) arrows may be set to one, leaving a separate letter on every \(A\)-arrow.

## The layer construction

Use \(2mL\) fibre sites on two shores, each of the form \((k,p)\) with phase \(p\bmod L\) and name \(k\). Let \(B\) advance the phase on both shores, and pair left \((k,p)\) under \(C\) to right \((s_p k,-p)\). The anchor is connected by the transitivity assumption. It has \(2m\) vertex cycles, \(mL\) edges and \(\sum_p c(s_p^{-1}s_{p-1})\) face cycles. The last formula follows by taking the second return of \(B^{-1}C\) to the left shore at phase \(p\). The length equality in the hypothesis is its planar Euler equality.

Set \(A\) to send phase \(p\) to \(p-2\) on both shores, transporting the names identically on the left and by \(a_p\) on the right. Put
\[
                    h_p=a_p^{-1}s_{2-p},\qquad H_i=h_{2-i}.
\]
These choices permit every prescribed \(H_i\). The \(B^2A\)-returns pin every left \(A\)-label. On the right write \(z_{2-p,k}\) for the \(A\)-label at \((k,p)\). Starting each circuit just before \(A\), the same returns at phase \(p\) give \(W(a_p;z_{2-p})\).

Invert and cyclically rotate the \(C A^{-1}B^{-1}\) family to use \(A C B\). This walk alternates shores. From the right, the two-step return keeps the phase \(p\) and sends the name by \(s_{1-p}s_{2-p}^{-1}a_p\), reading just the initial right label.

For the final family conjugate the starting site by \(A\). The site permutation now follows \(D B^{-1}\) where \(D=A C A^{-1}\) in path order. The involution \(D\) pairs left \((k,j)\) to right \((h_p k,p)\) for \(p=4-j\). Starting on the left and writing \(u=h_p k\), the next right site is \((u,p-1)\), and the following left site is \((h_{p-1}^{-1}u,j)\). In the original unrotated return the two \(A\) letters at that left step therefore give \(z_{2-p,u}^{-1} z_{3-p,u}\); the other step uses only pinned left letters. Successive names \(u\) advance by \(h_p h_{p-1}^{-1}\). Relabelling \(i=2-p\) proves (1).

The rotation graph has \(6mL\) darts, hence the cubic realization has \(6mL\) vertices. Inverting it up to exponential cost uses the previous result and a marking of the three blocks. The prescribed two \(d\)-tree arrows identify their fibres. The choice of the two shores is a bitmap; marking one origin per \(B\)-cycle costs at most \(L^{2m}\). Right names can be synchronized with the left via one phase of \(C\) and the known \(s\) at that phase. Any ambiguity fixing the anchored \(B,C\) generators is bounded by their transitive centralizer, of size at most \(2mL\). This controls readings also when \(L\) varies.

## Split counts and the exact binary test for constant transports

Write \(R_i=s_iH^{-1}\) and \(c_i=c(R_i)\). Form the subspace \(V_i\subset\mathbb F_2^m\) of functions constant on the \(R_i\)-cycles. Its basis of indicator vectors is the binary row system at this phase. The number \(o_i\) of joint \(R_i,R_{i+1}\)-orbits is \(\dim(V_i\cap V_{i+1})\). The rotations \(R_i,R_{i+1}^{-1}\) give a union of oriented maps. Their total genus is
\[
               g_i=(|s_{i+1}s_i^{-1}|-c_i-c_{i+1}+2o_i)/2 .
\]
Thus among the \((|s_{i+1}s_i^{-1}|+c_{i+1}-c_i)/2\) individual splits in any shortest factorization of this batch, exactly \(g_i\) are lost in the local binary dimension gain \(c_{i+1}-o_i\). The total number of individual splits over the loop is \(m-1\).

Cycle throughout the phases and send a vector in \(V_i\cap V_{i+1}\) to its copies in summands \(V_i,V_{i+1}\). The kernel of this map from the direct sum of intersections is the simultaneous intersection, of dimension one. Indeed all differences \(R_iR_j^{-1}=s_i s_j^{-1}\) act transitively together by the connected anchor condition (conjugate after normalizing one \(s\)). The image lies in the kernel of summing the \(V_i\) inside \(\mathbb F_2^m\). It follows that
\[
           \dim\sum_i V_i\ \le\ 1+\sum_i(c_i-o_i)
                            \ =\ m-\sum_i g_i .
\]
In particular **every adjacent pair of maps is planar on every component** at a binary pass, even for batches with simultaneous cuts and joins.

There is an exact remaining condition. Build a graph with the \(o_i\) components at each interface as vertices. For each cycle of \(R_i\), give an edge from its component at interface \(i-1\) to its component at interface \(i\). Each name describes a cyclic walk with one edge per layer. The graph is connected: the interface components and the walks of names connect exactly the orbits of the group generated by all \(R_i\). Its cycle space has dimension \(1+\sum_i(c_i-o_i)\). The vectors of the \(m\) walks are the columns of the cycle-indicator matrix stacked over all layers. Hence binary passing is equivalent to planarity of all adjacent charts and these \(m\) walks forming a binary cycle basis of the interface graph.

## A decoder from a full layer

On a binary pass the labelled partitions into \(R_j\)-cycles determine \(H\), even without the order within the parts. For each \(k\), the names \(Hk\) and \(s_j k\) lie in the same \(R_j\)-part. The common refinement of all the partitions is discrete: otherwise all binary rows agree in two columns, violating full rank. Thus intersecting the indicated parts over \(j\) recovers \(Hk\).

There is a uniform exponential bound in an important full-layer case. Suppose \(R_i\) is full and the two adjacent differences \(\delta_-=s_{i-1}s_i^{-1}\), \(\delta_+=s_{i+1}s_i^{-1}\) generate a transitive group. Normalize \(R_i\) as a single clock. Adjacent planarity gives
\[
                     |\delta_\pm|+|\delta_\pm R_i|=m-1 .
\]
Hence each \(\delta_\pm\) is a noncrossing permutation in the inverse clock. For completeness a shortest splitting of the clock cuts off its cycles by noninterleaving chords, and the orientation on each block is the induced circle order; the choices are bounded by the number of noncrossing partitions. Record the two permutations in this clock order. Naming them as the two prescribed differences costs at most \(m\) assignments, because the image of one point determines a simultaneous intertwiner under transitivity. Thus at this anchor there are at most \(m\,\mathrm{Cat}(m)^2\) choices of \(H\). In three layers the two differences generate transitively automatically. Without joint transitivity the same code has multiplicity at most the order of their simultaneous centralizer, allowing permutations between isomorphic components.

More generally let \(k=c_i\) and \(t\) be the number of joint orbits of \(\delta_-,\delta_+\). The number of \(H\) passing the binary test at this fixed anchor and these parameters is at most \(C^m\, k!\, t!\). Encode the two possibly disconnected planar rotation maps on permutations \(R_i,R_{i\pm1}^{-1}\) up to isomorphism. Their \(m\) edges cost only exponentially many possibilities each: use rooted plane spanning trees, positions of the remaining edge ends along the tree contours, and noncrossing pairings, then record component sizes by a composition. Use the first map as the abstract label set. Identifying its \(R_i\)-rotation with that in the second map needs at most \(k!\) matches of vertex cycles and a cyclic origin on each. The product of their lengths costs at most \(2^m\). Now both differences are known on these abstract labels. Matching their \(t\) components with the numerical components and naming one site in each gives at most \(t!\,2^m\) possibilities, since a connected intertwiner is determined at one site. This gives an exponential bound for \(k+t=O(m/\log m)\).

## Full orders realized by tree edges

Partition the edges of a tree on the \(m\) names into nonempty matchings \(E_1,\ldots,E_b\); write \(T_j\) for the corresponding products of transpositions. Use the cyclic anchor \(1,T_1,1,T_2,\ldots,1,T_b\). Its length budget is \(2m-2\) and it is connected. For a full \(H\), all words kill the free group exactly when every batch is noncrossing in the cycle of \(P=H^{-1}\). Necessity follows from the adjacent genus condition: multiplying a full cycle by a matching can split at every pair exactly when no two pairs alternate.

For sufficiency the single row \(W(P)\) expresses the letters as \(z_k=u_k^{-1}u_{Pk}\) for prefix products \(u\) in the \(P\)-cycle, with one origin pinned. Within a noncrossing matching erase a pair bounding no other endpoint on one side. In \(T_j P\) the arc on that side is a cycle and its product says the two endpoint prefix products coincide. Once this equality holds one can restore the pair's two ordinary \(P\)-arrows instead of their crossed successors without changing the other return constraints: the split-off arc has product one, and the joined cycle reads the same other word up to cycling. Repeat to see that \(u_a=u_b\) on every tree edge. Thus all \(u\) coincide and every \(z_k=1\).

Singleton batches realize all \((m-1)!\) full permutations, on \(6m(2m-2)\) cubic vertices. For larger batches store the marked endpoints and their noncrossing pairings on the unlabelled \(H\)-order for each batch. Their union recovers the given tree with its matching colours. An automorphism of this tree is fixed by the image of one vertex since no two incident edges have the same colour. Hence at most \(m\) assignments of the given names remain. This bounds the full-order stock for this tree construction by \(m\,C^{mb}\), including when \(b\) varies.

[Native signed-word, rank, split and tree checks](verify_positive_cubic_return_layers.py)
