# Two blocks and a single moving involution already suffice

Use the [three-site square action](three-sheet-square-packets-and-their-two-red-rotations.md) with $2m$ triples in two equal blocks. In each block take $m$ copies of $R=(u\,v)$ and $S=(v\,w)$. The only variable permutation $P$ is a fixed-point-free involution exchanging the blocks and preserving all three roles. Match left $u_i$ with right $u_i$, left $v_i$ with right $v_{Li}$, and left $w_i$ with right $w_{Mi}$ for two permutations $L,M$ of $m$ indices. These rules specify both directions of $P$.

Write $B_m$ for the number of simultaneous-conjugacy classes of passing actions in this restricted family. Then
$$
                    S_N\le 2 B_{36N},\qquad B_m\le96S_{24m}.
$$
Both growth questions already occur with this prescribed two-block quotient. Its group is $C_2$, and both named transpositions act trivially on it.

## The full stabilizer calculation

In the square presentation use the independent letters $P,R,S$. After imposing the native squares of $R,S$, the six first-return classes up to cyclic conjugacy are $R,S,P,PR,PRSR,P(RS)^2$. At fixed sheets the first return of $R$ or $S$ kills the corresponding singleton as well. Since $P$ exchanges the blocks involutively, the native $P$-returns kill all lifts of $P^2$. The index-two degree kernel of $C_2*C_2*C_2$ (with only $P$ odd) is the free product of the two copies of $C_2*C_2$ on the grade-zero and grade-one $R,S$. This follows by taking one $P$-edge as Schreier tree.

In either block the fixed-sheet returns of $R,S$ kill the entire stabilizer on each local triple. The coset graph after deleting singleton loops and reversing involution edges is just the path $u-v-w$. The remaining group before the three mixed families is the group of the bipartite graph $J$ with a vertex per triple and one edge per $P$-pair. Its three perfect matchings are the $u,v,w$ matchings above. In the two-grade kernel the words $(PR)^2,(PRSR)^2,(P(RS)^2)^2$ read the two consecutive local turns in the opposite triples, respectively $R_1R_0,T_1T_0,C_1C_0$ where $T=RSR=(u\,w)$ and $C=(RS)^2=(u\,w\,v)$ in each triple. Their first returns are precisely the first returns upstairs, including access paths.

The $R$-turns follow the alternating $u,v$ circuits of $J$, and the fixed $w$ turns give backtracks. The two traversal directions give conjugate or inverse based relations. The $T$-turns trace the $u,w$ circuits. Contract all $u$-edges, a matching forest. The graph becomes the two-letter Schreier graph on $m$ sites with steps $L,M$. Its first two families of relations are the individual first returns of $L,M$.

For the last family start by entering a left triple along its $u$-edge. Take successive $C$-turns in alternating blocks. The edges crossed in chronological order are left $w$, right $v$, left $u$, right $w$, left $v$, right $u$. The first return to the same role in the same block acts on the index by
$$
                  i\longmapsto L M^{-1}L^{-1}M i .
$$
Every such circuit visits this role. After the $u$-edges are contracted the word is the commutator of $L$ and $M^{-1}$, conjugate to the inverse of the usual commutator. Its first-return normal closure is exactly the commutator family in the pure two-generator test. This proves equality of the full stabilizer quotients. The cubic graph is connected precisely when the pair $L,M$ is transitive. For a trivial quotient the four planar conditions follow from the [two-splitting inequalities](two-cyclic-splittings-of-the-square-return-group.md).

## Counting without labels

The triple graph and its three named matchings are intrinsic to the named action. In a connected graph its block bipartition is determined up to a single exchange. Choose a shore, identify the other by the $u$-edges, and follow the $v,w$ matchings to recover $L,M$ up to simultaneous relabelling. Exchanging shores replaces both permutations by their inverses. Thus at most two simultaneous-conjugacy classes of pairs give one action. The [pure-triple inverse](pure-triple-origamis-encode-sphere-triangulations.md) injects the $N$-tetrahedron sphere inputs into passing pair classes on $36N$ sites. The new action has $6m$ square sites. The [four-matching transfer](four-tetrahedra-per-square-schreier-site.md) gives the other inequality at exactly $24m$ tetrahedra.

If $z_m$ is the probability that two independent uniform permutations of $m$ letters act transitively and pass the pure stabilizer test, the number of passing pair classes is between $m!z_m$ and $m\,m!z_m$. Their simultaneous centralizer acts freely on the sites. Consequently the lower target is equivalently unbounded $m z_m^{1/m}$, and a uniform bound on this quantity suffices for the exponential upper target.

The [direct checker](verify_two_block_triad_involution.py) decodes both matchings and compares native face-table groups with the pure presentations, including sphere and nonsphere controls.
