# The binary sphere chains give every completion of their links

Let $L_k$ be the full oriented modular vertex link of the cyclic chain of $k$ zero blocks from the [binary sphere construction](sphere-link-chain.md). For every $k\ge1$, $L_k$ has exactly $2^k$ tetrahedral completions on its fixed darts. Every completion triangulates $S^3$. Up to oriented isomorphism their number is
\[
             \frac1k\sum_{j=0}^{k-1}2^{\gcd(k,j)} .
\]
Forgetting orientation gives the same count. In particular the exponential rate per tetrahedron of these entire sphere fibres is exactly $2^{1/4}$.

## The cusp cycles in one block

Use the positive corner rotations $b$, the side involution $t$, and the cusp permutation $p=b^{-1}t$. A completion gives an involution $u$ pairing distinct cusps of the same width with reversed cyclic order. Its permutation $a=ub^{-1}$ has cycles of length three. Each triangle of the link is one corner of a tetrahedron. If $u$ pairs darts in two link triangles, those triangles belong to the same tetrahedron. Thus each component formed from any subset of these pairs has at most four distinct triangles. [Completion criterion](link-completion.md)

Number the darts in block $i\in\mathbb Z/k$ as $48i+x$, with $0\le x<48$. Start from the lexicographic dart labels of the zero block and reorder each consecutive triple starting at its first dart and following its positive rotation. In these labels $b$ adds 1 cyclically inside each triple. Write $x_i$ for local dart $x$ in block $i$. Its triangle type is $\lfloor x/3\rfloor$.

Each block contains the following eight local cusp cycles, in their $p$-order.

| Width | Cycles |
|---:|---|
| 1 | $(12),(22),(38),(43)$ |
| 5 | $(1,24,2,13,14)$, $(4,19,16,7,34)$ |
| 10 | $C=(3,17,18,11,30,47,39,29,9,20)$, $D=(5,33,44,42,35,6,23,21,8,15)$ |

The remaining darts lie in two cycles $A,B$ of width $7k$. The table lists $(x_j,\alpha_j)$ for $A$ and $(y_j,\beta_j)$ for $B$. Entry $7h+j$ of $A$ is $(x_j)_{\alpha_j-h}$, and entry $7h+j$ of $B$ is $(y_j)_{\beta_j+h}$.

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $A$ | (0,0) | (26,0) | (40,1) | (46,1) | (27,0) | (41,0) | (25,−1) |
| $B$ | (10,0) | (28,0) | (45,1) | (32,1) | (36,2) | (37,2) | (31,1) |

These tables follow by applying $p$ to the supplied tetrahedral face gluings. Checking every transition on five blocks verifies the local formula over the integers. In one step through $t$ the block index changes by at most one, and $b^{-1}$ preserves it. The displayed successive displacements also have absolute value at most one, including the transition to the next period. Reduction modulo five is injective on these possible displacements. Translation of one block and its boundary face pairing gives the tables for any $k$.

## The width-$7k$ pair is completely forced

Since $7k$ differs from 1, 5 and 10 for every positive integer $k$, $A$ must pair with $B$. There is an offset $7m+s$, where $0\le s<7$, taking $A[r]$ to $B[7m+s-r]$. When block indices are forgotten the possible pairs have types $x_j,y_{(s-j)\bmod7}$. Draw the seven undirected edges between their triangle types. Their component containing triangle type 0 has the following sizes in order of $s=0,1,\ldots,6$.
\[
                       2,\quad6,\quad8,\quad8,\quad8,\quad6,\quad8 .
\]
Every projected path lifts from any starting block, since all edges are present with their translates. A component with at least five distinct projected types therefore contradicts the four-corner condition for any $m$ or $k$. This leaves $s=0$.

For residue zero the table sends every occurrence of $x_j$ in block $i$ to the corresponding $y_{-j\bmod7}$ in block $i+m$. In particular the triangle edges include
\[
       8_i\sim10_{i+m},\qquad 9_i\sim10_{i+m},\qquad 8_i\sim9_{i+m}.
\]
Here subscripts on triangle types denote blocks. The component of $8_0$ contains $8_0,10_m,9_0,9_m,10_{2m}$. If $m\ne0\bmod k$, these are five distinct triangles. Thus $m=0$ as well. Within each block the resulting seven fixed unordered dart pairs are
\[
 (0,10),(25,28),(26,31),(27,32),(36,46),(37,40),(41,45).
\]

## Two choices determine all remaining darts in each block

Consider $C$ in a chosen block. Its partner must be $D$ locally, $C$ in another block, or $D$ in another block. Select a partner $E$ and an offset $j$, impose $u(C[r])=E[j-r]$ and its inverse, and include the seven fixed pairs in each block concerned. Compute the known steps of $a=ub^{-1}$. A known walk of length three must return to its starting point, and one of length one or two must end at another point. The complete thirty-candidate calculation gives

| Partner for $C$ | Surviving offsets $j\in\{0,\ldots,9\}$ |
|---|---|
| $D$ in the same block | 2, 8 |
| $C$ in any different block | none |
| $D$ in any different block | none |

This is independent of $k$. The tested darts belong to the one or two blocks involved, and all the imposed pairs and rotations have been specified on those blocks. To reproduce a table entry, start at $b(x)$ for each $x$ in the domain of the imposed matching. Apply $ub^{-1}$ up to three times, stopping when the next matching value is unspecified. Reject a return at step one or two, or a third step to a different dart.

Either surviving offset makes the remaining pairs compulsory. For known $u(x)=y$ and $u(b^{-1}y)=z$, the cubic law forces $u(b^{-1}z)=b(x)$. Reversal of each short cusp forces $u(p x)=p^{-1}y$. Applying these rules yields the following additional unordered pairs.

| Offset | First cubic step | Short cusp reversal | Second cubic step |
|---:|---|---|---|
| 2 | (1,34), (2,16), (7,24), (22,38) | (4,14), (13,19) | (12,43) |
| 8 | (1,4), (2,7), (24,34), (38,43) | (13,16), (14,19) | (12,22) |

Together with the seven fixed pairs and ten offset pairs, this accounts for all 24 pairs on the 48 darts of the block. There are at most $2^k$ completions.

Both phases exist independently. In a single closed block the two original oriented realizations are nonisomorphic and realize the two different local maps, after the marked link isomorphism identifies their darts. In the binary chain that isomorphism is applied separately inside each block and agrees on all six exposed darts, as proved in the construction. The involution $u$ pairs corners inside each tetrahedron, so transporting the realizations to the common link gives one of the same two local maps in each block, determined by its bit. Every assignment thus occurs exactly once on the fixed darts. The classification of the binary words up to oriented or unoriented isomorphism finishes the proof. For $k=1$ there is no other block and the two closures have distinct unoriented isomorphism signatures. [Binary construction and isomorphism classification](sphere-link-chain.md)

The verifier derives the cusp transitions from the face table, checks every offset and each forcing step, and uses no SAT solver. The independent SAT count through $k=6$ agrees. [Local verifier](sphere_chain_rigidity.py) · [Independent enumeration](sphere-block-search.md)

~~~sh
python3 -B sphere_chain_rigidity.py
~~~
