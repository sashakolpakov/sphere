# Pricing only the interval between consecutive register visits

In the [renewed-cell schedule](completely-renewing-a-registered-cell-at-each-visit.md) let $a_t$ denote the block visited at time $t$, including the distinguished last visit. Write $d$ for this total number of visits and $G$ for the number of blocks. Keep the time clock and all the firing words. There is a native presentation of the same trivial group with the following literal cost:

* $O(d+G)$ columns cover both arms apart from one interval per transition;
* at transition $a_{t-1}\to a_t$, that interval is the sequence of complete cells strictly between the two endpoints on **either** of the two arcs of the register, in numerical forward order. The choice may be made separately at every transition.

Each such interval occurs in exactly one remaining long definition. The two end cells are priced in the linear term. An empty interval costs no definition. For a repeated visit one may take the empty interior. These surgeries keep the clock word, firing words and pointer names, hence the existing anonymous partition inverse and exponential marking bound apply.

## Removing a common arc while preserving the later row

Use the occurrence permutations and planar bipartite turn graph of the [point slide](sliding-two-native-relators-that-differ-in-one-slot.md). The word-valued version takes cyclic rows $QX,QY$ to

$$
                          QY,\quad Xh,\quad Yh .
$$

Here $X,Y$ are nonempty and $h$ is fresh. Take the case used below: $Q$ is nonempty, its names are distinct and absent from $X,Y$, and its copies are consecutively aligned in forward variable-rotation order from the old to the later row. A name may occur in both $X$ and $Y$. Keep the later row intact. Remove the earlier $Q$, keep the old $X$ positions, and insert a copy of each site of $Y$ immediately before its site in the later row. Use the unique degree-two rotation at $h$. Eliminating $h$ imposes $X=Y$ in the presence of $QY=1$, giving exactly the original group.

For the rotation check delete the earlier internal turns of $Q$. At the first $Q$ letter, the incoming turns from the last letters of $X,Y$ are adjacent. Bypass that corner to join the two outgoing poles through the new incoming pole of $h$. At the last $Q$ letter make the corresponding bypass between the two incoming poles of the first letters of $X,Y$, through the outgoing pole of $h$. Each internal turn in the added $Y$ copy runs parallel to the surviving turn; inserting its sites before the later occurrences puts the new edge on compatible sides in the opposite plane rotations. These operations are at specified halfedges. A shared variable between $X$ and $Y$ does not identify those halfedges, and the construction also works for a one-letter $Q$. This gives the stated native array. The successor side of each surviving occurrence remains available for the next slide.

On the forward arm $A_t$ and $A_{t+1}$ differ just at their fired cell. Between them $B_t$ uses only names of the old or new cell and a clock name. The unchanged complement is aligned in its entirety, so the slide replaces the earlier full row by two bounded words and retains the later full row. Work from earliest to latest. The one final full register has $O(G)$ letters.

## The return arm

The return has consecutive rows $V_t,L_t,V_{t-1}$ for each $t\ge2$. One may use the complementary suffix in place of $L_t$. Indeed, if the old register reads $LS$, its rotation reads $SL$. Returning from $SL$ to $LS$ can be effected by splitting off either $L$ or $S$ and joining it at the other end. Both are nonempty, the full circles at the ends are identical in the two choices, and the cost is two switches. The retained full $A_t$ before word surgery gives $LS=1$, so either daughter imposes the same group condition. Transitivity follows as in the original full-circle schedule from triviality and the unchanged full starting circle.

Call the chosen daughter $K$. Delete its end-cell fragments conceptually to get the interior word $P$. Let $Q$ be the word of complete cells in the opposite open arc. For equal endpoints the two interiors are empty and the full complement, in some order. Outside the end cells the cell versions agree at the two successive times. Consequently $P$ occurs as a single contiguous word in all three rows. The word $Q$ occurs contiguously in the two outer rows and is absent from $K$. All the other parts of each row have bounded length, since a cell has at most three sites. These statements concern cyclic rows; a linear cut for writing down a row may be moved before the surgery.

If $Q$ is nonempty, slide the outer rows $QX,QY$ as above. The occurrences on $Q$ are consecutive across $K$. On $P$ we now have three copies in order: the earlier copy retained in $Xh$, the one in $K$, and the one in the fresh $Yh$ just before the surviving $V_{t-1}$. If $P$ is nonempty, replace these three aligned copies by one fresh representative in each row and retain its defining rows $Pz,cz$ by the [aligned block substitution](retaining-aligned-range-products-in-the-permutation-dispatch.md). Only the definition $Pz$ has unbounded length. The original later $V_{t-1}$ was untouched. If $Q$ is empty, use just the aligned copies in $V_t$ and $K$ and leave $V_{t-1}$ untouched. Equivalently duplicate $V_{t-1}$ in adjacent positions and apply the three-copy operation. If $P$ is empty, the new rows already have bounded length.

Sweep in decreasing $t$. All new occurrences at a surviving row were inserted on its predecessor side; hence the next untreated triple has the same alignments. The last unslid $V_1,L_1$ cost $O(G)$ together. All protected clock and firing occurrences survive. This proves the claimed linear overhead.

## A bound depending on the visit sequence

Choose any ordered binary tree $Y$ with the register blocks as leaves in circular register order, cut to give an ordinary leaf order. Let $\operatorname{dist}_Y$ denote edge distance. One can achieve

$$
 B=O\!\left(d+G+\sum_{t=2}^d\operatorname{dist}_Y(a_{t-1},a_t)\right).
$$

Choose each $P$ to be the open interval between its two leaves in the linear order (and empty for equal leaves). Its maximal complete subtrees are off-path children along the tree path between those leaves, so there are at most the length of that path. It remains to bound the cost of definitions, which cannot be inferred from the number of references alone.

For a tree node with leaf set $I$, take maximal runs of visits **outside** $I$. A transition with either endpoint inside $I$ cannot read the whole of $I$ in its open interval. Within an outside run, an interval reads all of $I$ or is disjoint from it, and no cell in $I$ changes. The bounded pieces created on the return sweep use original register names only at the endpoint cells of that transition. At any other block, the sole residual occurrence from that step is the defining copy in $Pz$. Such copies are in the original return order in each variable rotation: the aligned block operation collapsed the three targeted occurrences on the predecessor side of the surviving next row. Forward-arm definitions, the boundary rows and the protected clock are outside this return sequence. Thus at every whole read in the same outside run, the two child representatives occur consecutively in the same order, ignoring rows that miss $I$. A parent run is contained in one run of each child. The binary aligned substitution now uses at most one bounded definition pair per nonempty outside run per node, including the bounded cell definitions at leaves. The few full boundary rows may be kept literally.

The number of outside runs is bounded by one plus the number of transitions crossing the edge above that node. Summing over nodes counts each step once for each edge on its tree path and pays $O(G)$ for the first runs. This prices both the definitions and the final references.

In particular let $\delta_t$ be the shorter circular distance between successive block positions in any chosen layout. Then one can attain

$$
 B=O\!\left(d+G+\sum_{t=2}^d \log(1+\delta_t)\right).
$$

To see this, space the $G$ blocks around a circle of $M$ slots, where $M$ is the smallest power of two at least $G$. Each gap has at most two steps. Randomly shift the balanced dyadic tree on these slots. At scale $2^j$ the probability that a shorter arc of $s$ steps crosses a boundary is at most $\min(1,s/2^j)$. Summing these probabilities over scales bounds the expected tree distance by $O(\log(1+s))$ for $s\ge1$, and equal slots have distance zero. Erase dummy leaves and suppress unary nodes. Some shift gives the sum bound, with a cut and orientation allowed by the preceding construction.

These bounds give a genuine saving on locally moving schedules. A fixed binary tree and a walk of total tree length $D$, with visit boundaries marked, can themselves be specified in $O(G+d+D)$ bits: describe the plane tree, its starting leaf, the directed edge steps and their separators. For the logarithmic displacement bound, specify a starting site and signed distances with a self-delimiting integer code, at $O(d+\log G+\sum_t\log(1+\delta_t))$ bits. Anonymous blocks acquire names from their positions. Thus selecting input families solely by either small walk cost cannot prove a divergent rate from the displayed estimates. Further savings could come from sharing overlapping interval definitions that this tree charge prices separately.

The [physical verifier](verify_complementary_register_slides.py) builds the original and shortened occurrence permutations and checks the recovered predecessor chains for all 415 partitions in the original seven test families. Each is tested with prefix, suffix and shorter-daughter choices. These finite tests exercise the slides; the visit-dependent cost bound is the counting argument above.

The [outside-run verifier](verify_outside_run_register_ranges.py) also performs the tree substitutions on the physical rows. It checks the number of references against the total tree distance, expands every interval back to its original word, and reads the partition after the substitutions. It checks 820 combinations of partitions and tree shapes before the larger schedules.
