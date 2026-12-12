# Physical permutation strands from one ordered path and anonymous stars

For a surjective word $w:[m]\to[r]$, use the graph with path vertices $x_1,\ldots,x_m$, star centres $y_1,\ldots,y_r$, and one edge $x_i y_{w(i)}$ per site. Let $H(w)$ be the minimum sphere size for a minor model. The model specifies its path, its direction, and the two kinds of edges. The stars need no names in the sphere. Permuting the letters leaves $H(w)$ unchanged. The counts below concern ordinary uncoloured triangulations and charge the readout when it is needed.

**One-sided routing lemma.** There is a relative permutation port of size

\[
 O\bigl(H(w)+m+r\log(2+r)\bigr)
\]

whose input stations have the path order. The output intervals correspond to the letters in any prescribed order. A strand from input $i$ ends somewhere in interval $w(i)$. If the construction may choose the order of the intervals, its cost is $O(H(w)+m)$. Neither assertion prescribes the order of a single interval's strands.

In the minor model select one connecting edge per requested incidence and trees in the branch sets. In an internal path branch set take the tree joining its two path ends and one contact end. The unique path between the two path ends, including the median of the three ends, is part of a backbone. The remaining arm joins its contact to this backbone. The median may coincide with a foot. Use the path and contact feet also at the two end branch sets, joining them there. Disjoint neighbourhoods of the selected trees and tubes allow distinct truncated feet even at a shared physical vertex. The result consists of one comb in the path order, the disjoint star trees, and separate strands from the teeth to their respective stars. The comb can omit arms of zero length. All the neighbourhood and boundary charts have total size $O(H(w)+m)$ by fixed derived subdivision, charging ambient cell flags.

Thicken the comb and each star tree to separate balls. Join these balls by a tree in the exterior of their union and the strand tubes, with exactly one attachment foot on each ball. This uses $O(H(w)+m)$ cells by taking a tree in the dual graph of the connected exterior, followed by private terminal extensions. The chosen foot on the comb can lie beyond the first site. Their union with the tree neighbourhood is one ball. Its complementary closure in the sphere is a ball containing the strands. A ribbon around the auxiliary tree visits each of the old balls on one interval of its contour. Replace the visit at a star by a return arc on its frontier through its strand ends in any convenient order, using a disk tree as in the [unordered block construction](unordered-contact-blocks-to-a-physical-permutation-tangle.md).

At the comb use a ribbon along the backbone with every tooth on the same side. This can prescribe the combinatorial rotation at each trivalent branch point. In a small vertex ball at most three narrow strips must be joined. Their attachment directions are three distinct points on a link sphere, so either cyclic order is obtained by a small disk with three feet; a mirror choice at one vertex is accommodated by twisting the next edge's strip. A tree has no closed edge path imposing a framing condition. Cap and return at the far end and start the ribbon at the chosen foot. Indent its frontier at the terminal tips to pass through the actual strand ends. Equivalently choose the ribbon contour on the boundary of the regular tree neighbourhood, using two parallel segments on each edge tube and the specified connections on each vertex sphere. On a sphere with at most three used feet these connections take linear chart size: thicken a tree to the feet for the initial ribbon and exchange its two sides when selecting a mirrored disk. In a tube there are only two side segments and a bounded framing correction. Each vertex and edge chart is used once. Thus the comb visit meets the ends in the prescribed linear order at total linear cost, including when the ambient triangulation has vertices of large degree.

The resulting rim puts the path ends first and then $r$ consecutive star packets. Cut the little gaps between the two banks, and use the disk-chart collars from the [relative port construction](prepared-strands-for-composition-and-cabling.md). To get a prescribed output packet order, attach a permutation port on $r$ packet sites, permuted by binary partitioning at cost $O(r\log(2+r))$. Cable the *completed* strands to the actual packet widths at additional cost $O(m)$. Whatever internal order the first port delivered travels along its cable. This proves the lemma, also for a knotted initial model.

Conversely, close any such port by a ball on its boundary. Use the path along the input diameter and separate subpaths along the output diameter, one for each consecutive star packet. Their union with the strands is a minor model after shortening the strands to their separate connecting edges. End collars cost $O(m)$ above the port size and the closing ball is a cone on its existing chart. Thus $H(w)+m$ is comparable, with absolute constant factors, to the minimum size plus $m$ of a physical port for this word with free output packet order. The two optimization problems allow the same topology and within-packet freedom.

## Recover an arbitrary matching with unstable partitions

Take $j=r^D$ and write target ranks in base $r$, using $D$ digits. At a current consecutive input block choose $w$ to be the next digit of each strand's target, in its **current** order. Route the lemma and use the induced order inside each new packet as the input for its next step. Blocks at a common level occupy disjoint consecutive positions and their relative port costs add. The targets in a child block are precisely all ranks with its longer prefix, even if the last port arbitrarily scrambled them. Once all digits have been assigned, the singleton output position gives the exact original permutation. Each constituent is an actual strand tangle with matching end charts. The construction uses no per-packet stability requirement.

Write $U_r(m)=\max H(w)$ over equipopulated $r$-letter words of length $m$. Suppose $U_r(m)\le c(r)m+F(r)$ at the powers of $r$ used. Stop the recursion when the remaining packet width is $B=r^a$, where $0\le a\le D$, and sort each final packet by the binary construction. The total size is at most an absolute constant times

\[
 j(D-a)(1+c(r))
 +\frac{j}{(r-1)B}\,[F(r)+r\log(2+r)]
 +j\log(2+B).
\]

The number of internal nodes is $(j/B-1)/(r-1)$. In particular, at fixed $r$ the startup can be any finite number. Taking $B\ge F(r)+r\log(2+r)$ as a fixed power of $r$ gives an asymptotic upper bound $O((1+c(r))/\log r)$ for worst-case port size divided by $j\log j$ along these powers. The absolute implied constant is independent of $r$. If this coefficient tends to zero along a sequence of radices, one gets an unbounded logarithmic counting rate from full physical permutations. A specified $\log^* j$ rate requires the corresponding quantitative control of the radix and startup at the actual sizes $j$.

## A single switch size suffices for amplification of a family

Suppose at a single width $s\ge2$ there are $K$ *anonymous* word partitions with the rooted path fixed and with $H(w)\le h$, without any assumption on other widths. For each choose the linear-cost lemma with its convenient output packet order. With fixed packet sizes as an unordered multiset there can still be many boundary patterns. The output between intervals can be marked by a composition of $s$, with at most $2^{s-1}$ choices. Once the output permutation and this composition are given, their inverse images recover the anonymous partition of the inputs. Thus the resulting set contains

\[
 P\ \ge\ \max(1,K/2^{s-1})
\]

different ordinary $s$-permutations, each furnished by an actual port costing $O(h+s)$. For equipopulated words every cut is at a predetermined multiple of $s/r$, so $P\ge K$. This conclusion costs no $r\log r$ term. Distinct inputs here are distinct *partitions*, not distinct numerical letter renamings.

Let $j=s^L$. Use the $L$ coordinates of $[s]^L$ in turn. At stage $t$, each of the $j/s$ lines in coordinate $t$ independently uses any of the $P$ chosen ports. In a fixed lexicographic chart rotate the current coordinate to the contiguous position at cost $O(j)$ by the rectangular transpose on $s\times s^{L-1}$, and continue cyclically. The terminal chart is back at the initial coordinate order. These are fixed physical [rectangular transpose ports](adaptive-routing-of-sparse-catalogue-supports.md#relative-port-operations). The result has size

\[
 O\bigl(L(j/s)(h+s)\bigr)
\]

and gives exactly $P^{L j/s}$ terminal permutations from the independent gate choices. Indeed, at each intermediate time the processed coordinates are already the final ones and the unprocessed ones are still the initial ones. The pair of terminal addresses therefore determines the route, and all input values on every line are used since each previous layer was bijective. This recovers every gate's permutation from the final one.

For $K\ge\exp(\alpha s\log s)$ with fixed $\alpha>0$, taking increasing switch sizes yields $\log\#\text{permutations}\ge (\alpha-o(1))j\log j$ at every power of each switch size. The rate per tetrahedron is at least a constant times $\log P/(h+s)$, before the fixed finite-palette marking loss. In particular, a single-size family with $h=O(s\log s/\log^*s)$ and $L$ fixed gives the iterated-log rate on $j=s^L$. Closure by a cone on the port chart and finite-role readout transfer distinct matchings to sphere counts, with multiplicity at most $\exp(O(N))$ at size at most $N$. Equivalently the [fixed finite-colour subdivision](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery) can materialize the roles at constant-factor cost.

These reductions relax stable sorting, local hub names, local strand ranks and uniformity across widths. The geometric estimate still needed is a low-cost sphere host for a sufficiently rich population of these one-path, many-star graphs. The existing [direct seeded-partition reduction](reusable-selector-direct-set-partition-reduction.md) counts a collection of set partitions without asserting the physical multistage realization above.
