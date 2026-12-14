# Counting partial chronological records on the mobile ear path

Let $m=2p$. In the short-target stock, the two source banks have $p$ spatially ordered jobs each. A chronological word alternates banks and uses each job once, giving $(p!)^2$ words. Suppose the cut construction produces one ball with a marked mesh of $O(M)$ flags per word. Each spatial source label used below and each claimed record must be identifiable from the marked ball. Cap its boundary by a cone. The number of ways to distinguish the previous ball and its finite marks in a resulting sphere is $\exp(O(M))$. Choosing a bounded subset of roles at each of $O(M)$ flags has the same cost. The decoder uses the identified source labels directly in the cut ball. [Mobile ear path](verify_mobile_ear_spine.py) · [Counting by capping a marked blue ball](pairing-the-two-shores-in-the-red-vertex-ball.md#candidate-partners-in-the-blue-ball-alone)

## Known consecutive jobs

Suppose the marked output gives $q$ distinct unordered pairs of spatial source labels, each consisting of consecutive jobs in the original word. Include every unused job as an isolated vertex. The resulting graph is a union of paths with $m-q$ components. Each nontrivial component is a consecutive run. If there are $c$ such runs, arranging the components and choosing a direction for each run gives the fibre bound $2^c(m-q)!$. This counts every choice of chronological positions and directions for the recorded runs.

For $k$ fixed disjoint pairs the exact number of alternating words in which every pair is consecutive is

$$
{2p-k\choose k}\,k!\,((p-k)!)^2 .
$$

The occupied joints form a size-$k$ matching of the path on $2p$ time positions. Its edge starts are a $k$-subset of $\{1,\ldots,2p-1\}$ with no successive entries, which gives the binomial factor. Assign the $k$ labelled pairs to those joints. Their orientations are forced by bank parity, and each remaining bank can be permuted freely. Every completed word fixes the occupied joint of each specified pair. A convenient upper bound is $2^kp!(p-k)!$, obtained by placing all first-bank jobs and then assigning each matched second-bank job to one of its partner's neighbours.

For a subfamily of log size $2\log(p!)-L$, let $S_n$ count unmarked sphere triangulations of size $n$. The consecutive-run bound gives

$$
\log \sum_{n\le CM} S_n \ \ge\ q\log m-L-O(m+M).
$$

Indeed $m!/(p!)^2={m\choose p}\le 2^m$, and $\log(m!/(m-q)!)\ge q\log m-O(m)$ uniformly in $q$. At linear size and $O(m)$ log inventory loss, $q=\omega(m/\log m)$ suffices. For instance $q=\lceil m\log^*m/\log m\rceil$ gives a logarithmic output count of $\Omega(m\log^*m)$, even if every unrecorded adjacency is forgotten.

## Gaps between paired jobs

Disjoint labelled pairs that are noncrossing in the unknown chronological order also give a bound. This condition permits nesting and any number of unrecorded jobs between endpoints. Fix the output's $k$ pairs. In a uniformly random permutation of all $m$ spatial labels their $2k$ endpoints have a uniform relative order, hence a uniform matching on the ordered $2k$ positions. Of the $(2k-1)!!$ matchings, at most the Catalan number $C_k\le4^k$ are noncrossing. Consequently at most $m!4^k/(2k-1)!!$ alternating input words have the property. If the time intervals of different pairs are disjoint, exactly one matching of the ordered endpoints is possible and the factor $4^k$ can be omitted. This yields a logarithmic surplus of $k\log k-L-O(m+M)$.

Alternatively, if each of $k$ recovered disjoint pairs joins opposite banks at time distance at most $D$, each matched second-bank job has at most $D+1$ admissible positions after placing the first bank. The fibre is at most $p!(p-k)!(D+1)^k$. A positive density of recovered pairs with $D=o(m)$ gives superlinear logarithmic surplus at $M=O(m)$ and $L=O(m)$.

A short-target label can serve as an absolute time anchor. For a mixture of bounded-gap records, form the graph on the $m$ source labels and one root. A source–target record gives an edge to the root carrying that target's known time, and a source–source record gives an ordinary edge. Suppose every edge asserts time distance at most $D$ and a spanning forest has $r$ edges. In each component away from the root, choose one source time in at most $m$ ways. Propagating along each forest edge gives at most $2D+1$ options. The resulting upper bound on the fibre is $m^{m-r}(2D+1)^r$, giving logarithmic surplus at least $r\log(m/(2D+1))-L-O(m+M)$. An edge between two fixed targets supplies no constraint on a source.

## Choosing local sectors

Suppose a joint is readable for at least one ordered choice of its two incident rows. Assume choices on disjoint pairs of rows extend simultaneously to the claimed disk system and relative mesh. For $b$ such joints, take a maximum matching in their subgraph of the time path. It contains at least $b/2$ edges, by alternating along each run of available edges. Assign each selected pair a working choice. If the two alternatives at every row expose its immediately preceding or its immediately following neighbour, respectively, alternate following and preceding to attain $\lfloor m/2\rfloor$ disjoint pairs on a full path. If witnesses depend on a fixed-radius row neighbourhood, a greedy selection of disjoint support intervals retains a fixed fraction. In either application the geometric argument must establish extendibility with the intervening unselected rows.

Restrictions on constant-width source blocks can leave this inventory intact to exponential accuracy. Relative orders on disjoint sets of positions of a uniform permutation are independent and uniform. Prescribing one order per bounded block therefore costs $\exp(O(m))$. Prescribing a particular balanced assignment to any fixed number of numerical subintervals also costs at most that much by the multinomial bound. Thus a positive density of feasible local patterns depending only on those orders or interval memberships would suffice. The existence of a uniform disk system and the survival of the corresponding source-labelled contacts are separate geometric hypotheses.

A narrower inventory suffices for a repeatable isolated gadget. In each of $r$ constant-size time blocks, reserve one variable job from each bank and fix all sacrificial jobs at distinct prescribed addresses. Vary the two lists of variable addresses independently. If every block produces its one source-labelled pair, the marked cut ball determines a perfect matching on the two sets of $r$ variable positions. All $r!$ matchings occur, with $O(r)$ writes. The inverse uses neither a block name nor the chronological position of an individual pair.
