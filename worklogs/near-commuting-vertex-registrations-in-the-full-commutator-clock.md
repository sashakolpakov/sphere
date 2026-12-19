# Near-commuting vertex registrations with two full clocks

Use the [four-block mother](a-fixed-four-block-quotient-for-the-order-four-mother.md) with \(p\) and \(Q=p^{-1}rp r^{-1}\) full. Products are right actions. On a binary pass \(w\) is a near-perfect matching on \(n=2m+1\) darts, noncrossing on both clocks, and the components of \((r,w)\) are planar. Put \(s=pw\), \(d=|rsr^{-1}s^{-1}|\) where length is the minimum number of transpositions. The number of simultaneous classes at given \(m,d\) is at most
\[
                           C^n(6d-1)!!\,(2d)! .
\]
At \(d=0\) use the empty pairing count one. This is exponential when \(d=O(n/\log n)\). In particular even arbitrary permutations of equal-valence vertices of the \(s\)-tree give only exponentially many passing classes when they preserve its vertex partition. Indeed \(s\) and \(r^{-1}sr\) are both noncrossing prefixes of \(p\), using respectively \(|s^{-1}p|=m\) and \(|s^{-1}rpr^{-1}|=|wQ|=m\). The oriented cycles are determined by their blocks and the \(p\)-order. Thus preserving the partition of \(s\) implies commuting with \(s\).

The defect also has an exact description using the two partitions on the \(p\)-clock. Put \(s'=r^{-1}sr\). The rotation pair \((s,s'^{-1})\) is planar on each orbit: draw the noncrossing blocks of \(s\) inside the clock circle and those of \(s'\) outside, joining their centres through the corresponding site. The two induced orders at the centres are opposite, as required. Thus
\[
                         d=2(m+1-o(s,s')) .
\]
The resulting bipartite graph on the two sets of blocks has \(2m+2\) vertices and \(2m+1\) edges, so it is a tree in the maximum-defect case \(o(s,s')=1\).

## Comparing the two orders of the binary differences

Let \(P,R,S,W\) act on binary functions by \(S f(i)=f(is)\) and likewise for the other permutations, so products agree with path order. Write \(\mathrm{Fix}(s)=\ker(I+S)\), and similarly for other words. We use
\[
              (I+R)\mathrm{Fix}(w)\ \cap\ \mathrm{Fix}(s)=0 .           \tag{1}
\]
For a direct verification from the [four-block binary calculation](packet-endpoints-for-arbitrary-four-block-transports.md), a pass at the three planar rotations requires \(\operatorname{rank}(I+P+PWR+R)=n-o\) for \(o=o(r,w)\). The matrix is \(P(I+W)+(I+S)(I+R)\) and hence equals \((I+S)(I+R)\) on \(\mathrm{Fix}(w)\). The functions constant on the \(o\) joint \((r,w)\)-orbits already exhaust the whole kernel by the rank condition. They are exactly the kernel of \(I+R\) on \(\mathrm{Fix}(w)\), proving (1).

The \(s\)-cycles and \(w\)-edges form a tree as above. In particular the map \(I+S\) on \(\mathrm{Fix}(w)\) has kernel the constants and image of dimension \(m\), which is the whole \(\operatorname{im}(I+S)\). The latter consists of the functions of even sum on every \(s\)-cycle. The two maps \((I+S)(I+R)\) and \((I+R)(I+S)\) differ by \(SR+RS\) of rank \(d\), since \(I\) plus a permutation matrix has rank its transposition length. By (1) the first map restricted to \(\mathrm{Fix}(w)\) has kernel dimension \(o\). The second therefore gives
\[
           1+\dim(\mathrm{Fix}(r)\cap\operatorname{im}(I+S))\le o+d.    \tag{2}
\]

There are \(D\le2d\) bad sites at which \(rs\) and \(sr\) disagree. Each \(r\)-cycle containing no such site maps under \(s\) to another entire \(r\)-cycle with the same length and orientation. On the \(v=c(r)\) cycle vertices these good arrows form directed paths and cycles, including isolated vertices. Let \(b\) be their number of components. In the incidence matrix with rows the \(s\)-cycles, columns the \(r\)-cycles, and entries cardinalities of intersections modulo two, two columns connected by a good arrow agree. Indeed \(s\) preserves each of its own cycles. Thus the even-sum conditions on an \(r\)-constant vector have rank at most \(b\). From (2),
\[
                              v-b\le o+d-1.
\]

## Encoding through the partial action on rotation vertices

Join the \(o\) planar \((r,w)\) components to the \(b\) directed paths or cycles by one incidence per \(r\)-vertex. This graph has at most \(D+1\) components. Indeed cutting a bad \(r\)-cycle after every bad site gives as many nonempty consecutive segments as there are bad sites on that cycle. On each segment \(s\) takes consecutive sites to consecutive sites of a single target \(r\)-cycle. Adding these at most \(D\) source-target links makes the incidence graph connected: all \(s\)-arrows can then be followed between components, and \(\langle s,w\rangle\) is transitive. Consequently the cycle rank of the incidence graph is at most \(d+D\le3d\).

Use rooted planar encodings for the \((r,w)\) components, marking the one fixed \(w\)-dart. At the other vertices of the incidence graph record the linear or cyclic order of their path or cycle. Use a rooted spanning forest and mark a parent incidence at each nonroot vertex, then order the children by the local planar traversal or path order. The remaining at most \(6d\) incidence ends are marked by bitmaps and paired at cost at most \((6d-1)!!\). Tree shapes, root and parent choices, and the component sizes cost \(C_1^n\). This determines the partial good arrows on \(r\)-cycles. At each such arrow choose a cyclic offset to specify \(s\) on its whole source cycle, with product of costs at most \(2^n\).

Cut the remaining source cycles into their \(D\) directed segments as above. Their images partition all remaining target \(r\)-cycles into \(D\) consecutive segments because \(s\) is bijective. Mark a starting point even for a segment occupying a full cycle. Source and target cut bitmaps and a bijection of the segments cost at most \(C_2^n D!\). Within each segment the map is prescribed. Recover \(p=sw\). For \(d=0\) the incidence graph is a single tree and the segment step is empty, proving the claimed bounds.

[Binary dimensions, incidence defects and segment decoding](verify_near_commuting_vertex_registrations.py)
