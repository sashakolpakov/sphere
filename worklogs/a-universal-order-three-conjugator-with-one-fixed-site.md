# A universal order-three conjugator with one fixed site

The flag mother $\Gamma=A_4*_{C_3}S_3$ allows the following numerical problem. Use left permutations. Fix the full cycle $s$ on $h=3n+1$ sites. For two prefixes $v,w\le s$ in transposition length with $\langle v,w\rangle$ transitive, count the conjugators
$$
                 \phi v\phi^{-1}=w,\qquad
                 \phi\text{ of type }3^n 1 .
$$
Use one generator $x_D$ per cycle of $v$, denoting by $[i]$ the cycle containing $i$. If $o$ is the unique fixed site of $\phi$, the entire test is
$$
         x_{[o]}=1,\qquad
         x_{[i]}x_{[\phi i]}x_{[\phi^2 i]}=1
                         \quad\text{once per triple}.           \tag{1}
$$
Keep a conjugator if this presentation gives the trivial group. Write $F_n$ for the largest number kept for a single fixed pair $v,w$.

**Theorem.** There is an absolute constant $C$ such that
$$
             F_n\le192h S_{8h},\qquad
             S_N\le C^N F_{12N}.                              \tag{2}
$$
In particular superexponential growth is equivalent in both problems, including an arbitrarily slow unbounded logarithmic rate. The reduction to (1) preserves the whole group.

## From a conjugator to an action

Use the [two full cycles with one hub](arbitrary-leaf-lists-between-hub-visits-in-the-nine-comparison-action.md) on $2h$ sites. In the cyclic order $s$ on indices let
$$
      S=(\cdots H_i,X_i,\cdots),\qquad
      P=(\cdots H_i,X_{\phi^{-1} i},\cdots).
$$
Let $U$ rotate just the hubs by $s$ and let $V$ act just on the $X$ sites by $v$. Both are prefixes of both full cycles. For $V$ in $P$ order this uses exactly $w\le s$. The [common-prefix relations](two-geodesic-prefixes-in-the-nine-comparison-mother.md#common-arrow-coordinates-and-the-remaining-first-returns) give potentials $z_{H_i}=1$, $z_{X_i}=x_{[i]}^{-1}$, with just the products of $z_j^{-1}z_{Pj}$ along $S^{-1}P$ left. This last permutation acts by $\phi$ on $X$ and $\phi^{-1}$ on $H$. The two systems read the same relations up to inversion and cyclic shift, giving (1).

For the count use the [four positive systems](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#a-direct-four-side-table) on $2h$ sites with fixed rows $1,U^{-1},S^{-1},V^{-1}$ and moving row $P^{-1}$. Conjugating all four return permutations by $P^{-1}$ gives $P,U^{-1}P,S^{-1}P,V^{-1}P$, the same systems as the hub construction. The fixed $S$ order and $P$ recover $\phi$. The named count is at most $96(2h) S_{4(2h)}$.

## Connecting the three pairs with no new sites

In fact this step applies to any transitive triple $A,B,C$ on $n$ sites for which each pair $D,E$ satisfies
$$
                c(D)+c(E)+c(DE^{-1})=n+2o(D,E),
$$
where $c$ counts cycles and $o$ counts joint orbits. Use [the triangle presentation on the three partitions](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md). Its vertices are the pair orbits, with an edge for each cycle of one letter running between its two incident pair orbits. The $A,B,C$ edges run from $CA$ to $AB$, from $AB$ to $BC$, and from $BC$ to $CA$, respectively. Impose the ordered triangle $a_i b_i c_i=1$ at each site $i$, using the edge of its containing cycle in each family. Set the letters of a spanning tree to one.

Suppose there are two or more $AB$ orbits. Choose $i$ with $i,Ci$ in different ones. Replace
$$
                         A\ \longleftarrow\ (Ai\,\,Ci) A.       \tag{3}
$$
Two different $A$ cycles join, and so do precisely the corresponding $AB$ orbits. No $AC$ orbit changes since $i,Ci$ already lie in the same one. The $BC$ pair is unchanged. In the $AB$ cycle count both $c(A)$ and $c(AB^{-1})$ drop by one, since the transposition crosses orbits. In the $AC$ count the drop of $c(A)$ is offset by a split of $CA^{-1}$, which previously sent $Ai$ to $Ci$. Thus all three equalities persist and no old orbit splits.

On the presentation graph this identifies two $A$ edges with common $CA$ origin and distinct $AB$ ends. Include both edges in the old spanning tree. After the identification its image is a spanning tree. All letters and words left after erasing the tree are literally unchanged. This proves preservation of the filled group.

Apply (3) until $AB$ is transitive, then use the same argument changing $A$ to connect $AC$ by way of $B$, then changing $B$ to connect $BC$ by way of $A$. In particular **$C$ is unchanged**. Every change merges cycles by one transposition. Thus both old permutations $A,B$ are prefixes of their respective final permutations. On fixed final names the possible original triples cost at most $4^{2n}$ by the noncrossing count within individual cycles. No history of the changes is needed.

## Combining two tree letters into a single fixed point

Use the three connected pairs. On three copies of the sites labelled $a_i,b_i,c_i$, take $\phi$ to consist of the triangles $(a_i\,b_i\,c_i)$, with one additional fixed site $o$. Initially use the permutations $A,B,C$ on their respective copies. Choose any site $j$ and merge the two cycles containing $a_j,b_j$ into one cycle starting with $o$, then the old $A$ cycle beginning at $a_j$, then the old $B$ cycle beginning at $b_j$. Leave every other cycle unchanged and call the result $v$. Then (1) makes the merged letter trivial. This is exactly the triangle presentation with the two edges at $a_j,b_j$ used for its spanning tree.

To check the two prefixes, consider the rotation pair $(v,\phi^{-1}v\phi)$ with the inverse cyclic order on its second shore. Initially, before the merge and the new site, this consists of the three connected plane pairs $AB,BC,CA$. Edge $i$ in the first of these has ends the $A$ cycle of $a_i$ and the $B$ cycle of $b_i$. The new edge $o$ is parallel to edge $j$ there. Ignoring the other two pairs, the displayed rotation inserts $o$ just before $j$ on the first shore and just after $j$ on the second. Thus it adds one two-edge face. At the first end the entire $BC$ component is joined at its $B$ vertex as a consecutive block. At the second end the $CA$ component joins likewise at its $A$ vertex. Each join concatenates the rotations of two vertices from different components. This preserves the cycle equality, reducing the vertex and face counts by one each. The resulting pair is connected and planar.

Conjugating by $\phi$ and exchanging the two entries gives $(v,w)$. It too is a connected planar pair. Hence it has a [common full cycle above it](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions). Relabel this cycle to $s$.

## Counting the inverse

Start with [the four-colour flag action](pure-triple-origamis-encode-sphere-triangulations.md#a-four-colour-construction-with-no-fixed-sheets) of a sphere input on $N$ tetrahedra. The three nonreference permutations on $n=12N$ names have precisely the pair equalities and presentation used above. Their simultaneous conjugacy class recovers the input. Initially $A$ consists of triples, and $B,C$ are fixed-point-free involutions. After (3) the $A$ lengths are multiples of three and the $B$ lengths are even. The $C$ cycles are still pairs.

For a prescribed output $(v,w,\phi)$, cut the $v$ cycle at $o$ and specify the length of its $A$ segment, with at most $n$ choices. Delete $o$ and close the two segments separately. The first site after $o$ has type $a$. Types are constant on the separated cycles and advance cyclically under $\phi$. These rules reach every site since the separated permutations project to the original transitive triple with $\phi$ connecting the three copies of each index. Thus all types are recovered. Collapse the $\phi$ triples to obtain the connected-pair data up to simultaneous conjugation. The $4^{2n}$ bound above finishes the inverse.

There are at most $4^{2h}$ possible prefix pairs on the prescribed successor, so explicitly
$$
                         S_N\le n\,4^{2n+2h} F_n,\qquad
                         n=12N,\quad h=3n+1 .
$$
This proves (2). The single pin is essential for an exact trivial-group test with just triples. Without a pin sending every generator to the same generator of $C_3$ would always satisfy the words.

[Verifier for the joins, the pin and the two orders](verify_universal_order_three_pin.py)
