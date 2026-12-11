# Alternation and renewal in the matching cut game

Use sorted order on the natural bank in the [successive matching cut construction](permutation-matchings-from-cuts-of-an-expanding-path.md). Write \(p_1,\ldots,p_r\) for the successive original outer ranks. The actual construction can use any minimum cut at each step. Two auxiliary estimates apply to this same play simultaneously.

Just before step \(j\), the gaps are the maximal nonempty original intervals of unused outer sites. Let \(M_j\) be the number of whole other current gaps skipped by the jump from \(p_{j-1}\) into the gap containing \(p_j\). At the first step set \(M_1=0\). This target gap was born when its parent gap was split at some step \(b<j\), or was the entire initial bank. Let \(W_j\) count the earlier jumps \(p_i\to p_{i+1}\), \(b\le i<i+1<j\), across that target gap. Only jumps with endpoints on opposite sides count, and indices of actual writes start at one. If \(c_j\) is the cost of the actual write, then
\[
                   c_j\le 8+2\min(M_j,W_j).
\]
The two estimates measure the gaps skipped at departure and the crossings accumulated by the target since birth.

## Moving the natural train

The live natural sites form an original path segment. Every internal edge survives and all these vertices still have degree two. Indeed a past write pinned consecutive still-live natural sites to the same side. The same statement holds within each current outer gap. Flipping a whole natural train, or any connected subinterval of a current gap, costs at most two boundary edges.

Fix a future rank \(q\). Outside of the actual writes, consider the auxiliary minimum cut which pins all live outer sites strictly below and strictly above \(q\) to zero and one, respectively. Leave \(q\) free. The two sentinels retain their ordinary bits. Pin the live natural train uniformly to a switchable bit. For a write at \(p\ne q\), set this bit to zero if \(p<q\) and to one if \(p>q\). This is exactly the required auxiliary bit at \(p\), so the augmented pair edge is free in every admissible auxiliary cut.

If \(p<q\), an optimal auxiliary zero shore can contain the actual optimal zero shore. The actual required-zero set is contained in the auxiliary required-zero set, and the auxiliary required-one set is contained in the actual required-one set. For any two respective optima, their intersection and union are admissible for the actual and auxiliary problems, respectively. Cut submodularity and the two lower bounds on the optimum show that the union is an auxiliary optimum containing the original actual cut. For \(p>q\), use the intersection for the auxiliary optimum. These arguments take place on the same augmented graph, and they hold for any given actual optimum.

Put both new hubs in the auxiliary bit of \(p\). For \(p<q\), the actual zero end of each cut edge was already auxiliary zero. The zero stub costs nothing, and the other stub carries precisely the former auxiliary cost. Both new edges from \(p\) are free. For \(p>q\) exchange zero and one. Thus the auxiliary capacity can only decrease across a write when keeping the current convention. Changing the convention for the next write costs at most two, by flipping the surviving natural train.

There is a further possible decrease at every step. Let \(k\) be the actual cut size and let \(d\) of its opposing ends have auxiliary bit different from that of \(p\), in the nested auxiliary optimum. Flipping the opposing hub alone gives the alternative stub and attachment cost \(k-d+1\) in place of \(d\). The guaranteed saving is \(\max(0,2d-k-1)\). This saving can be used independently for each future query.

## Spatial renewal

Immediately after any write, its binary cut has a single crossing. To target a new \(q\), keep the old bits and flip the intervening live outer sites that acquired the wrong pins. Each whole skipped gap contributes at most two and the partially traversed target gap contributes at most two. All remaining natural sites are already one. Adding the next pair costs at most one, giving \(c_j\le4+2M_j\).

For the estimate from birth, perform this modification immediately after the parent split. The intervening live terminals form one segment, so the capacity is at most three. The desired auxiliary train bit for the parent's side costs at most two more. Until step \(j\), every switch of that bit is exactly a jump crossing the target gap, so the propagated auxiliary capacity is at most \(5+2W_j\). The actual demand can require returning the train to one, costing at most two. Adding the next pair costs at most one. The initial unsplit gap is handled by the original path, at capacity at most three. More generally, one may initialize this estimate at **any** past write, paying twice the number of intervening whole gaps at initialization and then twice the subsequent alternations. The median saving above can be subtracted along the propagation.

## Counting what the two elementary estimates certify

Let \(B=\sum_j\min(M_j,W_j)\). There are at most
\[
                      32^r\binom{r+B}{r}
\]
outer permutations of length \(r\) with this sum at most \(B\). To decode, first specify the binary insertion tree shape. Its root is the first accessed rank, and its left and right children are defined recursively on the two resulting intervals, with empty children recorded. Its inorder is the original outer rank order, so the shape fixes the future root of every currently available gap. There are at most \(4^r\) shapes. Mark each node in inorder as paying \(M\) or \(W\). Also give the chronological sequence of payment types and the direction of each jump. These bits cost a factor at most \(8^r\).

For an \(M\) write, record the number of current gaps skipped between the cursor and the target, in the indicated direction. For a \(W\) write, filter the current gap list to those whose fixed future root bears a \(W\) mark. Record the number of these skipped gaps. This locates the target on each step, since the previous cursor is always a consumed site and the tree specifies the chosen rank in the target gap. The first write is the known root. Every filtered gap skipped on a \(W\) write was alive on that jump and its future \(W\) payment includes that very crossing. Summing over all jumps, these skipped gaps charge at most the total \(W\) payments. The full-list instructions charge exactly their corresponding \(M\) payments. Thus the nonnegative instruction lengths have sum at most \(B\), giving the binomial coefficient.

In particular a stock of size \(\exp(\Omega(r\log t))\), with \(t\to\infty\), requires \(B/r\ge t^{\Omega(1)}\) on some members even if the better elementary bound is chosen separately at every step. The actual play can cost less. The counting estimate does not cover median savings, adaptive initialization after a gap's birth, or other schedules.

## A uniform cost bound for a factorial-size stock of block permutations

Take \(t=dw\) and divide the outer bank into \(k\) consecutive blocks of \(t\) ranks. Perform \(t\) sweeps, visiting each block once per sweep, in increasing block order. The natural bank is still processed in increasing order. In each outer block make \(d\) consecutive bins of size \(w\). Group the sweeps into \(w\) consecutive groups of \(d\). Impose just one restriction per block: each sweep group uses one previously unused rank in every bin.

For each block one may independently order its bins within each sweep group and assign each bin's actual ranks to the groups. The resulting matchings are distinct since the chronological natural order is fixed. Thus the exact number, on \(r=kt\) pairs, is
\[
                      ((d!)^w(w!)^d)^k
                       \ \ge\ (t/e^2)^r.
\]
For any query in the first sweep group, the path initializes its auxiliary profile at capacity at most three. There are at most \(2d\) sign alternations thereafter. For any later query at rank \(q\), use the pivot in the same bin in the previous sweep group. Immediately after that write the previous bridge and at most \(w\) intervening original ranks initialize the auxiliary cut at capacity at most \(3+2w\), including a possible natural-train flip. In the portion of the play from there through the current query there are at most \(2d\) increasing sweeps. Each has at most one internal sign change across \(q\), and each sweep transition contributes at most one more. Propagation costs at most \(8d\), followed by at most three for the natural train convention and the augmented pair. In particular
\[
                    \sum_j c_j\le (2w+8d+8)r .
\]
Taking \(d=w=\sqrt t\) gives an explicit stock of logarithmic cardinality at least \(r(\log t-2)\) and cost \(O(r\sqrt t)\). This is a uniform application of renewal after a gap's birth. A superexponential sphere bound via this stock still needs cost \(o(r\log t)\).

The [gap renewal checker](verify_matching_gap_renewal.py) checks the two exact auxiliary costs at each future rank for every sorted-natural matching through five pairs. It also constructs all 256 distinct matchings for \(d=w=k=2\) and checks the individual sweep bound in the evolving graph.
