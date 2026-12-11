# Renewing selected portal slots by cuts in the graph of word turns

An arbitrary portal certificate can keep an ordered bank of slots available for successive sparse insertions. Each retained inverse outer prefix is a distinct signed basis letter again after each insertion, even when the words for the rest of the host use another basis. There is an exact price for the basis change on the old word tuple. It is a sum of minimum cuts separating specified signed ends of the old generators. This prices the parts of the old certificate that a new insertion actually changes.

## The bank and the new basis

Use the [two-face sphere criterion](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md). Let \(W_H\) denote the weighted reduced length of a supplied host tuple of rank \(h\). The weights are two on active words and one on neutral words, including the baseline \(B_0\). List the retained gaps in outer order. At gap \(g\) suppose the inverse product of the active words preceding that gap is a signed letter \(e_g\) of the given free basis. Assume the underlying generators are distinct and include the final gap in the bank. The number of retained gaps can be much smaller than \(h\).

Insert \(k\ge1\) new low entries in increasing order at bank gaps, allowing repetitions. Keep the old order on the high entries. Give the low factor free generators \(y_1,\ldots,y_k\), put \(y_0=1\), set \(A_i^L=y_{i-1}y_i^{-1}\), and use trivial low suffix conjugators. Its cost is \(W_L=4k-1\). The inverse low prefix after \(s\) entries is \(y_s\). In the [stable interleaving](stable-shuffles-by-conjugating-low-portal-generators.md) use pivot one. At any descendant of an old gap \(g\) after \(s\) low entries, the mixed inverse prefix is \(e_g y_s\).

For each bank gap specify one descendant to retain. At the final gap take the descendant following all low entries so it is still the end. Let \(s(g)\) be its low count. Write \(\ell(x),r(x)\) for the left and right signed ends of an old oriented basis letter, interchanged on reversing the letter. An assignment of low words \(t_v\) to the signed ends gives the basis change
\[
                  x\longmapsto t_{\ell(x)}\,x'\,t_{r(x)}^{-1}.
\]
It fixes the low factor. This is invertible by solving for \(x'\) separately for every old generator. Require \(t_{\ell(e_g)}=1,\ t_{r(e_g)}=y_{s(g)}\) for each retained slot. Its new inverse prefix is exactly \(e'_g\), with the same sign. No constraint is needed on the other high generators. Bank gaps that have served their last insertion may also be dropped, except for the final gap.

## Exact cost on the old certificate

Form an undirected graph \(G\) whose vertices are the \(2h\) signed ends and one based endpoint \(*\). For each nonempty reduced old word \(a_1\cdots a_d\), add edges from \(*\) to \(\ell(a_1)\), from \(r(a_j)\) to \(\ell(a_{j+1})\) for \(j<d\), and from \(r(a_d)\) to \(*\), with that word's weight. Set \(t_*=1\). After the substitution each edge \(uv\) contributes \(|t_u^{-1}t_v|\) extra low letters. The original sequence of high letters was reduced, so introducing and reducing the intervening low strings leaves every original high occurrence. Thus, exactly,
\[
              W_H^{\rm changed}=W_H+\sum_{uv\in E(G)}w_{uv}|t_u^{-1}t_v| .
\]

For a nonempty set \(I\) of retained gaps, let \(b(I)\) be the minimum cut capacity separating their right ends from \(*\), all forced left ends, and all right ends for gaps outside \(I\). Put \(b(\varnothing)=0\). For \(s>0\) let \(I_s=\{g:s(g)=s\}\). Then the minimum possible extra cost on the old certificate is
\[
                           E=\sum_{s=1}^k b(I_s).
\]
To prove the lower bound, use the Cayley tree of the low free group with distance \(|t_u^{-1}t_v|\). For every nonempty \(I_s\), the edge from \(1\) to \(y_s\) separates its pinned words from all other pins. The inverse-image partition of the assigned vertices therefore has capacity at least \(b(I_s)\). Tree distance counts these cuts additively. For attainment, take the inclusion-minimal source shore of each such minimum cut. These shores are disjoint. Indeed for two distinct optima \(U,V\), the differences \(U\setminus V,V\setminus U\) are still feasible for their respective pins, and the sum of their cut capacities is at most that of \(U,V\) by the edgewise cut inequality. Minimality forces the two differences to be the original shores. Set \(t_v=y_s\) inside the \(s\)-shore and \(1\) elsewhere. Every separating tree edge now attains its individual optimum. This proves the formula even among assignments of arbitrary low words to the ends.

After applying the change to the full mixed tuple, the image of each sampled prefix has length at most two when its bank slot is retained. The image of the final host prefix also has length at most two. The telescoping bound for the stable interleaving follows by the triangle inequality in the new basis: its \(6\sum_i |P_i|\) term is at most \(12k\) and the endpoint correction is at most twice the length of the final host prefix, at most four. All low words are unchanged. Hence the new certificate with renewed bank has cost
\[
                W_{\rm new}\le W_H+E+(4k-1)+12k+4
                              = W_H+E+16k+3 .
\]
If an insertion slot is released before the optimization, its old prefix letter has image of length at most three; the term \(12k\) can then be replaced by \(18k\). The chart still gives a sphere, since this is a single automorphism of a certified free product. These bounds use \(W_H\) in the supplied host basis; an independent minimization that moves the bank would change the initial datum.

## Counting repeated use of the same bank

All \(I_s\) are intervals in the bank order, including when empty. For distinct insertion gaps and the after-all-entries descendant at each, starting at gaps \(i_1<\cdots<i_k\) of a bank numbered \(1,\ldots,r\), put \(i_{k+1}=r+1\). The exact price on the old certificate is
\[
                        E=\sum_{a=1}^k b([i_a,i_{a+1})) .
\]
Thus one table of at most \(r(r+1)/2\) cuts prices every subset of this bank for the next round. For example, with \(D(i,r+1)=b([i,r+1))\) and \(D(i,j)=b([i,j))\), the polynomials
\[
   F_i(x,z)=x z^{D(i,r+1)}+\sum_{j=i+1}^r x z^{D(i,j)}F_j(x,z)
\]
count nonempty selections starting at \(i\) by their cardinality and exact old-word cost. The coefficient of \(x^kz^e\) in \(\sum_iF_i\) counts the different one-round placements having price \(e\), without enumerating permutations or reducing their full word tuples.

There is an all-depth sufficient condition on these cuts. Start with the identity host on \(r=tb\) slots in its inverse outer prefix basis and assign its slots in \(t\) batches of \(b\). Keep all \(r\) anchor slots and choose the after-all-entries descendant each time. Use each of the original slots exactly once for an insertion. The final order records the assignment: high labels locate the original entries, and the natural label of the low immediately after each one specifies its batch. There are \(r!/(b!)^t\) possible assignments before any price restriction. For every history the certificate cost at size \(2r\) is \(O(r)+\sum_j E_j\). Passing to unmarked sphere triangulations with the native compiler loses only polynomial factors. Thus a set of \(\exp(\Omega(r\log t))\) assignments with total cut price \(o(r\log t)\) would prove the desired superexponential lower bound for any divergent \(t\). The slot letters themselves are renewed at all depths. The outstanding quantity is the boundary capacity of their consecutive groups in the successive turn graphs.

For a check on the scale of the first step, take \(P_j=x_j\) on the identity host. Its active words are \(x_{j-1}x_j^{-1}\), with \(x_0=1\), and \(B_0=x_r\). The right-end terminals form a path with edge weights two and end connections to the based vertex of weights two and one. The remaining left ends have only based incidences. Separating any one interval of the right ends therefore costs at most four, independently of \(r\), including after dropping some bank terminals. Consequently every first batch has \(E\le4k\); later costs are measured on the actual updated graph.

The [verifier](verify_portal_anchor_cut_renewal.py) builds the word-turn graph, reads minimal source shores from residual flows, and compares the formula with exhaustive end assignments when their number is small. It checks the new words, unit prefixes, physical disk complement and red-side group after 160 two-entry renewals and six successive interleavings on the same eleven original slots. It requires NetworkX and Regina.
