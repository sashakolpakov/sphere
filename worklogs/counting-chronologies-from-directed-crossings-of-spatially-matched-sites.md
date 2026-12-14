# How much chronology is visible from directed crossings

Put the source sites in order on one interval of a circle, followed by the target sites in order on a disjoint interval. Use each site exactly once. For a job its two sites specify a chord. Two jobs cross precisely when their source and target ranks have the same order, after fixing the two interval orientations. Reversing one entire list handles the other convention.

For $p$ jobs choose the source and target lists independently in chronological order. There are $(p!)^2$ inputs. Keep the spatial matching, and orient each crossing from the earlier job to the later one. There are at least
$$
                       (p!)^2 \, 2^{-4\pi^2 p-1}
$$
different records. Thus the loss from measuring only the order of crossing pairs is at most exponential on at least half the inputs. The conclusion applies to the even writes when both odd lists are fixed in the [shaved sphere construction](shaving-both-tip-slots-and-cutting-the-alternating-pole-exterior.md).

## Two-step comparisons

Sample $p$ independent points uniformly in the unit square, indexed in time order. Their two rank lists are independent uniform permutations. A possible chronology for a fixed record is a linear extension of the directed crossing graph. If the transitive closure has $I$ incomparable pairs, it has at most $2^I$ linear extensions, since the choices of directions on those pairs determine the entire total order.

For two points $i<j$, let $u$ be their smaller first coordinate, $v$ one minus their larger first coordinate, and let $w,z$ be the corresponding numbers for their second coordinates. Any intermediate point in the common southwest or common northeast rectangle crosses both endpoint chords. This gives a two-step directed path, regardless of whether the endpoints cross each other. The two rectangles have combined area $A=uw+vz$. Conditional on the endpoints, the probability of missing this witness is $(1-A)^{j-i-1}$. Therefore
$$
  \mathbb E I \le p\, \mathbb E(1/A)
   \le \tfrac p2\,\mathbb E[(uv)^{-1/2}]\mathbb E[(wz)^{-1/2}]
   =2\pi^2 p.
$$
The first bound sums the geometric series over all gaps and the second uses the arithmetic-geometric mean inequality. The minimum and the complement of the maximum of two uniform coordinates have joint density 2 on $u,v>0, u+v<1$, so the inverse-square-root moment is $2\pi$. The two coordinate pairs are independent. Markov's inequality gives $I\le4\pi^2 p$ on at least half the inputs. Each such record has at most $2^{4\pi^2 p}$ preimages.

## Reading only a sparse set

It suffices to keep all crossings *within* a distinguished set of $k$ jobs, together with the full spatial matching. For example, take the first $k$ chronological jobs and mark that subset with a binary mark per job. The relative source and target orders on the subset are independent uniform permutations. On at least half the inputs its directed crossings permit at most $2^{4\pi^2 k}$ relative orders. Given the matching and the subset, the remaining $p-k$ jobs have at most $(p-k)!$ possible orders. Consequently the number of such records is at least
$$
              \frac{(p!)^2}{2^{4\pi^2 k+1}(p-k)!}.
$$
Even allowing the selected jobs to occupy arbitrary times adds at most $2^p$ readings.

Here is the geometric requirement for applying this estimate. Suppose a capped blue cut ball of $O(p)$ tetrahedra, together with a pairing of its $2p$ disk scars and finite incidence marks, determines the spatial matching and these selected directed crossings. The scar pairing costs at most $(2p-1)!!\le2^p p!$ choices, and marking and regluing the bounded polygons costs $\exp(O(p))$. Then the logarithm of the cumulative unmarked sphere count at linear size is at least
$$
                    \log\frac{p!}{(p-k)!}-O(p).
$$
Taking $k=\lceil p\log^*p/\log p\rceil$ would suffice. The estimate only calls for crossing comparisons internal to this subset. Its geometric hypothesis requires a reading after compression, or a bound on the extra readings needed to restore the ambient linking values. A comparison computed in the original sphere alone cannot be substituted into the cut-ball inverse.

## An arbitrarily slowly growing number of reference chords

There is also a deterministic choice with no data-to-data comparisons. Take $p=n+k$ even writes and reserve the first $k$ spatial slots of their source bank and the first $k$ of their target bank for references. Pair these slots in their fixed order. Every reference chord crosses every chord between the remaining two banks, simply by their endpoint order. Give the references prescribed time slots among the even writes so the $k+1$ gaps have balanced numbers $b_j$ of data jobs. Fix the odd writes. The $n$ data positions in each bank can be placed in time independently.

Given the spatial matching, the directions of the crossings of a data chord with the $k$ named references identify its time gap. The number of exact records consisting of the matching and the gap labels is therefore
$$
                 n!\;\frac{n!}{\prod_{j=0}^k b_j!}.
$$
Indeed every matching and every balanced assignment of its pairs to the named gaps occurs. The balanced multinomial coefficient is maximal and is at least $(k+1)^n/(n+1)^{k+1}$, by summing all multinomial coefficients. The cap-and-reglue inverse above pays at most $2^p p!$ pairings at genus $p$. If that inverse supplies the reference comparisons with an additional $\exp(O(p))$ ambiguity, the resulting log sphere count through linear size is at least
$$
                 n\log(k+1)-O(p+k\log(p+1)).
$$
Here $\log(p!/n!)\le k\log p$. For instance $k=\lceil\log^*n\rceil$ gives a superlinear right-hand side. The outstanding geometric price is for preserving the ambient data-to-reference comparisons through the cut. There are $kn$ such comparisons but only $k$ reference curves; the argument permits recovering their values geometrically without listing the bits. [Ambient directional linking formula](directional-linking-of-the-shaved-ear-receipts.md)
