# Signed edge lunes at original tetrahedron size

Let \(S_N\) count unlabelled closed generalized tetrahedron tables of \(S^3\). Let \(p_N\) count those with no legal decreasing move among edge \(2\to0\), Pachner \(3\to2\) and Pachner \(4\to1\). There is an absolute \(C\) such that
\[
             p_N\le S_N\le C^N \sum_{1\le d\le N}p_d .                 \tag{1}
\]
Thus exponential boundedness is equivalent for these two counts at the original number of tetrahedra. This reduction uses the actual face pairings and permits any number of true vertices. A terminal table need only resist the three indicated moves. No uniqueness of the terminal table is required.

There is also a bound for histories that increase and decrease size. Given a fixed closed triangulation \(T_0\) with \(d\) tetrahedra, allow legal edge lunes in either direction and the four ordinary three-dimensional Pachner moves. Write
\[
 \Phi(T)=\sum_{e\text{ physical edge}}\log(1+\deg_T e),\qquad
 V_-(H)=\sum_{i=1}^{\ell}\max(0,\Phi(T_{i-1})-\Phi(T_i))
\]
for a history \(H=(T_0,\dots,T_\ell)\). The number of distinct \(N\)-tetrahedron endpoints admitting such a history of length at most \(L\) and \(V_-(H)\le B\) is at most
\[
                        \exp(O(d+N+L+B)).                              \tag{2}
\]
The constant is independent of all four parameters and the starting face table. Loops, repeated corners and self-pairings between distinct faces of one tetrahedron are permitted. This extends the [positive coloured dipole estimate](../positive-dipole-descendants.md) to signed moves on native tables.

## What a lune does to the physical edge links

Represent a tetrahedron by a bounded graph of its four parameter face banks and six parameter edge intervals. Each interval has two ends, one for each incident face. The affine triangle pairing identifies the three matching pairs of interval ends of the two banks. Consequently the intervals form disjoint unoriented circles, one per physical edge, with precisely \(6N\) intervals overall. A local flag gives either direction when traversing a circle. The full bank matchings and their corner bijections stay in the representation, so erasing the auxiliary list structure recovers the original triangulation.

First consider two *different* physical triangles with chosen parameter sides on a common physical edge \(e\). These choices mark two gaps of its circle. Open the two triangles and insert the ordinary two-tetrahedron lune. In the parameter chart, the tetrahedra have their common new edge \(pq\), and the edge opposite \(pq\) in each is a copy of the old carrier. On each copy the two exterior faces attach to one bank at each of the two gaps, in angular order. The two old intervals of sectors between the gaps therefore close separately, each with one new sector. The new edge \(pq\) has two sectors. At every other formal side of the opened triangles, the two old banks are joined again by a path of fresh sectors around the corresponding spoke. This follows by tracing that spoke through the internal face containing \(pq\). At most eight such fresh spoke sectors are used. Folded sides can refer to the same old circle, even to \(e\) itself. They insert local paths at their own parameter gaps and do not change these connections of old intervals.

Let \(k\) be the number of old sectors on the shorter of the two arcs between the selected gaps. Apart from boundedly many single-sector insertions, the change in \(\Phi\) from the split alone is
\[
    \log\frac{(k+2)(h+2)}{k+h+1}\ge \log\frac{k+2}{2},\qquad h\ge k,
\]
where \(h\) is the other old length. All remaining spoke insertions and the new degree-two edge have nonnegative change. Conversely \((k+2)(h+2)/(k+h+1)\le 2(k+2)\), and changing a bounded number of sectors has bounded logarithmic cost. Thus the positive move costs \(O(1+\log(1+k))\) in the circular-list algorithm below, and its potential gain agrees with \(\log(1+k)\) up to an absolute additive constant.

**Two visits to one physical triangle.** The native move also allows two sides of the same face, including the very same side twice. There is a convenient uniform simulation. Before the move, pad this face pairing by a two-tetrahedron triangular pillow. Its exterior banks are two different physical triangles with identical parameter charts. The three identity side pairings within the pillow preserve each rim side through the padding, including when the old rim is folded. Perform the distinct-face lune on the two exterior triangles using the designated old corner sides. Then flatten the new degree-two *vertex* of the pillow, identifying its exterior banks through the preserved corner chart. None of its three internal face pairings has been opened.

To see the equality with the repeated-face move, follow the old face pairing as a wire carrying its three parameter corners. The two cuts on that same wire have an order from the first exterior bank to the opposite one. The first and last cut ends go to the old banks. The intervening cut ends are joined to each other by the original corner transport. Padding places one cut on each side of the pillow in precisely this order. Flattening the pillow composes those same corner transports. If the two approach directions are opposite, the intervening ends can be faces of the same new tetrahedron. If the two selected side occurrences coincide, the angular interval between them may have no old sector. Both are allowed by the wire description. This is also the two coincident-bank branches of the native implementation. The helper vertex is still the centre of two distinct tetrahedra joined across all three original inner faces. Their two outer faces meet the inserted lune instead of each other, so their flattening is legal. Padding and unpadding change only a bounded number of sector intervals and bounded-degree new spokes. They therefore cost bounded expected local work and alter \(\Phi\) by \(O(1)\). This gives the same estimate, up to constants, for the padded split and for its reverse. [Regina's native face-bank gluings](https://github.com/regina-normal/regina/blob/main/engine/triangulation/dim3/moves.cpp#L263-L425) · [Triangular pillow construction](verify_pillow_slit_words.py)

## Counting endpoints of signed histories

Use the [circular-list lemma and connected graph grammar](../even-cubic-sphere-subgroups.md#exponential-bound-on-all-descendants-under-mixed-square-insertions) on the native edge-sector circles. Give each sector an independent geometric tower height, and link surviving sectors around the circle separately at each level. The towers use boundedly many ports per node. In an unoriented circle one can store two directed copies, one for each local direction, with reversal ports pairing the copies. The two directions can use the same heights. A split or merge splices the locally indicated copies, so no long list needs its directions rewritten. A fresh circle or a bounded number of single-sector changes at known positions have bounded expected work. Splitting a list at two gaps, including walking to the second gap from the first, costs expected \(O(1+\log(1+k))\). In the reverse operation both gaps are already held by the opposite parameter edges of the two adjacent lune tetrahedra. Joining the two lists costs the same estimate. Indeed the changes at any one level are at the two ends of the shorter list and their neighbours in the longer one. There are expected \(O(1+\log(1+k))\) occupied levels on the shorter list and bounded expected sweep work per level. Equivalently, reverse the local edits of the corresponding split with the same heights, retaining deletion pointers to the two adjacent lune tetrahedra. The histories are fixed before sampling heights.

The tetrahedra of an ordinary Pachner site form a connected patch of at most four cells. Each surviving boundary edge of its formal bipyramid or simplex has a consecutive short interval of incident tetrahedra replaced by another bounded interval with the same two outside banks. Distinct parameter edges that coincide physically give separate replacements at their occurrences. New interior edges, or interior edges to be removed, have bounded degree. Therefore in either direction such a move changes \(\Phi\) by \(O(1)\) and has bounded expected list work. A triangular vertex pillow and its inverse satisfy the same assertion by the preserved rim chart above.

All bank changes are finite local edits after the chosen sites are held. The list operations keep bounded-degree cursor pointers to these sites while advancing locally. For a positive or negative edge lune the resulting expected work is \(O(1+|\Delta\Phi|)\). For the entire signed history it is
\[
 O\!\left(L+\sum_i|\Delta_i\Phi|\right)
    = O(L+\Phi(T_\ell)-\Phi(T_0)+2V_-(H))
    = O(L+N+B),
\]
since \(0\le\Phi(T_\ell)\le 6N\log2\). Including the initial towers costs expected \(O(d)\). Hence each history has a choice of towers with total initial size and connected graph-grammar work \(O(d+N+L+B)\). The initial heights on the \(6d\) formal sectors can be recorded in this many unary symbols, giving exponentially many possible augmented starts. From each start, the finite connected graph grammar has at most exponentially many isomorphism classes of endpoints in its initial size plus work. Erase the towers and retain the native face table. This proves (2). [Sleator–Tarjan–Thurston, Theorem 2.3](https://www.cs.cmu.edu/~sleator/papers/evolving-structures.pdf#page=5)

For a negative edge lune let \(m_i\) be the smaller of the two degrees of the opposite physical edges in its two tetrahedra immediately before collapse. These degrees differ by at most a bounded additive change from the lengths of the two closed daughters in the parameter description; this follows from the bounded number of added sectors and also holds using the temporary pillow. Single positive lunes, negative lunes, and all Pachner moves now give
\[
             V_-(H)=O\!\left(L+
                         \sum_{i\text{ negative edge lune}}\log(1+m_i)\right).
\]
In particular linear-length histories from a fixed seed with \(O(N/\log(2+N))\) arbitrary remergers and any remaining negative lunes of bounded smaller degree have exponentially many size-\(N\) endpoints. Intermediate sizes are \(O(N)\) in a linear-length history because a single move adds at most three tetrahedra. The logarithmic sum also covers histories containing many different merge scales.

Finally, from any sphere table repeatedly apply one of the three available decreasing moves until none remains. The process terminates, preserves topology and uses at most \(N\) moves. Its reversal consists of positive moves only, whose total downward variation is \(O(N)\). By (2), for each terminal core of size \(d\le N\) there are at most \(C^N\) such descendants at size \(N\), uniformly in \(d\). Summing over the terminal cores proves (1). The signed estimate does not assert a small downward-variation history from a fixed seed for every sphere.
