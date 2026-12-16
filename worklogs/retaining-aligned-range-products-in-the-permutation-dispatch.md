# Retaining range products in the permutation dispatch

In the [complementary return construction](arbitrary-register-visits-with-a-complementary-return.md) all $(d-1)!$ visit orders have presentations of the trivial group. Their numerical address and time registers can be preserved at a uniform cost of **$O(d\log d)$ columns**, including the return arm. The proof below changes the physical words and their occurrence permutations. Merely abbreviating an interval in a written presentation would not give this bound.

## Replacing an aligned block by a variable

Use the planar bipartite rotation graph of a native array. Each transition from $x$ to $y$ in a positive relator is an edge from the outgoing pole of $x$ to the incoming pole of $y$. The rotations at the two poles of a given name read its occurrences in opposite directions. [Rotation criterion](projecting-chord-relations-along-a-spanning-tree-of-pins.md#local-version-at-a-singleton-relator)

Let $U=x_1\cdots x_L$ be nonempty with distinct names. Choose $k\ge1$ copies in distinct cyclic rows. Assume at every $x_i$ the selected occurrences form a consecutive block in its variable rotation, **in the same order of copies** $1,\ldots,k$. Other occurrences, including in the same rows, need not be selected. Replace each copy by the fresh letter $c$ and add two positive rows

$$
                         U h,\qquad c h
$$

with $h$ also fresh. At each $x_i$ collapse the selected rotation block to the defining occurrence. Give $c$ the rotation consisting of its copies in order followed by its occurrence in the bigon. The rotation at $h$ has degree two. The relations eliminate $h=U^{-1}$ and $c=U$, so this presents the original group. The change in column count is $L+3-k(L-1)$.

For planarity, each internal transition $x_i\to x_{i+1}$ has $k$ parallel edges consecutive at both ends. Delete all but the first, which now represents the defining word. At the incoming pole of $x_1$ detach precisely the selected consecutive incoming ends to a new pole $I_c$. Join the old pole and the new pole by a path through $O_h$. Splitting off a consecutive interval of ends and inserting this path can be done inside the old vertex disk. In plane rotation order at $I_c$ the old ends are in reverse copy order, followed cyclically by the path. At the outgoing pole of $x_L$ make the same split onto $O_c$, with joining path through $I_h$. The ends here are in positive copy order. The four path edges are the turns of the two new rows at $h,c$ and at the ends of $U$. All other exterior turns acquire exactly their new endpoints. The two splits use distinct poles even for $L=1$; the construction also works when all ends move off an old pole. When a selected copy is a whole cyclic row its former closing edge becomes the loop word on $c$ in the bipartite graph. This proves that the two resulting occurrence permutations have a common noncrossing order. [Independent rotation checks](verify_aligned_word_macro.py)

## Compressing changing interval words

Here is a sufficient time-ordered input model. A register consists of $d$ linearly ordered cells. Each cell has a current nonempty word of bounded length in distinct names, and the names that a cell ever uses belong only to that cell. Use a fixed linear cut for time. At each row the compressible pieces read intervals of complete current cells in forward order. Cut intervals at the end of the register if necessary. The rest of a row may be arbitrary protected letters. Each cell occurs in at most one compressible piece of a given row. The physical variable rotations before compression follow chronological row order, with each variable used at most once in a row. Let $q$ count the interval pieces, $p$ the protected letter occurrences and $u$ the cell changes over the period. Unaffiliated protected variables are allowed.

Choose a balanced binary tree on the cells in their numerical order. At each node $v$ split the timeline at three kinds of events:

* an update to any of its cells;
* a row with a protected occurrence from one of its cells;
* a row with an interval endpoint strictly inside its range, meaning a gap between two of its cells.

Isolate a row carrying a split event as its own time segment, with cuts on both sides. Updates between rows need only a single cut. Include the start/end time cut throughout. Every child's cuts are also cuts of its parent. A segment which contains any whole read of $v$ and no event contains only whole reads or misses of $v$; it uses a fixed version of the cells. The same whole-read property holds for the selected copies in an isolated one-row segment.

Work from the leaves up. In each time segment of a leaf give all whole reads one fresh representative by the block operation above, even for a one-letter leaf word or just one copy. In an event-free segment the required occurrences are consecutive and aligned, since they are all the uses of those names during that segment. In an isolated row a single copy suffices. At an internal node substitute one new letter for the two child representatives at every selected whole read in a segment. Each child is in a single time segment there. Its occurrences are in chronological order, with just its defining bigon occurrence outside that list. Between two consecutive selected parent reads, a child-only read would have required either an interval endpoint inside the parent or a protected use there. This proves the aligned consecutive-block hypothesis for both children. Substitution on a disjoint earlier block collapses that block to one defining occurrence and leaves the later block consecutive. All definitions survive at the charged lengths. Protected rows and sites survive literally.

At any level a given interval supplies at most two internal endpoint events, and a protected affiliated occurrence or update touches one node. Thus the total number of nonempty node segments used is $O(d+(q+p+u)\log(2d))$. Their defining rows have bounded lengths. Each interval in the final row decomposes into at most $2\lceil\log_2 d\rceil+1$ maximal full tree nodes. Its final physical cost is one letter per such node, in addition to the $p$ protected occurrences over all rows. This gives the same upper bound for the whole array. More precisely, one can charge just one pair of definitions per node segment with a whole read, and one letter per maximal node in each interval. That more precise count can use any ordered binary tree, without a balance assumption.

In the dispatch, cell $i$ owns $u_i,r_i$ and the $z_t$ installed when $i$ is visited. The forward and reverse timelines each change a cell at most once per visit. The row $A_t$ is a cyclic whole register, $V_t$ has the interval of other cells and the two terminal letters $z_t,r_j$, and $L_t$ has an interval of complete cells and its terminal $u_j$. Each therefore uses at most a constant number of linear intervals. Keep the full $P$ and every ternary $B_t$ protected. Now $p,q,u=O(d)$. The group and the physical ordered positions of $P,B_t$ survive every substitution. The usual mask and cyclic origin recover the order from these rows in the new array, even though its common column order can change. The native realization uses ten tetrahedra per resulting column.

At any resulting size $B$, let $M_B$ count the visit orders compiled to that size. Then

$$
 S_{10B}\ \ge\ \frac{M_B}{48B(4d+1)\,3^B}.
$$

Here $P$ still consists of exactly $4d+1$ original sites. The mask distinguishes its sites and the optional ternary sites from all the administrative definitions. This keeps explicit the multiplicity loss from forgetting the markings. The logarithm of the inventory and the uniform cost bound are both of order $d\log d$. The bound prices every visit order but establishes no divergent normalized rate.

The [end-to-end compiler check](verify_dyadic_dispatch.py) constructs and tests the original and final occurrence permutations, expands the definitions back to every original word, and reads the visit order from the two masks and an origin. It exhausts all 153 orders through six addresses. On the even-then-odd order at 64 addresses the literal count drops from 12,961 to 4,840 columns.
