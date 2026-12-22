# Open chains of matchings and four permutation substitutions

Compose rightmost first. Use the [one-walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles), where on a single vertex the letters are loops with opposite rotations at their two ends. Use the criterion directly for trivial groups.

## Matching chains

In layers $1,\ldots,k$ take finite nonempty lists of even length with a perfect matching $m$ in each. Give matched positions mutually inverse letters, one independent generator per pair. For every two successive lists choose any cyclic interleaving preserving both given cyclic orders. Also take the two end lists separately. For each of these $k+1$ orders $T$ take the cyclic products of the letters around $Tm$ with $m$ restricted to the involved lists. Put $n$ equal to the total length of the $k$ lists.

The number of successful chains with trivial group up to renaming is at most $C^n S_{8n}$. Here the lists and the interleavings are cyclic.

Indeed put poles at the positions. The turn after letter $i$ goes from pole $mi$ to $Tmi$. Thus on poles the turns of each interleaving give exactly its directed circuit, called a track. At a pole rotate the four incidences as incoming on the earlier track, outgoing there, outgoing on the later track, incoming there. This gives opposite orders of occurrences at the two paired poles since the occurrence at one incoming incidence is at the corresponding outgoing incidence on the other pole.

The turn graph is connected, with $n$ poles, $2n$ edges and $2+n$ rotation circuits. The two outer tracks each give an outside circuit. For two consecutive tracks, each pair of consecutive common positions gives one rotation circuit running between them on one track and back on the other. The count follows because their common positions are precisely the shared layer and have the same cyclic order. The signed words total $2n$ occurrences, so the stated transfer applies. To recover the input, mark directions of the turns and the continuation pairing within each pole. The tracks then read the orders. Their sharing graph is a path, determining their linear order up to reversal. The pole pairs give the matchings. The extra marks have at most exponential cost.

## Packets

Fix $S$ a full cycle on $d$ names. For permutations $q,r$ give their inverse arrows arbitrary labels $a_i,b_i$ at the tail $i$. Labels of products multiply in traversal order. Use $S$ bare. Write $A_i=a_i^{-1}$ and $B_i=b_i^{-1}$. One layer consists of packets
$$
                  a_i\quad b_i\quad A_{qi}\quad B_{ri}
$$
in $S$ order, matching each letter with its inverse by name. The words of this layer taken alone are
$$
 W(Sr^{-1}qrq^{-1};\ a_i B_{rq^{-1}i}A_{qrq^{-1}i} b_{qrq^{-1}i}),   \tag{1}
$$
or equivalently the first returns of the indicated labelled permutation.

Allow any sequence of the four substitutions
$$
 q\gets q r^{-1},\qquad r\gets r S^{-1}q,\qquad
 q\gets S r^{-1}q,\qquad r\gets q r
$$
and their inverses, as literal products of labelled permutations. In the first substitution $r$ may be restricted to any union of its cycles, taking the identity with unit labels elsewhere. The same permission applies to the multiplier of any other substitution, taking whole cycles. Each substitution uses one further packet layer. Require (1) initially and prescribe the following endpoint constraints at each end independently.

* If $q\le S$, set all $a_i=1$.
* More generally choose any subset of indices $i$ such that the pairs joining the gap just before $a_i$ to the gap just after $A_i$ are noncrossing. Set just those $a_i=1$.
* Either rule can also be used after rotating the packet start by one, two or three positions as below. The empty subset amounts to using the end layer by itself.

Thus for $s$ substitutions, a superexponential count of distinct packet sequences with trivial resulting presentation, in $d(s+1)$, would suffice for a superexponential lower bound. In fact the chain uses $n\le 4d(s+2)$ positions. A bounded role palette specifies packets and ends. Each packet layer then reads its two permutations after one choice of cyclic origin. Even giving all origins separately costs at most $d^{s+1}$, at most exponential. Restriction masks and choices of operation can also be marked at exponential cost.

### Substitution check

For the first substitution take a union $U$ of $r$ cycles and write $r_U$ for the restriction extended by the identity. Put $q'=q r_U^{-1}$. Interleave each packet with the corresponding new packet as follows.
$$
\begin{array}{c|cccccccc}
 i\in U &a'_i&a_i&b'_i&b_i&A'_{q'i}&A_{qi}&B_{ri}&B'_{ri}\\
 i\notin U&a'_i&a_i&b'_i&b_i&A_{qi}&A'_{q'i}&B_{ri}&B'_{ri}
\end{array}
$$
The paired returns give $b'_i=b_i$. From $a_i$ the return visits $B_{rq^{-1}i}$ and then $A'_i$ if $q^{-1}i\in U$, and otherwise goes directly to $A'_i$. Thus $a'_i$ is the prescribed label of $(q')^{-1}=r_Uq^{-1}$. Starting at $a'_i$, the remaining returns pass through $A_j,b'_j$ with $j=qrq^{-1}i$, preceded by $B_{rq^{-1}i}$ only if $q^{-1}i\notin U$. After substitution the exact remaining words are (1) in the old state. Equivalently they give the singleton-layer words of the new packet state. Indeed the corresponding labelled permutation is unchanged under this substitution after free reduction.

Rotating the start by one gives
$$
 (q,r;a_i,b_i)\longmapsto (r,q^{-1}S;b_i,A_{qi}).
$$
This respects the label convention and rotates the same cyclic list. Applying the first move after one, two and three rotations and undoing the rotations gives respectively the other three substitutions. The successive rotated pairs are $(r,q^{-1}S)$, $(q^{-1}S,r^{-1}S)$ and $(r^{-1}S,S^{-1}qS)$, so transport the last mask by this conjugacy. Reversing an interleaving as a step in the chain gives the inverse substitution. The list of extra products from each step is therefore exactly the one-layer return system, preserved up to cyclic changes of origin at each step.

### Endpoint check

Use one extra layer of matched probes $y_i,Y_i$ for the selected indices. Insert $y_i$ immediately before $a_i$ and $Y_i$ immediately after $A_i$. On the probe layer alone noncrossing kills all its generators by successive adjacent deletions. For the full probe set noncrossing holds precisely for $q\le S$: in probe order the packets are $y_i,Y_{qi}$, so the matching product has $c(q)+c(Sq^{-1})$ cycles. In the mixed layer the rows $a_iY_i$ impose the desired pins. The other words are (1), with each selected $a_i$ replaced by $y_i$ before the pins. The substitutions work over arbitrary groups at all stages.

[Substitution and endpoint checks](verify_packet_shears.py)
