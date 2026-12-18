# Three rotation diagrams encode all independent-anchor branch extensions

Fix a named initial mother-group coset chart \(P_0,S_0,R_0\) on \(h\) sites, with \(F_0=S_0P_0\). Consider the [independent-anchor operation](independent-anchors-for-complementary-schreier-tree-extensions.md), allowing arbitrary old or newly created sites and arbitrary changes of diagonal. Up to renaming the new sites, **all** final charts reached after \(m\) operations have at most \(C^{h+m}\) possibilities, for a universal \(C\). This includes remote attachments and repeated use of any anchor. Only the orbit and comparison-tree conditions are needed for the count; imposing a return-word pivot selects a subset.

In each operation call the site permutation getting the insertion \(N\) and the site permutation getting the split \(Q\). Thus \((N,Q)=(P,F)\) or \((F,P)\). Define \(D=S\) or \(S^{-1}\) respectively, so \(Q=DN\). Choose distinct \(s,t,u\) with \(t,u\) in one \(Q\)-cycle, and put \(a=Ns,\ b=Nt,\ c=Nu\). The rotation \(D\) splits at \(a,b\). The new sites are \(e,f\). The replacements are
\[
\begin{array}{ll}
N: & s\to f\to e\to Ns,\\
Q: & t\to f\to Qu,\qquad u\to e\to Qt,\\
D: & a\to Db,\qquad b\to f\to Da,\qquad c\to e\to Dc .
\end{array}
\]
Here \(a,b\) lie in the same \(D\)-cycle. The new white rotation extends \(R\) by \((e\,f)\).

### The local records

For each of the three persistent permutations \(P,F,S\), start a rooted disk for every one of its initial cyclic words. Its boundary sides correspond to the old sites in their known order. Encode the evolution of each cyclic word by bounded-size cells inserted in the disks. The outstanding face boundaries represent the current cycles.

* In the \(Q\) diagram a split cell meets the occurrences \(t,u\) on a single boundary and records both new occurrences. A strip inserted between those two sites separates the face, with the two remaining boundary segments going to the specified new faces.
* In the \(N\) diagram a one-site cell at \(s\) replaces that occurrence by \(s,f,e\).
* In the \(S\) diagram a split cell meets \(a,b\) and adds \(f\). Independently a one-site cell at \(c\) inserts \(e\). At each of \(a,b,c\) include its old predecessor and successor around the \(S\)-cycle in that cell's contact interval. Merge the \(c\) cell with the split cell if their contact intervals overlap. The new cyclic words use the displayed \(D\) rule, read backwards in the \(S\)-diagram when \(D=S^{-1}\).

All these cells have bounded size. For instance, cut the old \(S\)-polygon by a strip joining the \(a,b\) corners, place \(f\) on the prescribed new side, and subdivide at \(c\) to put in \(e\). Thicken the strip ends and subdivision to include their adjacent sides. If the marked neighborhood covers a whole small polygon, its size is bounded and the two new face boundaries fit in a bounded planar cellulation. Incoming sides, outgoing sides, persistent site correspondences, roles and births have finitely many local types. An unchanged site persists when carried across a cell. No initial side or new intermediate side is charged more than once for each of the boundedly many contacts of the relevant operations.

For this operation let \(A\) contain \(s,t,u,a,b,c\) and the \(S\)-neighbors just specified. In **each** diagram add a separate passive one-site cell at every \(x\in A\) that lacks a contact in that diagram, carrying \(x\) across unchanged. Each operation therefore leaves exactly one local contact at every site of \(A\) in each diagram. There is no record pairing these separate cells to one another. Every \(x\in A\) is in an active cell in at least one diagram.

Each diagram now has \(O(h+m)\) sides, cells and finite marks. Rooted planar maps of this total size and the component sizes in fixed initial order require \(O(h+m)\) bits. One elementary encoding uses a rooted spanning tree in each component, the slots of the remaining edge ends, and their noncrossing contour matching. Mark cell boundaries and local side types with a bounded alphabet. Thus it remains to recover mutual site names using only the three diagrams.

### Synchronization

A cell is ready when its input sides are presently exposed with known names. Start with the names of the \(h\) old sites in all three diagrams. To decode an operation, seek the following ready cells and the matching passive contacts. A split cell in one of \(P,F\) supplies \(t,u\) and the choice of \(Q,N\). A split cell of the same operation type in \(S\) must have \(b=Nt\); its other named corner gives \(a\). The insertion at \(c=Nu\) is either part of that same cell or a ready cell at \(c\). The ready \(N\)-cell at \(s=N^{-1}a\) carries the spike. Require the displayed roles, neighboring names and all passive contacts on \(A\) to match, including where some roles agree. There is such a candidate whenever a true next operation remains.

To show there are no false alignments, fix a true continuation of the currently decoded prefix. At any exposed and known physical site, all three diagrams have the same sequence of remaining operations that contact this site. This follows from the passive contacts and holds even though that sequence's operation identities are absent from the code. Also, \(N(x)\) can change only in an operation contacting \(x\), in either mode: each of \(P,F\) changes its old forward arrows only at \(s\) or at \(t,u\).

Consider the first true remaining operation that touches \(t\) or \(b=Nt\). If it touches \(t\), it belongs to the ready \(Q\)-split cell there. The value \(Nt=b\) still holds, so its \(S\)-split must touch \(b\), as the ready \(S\)-cell there. If it touches \(b\) first, it belongs to this latter cell, and the same value together with injectivity gives \(t=N^{-1}b\) as its true split contact. Thus the two cells are from one operation. Using \(u,Nu\) in the same argument identifies the separate \(c\)-cell, when present. Using \(s,Ns\) identifies the spike. Every site of \(A\) is part of an identified ready active cell somewhere. Hence this true operation is first at each such site in **all** three diagrams, and every required passive contact is its own.

It can be taken immediately. Any preceding operations in the chosen true continuation have disjoint contact sets throughout those preceding steps. Their \(P,F\) arrow edits commute, as each uses different old sources and fresh sites. In \(S\), the interval contacts include both neighbors of every edited site, so edits to adjacent gaps in opposite reading directions are also ordered. The old values of \(N\) used in computing \(a,b,c\) stay fixed until the move. Peeling the matched cells exposes exactly the new cyclic words on taking that move early. Equivalently, for decoding it suffices to commute the local arrow edits; the global sphere certificate need only hold in the supplied true order. Give \(e,f\) fresh common names across the three diagrams, and iterate. At the end \(P,F\) and all the white pairs are read in common names, giving \(S=FP^{-1}\) and \(R=R_0\prod(e\,f)\). This proves the asserted count.

The [synchronization check](verify_synchronized_independent_branches.py) separately renames the sites of each of three histories, erases the linkage between active and passive cells, chooses among ready alignments, and checks the recovered permutations. It reconstructed 1,440 operations in 48 mixed-mode histories, changing the chronological order in every history. The test uses per-site contact queues extracted from the records. The planar size bound is the disk construction above.
