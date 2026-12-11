# The original private blocks survive repeated sparse enrichment

Start with a direct sum of \(g\) certified blocks on disjoint private alphabets. In each round insert an increasing set of new high entries independently on the two banks. Slots can be anywhere between whole old blocks or next to previously inserted entries. The original block orders and alphabets remain available after their common direct-sum boundaries have disappeared.

## The exact update without sealing any boundaries

Keep a separate free factor for all added generations. In an original block \(b\) the active words stay the original \(A_i^b\) and its suffixes have the form \(Q_i^b d_b\), with one added-factor word \(d_b\) for the entire block. Initially \(d_b=1\). Words for the previously added entries use no private block letters.

For a new identity cohort use its prefix basis \(x_0=1,x_1,\ldots,x_h\). Let \(\mu_b,\nu_b\) be the numbers of new highs before block \(b\) in natural and outer order respectively. Give every generator of that private block the pivot \(x_{\nu_b}\). On the previously added free factor use any of the allowed pivot conjugations \(\phi\) by words in the new high group. The [two-bank formula](two-bank-cohort-insertions-and-tree-pivots.md) now gives exactly

\[
                 d'_b=x_{\nu_b}\,\phi(d_b)\,x_{\mu_b}^{-1}.
\]

Indeed the new active is \(x_{\nu_b}(x_{\nu_b}^{-1}A_i^b x_{\nu_b})x_{\nu_b}^{-1}\). In the transformed suffix the two opposite outer factors cancel on the left of \(Q_i^b\), giving \(Q_i^b d'_b\). The new and old added entries undergo precisely the cohort construction on the added entries alone, with their projected slot counts. This proves the assertion at every depth. All within-block neutral words remain literal. A boundary between two original blocks with no old added entries on either bank between them and with identical new counts on both banks keeps an identical transport for those blocks. Other changes act only on the transports and the added letters.

There is a useful limit to this independence. The projection killing all the original private letters is 1-Lipschitz in the supplied basis and kills all original block actives. Delete those entries on both banks, project the remaining active words, and fuse neutral words across each deleted run. In particular the baseline \(Y^{-1}Q_1^{-1}\) fuses on its right with any initial neutral run to reach the first surviving suffix. Each fusion is a product of the corresponding projected physical words. This recovers the certified added permutation \(\tau\) above, with weighted word cost no greater than that of the full tuple. The same deletion argument works in any final chart equipped with such a 1-Lipschitz projection to a certified remaining tuple. A different final free basis need not have that property.

## Where placement information survives

For a fixed initial list of blocks and \(K\) added singletons, \(\tau\) and the two weak interleavings of those singletons with the \(g\) ordered blocks determine the full permutation. Thus for a stock of projected skeleton orders \(T\), the number of outputs is at most

\[
                      |T|\binom{g+K}{K}^{\!2}.
\]

This bound allows arbitrary stage sizes, masks, and orders among stages; it requires no recognizable marks. To use the marginal gain of a [single sparse round](padding-arbitrary-orders-and-sparse-enrichment-of-direct-sums.md) repeatedly, the relative order of the added entries must itself carry all the superlinear logarithmic count beyond \(O(g+K)\). An extra intrinsic marker occupies entries in one of these orders.

A separate restriction applies when every new component is sealed as a common interval before being used as an independent block again. If each merge interleaves an increasing list of old children with an increasing list of new entries, its tagged quotient of arity \(k\) has at most \(4^k\) descriptions by the two binary masks. Record the ordered tree of such merges and their local quotients. Suppress unary merges. With \(n\) atomic leaves the sum of all arities is at most \(2n-2\); there are exponentially many plane trees of this size. This entire recursive class consequently has only exponentially many orders when the atomic labels also cost at most an exponential in their total size. A general sparse round with unresolved crossed boundaries is outside that tree count.

## Reusing a fixed set of outer bins

Fix \(m\) ordered bins, append each of \(r\) data entries in natural order, and insert entry \(i\) at the current tail of outer bin \(c_i\in\{1,\ldots,m\}\). Erasing the bin boundaries leaves the stable sort of the data word by its bin. Given the stable sort and the \(m\) bin sizes, each \(c_i\) is recovered. Thus at least \(m^r/\binom{r+m-1}{m-1}\) distinct added permutations occur. For \(2\le m\le r\) their log count is at least \(r\log m-O(r)\). No chronological tags are needed.

To retain the full word visibly one may put \(m-1\) marker blocks first in natural order and one between each pair of adjacent outer bins, including empty bins. Take each marker to be the value complement of \((2,4,\ldots,2k,1,3,\ldots,2k-1)\) with \(k=m+1\). The parallel alternation is simple: a nonsingleton interval entirely in one parity run misses intervening ranks; an interval meeting both runs contains both extreme values and therefore must be the whole permutation. Complementation preserves simplicity and gives \(2k-2\) descents. A simple block of size at least four cannot partially overlap another visible copy: an overlap of two or more entries would give a proper nonsingleton interval, and a one-point overlap would put an extreme value at an extreme position. The latter forces a proper interval on the other positions. A copy disjoint from the planted markers would be a subsequence of the data, which have at most \(m-1\) descents in any subsequence. Thus the markers are intrinsically visible and delimit all bins. Their total number of entries depends only on \(m\).

The unmarked skeleton has a direct sphere certificate and a concrete outstanding word-cost question. Keep one current prefix \(X_b\) for each bin, initially 1. For event \(i\) introduce the new free generator \(x_i\) and take active \(X_{c_i}^{-1} x_i\) and suffix \(Q_i=X_{c_i+1}\cdots X_m\), then put \(X_{c_i}=x_i\). The conjugated natural product at each stage equals \(X_1\cdots X_m\), because appending \(Q_i^{-1}X_{c_i}^{-1}x_i Q_i\) changes just that bin's factor. The final outer product telescopes to the same word. The actives are a triangular free basis. Hence the [two-face sphere criterion](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md) applies.

Each difference \(Q_iQ_{i+1}^{-1}\) is one interval (or inverse interval) of the ordered currently nonempty bin prefixes. In a rise it takes the old bins strictly above \(c_i\) through \(c_{i+1}\); in a fall it takes the inverse of the new bins strictly above \(c_{i+1}\) through \(c_i\). Only the chosen bin can change at one step. This gives a variable-order problem with enough entropy: finding a uniform \(o(r\log m)\) sphere budget on a stock of \(\exp(\Omega(r\log m))\) such orders would suffice. The unchanged private factors and the interval formula establish neither this budget nor a superexponential lower bound.

The [verifier](verify_repeated_sparse_enrichment.py) compares the full and projected physical words with separate cohort assemblies, including nontrivial pivots on previously added letters. It also checks the bin walks, unequal and empty bins, and the marker inverse on every length-six word over three bins. Run with `PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_repeated_sparse_enrichment.py`.
