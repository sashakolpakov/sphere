# All sphere completions of the three-arm theta anchor

Let both parts of the anchor be indexed by the hub \(o\) and three disjoint ordered arms \(A_0,A_1,A_2\) of lengths \(L_0,L_1,L_2\). Write \(T_i=\{o\}\cup A_i\). The three fixed matchings \(C_i\) are the cycles listing \(o,A_i\) in that order and fixing the other arms. Put \(q=1+\sum L_i\). This is the connected planar theta anchor with \(2q\) tetrahedra in each completion. The following classification includes moving permutations \(D\) of every cycle type. [Theta anchor and earlier shuffle count](three-arm-return-surfaces.md)

A fourth permutation \(D\) gives a three-sphere if and only if both of the following conditions hold.

1. Each cycle of \(D\) other than the one containing \(o\) lies on a single arm.
2. Write \(\pi_i\) for the first return of \(D\) to \(T_i\). Its cycles form a noncrossing partition in the circle \(C_i|_{T_i}\), and each cycle has the induced cyclic orientation.

Consequently, choose three noncrossing partitions independently. Retain every block disjoint from \(o\) as a cycle on its own arm. Read each root block forward starting just after \(o\) and shuffle its list with the other two lists in any order preserving each list. Appending the shuffle after \(o\) makes the remaining cycle of \(D\). This procedure lists exactly the sphere completions, each once.

## Excluding mixed cycles away from the hub

Use the positive presentation with a generator \(x_s\) per site and a cyclic relator for each cycle of \(C_i^{-1}D\), read in its permutation order. Its triviality is equivalent to the sphere condition. [Positive presentation and topological criterion](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)

Suppose an off-hub cycle \(Q\) meets two arms. Give potential \(y_s=1\) to its sites on one of these arms and \(y_s=0\) to all other sites. Send \(x_s\) to \(y_{D(s)}-y_s\) in the additive group of integers. A \(C_i^{-1}D\) return that misses \(T_i\) follows a whole \(D\)-cycle, so its sum vanishes. Every other return is a concatenation of segments that start at \(s\in T_i\), follow \(D\) up to the next visit \(\pi_i(s)\in T_i\), and then start anew at \(C_i^{-1}\pi_i(s)\). The segment includes \(s\) and excludes \(\pi_i(s)\). Its sum is \(y_{\pi_i(s)}-y_s=0\), because all visits of one \(D\)-cycle to \(T_i\) have the same potential. Some successive sites of \(Q\) have different potentials, so this is a surjection onto \(\mathbb Z\).

## Splitting the remaining presentation into three parts

Assume condition 1. For each \(s\in T_i\) let \(w_{i,s}\) be the ordered product of the old letters on the segment from \(s\) up to its next visit to \(T_i\), as above. Put \(f_i=(C_i|_{T_i})^{-1}\pi_i\). The colour-\(i\) relators meeting \(T_i\) are exactly the cyclic products of \(w_{i,s}\) on the cycles of \(f_i\). A relator missing \(T_i\) is a whole off-hub \(D\)-cycle from another arm. On a monochromatic off-hub \(D\)-cycle of arm \(j\), each \(w_{j,s}\) equals \(x_s\). The two other colours give the same cyclic relator, so one copy suffices.

The presentation in the \(w\) generators therefore has the following relations.

* In part \(i\), the cyclic products on all cycles of \(f_i\) and on the non-root cycles of \(\pi_i\) are one.
* The products on the three root cycles of \(\pi_i\), each read starting at \(o\), equal one another.

For the change of variables on the hub cycle, every proper prefix product of its original word ends just before a particular arm site, except for the empty prefix at \(o\). It equals the corresponding prefix of the \(w\) list on that arm's root cycle. Conversely, from these prefixes and their common total, recover each \(x_s\) by taking the inverse of one prefix times the next. The empty prefix is one, and for the last letter the next prefix is the total. These are mutually inverse changes in a free group with exactly the two equal-total relations, valid for all interleavings, including empty arm lists.

For part \(i\), form the bipartite graph whose vertices are the cycles of \(\pi_i\) and \(f_i\), with an edge labelled \(s\) between the two cycles containing \(s\). It is connected since \(\pi_i f_i^{-1}=C_i|_{T_i}\) is transitive. Root it at the \(\pi_i\)-cycle of \(o\). When it is a tree, repeatedly remove a non-root leaf. Its relator kills its last edge generator, since edges already removed represent one. Thus the local relators alone kill every \(w_{i,s}\).

If the graph contains a cycle, take a simple cycle, allowing a pair of parallel edges. Give successive cycle edges the alternating integer values \(1,-1\), and all other edges value zero. All cycle-vertex sums vanish, including the omitted root sum. Setting the other two parts to zero extends this assignment to a surjection of the whole presented group onto \(\mathbb Z\). Thus all three graphs must be trees and that condition suffices.

For \(n_i=|T_i|\) the tree condition is \(c(\pi_i)+c((C_i|_{T_i})^{-1}\pi_i)=n_i+1\), where \(c\) counts all cycles. This is the transposition-distance geodesic condition from the identity to the full cycle \(C_i|_{T_i}\), equivalent to the oriented noncrossing condition 2. [Geodesic criterion on an oriented circle](bracketed-schreier-return-times.md)

## Exact count and a balanced family

Let \(F(L_0,L_1,L_2)\) denote the number of sphere completions with the anchor fixed and its sites named. Write \(C(x)=1+xC(x)^2\) for the Catalan series with constant term one. For an arm of length \(L\), the number with exactly \(a\) arm sites in the root block is

\[
R(L,a)=[x^{L-a}]C(x)^{a+1}
       =\frac{a+1}{2L-a+1}\binom{2L-a+1}{L-a}.
\]

Indeed the \(a+1\) cyclic gaps between successive root-block sites carry arbitrary independent noncrossing partitions. Thus

\[
 F(L_0,L_1,L_2)
 =\sum_{0\le a_i\le L_i}
 \binom{a_0+a_1+a_2}{a_0,a_1,a_2}\prod_i R(L_i,a_i).
\]

Summing the shuffles as words in three letters gives the ordinary generating function

\[
 \sum_{L_i\ge0}F(L_0,L_1,L_2)\prod_i x_i^{L_i}
 =\frac{\prod_i C(x_i)}{1-\sum_i x_i C(x_i)}.
\]

For a concrete fixed sequence take all three arms of length \(2m\) and retain just the term \(a_i=m\). It gives at least

\[
 \frac{(3m)!}{(m!)^3}
 \left(\frac{m+1}{3m+1}\binom{3m+1}{m}\right)^3
 =\Theta\!\left(m^{-5/2}(9/2)^{6m}\right)
\]

named spheres at exactly \(12m+2\) tetrahedra. In each arm the original cycles \(C_i\) prescribe the order, and the products and first returns above recover all three partitions and their shuffle. The three-colour anchor has a unique black vertex outside its digons when all arms are nonempty. Its coloured bipartition-preserving automorphism group fixes that vertex and hence the whole connected anchor. Forgetting colours and bipartition therefore divides this count by at most \(48\). In particular the logarithmic growth here exceeds the earlier single hub-cycle shuffle rate on the same fixed anchors. The closed form counts this sector at an exponential rate.

The neighbouring terms improve the uncoloured lower bound to \(\Omega((9/2)^{6m}/m)\). If \(W(a)\) denotes a summand and \(S=\sum a_j\), then

\[
 \frac{W(a+e_i)}{W(a)}
 =\frac{(S+1)(a_i+2)(2m-a_i)}{(a_i+1)^2(4m-a_i)} .
\]

Uniformly for \(m\le a_j\le m+\lfloor\sqrt m\rfloor\), this ratio is \(1+O(m^{-1/2})\). Every summand in this box is at most \(3\sqrt m\) steps from the central one, so it is at least a fixed positive multiple of that term. The box contains \(\Omega(m^{3/2})\) distinct summands.
