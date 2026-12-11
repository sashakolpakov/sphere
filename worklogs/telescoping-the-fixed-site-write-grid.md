# A bounded-length basis for the fixed write grid

In the [factorial fixed-site stock](fixed-spatial-sites-for-factorial-single-write-orders.md), let \(L=2^d\) be the number of original sites, \(K\) the spacing and \(j_0=\log_2 K\). Group the sites into spatial rows \(q=0,\ldots,L/K-1\) of \(K\) consecutive sites. Each row carries exactly one write of every active height, in increasing height order. Each write has two consecutive temporal and rank entries. The input size \(n\) counts original sites and both entries of all writes. In the displayed stock the number of active heights is strictly smaller than \(K\), so the final site of a spatial row is unwritten.

Use independent generators \(x_i\) for the original sites, \(p_i\) for the first halves of written pairs, and \(U_{qj}\) for the full write at each row and active height. Set \(x_{-1}=U_{-1,j}=U_{q,j_0-1}=1\). Define
\[
 X_{qj}=U_{q-1,j}^{-1}U_{qj},\qquad
 Y_{qj}=X_{q,j-1}^{-1}X_{qj}.
\]
Give the original donor at site \(i\) the word \(x_{i-1}^{-1}x_i\). At its assigned write of height \(j\) give the two new donors the words
\[
               x_i^{-1}p_ix_i,\qquad x_i^{-1}p_i^{-1}Y_{qj}x_i .
\]
This is one common free change of basis. The original donors first recover the \(x_i\)'s, the first write entries then recover the \(p_i\)'s, and the full pairs recover the \(Y_{qj}\)'s. Taking products first along the spatial row and then down each height column recovers every \(U_{qj}\). Conversely the displayed formulas express all old letters in the new ones. There are equally many new and old generators, and the transforms are successive invertible prefix and triangular changes. No active word has length above seven.

## What the actual donor rectangles read

An original site's strict predecessor word is empty. Consider the write at \(i=qK+(j-j_0)\) in the window starting at site \(a=q_0K\). For each preceding spatial row \(r=q_0,\ldots,q-1\) let \(\epsilon_r=1\) if its height-\(j\) write is earlier in the epoch order of that window, and zero otherwise. Other earlier windows lie higher in rank. In the current window, lower heights always qualify, higher heights never qualify, and the bits decide the remaining complete pairs. The conjugating site words telescope over precisely the full original-site interval \([a,i]\). Thus the preceding full-row contribution is
\[
                       V=\prod_{r=q_0}^{q-1}X_{r,j-1+\epsilon_r}.
\]
The strict and inclusive endpoints of the first half of the write are
\[
    x_{a-1}^{-1}V X_{q,j-1}x_i,\qquad
    x_{a-1}^{-1}V X_{q,j-1}p_i x_i.
\]
The latter is also the strict endpoint of its second half. Its inclusive endpoint is \(x_{a-1}^{-1}V X_{qj}x_i\). For a constant-bit run \([s,t]\) in \(V\), the entire product is \(U_{s-1,j-1+\epsilon}^{-1}U_{t,j-1+\epsilon}\). Hence the two rectangle lengths for either half cost at most a constant plus four times the number of runs. Every unsigned generator occurs at most twice in each such word. This also follows directly from the ordered spatial boundaries of the runs; only a boundary between consecutive rows, or a single endpoint, can contribute its own \(U\) generator. All dependence on the other heights is accounted for by the displayed boundary terms, with no factor of \(d\).

For consecutive spatial rows \(q,q+1\) in a common height-\(j\) window, let \(k_{qj}\) be the number of later rows in that window whose epoch ranks are strictly between the two indicated ranks. Summing the number of switches over all queries in a window gives exactly \(\sum_q k_{qj}\): a query at row \(s>q+1\) sees a switch at this internal boundary precisely when its rank separates that pair. Consequently the total number of neutral passages in the [single-use donor chart](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor) is
\[
                        W=O\!\left(n+\sum_{j,q} k_{qj}\right).
\]

## The number of cuffs that still need expensive cuts

Fix a threshold \(t\ge 1\). Apart from \(O(L/K)\) exceptional labels and the labels at or adjacent in height to a gap with \(k_{qj}>t\), every basis label has \(O(1+t)\) neutral occurrences in the **whole** donor diagram. The original private reservoir and terminal labels have one baseline visit apiece. The \(p_i\)'s occur on endpoints for their own write and on boundedly many individual terminal and baseline occurrences. A site label \(x_i\) likewise occurs only in its site and adjacent site words, the two local write words, and endpoint terms, except when \(i=a-1\) is immediately before a window. There are at most \(L/K\) such sites.

For \(U_{qj}\) only queries at heights \(j,j+1\) can contribute. For an internal row boundary in the run product the number of appearances is bounded by a constant times \(k_{qj}+k_{q,j+1}\). Missing or inactive heights give zero. Queries at one of the two adjacent rows give only a bounded number of endpoint terms. If \(q+1\) begins a window at one of the two heights, there can be additional appearances as an outer endpoint; list those labels separately. Across all heights the number of such exceptions is \(O(\sum_{j\ge j_0}L/2^j)=O(L/K)\). Each \(U\) label also has bounded active uses and hence bounded use in the individual terminal and baseline copies of the genuine donors.

Set
\[
 B(t)=O\!\left(L/K+\#\{(q,j): k_{qj}>t\}\right)
\]
large enough to include the exceptional labels. Prune the region graph with cheap components first, where a component carrying any of the other labels is cheap. The sums of signed coedges for the cheap labels are independent in mod-two homology because they pull back the corresponding rose basis. Thus the selected cheap geometric components span at least \(h-B(t)\) independent active coordinate vectors on the full rank-\(h\) paired portal. Their cuff segments have length \(O(1+t)\). The edge-boundary spans of the affordable cuff graph contain these active vectors, so at most \(B(t)+1\) connected components remain. Select and pay a green forest connecting each such component, of total full length \(O(n(1+t))\). Its cuts leave a planar surface whose number of cuffs minus one is \(O(B(t))\). [Priority pruning and cuff thresholds](relative-cuff-cost-of-inflated-donors.md) · [Forest contraction](contracting-private-cuff-forests-before-independent-disk-cuts.md)

The remaining red neutral arcs and green segments contain spanning trees on the quotient. Red subarcs from the paid cuts only decrease their pairwise intersection bound. Every selected red/green pair intersects at most a constant: a green segment belongs to a single label, each neutral rectangle row uses that label at most twice, individual donor rows have bounded length, and the long baseline can be omitted from the red neutral cycle. Red private anchors and paid green arcs need not be registered by their word names. The total number of intersections between the remaining selected trees is at most \(O(W)\). The logarithmic interpolation with cut rank separated from boundary length consequently gives the estimate
\[
           O\!\left(n(1+t)+B(t)\log\left(2+\frac{W}{B(t)}\right)\right)
\]
for this family, with zero contribution from the second term at zero residual rank. [Layered interpolation](layered-interpolation-of-two-meridian-cut-systems.md) It is the count of costly spatial gaps, rather than the total number of sites, that enters the rank factor. The bound has not yielded a superexponential sphere stock. Indeed, inserting the entries of each window backwards, a site is determined by its side of the next site and by the number \(k_{qj}\) of later ranks skipped. For every stock with bounded \(D=\#\{k_{qj}>t\}\) and \(S=\sum k_{qj}\), the small gaps use \(O(n\log(2+t))\) bits. Flagging the large positions costs \(O(n)\), and self-delimiting integer codes plus concavity use \(O(D\log(2+S/D))\) bits for their values. Thus an estimate using just the large-gap count and their summed weights does not by itself give an unbounded information rate relative to the displayed numerical price.

## A local test for a proposed base-site witness

The cheap \(x_i\) of a written site occurs twice on each of its genuine write actives, as a conjugating label. It need not link their negative cuff endpoints to the site's already rooted original cuff. For the usual ribbon filling, if the same window has both a later-in-space lower-epoch write \(u\) and a later-in-space higher-epoch write \(v\), that link cannot pass through these \(x_i\) occurrences.

In the positive neutral disk the word is the rank-ordered product of all \(G_tH_t^{-1}\), followed by the chronological terminal donor words. Baseline and outer active passages lie in their forced private-marker regions. If \(F_t\) is the chronological word in all later lower donors, the rank product preceding \(t\) is \((G_t F_t)^{-1}\): the product of inverse predecessor conjugates over all smaller ranks is exactly the inverse of their chronological product. Hence the path location at the end of its strict row \(G_t\) is \(F_t^{-1}\). At each of the two writes here, \(x_i\) is the last letter of the strict word and immediately reverses in its inverse inclusive word. The two writes have the same later lower letters outside their pair.

Project the original free group to one raw donor from each of \(u,v\), killing all others. The projected location of either write spur records \(u\) but not \(v\). The \(x_i\)-letter is trivial in this projection. At the other neutral occurrences in original-site inclusive rows at \(i,i+1\) the location records neither, since both witnesses outrank these base sites. At the terminal donor copies involving \(x_i\) it records both, as both witnesses lie strictly later. Intermediate syllables within those particular terminal words do not alter the projection: the inverse coordinates of all their local generators involve only macrorows up to the current one, whereas \(u,v\) are both in later macrorows. There are no other sites with this base label at a window's starting boundary, because a written site is never the last site of a macrorow. Two opposite terminals of a freely cancelling chord must traverse the same unoriented Cayley edge; their endpoint projections must therefore agree. No chord can join either local spur to these other occurrences. In the natural face each negative write endpoint of label \(x_i\) meets its own adjacent strict or inverse inclusive row: joining the conjugating pair around the active would enclose its nontrivial middle word. Thus these cheap negative endpoints give at most within-pair connections. In a uniformly random window ordering the sites without both witnesses are suffix minima or suffix maxima, with expected number at most twice the corresponding harmonic number. The conclusion concerns this particular local carrier.

The [word checker](verify_fixed_spatial_grid_basis.py) tests the complete strict and inclusive words, their multiplicities, and the constant active bound at 4,160 actual donors in 25 fixed-site schedules.
