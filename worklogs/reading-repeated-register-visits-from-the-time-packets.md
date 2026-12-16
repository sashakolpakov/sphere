# Reading repeated register visits from the time packets

Partition $gb$ times into $g$ anonymous blocks of size $b$, with $g,b\geq1$. There is a closed native schedule whose marked **time word and firing words alone** recover this partition. It uses $m=4d+1$ letters and exactly $2(m-1)$ transpositions, where $d=gb+1$. Its selected words present the trivial group for every partition. Its complete word selection compresses from $O(d^2)$ to $O(d\log(2d))$ columns. No numerical address circle is needed for registration. The number of distinct marked readouts is exactly
$$
                           \frac{(gb)!}{(b!)^g g!}.
$$

## A block reuses its own output letter

Temporarily order the blocks arbitrarily. Append a distinguished singleton block $k$ at time $d$, after the regular visits. For a block $i$ visited $b_i$ times ($b_i=b$ on the regular blocks, $b_k=1$) its initial stack in the register is
$$
                  u_{i,b_i},\ldots,u_{i,1},r_{i,0}.
$$
Every physical letter described as fresh is distinct. Cut the register circle just after the closing block $k$. Write its resulting initial linear word as $A_1$. For each time $t$ provide a packet $(w_t,z_t,q_t)$ when the block will be visited again, and $(w_t,z_t)$ otherwise. Let $Q_t$ denote the optional one-letter word $q_t$ or the empty word. The full starting circle is $P=(T,A_1)$, where $T$ starts with a marker $h$ followed by the packets in reverse chronological order, each packet in its indicated order. There are $d+g+1$ stack sites, $2d$ compulsory packet sites, $d-g-1$ optional sites and one marker. Their sum is $4d+1$.

At a visit to $i$ for the $s$th time, let $u=u_{i,s}$. The tip $r$ is $r_{i,0}$ on the first visit and $z_p$ of its immediately preceding visit $p$ on every later visit. Before firing, $u,r$ are consecutive. Indeed, after a nonterminal visit its block reads
$$
  u_{i,b_i},\ldots,u_{i,s+1},z_t,q_t,q_{p_{s-1}},\ldots,q_{p_1},
$$
where $p_j$ denotes its $j$th previous visit. The earlier tail is empty for $s=1$. A terminal visit leaves just $z_t$ followed by the earlier $q$'s. Other blocks stay in their order. At every full firing boundary the circle is the remaining time packets, the linear register $A_t$, then the spent ledger containing $h$. Its register starts immediately after the preceding replacement $z_p Q_p$ or initially after $k$. No unvisited pair $u,r$ straddles that cut. After a nonterminal visit the pending pair ends in the new $z_t$ and lies before the cut after $q_t$; no later firing cuts through it until this block is chosen again. After a terminal visit the current block has no pending pair.

Write $L_t$ for the prefix of $A_t$ ending in $u$ and $U_t$ for the register with $u,r$ omitted, starting just after $r$. The prefix is nonempty and proper. The register contains at least two blocks and the other block contributes a site to $U_t$.

1. Split off $A_t$ and rejoin it in its old gap, rotated to $(r,U_t,u)$. Retain its split word $A_t$.
2. The final unused packet is now followed by $r$. Split off $B_t=(w_t,z_t,Q_t,r)$ and reinsert the rotation $(z_t,Q_t,r,w_t)$ immediately before $u$. Retain $B_t$. The next register is $(U_t,z_t,Q_t)$ and the spent ledger acquires $(r,w_t,u)$ at its front.

Undo the visits in reverse. In the second move let $a$ be the predecessor of $w_t$ before the forward split and $e$ the final letter of $U_t$. Its forward right transpositions are $(a,r)$ and $(w_t,e)$. The marker keeps $a$ outside the packet and the register even when it is the final firing. These two swaps are disjoint. Undo $(a,r)$ first and retain the daughter
$$
                              V_t=(U_t,z_t,Q_t,r).
$$
For the reverse of the first move, cut the prefix $L_t$ out of the rotated circle, retain it and put it back before the complementary register suffix. This reproduces every old boundary including the initial $P$. Each visit and its return use eight transpositions. These descriptions also cover an empty $Q_t$, a one-site $L_t$ or a one-site $U_t$.

## Nonabelian reduction at every depth

The words $A_t=(r,U_t,u)$ and $V_t$ imply $z_tQ_t r=U_t^{-1}=u r$, hence
$$
                                  z_t Q_t=u .
$$
For $t<d$ the next register $A_{t+1}=(U_t,z_t,Q_t)$ also gives $r=1$. Each regular initial tip and each tip produced at a nonterminal regular visit is therefore one: each is consumed on a later or current *regular* visit before $d$. Thus on a nonterminal visit $q_t=u_{i,s}$ and $z_t=1$; on a terminal visit $z_t=u_{i,s}$. In particular a complete regular block always has the group product of $u_{i,b},\ldots,u_{i,1}$, in that order. More precisely, dropping its trivial tip, the displayed state after a nonterminal visit reads exactly that sequence, with consumed entries represented by their $q$'s. The gap after the replacement $z_t Q_t$ consequently represents the static gap immediately after $u_{i,s}$. On a terminal visit the same statement follows from $z_t=u_{i,b}$.

For the static cyclic list take the $gb$ individual regular $u$'s in their initial order and the single closing item $v_k=u_{k,1}r_{k,0}$. The group word $A_1$ makes their cyclic product one. Prefix products based at the gap after $k$ therefore give consistent values on its $d$ gaps. The physical $L_t$ at every $t<d$ starts after the preceding replacement and ends at the present untouched $u_{i,s}$. By the preceding explicit block states its group word is exactly the clockwise interval between the preceding static gap and the static gap after $u_{i,s}$, including across the fixed cut. The first $d-1$ such intervals visit all regular gaps once, so all $d$ prefix products agree, and every regular $u$ as well as $v_k$ is one. The last prefix ends at $u_{k,1}$ with only trivial regular letters before it. Hence $u_{k,1}=r_{k,0}=1$, including the tip not covered by any subsequent $A$ relation. Every packet letter except the $w_t$ is now trivial. Each $B_t$ kills its $w_t$ and $P$ kills $h$. As in the [single-use return](arbitrary-register-visits-with-a-complementary-return.md), the full initial circle and trivial selected group force the switches to act transitively by the component-potential argument. The [native realization](realizing-selected-permutation-cycles-in-the-six-word-action.md) applies.

The marked clock can be a physical row $T$ without the address register. At the very first split, the two daughters are $A_1$ and its entire complement $T$. Select both there and omit $P$. The two daughter relations imply $P$ in the group. Transitivity is a statement about the unchanged schedule. Every selected $A,V,L$ has at most $m$ letters and every $B$ has at most four, giving the stated cost.

## The anonymous readout

Mark the clock, its origin $h$, and the $w$ and $z$ sites on it with constant-alphabet masks, together with the firing rows. Reading the packets in reverse chronological order identifies $w_t$ and $z_t$ for every time even when packet lengths differ. In each firing row the unique $w_t$ gives the present time. Besides its own $z_t$, that row contains an earlier clock $z_p$ exactly when its block has previously been visited; in that case $p$ is its immediate preceding visit. A first-visit tip $r_{i,0}$ occurs outside the clock. These directed predecessor chains recover the blocks on the time set. The extra final singleton is discarded. Conversely every partition has such a realization, for example by ordering its blocks by their first appearances. At any column cost $B$ the masks use $\exp(O(B))$ descriptions. The marking loss therefore has logarithm linear in the number of retained columns.

## Cost with whole stacks as cells

The [aligned binary range construction](retaining-aligned-range-products-in-the-permutation-dispatch.md) gives an upper cost of $O(db+d\log(2g))$ while keeping the entire clock and every firing word intact. Use one leaf per original stack, including the final singleton stack. Assign $z_t,q_t$ to the block fired at $t$ and leave the $w_t,h$ unaffiliated. At all times a regular stack has at most $b+1$ sites. Each $A_t,V_t,L_t$ consists of a bounded number of intervals of complete current stacks together with protected portions of at most two stacks. For $V_t$ these are the puncture and its terminal letters, where the current and immediately previous versions differ only in that stack. For $L_t$ the two partial stacks are the endpoint blocks. Splitting a wrapped interval at a fixed cut has constant cost in interval pieces. There are $O(d)$ state changes on the two arms.

Count protected events at each internal binary-tree node by distinct affected rows, even when several letters of that row belong to the same stack. Apart from the clock, each row touches only a bounded number of stacks partially or at protected sites. The single clock row touches at most all $g+1$ stacks. Therefore all updates, interval boundaries and protected uses cause $O(d\log(2g))$ internal node segments and $O(d)$ leaf segments. At internal nodes the physical definitions use two child letters. At leaves each definition has length $O(b)$ and all literal boundary portions outside the definitions also cost $O(db)$. The proof of the aligned block operation applies even when just one selected stack occurs in the segment. The final interval decompositions use $O(d\log(2g))$ letters. This accounts for every physical word and preserves the direct time-packet decoder.

## Cost after physical range substitutions

The [aligned range construction](retaining-aligned-range-products-in-the-permutation-dispatch.md) gives $O(d\log(2d))$ columns uniformly in $b,g$. Give each individual visit its own fixed numerical cell at the position of its original $u_{i,s}$, with the positions of a block in descending $s$. Initially only its first-visit cell has a second letter, the initial tip. At a nonterminal visit the fired cell changes from $(u,r)$ to $q_t$ and the immediately preceding cell, for the next visit of that block, changes from $(u_{i,s+1})$ to $(u_{i,s+1},z_t)$. At a terminal visit replace $(u,r)$ by the single $z_t$. This gives the required physical order and assigns every name used in a register to a single cell for its entire history. Each cell always has length one or two. Its chronological state changes a bounded number of times over both arms. The cut after $z_t Q_t$ is a cell boundary. The three long row types each use a bounded number of intervals and a bounded number of additional letters. Keep the clock and the firing rows protected, with $O(d)$ occurrences in total. The range construction now preserves both the group and the predecessor-chain decoder at the claimed cost.

A second bound is $O(db+d\log(2g))$. Use the regular blocks themselves and the closing block as the leaves of the range tree. They cost at most $b+1$ letters per leaf definition. The endpoints of the intervals in $A,V,L$ contribute at most two partial blocks per row. Price their letters at $O(b)$ per row; at higher levels charge only the distinct endpoint blocks and cells with updates. The firing row touches one regular or closing block. The one protected clock row touches at most $g+1$ different blocks, hence at most $2(g+1)-1$ tree nodes in all. There are $O(d)$ leaf segments and $O(d\log(2g))$ segments at internal nodes. This gives the second bound. Either tree may be used for any given input.

For $b=2$ the exact inventory is $(2g-1)!!$. A uniform cost $o(g\log g)$ on all such inputs, or on a subfamily of logarithmic size $\Omega(g\log g)$, would therefore give the desired unbounded sphere rate after the exponential marking loss. The present uniform bounds reach $O(g\log g)$.

The [finite check](verify_repeated_register_visits.py) constructs both arms as explicit permutations, checks each swap, the closing circle and transitivity, and verifies the signed group elimination on the smaller instances. Its decoder receives randomly renamed, rotated and shuffled firing words, the independently rotated clock and its masks, with every numerical address hidden.
