# Sphere registrations between two fixed plane maps

Take two connected oriented plane maps $R_A,R_B$. In each, distinguish ordinary edges from auxiliary edges; there are $n$ ordinary edges. The ordinary submap is bipartite, with vertex roles *cell* and $C$, and has no isolated vertex. The auxiliary edges form a forest on the cell vertices. Isolated cell vertices of this forest count as singleton trees. Contract the auxiliary forest in $R_A$ to obtain a connected plane map on the $A,C$ banks; do the corresponding contraction in $R_B$ to obtain the $B,C$ banks. In particular each host has at most $2n$ edges.

A registration is an isomorphism $\phi$ between the two ordinary submaps as **oriented ribbon graphs**, preserving the two vertex roles. On a disconnected ordinary submap this means preserving the cyclic lists on each component. It entails no choice of how to nest components in a sphere. Use $\phi$ to identify the ordinary edges as sites and the $C$ vertices as blocks. Read $S_C$ as the positive rotation at $C$, and read $S_A,S_B$ as the inverses of the rotations on the contracted cell banks. The two diagrams agree on $S_C$ by construction. The three resulting block systems are the cycles of $S_A,S_B,S_C$ on the $n$ sites.

Call a registration successful when the following two tests pass.

- The $A,B$ incidence map with rotations $S_A,S_B^{-1}$ is connected and planar.
- In the simple $A,B$ support $H$ with one edge per occupied pair, use the group test on signed cycles: form the bipartite graph of occupied pair cells and $C$ blocks, with one edge per site, and label each $H$ edge by the connected component containing its pair cell. Set the label on a reference edge to one. The signed words of based fundamental cycles of $H$ must normally generate the free group on the other labels.

In the second test the cells are the actual occupied pairs after contraction. If two host cell vertices acquired the same pair of endpoints, they are identified for that test. The $A,C$ and $B,C$ planarity and connectivity conditions already hold by contraction. The cyclic lists have the required opposite readings, reversing the orientation of the $B,C$ drawing where needed. Thus every successful registration gives an unmarked sphere with exactly $2n$ tetrahedra. This uses the three-partition face table and its group calculation. [Native face table and signed cycle words](native-sphere-tables-from-three-set-partitions.md)

Write $M_n$ for the maximum number of successful registrations of any one fixed pair of hosts at $n$ sites. The sizes of two centralizers give
$$
                      S_{2n}\ \geq\ M_n/(48n^2) .
$$
Moreover superexponential growth of unrestricted sphere triangulations is equivalent to unbounded $\log\max(1,M_n)/n$. Thus a single fixed pair at each size suffices. Every isomorphism between the ordinary submaps supplies the first two plane diagrams; the remaining tests involve only the third diagram and the signed cycle group.

## Why the registration survives forgetting the two hosts

Fix the ordinary edge sets \(X,Y\) of the two hosts. Write \((A,C_X)\) for the two site permutations of the first contracted map and \((B,C_Y)\) for those of the second, using the signs above. A registration induces an edge bijection \(\phi:X\to Y\) which conjugates \(C_X\) to \(C_Y\). Its edge bijection determines the full registration since every vertex is incident and its role identifies its endpoint. The output on \(X\) reads \((A,\phi^{-1}B\phi,C_X)\).

If two registrations \(\phi,\psi\) yield the same coloured, oriented chart up to site names, a simultaneous conjugator \(u\) centralizes \((A,C_X)\). The map \(v=\psi u\phi^{-1}\) centralizes \((B,C_Y)\), and \(\psi=v\phi u^{-1}\). Conversely that condition makes the charts isomorphic. Both permutation pairs act transitively by row connectivity, so each centralizer has order at most \(n\): a commuting permutation is determined by the image of one site. The occupied double cosets therefore give the exact count of coloured charts, and each contains at most \(n^2\) registrations. Forgetting the global colours and shore admits at most 48 readings. This proves the stated lower bound even if some nominal cells acquire the same pair of endpoints. In particular the logarithmic loss on a fixed pair is at most \(2\log n+\log 48\).

## Every synchronized planar triple has such hosts

Start with any three-site-partition diagram with all three incidence maps connected and with synchronized plane rotations. In this direction use the canonical cells $(a,b)$ of the simple support $H$. In the plane $A,B$ map, the sites at a given vertex $a$ partition by their opposite endpoint $b$. This is a noncrossing partition in the cyclic order at $a$. Indeed two parallel edges from $a$ to the same $b$ give a Jordan curve; edges from $a$ to a different $b'$ cannot reach $b'$ through both sides of that curve. Furthermore all the edges of a parallel bundle occur in opposite orders at its ends in that plane map, by restricting to the bundle. The rotations there are $S_A,S_B^{-1}$. Consequently the restricted cyclic lists of $S_A$ and $S_B$ on each pair cell coincide.

Inside each $A$-vertex disk of the $A,C$ row, split the ports by their pair cells into disjoint stars, one cell vertex per star. This can be done because the partition is noncrossing, including after reversing the whole circular reading. The result is the bipartite ribbon graph $D$ on pair cells and $C$ blocks. Make the corresponding splits on the $B$ bank of the $B,C$ row. Use the orientations in which each row reads $S_C$ positively: the other banks then read $S_A^{-1}$ and $S_B^{-1}$. The lists at the split cell vertices agree by the parallel-bundle observation. Hence both constructions induce the **same oriented ribbon graph** $D$ on the same sites.

In each original bank disk add disjoint auxiliary arcs joining its star centres to a tree. For existence, draw the noncrossing stars with their tips on the rim. Each component of their complement is a disk touching rim intervals. Centres of stars on its boundary can be joined inside the component; the adjacency of stars through complementary regions is connected, as is also seen by walking the rim. Choose connections joining different current components until there is one tree, using distinct sectors at the centres. Equivalently one can join consecutive tip stars along an intervening rim gap, following their incident arms on the side of that gap, and keep a spanning tree of those joins. Contracting the added tree restores the original bank vertex and its cyclic list, since the outside tips have kept their rim order. This constructs $R_A$ and $R_B$. When the original chart is a sphere the identity on sites is a successful registration.

There are only exponentially many host pairs up to isomorphism. Each host is a connected plane map with at most $2n$ edges and a fixed palette for the two sorts of edge and the two sorts of ordinary vertex. For example one can root a spanning tree, encode its plane contour and the positions of the nontree germs, and pair those germs without crossings in the resulting disk. This gives $K_1^n$ possibilities. Every nonbasic dipole-free sphere crystallization has the three-partition chart used above. Thus if $M_n$ were uniformly bounded by an exponential, so would be the dipole-free charts and then the unrestricted sphere counts, by the existing barycentric and dipole-descendant bound. The converse is the fixed-host lower inequality. [Dipole-free charts and unrestricted transfer](sphere-registrations-from-three-linear-forests.md#every-dipole-free-sphere-chart-occurs-with-an-independent-path-choice-on-each-edge)

## How much component freedom is available

If the common ordinary submap has $q_T$ components of oriented ribbon type $T$, with the two vertex roles distinguished, then its number of self-isomorphisms is exactly
$$
                  \prod_T q_T!\,|\operatorname{Aut}(T)|^{q_T}.
$$
A connected $n_T$-edge component has at most $2n_T$ automorphisms by a dart image. Their product over components is at most exponential in $n$. The same formula counts registrations between isomorphic ordinary submaps. It follows that all rotated triples whose **canonical** $D$ is connected number at most exponentially many up to simultaneous site renaming, even when the hosts vary. More generally the factor beyond the exponential is bounded by $\prod_T q_T!$. The remaining lower-bound opportunity is a pair with many repeated components for which enough of these registrations also satisfy the two success tests.

There is a direct check on attempting to join all components by a single cycle of sites. Select one site in each of the $q$ canonical components, remove the $q$ corresponding edges, and reassign their $C$ ends by a permutation while preserving their specified rotation slots. If every selected edge was a nonbridge, every old $D$ component stays connected after deletion. Projection of each surviving component into the $A,C$ row joins the two endpoints of its deleted edge there. Thus the residual $A,C$ row stays connected, as does $B,C$. In just one of these residual plane maps, new bands must form disjoint chords in disk faces at the prescribed tips. There are at most $\mathrm{Cat}_q$ possible planar permutations, by independent noncrossing matchings in the faces. If $b$ selected edges were bridges, deletion leaves $q+b$ components of $D$. Reconnecting them with $q$ edges requires $b\le1$. In the case of one bridge a residual row has at most two components; if disconnected, choose one joining band in at most $q^2$ ways, then use the same disk count. This repair cannot supply factorial freedom at the existing site count.

## Counting only registrations with a subgroup certificate

The group part of the test admits certificates with arbitrarily many component labels. Fix the connected simple support \(H\) of a registration after its last planarity test. Label each oriented edge by its component generator or its inverse according to the signed-walk convention, erasing the reference label. Let \(F\) be the free group on the nonreference labels and \(J\le F\) the image of the based loops in \(H\). The group of the triangular spine is exactly \(F/\langle\!\langle J\rangle\!\rangle\). Two sufficient tests apply to individual registrations or uniformly across a stock on which their hypotheses are guaranteed.

1. Start with the reference label killed. Whenever an edge of a new label has its endpoints joined by a path using earlier killed labels, the edge closes a walk whose word is the new letter up to inverse and conjugacy in the current quotient. Kill that label on **every** edge and continue. All deletions in a round are valid at once. If every label is reached this proves that the output is a sphere. For instance a connected spanning subgraph of reference edges already suffices with arbitrarily many other labels. The rule also works when the available subgraph initially has many components.
2. Read the based fundamental cycle words in \(H\). Fold their labelled loops to the based subgroup graph of \(J\), removing any hanging trees away from the base. Identifying two outgoing arcs of the same label preserves the image subgroup because the path through their two old ends maps to a free cancellation. Applying this to inverse arcs too gives the folded graph, where each reduced word has at most one lift from a specified vertex. If every letter and its inverse have their transitions everywhere, this finite connected graph is the Schreier graph of \(J\) in \(F\). Let \(G\) be the permutation group generated by the transitions and \(G_x\) its base stabilizer. The kernel of \(F\to G\) is contained in \(J\), which is exactly the inverse image of \(G_x\). Consequently the *exact* sphere test in this case is
\[
                G=\langle\!\langle G_x\rangle\!\rangle_G .
\]
In particular every primitive nonregular action succeeds. Its point stabilizer is maximal, and cannot be normal: a normal point stabilizer in a faithful transitive action fixes every point and is trivial. Its normal closure therefore contains it properly and is all of \(G\). This certificate allows a proper subgroup of arbitrarily large index to kill the whole group after normal closure. It requires a complete folded graph for the cycle words of the actual support.

For the desired small excess over exponential growth let \(P\) be the proportion of all registrations of one host pair that pass both tests. One may also take only those passing either of the sufficient group certificates and the last planarity test. Writing \(q_T\) for the common component multiplicities, the fixed-host inverse and the factorial formula give
\[
 \log S_{2n}\ \ge\ \sum_T q_T\log q_T+\log P-O(n)\qquad(P>0).
\]
Before applying Stirling, the corresponding bound is
\[
 \log S_{2n}\ \ge\ \sum_T\bigl(\log(q_T!)+q_T\log|\operatorname{Aut}(T)|\bigr)
            +\log P-2\log n-\log48 .
\]
Thus the logarithm of the success fraction can consume nearly the entire factorial contribution. An excess of \(n\log^*n\) along a subsequence would suffice. The formula uses the joint success fraction on one pair of actual hosts.

The native verifier also splits each of the 2,815 admissible small charts in all three cyclic roles. In these 8,445 readings it checks both noncrossing partitions, equality of the induced cyclic orders at every cell, and the capped Euler characteristic of each of the 10,497 component drawings. [Fixed-host regression](verify_triangular_partition_sphere_transfer.py)

## For contracted spheres the common components are trees

Let \(a,b,c\) count the three sets of blocks, let \(m\) be the number of occupied \(A,B\) pairs, and let \(q\) be the number of components in the canonical graph \(D\). Write \(h=m-a-b+1\) for the cycle rank of the connected simple support \(H\), and \(k=n-m-c+q\) for the total cycle rank of \(D\). If the output is a sphere, its cap count is \(L=3+n-a-b-c\), so
\[
                         h+k=q+L-2 .
\]
Since \(h\) cycle words normally generate the free group on \(r=q-1\) letters, their images span its abelianization and \(h\ge r\). Thus \(k\le L-1\). In the contracted case \(L=1\), all \(D\) components are trees, the signed-cycle presentation is balanced with \(h=r\), and its integer exponent-sum matrix is unimodular. In a nonbasic dipole-free chart every \(C\) block has at least two sites. Each tree then has at least two cell leaves. This applies in each of the three choices of the paired partitions.

Consequently the search on fixed pairs for the unrestricted growth alternative can be restricted to ordinary submaps that are **forests of plane trees**, and to pairs with \(a+b+c=n+2\). The reverse direction uses the canonical extraction of a dipole-free chart. For these pairs the third planar test plus the normal-generation test still suffices, and the fixed-host inverse still costs at most \(48n^2\). In particular, with \(N_{\rm good}\) actual successful permutations the direct estimate is \(\log S_{2n}\ge\log N_{\rm good}-2\log n-\log48\).

There is an important distinction among the subgroup certificates here. For \(r\ge2\), a finite-index subgroup of index \(d\) in \(F_r\) has rank \(1+d(r-1)\), so the finite-index test on the ordinary image requires
\[
                         L\ \ge\ 1+k+(d-1)(r-1)
\]
for a successful chart. Thus in the one-cap case the finite-index test can succeed only at index one. More precisely, the cycle map \(F_r\to F_r\) of a contracted sphere injects: its image is a free subgroup generated by at most \(r\) elements and maps onto \(\mathbb Z^r\) on abelianization. It therefore has rank \(r\), and the surjection onto that image is an isomorphism by Hopficity of finite-rank free groups. Its image is either the full group or a proper infinite-index subgroup of rank \(r\) with full normal closure. A free basis of signed cycle words certifies a sphere on a planar registration. A proper infinite-index image must be checked for normal generation by another method.

The native regression checked the inequality for all 6,573 cyclic host readings arising from the 2,191 small spherical charts. Every one of the 4,224 readings with a single cap gave a forest. [Regina and combinatorial checks](verify_triangular_partition_sphere_transfer.py)
