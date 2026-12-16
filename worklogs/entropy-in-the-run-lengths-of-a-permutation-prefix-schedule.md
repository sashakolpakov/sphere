# Entropy in the run lengths of a permutation-prefix schedule

The [four-pivot sphere family](four-pivot-registered-packets-and-permutation-prefixes.md) needs only the following words from its variable bin. At time $h$ take, in spatial order, the surviving leaves strictly to the left of the leaf deleted at that time; the surviving leaves have deletion labels $j>h$. The clock and the registered triples already determine the entire deletion order, using fixed site markings. This note gives an explicit family with large entropy and few changes of child in the projected deletion sequences of a fixed spatial tree.

Let $k=2^L$ be the size of the variable bin and use the complete binary tree on its spatial positions. At each internal node $v$, restrict the full chronological deletion list to that subtree. Record the binary word choosing its left or right child. Let $A$ be the sum, over internal nodes, of the number of switches between adjacent letters of this restricted word. Visits outside the subtree are omitted before counting switches. Choosing an interleaving word with equally many letters of the two types at each node determines exactly one full chronological leaf order: recursively merge the two child orders according to that word. Conversely the full order gives back every interleaving word. Assigning deletion labels in chronological order now gives a permutation in spatial order. This construction fits the sphere schedule with $g=4k+1$.

Put $s=2^{\lceil\log_2 L\rceil}$ and take $L$ large enough that $8s\le k$. At a node with $m\ge8s$ leaves, put $p=m/(8s)$. Use $p$ successive groups of runs. In each group choose $u,v\in\{0,\ldots,s-1\}$ independently and write

$$
  {\rm left}^{s+u}\ {\rm right}^{s+v}\
  {\rm left}^{3s-u}\ {\rm right}^{3s-v}.
$$

Each child receives exactly $4s$ visits per group. There are $s^{2p}$ choices and exactly $4p-1$ switches at the node. At smaller internal nodes choose the entire left word followed by the entire right word. There are $H=L-\log_2s-2$ levels of large nodes. The product count is exact:

$$
        |\mathcal F_k| = s^{kH/(4s)},\qquad
        A < k + \frac{kH}{2s} \le \frac32 k.
$$

In particular $\log |\mathcal F_k|=\Theta(k\log\log k)$. Merely forgetting the sizes of these runs would discard this entropy. The same tree and the same number of switches at every node are used by every member of the family.

## The physical cost needed for the sphere bound

It would suffice to compile the actual four-pivot rows for this family at $o(k\log\log k)$ columns, including auxiliary definitions, while preserving the two clocks and registered triples. A bound $O((k+A)u(k))$ with $u(k)=o(\log\log k)$ on this family is enough. Indeed the original inverse has at most $48B$ readings at $B$ columns before application of the fixed marking alphabet, and there are $10B$ tetrahedra. At most $1+B_{\max}$ column counts have to be tested in pigeonholing. The resulting loss in the logarithm is $O(B_{\max}+\log B_{\max})=o(\log |\mathcal F_k|)$. The preserved clocks force the sizes to tend to infinity.

Projection in the definition of $A$ matters for this target. During a projected run in a right child, the surviving portion of its left sibling is frozen; visits outside the parent can change the prefix preceding the entire parent. A representative for the frozen left word alone still occupies one slot in every row using it. Summing these references over the levels can cost order $k\log k$. The entropy calculation proves no corresponding physical bound from $A$. An improvement needs to price references or equations across those interrupted runs as well.

## An exact change of prefix equations before imposing the unary pins

Give the $w_i$ arbitrary values in a free group. Let $F_i$ be the initial product of all letters strictly to the left of $i$ in spatial order. At time $i$ let $U_i$ be the surviving prefix as above and put $X_i=U_i w_i U_i^{-1}$. If $j_1<\cdots<j_r<i$ are the earlier deletions strictly to the left of $i$, one has the identity

$$
                     X_{j_1}\cdots X_{j_r}U_i=F_i .
$$

Indeed, deleting $j$ to the left of a fixed boundary changes the prefix up to that boundary from $U_jw_jV$ to $U_jV$, by multiplication by $X_j^{-1}$ on the left. Deleting on its right leaves that prefix unchanged. Applying the updates in order proves the formula without interchanging factors.

Thus if $e_i$ is the prescribed value of the query at time $i$, the equations $e_i=U_i$ for all $i$ are equivalent to the triangular system

$$
       (e_{j_1}w_{j_1}e_{j_1}^{-1})\cdots
       (e_{j_r}w_{j_r}e_{j_r}^{-1})\,e_i=F_i .
$$

Induction in time proves the converse since the current equation contains only previous conjugates. Every $F_i$ can be specified in one cumulative chain along the initial clock. The variable part on the left reads past events in chronological order, whereas the original query reads future events in spatial order. In a daughter with a single contiguous query, the cyclic complementary word specifies $e_i$ as its inverse. Several daughters with the same query give additional equalities among those complementary words. This is a signed change of presentation; the equation by itself supplies neither compatible positive occurrence rotations nor a price for carrying it out on the triangulation.

## A linear number of block conjugations for the same family

The complete tuple $(X_i)$ in chronological order can be obtained from the original tuple of letters in spatial order with at most $A+k-1$ simultaneous block conjugations. A block conjugation moves a contiguous tuple $B$ left across a contiguous tuple $C$, conjugating each entry of $B$ by the ordered product $c$ of $C$. The resulting tuples $(cBc^{-1},C)$ have the same total product as $(C,B)$. This is an operation in a free group with both blocks specified, without a bound on their lengths.

Prove the assertion bottom up on the spatial tree. Having formed the child tuples in their local chronological orders, merge them by their prescribed interleaving. Whenever a right-child run is next, move that entire run left across the unconsumed suffix of the left-child tuple. The product of that suffix equals the product of the still-undeleted original left-child letters in spatial order. Indeed the product of the already emitted left-child conjugates times this surviving word is the original full left-child product, by the prefix update identity. The product of the entire left-child tuple is that same full product. Left cancellation gives the assertion about its unconsumed suffix. For a right-child event the prefix in the parent is this surviving left-child product followed by the local prefix in the right child. The simultaneous conjugation gives exactly the parent $X_i$ throughout the run. A left-child event already has the correct conjugate. This proves the induction. There is at most one such operation per right-child run, and the sum of the numbers of runs over all internal nodes is $A+k-1$.

This tuple change interacts with the four actual comparison sites. Write the packet letters of an address in the varying even bin as $p_i,r_i,w_i$. Set $P_i=U_ip_i$ and $R_i=r_iU_i^{-1}$, a reversible change of generators with the $w$'s fixed. Then $r_ip_i=R_iP_i$ in the spatial register and its suffixes; the pair relator $p_ir_i$ is conjugate to $P_iR_i$. Every main occurrence $U_ip_i$ is now just $P_i$. The registered triple $p_ir_iw_i$ is conjugate to $P_iR_iX_i$. The two boundary comparisons together can be charged $O(k)$ literally before the change; this statement about the main occurrences does not price substitution into boundary rows. Recovering the order after killing the $w$'s requires retaining the correspondence between $X_i$ and its marked clock letter $w_i$ in the physical record. The block count supplies an algebraic schedule for that correspondence. A realization whose total charge, including marking and both boundary rows, is $o(k\log\log k)$ on $\mathcal F_k$ is still missing. The [decoding obstruction for word substitutions](decoding-pinned-permutation-prefixes-in-four-pivot-arrays.md) explains why abbreviating the words alone cannot supply such a realization.

The [free-word verifier](verify_run_block_conjugations.py) checks the block merge against individual prefix extraction, verifies the triangular equations before imposing any pins, and checks the run-count estimate on every permutation through seven labels.
