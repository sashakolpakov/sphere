# Reading cancellations in a partly visible Schreier forest

Fix the images $Z,Y$ of $z,k^{-1}z^{-1}k^2$ in the index-six free subgroup of the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Count permutations $K$ on $n$ names such that
$$
          K^2=YKZ,\qquad
          G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle=1 .
$$
Consider [binary deductions](long-binary-identifications-in-the-cubic-extension.md). An occurrence of an already trivial letter allows a row to identify two signed letters. Keep a forest of these identifications. A row can kill a new letter when its other two occurrences are already trivial or when they cancel along a path of identifications.

For each cancellation in the second case mark the pair of ports joined by the tree path in the site forest below. Give each site tree any cyclic orders at its vertices. Its contour lists the marked ports. Two pairs interlace if their ends alternate in that list.

**Theorem.** For a fixed integer $p\ge 1$, count the extensions admitting a complete deduction in which, on each site tree separately, the cancellation pairs can be divided into $p$ colours without interlacing in any colour. There are at most
$$
                               \exp(O(pn))
$$
such extensions. The rotations, colours and whole deduction may depend on the extension. With $s$ exceptional cancellations the bound is $s!\exp(O(pn))$. There is no dependence on the number of times a tree edge is used or on the order in which the two ends of the edges become identifiable.

In particular even an unbounded number of long cancellations per class costs only exponentially many choices under the one-colour hypothesis. A possible superexponential family proved by binary deductions must force unboundedly many colours even allowing $O(n/\log(2n))$ exceptions and choosing the local rotations to help the decoder.

## A decoding lemma for trees

Take a forest of maximum degree three with some terminal leaves, paired within their respective trees. Each edge has one local port at each end. The decoder initially knows only the separate vertices, their local ports and the terminal flags. Any subset of edges can become readable. A readable edge can be followed in both directions.

If the terminal pairing is noncrossing in the contour of each tree, $O(N)$ bits for $N$ vertices suffice for the following operation. From any terminal, recover its partner if every edge of the terminal-to-terminal path is visible, and otherwise defer.

For several colours apply this lemma separately, ignoring the other terminals in each application. One may even choose different rotations for each colour.

### Splitting into paths

Root each nontrivial tree at a leaf. At every vertex with children choose a child of largest subtree size. Mark the edge to that child heavy and the others light. The heavy edges form disjoint paths, the isolated vertices included. Give the parent port, heavy child and cyclic order locally. If $s_e$ is the number of vertices below a light edge $e$, then
$$
                        \sum_{e\ {\rm light}}\log(2+s_e)=O(N).       \tag{1}
$$
Indeed the subtree size at least doubles going up between successive light edges. For each dyadic size range the subtrees are disjoint, so at most $N/2^j$ light edges have sizes in $[2^j,2^{j+1})$.

View a terminal as an extra free port at its leaf. At each path retain these extra ports and give every incident light edge one slot per paired route crossing it, at both ends. There are at most $s_e$ slots at either end of $e$. Their orders are opposite in the boundary orders on the two sides of this cut. To see this, the terminals on the two sides form two intervals in the full contour, and two chords connecting the intervals in the same order would interlace.

Each light edge end or terminal at a path thus has one ordered list of slots, possibly empty. On the path pair the slots joined by routes using it. There is no pair within one list, since a tree path never crosses the same light edge twice. The projected pairing is noncrossing. Indeed the list at an edge end replaces the whole contour interval on the other side by the terminals in it paired to the outside, in their inherited order. All these intervals are disjoint for one path.

Read both sides of the path in the direction from its top towards its bottom. Assign each list at a path end to one side, so that the contour is the first side followed by the reverse of the second. All lists and their orders at any one vertex are local data. Record the side and any ordering conventions at constant cost per vertex.

### Three counts per list

On each side treat a pair staying on that side as an opening and a closing parenthesis in the indicated direction. Use a third symbol for slots paired to the other side. In **every single list** all closes precede all third symbols, which precede all opens. In fact an open before a close would give alternating ends as the two mates must lie outside the list. An open before a third symbol or a third symbol before a close would likewise give alternating ends. Thus three counts suffice. Use self-delimiting integers, costing $O(1+\log(1+s_e))$ bits per light incidence and a constant per terminal. Formula (1) gives linear cost.

The decoder knows every list at a visible vertex even if the corresponding light edge cannot yet be followed. Pairs staying on a side are read by ordinary parenthesis matching, ignoring third symbols. Starting from a given slot, scanning in the required direction only needs the interval up to the mate. Never accept if this scan is interrupted by an unreadable heavy edge.

### Offsets for the two sides

The third symbols are matched in order between the sides. In a visible segment, knowing just one difference of prefix counts determines every cross pair internal to the segment. At a vertex $v$ write $l_v,r_v$ for the numbers of third symbols on the left and right sides. Put
$$
              \mu_v=1+l_v+r_v,\qquad
              \delta_v=\sum_{u<v}(l_u-r_u).
$$
Here $u<v$ follows the heavy path from the top down. At cost $O(1+\log\mu_v)$ bits **on average**, we can ensure that any visible segment containing a cross pair sees at least one exact $\delta_v$.

Replace each vertex temporarily by a block of $\mu_v$ consecutive integer positions, concatenated in path order. Choose $T$ with $2^T$ at least the total number of positions. Shift all positions on the path by one common uniformly random residue modulo $2^T$. Let $k_v$ be the largest $k\le T$ such that some shifted position of $v$ is divisible by $2^k$. Send $k_v$ in unary and a bit for whether $|\delta_v|<2^{k_v+1}$. When this holds, give the signed value using $O(1+k_v)$ bits. Since
$$
             \Pr(k_v\ge j)\le\min(1,\mu_v/2^j)
$$
a shift exists with total cost $O(\sum_v(1+\log\mu_v))$. The shift need never be recovered. This is a linear cost by (1) and the bounded number of lists per vertex.

Suppose a visible segment has weight $W=\sum\mu_v$ over its vertices. It contains a vertex of level at least $\lfloor\log_2 W\rfloor$, because any $W$ consecutive positions meet a multiple of that power of two. If the segment contains both ends of a cross pair then $|\delta_v|<W$ everywhere in the segment. Indeed the two matched symbols have identical global rank on the two sides. Subtract that rank from each side's prefix count. Each difference in absolute value is bounded by the number of third symbols of that side in the segment. The sum of those bounds is less than $W$. Thus at least one exact value is present. Propagate this value in both directions via local differences. To match a third symbol, use equality of ranks and require the corresponding position to lie in the visible segment. If no offset is present or the other end lies outside the segment, defer.

Between paths, use the known reversal of the two lists at the ends of each readable light edge. Repetition takes a terminal to its mate as soon as all edges of its route are available. No order of edge discovery is assumed. This proves the lemma.

## Application to coset extensions

Use the two copies of the identification forest from the [binary proof](long-binary-identifications-in-the-cubic-extension.md#two-copies-of-the-forest). Its sites are $O_i,I_i$ and its fixed links are $O_i O_{Zi}, I_i I_{Yi}, O_i I_i$. The unknown mate of $O_i$ is $I_{Ki}$. The square equation makes each row a circuit alternating three fixed links with three matched port pairs. The correspondence between the three ports at a site and those at its mate is known in advance.

Each forest identification gives one ordinary link and one link obtained by bypassing a previously killed occurrence. The links are on opposite copies of the tree. Mark the single links and the parts of each bypass locally as in the binary proof. A bypass becomes readable once the intervening matched pair is known. All ports of a forest occurrence are reserved before marking the queries below.

For each cancellation pivot $i$ read its row beginning just after passing backwards through the pivot, at $O_i$. On the other two occurrences we have $x_u^\alpha=x_v^{-\beta}$ in the signed forest. The first fixed link from $O_i$ and the last fixed link into $I_{Ki}$ meet sites on the same copy of that tree. Use the two ports there, at the ends of these fixed links, as paired terminals. Attach one leaf per terminal. Even for a length-zero identification path the terminal ports are distinct. Each row corner uses its own fixed link and each occurrence its own matched port pair. Forest rows, direct kills and cancellation pivots are used with distinct row indices when we first merge live classes only and propagate a kill to the whole class immediately. In particular no terminal port is reused. There are still only three ports at a site.

Supply the local data of the lemma, including the terminal colours. All terminal leaf edges are always readable. For exceptional pivots send the sets of their $O$ and $I$ sites and the bijection, at cost $4^ns!$ choices. This just installs these assignments in advance.

Mark the pivot port at each $O_i$ used for a kill, specifying whether the other two occurrences were killed or cancel. In the first case use the ordinary three-link read with the two known matches. In the second follow one fixed link, consult the forest decoder at its terminal, then follow the fixed link at the resulting terminal. This gives $I_{Ki}$. Propagate installed pairs along readable twin tree links whenever possible, using the already known port correspondence of each installed pair. All these rules can be retried in any order and every completed step is correct.

For progress, consider the first uninstalled kill in the original deduction. If it is a propagation within a killed class, both copies of its necessary forest link are readable. For an ordinary kill both intervening letters are already installed. For a cancellation, all links on the relevant tree path are readable by that time, so the lemma applies, including its assertion about offsets. Thus the decoder finishes without being given the witness order.

The local data cost $O(pn)$ bits in total. This proves the stated bound. The argument assumes a bound on interlacing in the forest orders. The original rotations of $Y,Z$ do not by themselves provide this after bypasses.

## Interlacing must occur in many disjoint subtrees

There is a stronger exception estimate. For each site tree take the family of all connected subtrees for which the terminal pairs wholly contained in that subtree cannot be given $p$ noninterlacing colours. One may either fix rotations in advance or optimize the rotations on the subtree. Use the same convention throughout. Let $k$ be the maximum number of vertex-disjoint such subtrees over the whole forest. The number of roots admitting a witness with this parameter at most $k$ is at most
$$
                         k!\exp(O(pn)).                               \tag{2}
$$
One seed thus pays for arbitrarily many interlacings at a common location, even when those cancellations take place at different stages.

Indeed a family of subtrees of a forest has a vertex transversal of size equal to its maximum disjoint packing. Root each tree. Choose a subtree whose top vertex has greatest depth among the remaining subtrees. Select that vertex and discard every subtree containing it. Every remaining subtree is disjoint from the chosen subtree. An intersection point would have both top vertices on its root path and the discarded top vertex would lie in the other subtree. Iterating proves the claim.

Supply the mates of the selected sites in advance. A site on either copy is enough, and for a terminal leaf take its adjacent site. Supply both subsets of sites and the pairing, using at most $k!\exp(O(n))$ choices. Whenever a cancellation path meets such a site, by the time of the cancellation the two copies of every link of that path are readable. Transfer from the seed along the path in both directions. Both intervening matches are now installed, so one uses the ordinary read for this pivot.

On deleting the selected sites, every remaining component admits the $p$ colours for its internal pairs, or it would itself be an unhit subtree. Mark just the terminal pairs avoiding the selected sites. Their paths now lie in those components. Local rotations chosen independently on disjoint components can be extended over the deleted sites, and pairs in disjoint subtrees cannot interlace in the full contour. Indeed an edge separating the subtrees isolates their terminal sets in complementary intervals. Apply the lemma to these remaining pairs. Ordinary reads for paths meeting seeds and propagation along known links are sound even when the assigned generators have not yet been proved trivial. This proves (2).

For $p=1$ with fixed rotations one may just use the union of the two paths for each interlacing pair of chords. These paths intersect, since otherwise they would lie in complementary contour intervals. Each such union is a subtree. For example, if the binary interlacement matrix of all the chords has rank $2g$, the maximum disjoint packing has size at most $g$. Choose the two interlacing chords in each packed subtree. They give principal blocks of size two with off-diagonal entries one and all entries between blocks zero. In particular $g=O(n/\log(2n))$ suffices for an exponential count, even with no estimate on the number of interlacing pairs.

[Checks of the slot orders, sampling procedure and decoding on every visible segment of the test paths](verify_partly_visible_schreier_forest.py)
