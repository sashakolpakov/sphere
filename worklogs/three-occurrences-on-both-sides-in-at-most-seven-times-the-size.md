# Three occurrences on both sides at cost at most seven

Use the [signed list of the flag mother](../sphere-whitehead-presentations.md) with $g=N+1$ letters and $g$ cyclic words. Each letter occurs three times in total, counting signs together and retaining repetitions. The two poles of each letter are matched by the occurrence bijection, with opposite cyclic orders. A signed occurrence enters at the pole of its sign and leaves at the other pole. The turns joining each exit to the next entry form the matching $J'$, and the pole rotations form $W$. Assume this connected rotation is plane. Assume also a perfect matching between letters and words on actual occurrences. This holds in particular for every passing list, by the determinant.

**Theorem.** There is a direct operation on these signed words preserving the group, connected rotation and opposite orders. At its output every word has length three and every letter occurs three times, with
$$
                  h=g+3a,\qquad 0\le a\le 2g,\qquad h\le 7g .
$$
The inverse costs $O(h)$ bits. For sphere inputs this gives the [cubic mother](../cubic-peripheral-amalgam.md)
$$
       \Lambda=\langle r,s,t\mid r^3=s^2=t^2=(rt)^2=(st)^3=1\rangle
                   =S_3*_{C_2}S_3
$$
on $6h$ darts with transitive planar $\langle r,s\rangle$. In the earlier [cubic comparison](../cubic-heegaard-count.md) the bound was $387g$. Here even the ordered lists can be made mixed at no further cost. The proof uses signed words and permutation rotations throughout.

## A transfer through two occurrences

Choose a word $P$ of length at least four and a distinct word $Q$ containing the same letter $x$. Rotate or invert the words and choose the sign of $x$ so the selected occurrences are both positive. In $P$ let $s_0$ denote the next signed letter.

Take fresh letters $Z,Y,L$. In the two selected positions make the following changes and add three words,
$$
 P:\ x s_0\longmapsto Z,\qquad Q:\ x\longmapsto Lx,
\qquad U=Z^{-1}x s_0,\qquad V=Z Y^{-1} L,\qquad H=Y Y^{-1}L .
$$
The two consecutive occurrences in $H$ are separate darts. The equations give $L=1$, $Y=Z$, $Z=x s_0$ by reversible eliminations. All old multiplicities are preserved. Each new letter occurs three times. The word $P$ loses one occurrence, $Q$ gains one, and the three new words have length three.

Retain the old cyclic slots at $x$ and $s_0$, using their copies in $U$. The turns admit the following rotations. Poles are denoted by superscript signs.

* In the three slots at $x^+$, replace the star by a triangle on $x^+,Z^+,L^-$. The old incoming turn of $P$ goes to $Z^+$, the old third turn stays at $x^+$, and the $Q$ branch at $L^-$ runs to $Y^+$ and then by two parallel edges to $L^+$, where it takes the old incoming turn of $Q$.
* The old turn from $x^-$ to the entry of $s_0$ stays as it was, now in $U$. Subdivide the old turn leaving $s_0$ by $Z^-$ and attach to this new vertex $Y^-$ with a loop.

Indeed $U$ contributes the two edges from $Z^+$ to $x^+$ and from the exit of $s_0$ to $Z^-$ besides the unchanged turn. The other triangle edges are $Z^+L^-$ in $V$ and $L^-x^+$ in $Q$. The turns in $V,H$ give precisely the parallel pair and the loop with the indicated attachments.

The triangle expansion preserves the external order and the slot order at $x^+$. Reverse the two parallel edges together at their ends if needed to make $L^+$ opposite to $L^-$. Choose the side of the pendant attachment to make $Z^-$ opposite to $Z^+$. Finally choose the order of the loop ends to make $Y^-$ opposite to $Y^+$. These choices preserve the external face successors and add the internal face of the triangle, the digon or the loop respectively. These give the required three extra faces for six new vertices and nine new edges. A subdivision along the interior of an edge is separate from the change at a vertex, even when a turn is a loop or $s_0$ uses the name $x$.

## Scheduling at most $2g$ transfers

Choose a perfect matching. Each old letter now has an owner word containing its assigned occurrence. For each of its two other occurrences draw one directed arc from the word containing it to its owner word. The outdegree minus indegree at a word of length $d$ is
$$
                            (d-1)-2=d-3.
$$
Delete directed cycles, including loops, until the digraph is acyclic. This preserves every difference. Process the vertices in a topological order.

At $P$ all incoming insertions have arrived. Its current length is three plus its remaining outdegree. Mark the occurrences specifying the remaining outgoing arcs. The three unmarked positions guarantee that if a mark remains, there is a marked occurrence adjacent to an unmarked one. Orient $P$ to read this pair as $x s_0$ in that order. The destination $Q$ has not yet sent an arc and its matched occurrence is still there. Apply the transfer. Take the new $Z$ in $P$ to be unmarked. This consumes just the chosen mark and retains the other ones. A processed word finishes at length three and the new words require no processing.

For the inverse mark the old words, the types $U,V,H$ of the others, the letter types and the defining slot of each $U$. Record orientations as needed. In the old words expand each signed $Z$ by its defining word $U$, inverting the substitution for the opposite sign. Ignore $L$ wherever it occurs. These substitutions are triangular in creation order, even if a word or a letter has subsequently been reversed. There is no need to encode that order. The defining slot for a given $Z$ is found by incidence. Every occurrence moved out of a current old word appears once in its defining substitution. Consequently each old occurrence is recovered exactly once, with its place in the old pole rotation unchanged. All marks are from fixed finite alphabets. This recovers the original registration and rotation up to simultaneous relabelling in $O(h)$ bits.

## Counting subgroups of the cubic mother

Put $r=W$, $s=J'$, $t=J$ on the final $6h$ darts, where $J$ pairs the two poles by matching occurrences. Then $t$ reverses $r$ and $st$ has two cycles of length three per word. Both factors of $\Lambda$ act freely. We have
$$
              \langle r,s\rangle\text{ transitive},\qquad c(rs)=h+2.
$$
For a stabilizer $D$ write $R_D$ for the normal closure in $D$ of all intersections with conjugates of $\langle rs\rangle$. The signed word test here is $D=R_D$. Indeed after the $rs$ returns are killed the $r,s$ transports are unique up to choice of base transports by [integration](one-product-equation-for-each-paired-triple.md#two-pairs-on-the-same-darts). With those transports trivial the $t$ values are constant along $r$ and inverted at the other pole by $(rt)^2=t^2=1$. The relations $(st)^3$ are precisely the signed words. This also follows from the [amalgam calculation](../cubic-peripheral-amalgam.md).

Let $A_h$ count conjugacy classes of such $D$ of index $6h$ satisfying these conditions and free on both factors. With $g=N+1$ the inverse gives
$$
               S_N^{(1)}\le C^g\sum_{a=0}^{2g}A_{g+3a}.
$$
In fact a marked input tree determines the old words with their rotations, and those recover the input by the [native inverse](../sphere-whitehead-presentations.md). Only one choice of tree and successful transfer history per input is needed. The linear comparison in the [other direction](../cubic-peripheral-amalgam.md) applies to all these classes.

For a pass the signed matrix is unimodular. Use the [direction lemma](a-mixed-direction-at-the-original-index.md) to orient the returns so that both marks occur on every $r$ triple. For fixed marked $r,s$ the only unknown is then a bijection of two $h$-sets. In the [ordered product test](one-product-equation-for-each-paired-triple.md) every variable now has **exactly three occurrences** too.

[Local rotations, simultaneous inserts and full word checks](verify_three_occurrences_on_both_sides.py)
