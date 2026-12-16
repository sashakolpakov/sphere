# A linear relative certificate for an arbitrary permutation of packets

Let $g\ge2$, let $\alpha=(0,1,\ldots,g-1)$, and let $\beta$ be any full cycle on these indices. A register can change from its $\alpha$ packet order to its $\beta$ packet order along two shortest transposition paths. Their combined positive relations identify all packet half-products. In the two-letter model the complete relative presentation, including the initial full register, uses exactly **$6g-2$ physical columns** after erasing repeated null words. The same final presentation works for every $\beta$. Its group is infinite cyclic. Registration of a particular $\beta$ must therefore come from additional physical rows of a surrounding sphere schedule. The erasure criterion below specifies which of those rows can intervene.

## The two circular orders

Use sites $p_i,q_i$ and the initial register $P$ with
\[
             P(p_i)=q_i,\qquad P(q_i)=p_{\alpha(i)}.
\]
Right-multiply $P$ by a permutation $a$ on the $p$ indices and $b$ on the $q$ indices. Put $A=\alpha a$ and $B=\alpha b\alpha^{-1}$. The current permutation sends $p_i$ to $q_{\alpha^{-1}A(i)}$ and $q_{\alpha^{-1}j}$ to $p_{B(j)}$. The first return on the $p$ indices takes two steps and is $BA$.

One path first takes $a$ from the identity to $\alpha^{-1}$ along a shortest path, and then takes $b$ to $\alpha^{-1}\beta\alpha$ along a shortest path. At its midpoint $A=B=1$ the $g$ cycles are the packets
\[
                         C_i=(p_i,q_{\alpha^{-1}i}).
\]
Retain all of them. Initially the pairs $(q_{\alpha^{-1}i},p_i)$ occur in order $\alpha$. At the endpoint $Q$ the pairs $(p_i,q_{\alpha^{-1}i})$ occur in order $\beta$. The two factors act on disjoint supports, and each has length $g-1$, so the path has minimum length $2g-2$.

In the quotient by the packet words, put $x_i=p_i$, so $q_{\alpha^{-1}i}=x_i^{-1}$. Any current $BA$ cycle then gives the word with successive factors $x_i x_{A(i)}^{-1}$ in its cycle order.

## The second path

For $i=1,\ldots,g-1$, put $p=i-1$. At the start of this transfer $A$ is the $\alpha$ cycle restricted to $p,\ldots,g-1$, and $B$ is the $\beta$ cycle restricted to $0,\ldots,p$. Each fixes all omitted indices. First insert $i$ into $B$ in its prescribed restricted $\beta$ order. Then remove $p$ from $A$. Each operation is one transposition. Before the two operations and after them $BA$ has one cycle since the two active cycles have one common index. At the intermediate state their common indices are $p,i$. The $BA$ cycle through $p$ first uses $A(p)=i$ and then follows the $B$ arc from $i$ back to $p$. Its physical word, starting at $p_p$, is
\[
           p_p q_{\alpha^{-1}i}\ C_{s_1}\cdots C_{s_k},
\]
where $s_1,\ldots,s_k$ are the intermediate $B$ indices on that arc. All satisfy $s_j<p$ and $A(s_j)=s_j$. Retain this daughter. At the endpoint $A=1$ and $B=\beta$, giving exactly the same $Q$. The second path is also shortest.

Run the first path forward and the second in reverse. Keep $P$, the first midpoint packets, and the second path daughters, leaving $Q$ unmarked. A packet $C_s$ used as an entire token in a daughter is available for erasure starting at its midpoint relator. In reverse transfer order the other later-indexed daughters contain either another complete copy or neither letter. The two partial appearances of its letters as pivot ends occur only at transfers $i\le s+1$, after all the complete copies in this reading direction. Thus successive complete copies are aligned at both ends until all are erased. The resulting $g-1$ daughters have *literally* two columns each. They give $x_{i-1}=x_i$, with no further relation from $P$ since its word telescopes in the packet quotient. The column count is $2g+2g+2(g-1)$. The two switch supports remain distinct components in this relative construction. Their plane occurrence orders can be obtained component by component, or by restricting the full time-layer array to the retained cycles. [Rotation and selective realization](realizing-selected-permutation-cycles-in-the-six-word-action.md)

The [permutation verifier](verify_moving_pivot_packet_return.py) checks both full orders, every moving-pivot step, the exact daughter words, all successor-side token erasures, the resulting plane rotations and the final column count on all 5,913 cyclic orders through $g=8$.

## Erasing a null word needs alignment only at its two ends

Write $f$ for the row cycles, $r$ for the variable rotations and $s=f^{-1}rf$. Suppose the occurrence system is planar, a retained row is $(x_1,\ldots,x_k)$, and another row contains the consecutive occurrences $y_1,\ldots,y_k$ spelling the same variable word. It suffices that
\[
                    r(x_1)=y_1,\qquad r(x_k)=y_k .
\]
One may instead have the two predecessor equalities. Interior letters may have unrelated intervening occurrences in their variable rotations. Under these conditions the entire segment $y_1,\ldots,y_k$ can be erased, taking first returns of $r$ and $f$. The retained null word makes this a group-preserving operation.

For a segment comprising its entire row, simply delete its edges at both poles. Otherwise put $z=f^{-1}(y_1)$, which is outside the segment. First delete edges $y_1,\ldots,y_{k-1}$ from both plane rotations. This always preserves planarity. The shortened outgoing rotation still sends $x_k$ to $y_k$. At the incoming side $s(x_k)=f^{-1}r(x_1)=z$, and this adjacency also survives. The two-edge bypass around the corner of $x_k$ removes $y_k$ at black and $z$ at white, relabelling the white end of $y_k$ as $z$. These are exactly the first-return conjugate rotations, since $z,y_1,\ldots,y_{k-1}$ were the $f$ preimages of the erased segment. The case $k=1$ uses the same bypass directly. Reversing both pole rotations gives the predecessor version. [Corner bypass proof](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-an-aligned-copy-of-an-arbitrary-relator)

The [endpoint checker](verify_endpoint_guard_erasure.py) enumerates small planar rotation systems, including 1,179 systems with a genuinely interrupted interior position, and checks the shortened occurrence permutations.

## External rows and expanded packets

A switch at a seam tail carries along the entire contiguous string preceding its next seam tail. Thus a two-site packet can represent two nonempty words $L_i,R_i$, in order $L_i R_i$ on the initial register and $R_i L_i$ at $Q$. A complete idle copy in the displayed daughter spells exactly $C_i=R_i L_i$. Its guard ends are the first letter of $R_i$ and the last letter of $L_i$. They are adjacent inside the old cyclic packet. They lie at the two outer ends of the packet in the new linear register. This distinction matters when placing a neighboring firing.

The isolated erasures still work in a larger planar array if, on the chosen two endpoint rotations from the stored packet toward its required copies, the next required copy is the immediate successor at **both** ends each time. External uses of interior letters are unrestricted. With an obstruction at either end, one can erase the common initial list of available copies. For this one-sided procedure the residual literal cost is exactly
\[
       \sum_s |C_s|\,
       (\text{number of complete idle uses of }C_s
          \text{ left after that common initial list}).
\]
This is in addition to the templates, initial register, partial pivot terms and external rows themselves. Even one intervening use at an end can leave many copies on its far side. Marked copies one chooses to preserve likewise interrupt that direction. The formula charges an explicit procedure and allows other native moves to improve it. The local theorem supplies no partition inverse after the erasures.
