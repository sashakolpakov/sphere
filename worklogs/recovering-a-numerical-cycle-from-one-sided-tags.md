# Recovering a numerical cycle when tags can be on either side

Suppose a ribbon construction has $r$ packets in unknown cyclic order $\sigma$ at one common vertex. In each packet the working darts form one nonempty interval. The exterior can read one named tag per packet immediately before or immediately after its interval in the boundary walk. Tags at the same seam keep their order. An inverse can tolerate some packets whose choice of side conceals an entire boundary segment.

Cut the cyclic rotation into its $r$ packet intervals. Keep the rotations away from this vertex, the linear order of the darts in each packet, and the edge matching. From the start $\mathrm{in}_i$ of an interval, walk the ribbon boundary until the end $\mathrm{out}_{f(i)}$ of an interval. This defines a permutation $f$. The cut successor relation is injective on a finite set, so a path starting at one of its sources terminates at a sink. Components with neither a source nor a sink play no role. Thus $f$ can be calculated before supplying $\sigma$. Joining the ends by $\mathrm{out}_j\to\mathrm{in}_{\sigma(j)}$ makes the successor permutation on these $r$ paths equal to $\sigma f$.

Let $P$ be the labels with a before tag and $T$ those with an after tag. Write
$$
                b=|\{i\in P:f(i)\in T\}|.
$$
Exactly $b$ fixed paths have two tags and exactly $b$ have no tag. On the directed path from $\mathrm{in}_i$ to $\mathrm{out}_{f(i)}$ the candidates are its start when $i\in P$ and its end when $f(i)\in T$. For given $f$ and sides, each tag therefore names its fixed path. Collapse the two tags of any doubly tagged path in the observed cyclic reading, taking account of a cyclic wrap if needed. What remains is the permutation $\sigma f$ after deleting the $b$ empty path names, including any entirely invisible cycles. Starting with the recovered permutation, insert the missing names in a prescribed order. With $j$ names present there are $j+1$ possible insertions, one after any existing name or a new singleton cycle. Hence the number of completions of $\sigma$ is at most
$$
                         \frac{r!}{(r-b)!}.
$$
This count already allows independent numerical components; imposing that $\sigma$ is one cycle only reduces it. Unknown orientations for the observed cycles can be supplied in $2^r$ ways. When all tags are on the same side, $b=0$ for every $f$ and every numerical order.

For example, suppose the tags identify the ends of $u$ vertex-disjoint pairs of consecutive packets in the old chronological order. Guessing that entire order costs at most $2^u(r-u)!$, since each surviving pair is one oriented block. If chronology and $O(r)$ further bits determine the split packet data and tag sides, the two bounds together give an inverse ambiguity at most
$$
               \exp(O(r))\,(r-u)!\,\frac{r!}{(r-b)!}.
$$
For an $r!\exp(-O(r))$ input stock at linear material cost, the resulting logarithm after forgetting fixed colours is at least
$$
                \log\frac{(r-b)!}{(r-u)!}-O(r)
$$
when the chosen $b$ is a uniform upper bound. Since $u\le r/2$, a positive $u-b$ contributes at least $(u-b)\log(r/2)$. Thus $u-b\gg r/\log r$ suffices. Applying this bound to a three-dimensional construction requires the named tags, directed cuff readings, and surviving chronological pairs to be present in its marked exterior. Only a sign bit per packet is charged for the choice of side.

For a fan graph with two spokes per packet and a chain between private vertices, splitting the common vertex gives a chain of circles joined by bridges. Its ribbon surface is planar in every rotation. Each circle contributes one extra boundary face by thickening the circles one by one and connecting them along the bridge tree. The graph dual to the circles on the capped sphere is a tree on $r+1$ faces. The path permutation $f$ can be read by putting one seam mark at the corresponding side of each circle and tracing these faces. If a geometric input independently allows either side for each seam while keeping this split ribbon, root the dual tree and assign each circle to its child face. Every nonroot face then has one seam mark, giving $f$ equal to the identity. The independence of the seam choices is an additional geometric condition. [Cuff replacement and linear mesh bound](removing-a-proper-product-between-two-boundary-roses.md)
