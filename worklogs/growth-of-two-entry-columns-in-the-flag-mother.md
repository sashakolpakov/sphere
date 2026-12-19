# Growth of two-entry columns in the flag mother

Work over $\mathbb F_2$. In the [three-slot return matrix](a-quarter-bound-in-the-flag-mother.md#the-return-matrix) consider any invertible minor of order $n$. Call a supplied row a seed. The [one-fifth algorithm](one-fifth-by-propagating-two-entry-returns.md) can be run with **at most $51n/256$ seeds**. We choose the low components in a specific order, allow a short forward cancellation and exclude more columns when making a distant deletion.

This is a matrix bound for all invertible binary matrices with at most three nonzero entries per row. We keep the operations compatible with the [linear decoder](linear-decoder-for-cubic-parity-pruning.md), so for $g$ pairs and binary defect $b$ the log count with fixed strands is at most
$$
                  (b+51(g-b)/256)\log(1+g)+O(g).                \tag{1}
$$

## Conventions for a round

The degree is the number of nonzero entries of the current matrix. Let $l$ count the degree-two columns, called low columns. Regard them as edges on the rows. They form a forest, since a cycle would be a binary dependence. A row on one of these edges is called low and another row isolated. Measure distances in the bipartite incidence graph.

Use the following priorities, restarting after each complete round.

1. Use free single-row operations at row degree one or two (reverse) or column degree one (forward). A reverse degree-two operation combines the two columns by addition. If a low column is contained in the support of a degree-three column, use their sum to recover the remaining row by a free forward step.
2. At maximum column degree at least five use the high-degree round of the one-fifth algorithm. At degree at least six any inverse-supported cofactor seed works. At degree five choose a nonincident inverse-supported seed, or take the free local inverse block if none exists. For a seed, discard the selected column and use reverse steps on all its other rows. This round is free or removes at least six rows for one seed.
3. Otherwise all rows have degree three and all column degrees are two, three or four. There are exactly $l$ degree-four columns, here called high columns. If the low forest has a component with at least five vertices, root it at a leaf and take as $U$ the subtree of a deepest vertex with at least five descendants including itself. It contains at most nine rows by the degree bound, and at most one low edge leaves it. Otherwise take an entire largest component if it has three or four vertices. If the low edges form a nonempty matching, take one edge as $U$ by the rule below. If there are no low edges, take a single row.

In case 3 pick $i\in U$ and seek a column $j$ with $(M^{-1})_{ji}=1$ for the current matrix $M$. Exclude all columns within distance 16 of $U$. When $l\le20$ also exclude all columns within distance 16 of **any** low or high column. Require degree at least three for $j$ when $|U|\le4$.

Only a bounded number of columns are excluded by distance. If no such $j$ exists, the inverse column at $i$ has bounded support. Indeed for $|U|\ge5$ this follows directly. Otherwise every contributing low component has at most four rows and contains $i$ or meets a contributing column of higher degree, since a nonempty subforest has nonzero boundary. There are only boundedly many such components. Take a free forward step with that inverse column, deleting a participating column of greatest history mass. This is a legal pivot by cofactor expansion. The same maximum mass convention applies to the two-column forward step above.

If $j$ exists, seed $i$, discard $j$, recover $U$ along its tree by forward singleton steps and then recover all the original neighbours of $j$ by reverse steps as in the one-fifth proof. The round removes $|U|+\deg j$ rows. On the $U$ side this just deletes those rows and their tree edges. The other activity combines or discards columns originally incident to neighbours of $j$. In particular it cannot alter any incidence in the radius-eight neighbourhood of $U$ that survives the row and tree-edge deletions. Every new column there would need an original contributor adjacent to a row at $j$.

For $|U|=2$ always choose a low edge touching a degree-three column when possible. If none exists, all $4l$ non-low incidences on the low rows exhaust the $4l$ slots of the high columns. This gives a separate square block of the low and high columns, so a chosen $j$ must have degree four. Thus rounds removing only four rows per seed start at a cubic matrix, and those removing five rows use $|U|=2$, $\deg j=3$ with a degree-three contact at $U$. Call these fours and fives. Everything else is a positive round, contributing its row count minus five times its seed count to a total $P$.

## Which low edge to take

This part concerns the nonempty matching case with at least one degree-three contact. Use these tests in order. Call a degree-three column meeting a low row a contact. Write $q(U)$ for the number of contacts at a low edge $U$. By pre-emption none contains both its ends.

* **A.** Some contact meets at least two low rows. Choose $U$ at one. In a five the contact becomes a low edge touching another existing low edge. A component of at least three vertices forces a positive round next, possibly by an earlier priority.
* **B.** Two contacts have a common isolated row. Choose $U$ at one. In a five, if the other also meets $U$, two new low edges meet. Otherwise the other contact now meets two low rows, forcing A unless a positive round intervenes.
* **C.** A low edge with $q(U)>0$ touches a high column with at least three low rows. Choose that $U$. In a five the high column either becomes a contact touching at least two low rows or loses both endpoints of $U$ and becomes a low edge touching an old low edge. Thus again A or a positive round follows.

All incidences just used lie within distance eight of the chosen edge, including the other low edges. They are unaffected by the distant part of the round. Parallel low edges or a low cycle are excluded by invertibility. These tests account for at most two consecutive fives before a positive round. Call these the exceptional fives.

Suppose none of A, B, C holds. Let $a$ count low edges with $q>0$ and $B_0=\sum_U q(U)$. Then $B_0$ also counts incidences of isolated rows with high columns, by subtracting the $4l-B_0$ incidences of low rows with high columns from $4l$. Each high column touching one of the $a$ edges has at most two low rows, hence at least as many isolated as low rows. Therefore
$$
                         4a-B_0\le B_0 .
$$
If some $q(U)\ge3$, take such a $U$. In a five we lose the low edge $U$ and at most one other low edge at the three neighbours of $j$, since A fails. Every contact at $U$ becomes a new low edge. Thus $l$ increases by at least one.

In the remaining case every positive $q(U)$ equals two. Each of the $B_0$ contacts has two isolated ends other than its low row. These $2B_0$ ends are all distinct since B fails. They have $4B_0$ further incidences, of which at most $B_0$ are with high columns. Choose a contact for which at least three of the four further incidences are at degree-three columns. Take its low edge as $U$. A five then has $\Delta l\ge0$. The chosen contact becomes a new low edge whose two ends retain these three incidences. If the next round is another nonexceptional five, it must therefore take an edge with $q\ge3$. Indeed a repeated incidence with one degree-three column would have triggered the free pre-emption in priority 1.

For later accounting, a five of type A has $\Delta l\ge-3$, since it loses $U$ and at most three low edges at $j$ and creates at least one. A five of type B or C has $\Delta l\ge-1$, since at most one low edge is then lost at $j$. Thus all exceptional fives in a run of consecutive fives together cost at most four units of $l$.

## Two units of positive credit after each four

A four creates at least three low columns. The three distinct columns at the seeded row lose one incidence each, away from the reverse operations. A five starting with $l\le20$ never decreases $l$. Indeed $j$ is remote from **all** low columns, $U$ loses just one low edge and creates at least one. From $l>20$ a five leaves at least 18. Consequently a four followed by any number of fives leaves $l\ge3$.

Every positive round with $m$ removed rows and $s\in\{0,1\}$ seeds loses at most $8(m-5s)$ low columns. An individual reverse operation loses at most one. In the only case requiring a check, merging two low columns leaves another low column because their other endpoints are different by invertibility.

* An ordinary free forward operation can lose at most three low columns meeting the deleted row and at most one additional discarded column. A free inverse block touches at most six columns.
* Under priority 2 a seed loses at most three low columns, since the discarded column is not low. The subsequent $m-1$ reverse operations lose at most one each, for a total at most $m+2\le8(m-5)$ when $m\ge6$.
* Under priority 3 at most $|U|$ low edges have an endpoint in $U$, including any edge leaving its subtree. Deleting $j$ can lose one more. Each of the $\deg j$ reverse operations costs at most one. Thus the loss is at most $m+1\le8(m-5)$ for $m\ge6$.

Consider the interval after a four until the next four or the end of the algorithm. The state at its end has $l=0$. Thus some positive round must occur. If the interval had just one unit of positive credit, its positive round would have to come last, since every five leaves at least one new low column. Directly before that positive round $l\ge3$.

A single free row deletion cannot restore a cubic matrix or finish the algorithm. A reverse step touches at most two columns. A forward step deletes only one column and the surviving low columns would have degree at most two. A seeded six-row round with $l>8$ cannot suffice either. At $3\le l\le8$ under priority 3, $j$ avoids all low and high columns and their neighbourhoods. Hence $|U|=3$, $\deg j=3$ and only the two low edges of $U$ can disappear.

Finally a seeded six-row round under priority 2 must discard a column of degree five or six. This column was newly formed by the remote reverse operations of the immediately preceding four or five. All columns before that preceding round had degree at most four. At its $U$ at least one degree-three column became low. Its two surviving rows are remote from the new column of degree five or six, since the new column is supported on neighbours of columns incident to the preceding $j$'s rows. Thus neither of the surviving rows is among the new reverse targets. Even if the new seed is one of them, the protected column survives with degree one or two. This too rules out a cubic or empty result.

It follows that the number $F$ of fours satisfies $2F\le P$.

## Balance and the count at the original degree

Count by $G$ the nonexceptional fives with $q(U)\ge3$. Each maximal run of consecutive fives ends immediately before a positive round, because a five leaves a low column. Thus there are at most $P$ runs. Each has at most two exceptional fives, at its end. Among its other fives, the number with $q(U)=2$ is at most the number counted by $G$ plus one. Therefore the total number of fives is at most $2G+3P$.

The low count starts nonnegative and ends at zero. Each four adds at least three units, each round counted by $G$ adds at least one, exceptional fives cost at most four per run, and positive rounds cost at most $8P$ overall. Hence
$$
           G+3F\le12P .
$$
For the total number $s$ of seeds we obtain
$$
 s\le F+2G+3P+P\le28P-5F\le51(P-F),\qquad n=5s+P-F .
$$
The last inequality uses $2F\le P$. Thus $256s\le51n$.

The longer cutoff and the additional forward pre-emption change only the absolute support bound in the linear decoder. All reverse steps still merge disjoint histories or use the same bounded inverse blocks. Thus the number of mate specifications outside a rank-$g-b$ minor and inside it is at most $b+51(g-b)/256$. The decoder proves (1).

In the [flag action with reattached returns](reattaching-earlier-neighbours-of-flag-returns.md), $g=N+1$ and $k\ge N/7-(272/875)b_H$ pairs are installed before using (1). Restriction to the other $g-k$ rows leaves defect at most $b_H$. At $b_H=0$ this gives
$$
               \boxed{\log S_N\le\frac{153}{896}N\log(N+1)+O(N)} .
$$
This uses the binary rank of the first returns, a necessary condition for normal generation. The same estimate applies to all binary homology spheres. The argument with the low forest here requires characteristic two.

[Verification of the reductions and accounting](verify_two_entry_growth.py)
