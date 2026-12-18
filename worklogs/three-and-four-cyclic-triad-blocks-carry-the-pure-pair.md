# Three and four cyclic triad blocks carry the full pure-pair problem

Take $q$ cyclic phases, each with $m$ natural triads for the prescribed $R=(0\,1)$ and $S=(1\,2)$. The moving permutation $P$ goes from each phase to the next. Call the transitions role-uniform if, at any one phase and role, all $m$ images have the same role. Arbitrary bijections of the $m$ columns are allowed at the different roles. The induced $3q$-site chart then has one triad in each phase. Let $D_{q,m}$ be the number of unmarked transitive passing actions in this sector.

Both $q=3$ and $q=4$ already encode every transitive pair of permutations on $m$ columns with the [pure stabilizer test](pure-triple-origamis-encode-sphere-triangulations.md), the first returns of $L,M,[L,M]$. At $q=5$ no role-uniform action passes. In particular
$$
 S_N\le D_{3,36N},\qquad S_N\le2D_{4,36N},\qquad
 D_{q,m}\le96S_{12qm}.
$$
The upper estimate is the [direct square transfer](four-tetrahedra-per-square-schreier-site.md) on $3qm$ sites.

## The phase graph and the fifth phase

As in the [two-block calculation](two-block-involutions-already-carry-the-unrestricted-sphere-count.md), the $R,S$ first returns collapse each local triad to a vertex. The remaining four families are $P,PR,PT,PC$, where $T=RSR$ and $C=(RS)^2$. On the role quotient the directed phase graph has $q$ vertices and $3q$ edges, one edge out of each role in each phase. Its fundamental group is free of rank $2q+1$. Each protocol uses every directed edge once across all of its return circuits. Therefore its sum of integral relation vectors is the same as that for every other protocol. If $h_w$ is the three-letter holonomy after a full phase circuit for protocol $w$, then
$$
  b_1(\text{filled role quotient})\ \ge\ 2q+4-\sum_{w=P,PR,PT,PC} c(h_w).
$$
Each $c(h_w)\le3$. At $q=5$ the right side is at least two. The site stabilizer is contained in the normal closure in the role stabilizer of its base returns if the lifted group is trivial, so that role quotient would have to be finite of order dividing $m$. This excludes the whole role-uniform fifth phase. [Projection lemma](imprimitive-quotients-of-the-three-site-square-action.md)

If every transition preserves all roles in the original frame, the sharper bound is $2q-2-2\mathbf1_{2\mid q}-2\mathbf1_{3\mid q}$. For $PR$ and $PT$ the protocol sum is $P$'s total; more sharply their paths restricted to the two swapped roles have total the sum of those two $P$-rows and the third role duplicates its $P$-row. Each adds at most one independent relation for even $q$ and none for odd $q$. The $PC$ runs add at most two for $3\mid q$ and none otherwise. This proves the displayed sharper bound and explains the phase role changes in the constructions below.

## A three-phase table

It is convenient to write the role labels so that $P$ preserves them between successive phases. Rotate the local charts so that
$$
 (R_0,R_1,R_2)=((0\,1),(1\,2),(0\,1)),\qquad
 (T_0,T_1,T_2)=((0\,2),(0\,1),(0\,2)),\qquad C_j=(0\,2\,1).
$$
Changing the frame back separately in each phase yields the prescribed standard triads. For any voltages on the nine grade arrows $e_{j,r}$, read their products in traversal order. Use $e_{0,0},e_{1,0}$ as tree. Name the remaining arrows by the array
$$
          \begin{pmatrix}1&b&e\\1&c&f\\a&d&g\end{pmatrix}.
$$
The three $P$-returns are $a,bcd,efg$; the $PC$-returns are $fd,bg,eca$. Choose the first five of these six to be the identity. As relations in the free phase group they successively give $a=1,d=c^{-1}b^{-1},f=bc,g=b^{-1},e=bc^{-1}b^{-1}$, with no relation on $b,c$. The last $PC$ word becomes $bc^{-1}b^{-1}c$. The two $PR$ return words read $d$ and $bfgeca$; after the five relations they are $(bc)^{-1}$ and $bc$. The two $PT$ returns read $efa$ and $bgcd$, giving $b$ and $b^{-1}$. Take $b=L$ and $c=L^{-1}M^{-1}$. The residual first returns are exactly those of $L,M,LML^{-1}M^{-1}$ up to inversion.

## A four-phase table

In phases $0,1$ use the standard local triple. In phases $2,3$ conjugate its three rotations by $(1\,2)$. Write the tree-gauged arrows as
$$
          \begin{pmatrix}1&a&b\\1&c&d\\1&e&f\\g&h&i\end{pmatrix}.
$$
All four protocols have three base returns. In the order $P,PR,PT,PC$ they read
$$
 \begin{array}{c|ccc}
 P  &g&aceh&bdfi\\
 PR &afg&ceh&bdi\\
 PT &beg&ach&dfi\\
 PC &bcfg&dh&aei .
 \end{array}
$$
Impose the seven identity words $g,aceh,bdfi,ceh,dfi,bcfg,aei$. The first three together with $ceh,dfi$ give $g=a=b=1$. Next $c=f^{-1}$, $e=i^{-1}$, $d=i^{-1}f^{-1}$ and $h=if$. This eliminates seven arrows without imposing any relation on $f,i$. The remaining five returns are $f,i^{-1}f^{-1}i,i^{-1},f^{-1}if,i^{-1}f^{-1}if$. Taking $f=L$, $i=M$ gives the two pure generators and the commutator up to conjugation and inversion.

## Equality of the stabilizers and decoding

In both tables the stated identity words act identically on all columns. Their native first returns therefore kill their full normal closure in the free phase group inside the point stabilizer: lift each word at every column and conjugate by its access path. The remaining presentation is a free two-letter action, and the other three protocol classes give precisely the relative returns computed above. Thus the filled group agrees with the pure-pair group for every transitive input. For a trivial group the planar tests follow from the [two-splitting inequalities](two-cyclic-splittings-of-the-square-return-group.md). The role-labelled action is transitive precisely when the two input permutations are transitive together, by the spanning tree and its two remaining free arrows.

In an unmarked connected action the cyclic phase function with $P$ advancing by one and both transpositions preserving it is unique up to translation in $\mathbb Z/q$. The three roles in a triad are intrinsic to its named $R,S$. On restoring the standard roles in the three-phase table, the role changes of $P$ are one nontrivial rotation, its inverse, and the identity. They distinguish all phases. In the four-phase table the role changes alternate between the identity and $(1\,2)$, leaving at most two origins. Once the phases are named, the tree edges transport the column labels, leaving just simultaneous conjugation. This recovers the two pure permutations directly from the two indicated arrows in each table. The [recoverable pure inputs](pure-triple-origamis-encode-sphere-triangulations.md) on $36N$ columns prove the sphere lower comparisons.

[Native table verification](verify_three_and_four_block_triads.py)
