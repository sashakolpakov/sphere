# Arbitrary register visits with a complementary return

For $d\ge2$ fix a position $k$ on a circle of $d$ indexed slots. Every permutation of their visit order ending at $k$ gives a closed native sphere schedule on $m=4d+1$ names. A marked starting circle and $d$ ternary words distinguish all $(d-1)!$ orders. The forward and return arms certify the group at their exact switch budget. Their literal word selection costs $O(d^2)$ columns; its shorter asymptotic pricing is a separate question.

## The dispatch

There is a pair of address names $u_i,r_i$ in each slot, two fresh names $w_t,z_t$ for each time $t$, and a marker $h$. Use the initial full word

$$
       P=(h,w_d,z_d,\ldots,w_1,z_1,
               u_{k+1},r_{k+1},\ldots,u_k,r_k)
$$

with the slot subscripts read cyclically. At a typical step the circle, read from $h$, has its remaining time packets in reverse chronological order, followed by a register circle cut at a specified boundary, followed by the spent packets. Its register block starts just after the previous visited slot (initially after $k$). An unvisited slot contains $u_i,r_i$ and a visited slot contains the single $z_s$ installed at its visit $s$. Write $j$ for the new address, $A_t$ for this entire register block and $L_t$ for its prefix ending at $u_j$. The prefix is nonempty and proper since the slot is intact and followed by $r_j$. Write $U_t$ for the circular register list with both names of slot $j$ omitted, starting just after that slot. It has at least one site.

1. Split off the full $A_t$ and reinsert it in the same gap, rotated to read $r_j,U_t,u_j$. Retain the split word $A_t$, of length $2d-t+1$.
2. The three sites $w_t,z_t,r_j$ are now consecutive. Split them off as the word $B_t=(w_t,z_t,r_j)$ and insert the rotation $(z_t,r_j,w_t)$ immediately before $u_j$ at the other end of $U_t$. This leaves the new register block $U_t,z_t$ followed by the new spent packet $r_j,w_t,u_j$ and the earlier spent packets. Retain $B_t$.

Each operation is exactly two transpositions. For the first one, cutting a block from one circle gives a circle for that block and a complementary circle; any chosen gap in each specifies their join. Their reunion here is a nontrivial rotation, since $L_t$ is proper.

## The complementary reverse arm

Return through the same full circles in reverse order, changing the intermediate split in *both* operations of every visit.

For the reverse of step 2, let $a$ be the site immediately before $w_t$ in the forward circle and $b$ the last site of $U_t$. The two forward right transpositions are $(a,r_j)$ and $(w_t,b)$. They are disjoint: the marker $h$ keeps $a$ in the outside part even on the last packet, while $b$ belongs to the nonempty $U_t$. Thus undo the first transposition before the second on the return. In the post-firing circle, the segment just after $a$ through $r_j$ is $U_t,z_t,r_j$. Retain this daughter

$$
                             V_t=(U_t,z_t,r_j).
$$

For the reverse of step 1, the full register block is in the order consisting of the suffix of $A_t$ followed by $L_t$. Cut $L_t$ alone, retain that daughter, and reinsert it just before the suffix in its original order. This restores the entire old circle, including its boundary with the time packets and ledger. Thus the schedule really closes at $P$. It uses $8d=2(m-1)$ transpositions, even at the first and last visit.

## The group and the readout

Retain $P$ as well as $A_t,B_t,V_t,L_t$ for every $t$. From the cyclic presentation of $A_t$ as $(r_j,U_t,u_j)$ and the relation $V_t$ one obtains

$$
                       z_t r_j=U_t^{-1}=u_j r_j,\qquad z_t=u_j.
$$

For $t<d$, the next full register word $A_{t+1}=(U_t,z_t)$ additionally forces $r_j=1$. Hence every $r_j$ except $r_k$ is already trivial. Put $v_i=u_i$ for $i\ne k$ and $v_k=u_k r_k$. The initial register relation $A_1$ gives their full cyclic product as one. At every intermediate visit each complete slot other than $k$ reads $v_i$ in the group, irrespective of whether it has already been visited.

For $t<d$ its prefix $L_t$ reads the interval of consecutive $v_i$ after the previous visited slot up to and including this visit, with initial boundary after $k$. Fix prefix products in the $v$-circle, based at that gap; this is consistent across wraps by $A_1$. Each interval equates the prefix products of its two endpoint gaps. The first $d-1$ intervals visit all $d$ gaps along a path, hence all prefix products are equal. Every $v_i$ is one. The final prefix ends with $u_k$ and all its preceding complete slots are one; thus $u_k=r_k=1$ as well. The ternaries now kill all $w_t$, and $P$ kills the sole remaining letter $h$.

The switch graph is connected: a potential constant on each component would assign to each name the difference across its edge in the full $P$ circle. This character telescopes around every snapshot, so triviality forces every such difference to vanish. The full circle then has only one component. The [native realization](realizing-selected-permutation-cycles-in-the-six-word-action.md) gives $10B$ tetrahedra at the selected literal size $B$. Since $|V_t|=|A_t|$ and $|L_t|\le|A_t|-1$, one may take $B\le 4d+1+\sum_{t=1}^d(3(2d-t+1)+2)$.

In a reading of the unmarked output mark $P$ and the sites of the ternaries, at cost at most $3^B$. Choose the origin $h$ on $P$ in at most $m$ ways. This names every variable in the prescribed order without requiring a common column order across inputs. In each marked ternary the name $w_t$ identifies its time and the name $r_j$ identifies its address. The usual $48B$ bound for the numbered native pair applies. In particular the $(d-1)!$ records are genuinely different as numbered data even though the entire period returns to the same $P$. This literal bound does not transfer their factorial count to superexponential sphere growth.

The [exhaustive schedule and decoder check](verify_register_visit_return.py) constructs every order ending at the designated slot through $d=7$. It checks both reverse splittings and the exact switch budget. The decoder receives only the cyclically oriented starting word, its marked origin, and the unordered collection of marked ternaries. The test relabels every name, cyclically rotates each word independently, and shuffles the ternaries before decoding. The signed group reduction is also checked independently through $d=5$.
