# Sparse switches at many binary merges retain iterated-logarithmic entropy

For \(m=2^d\) bins there is an explicit stock of variable portal orders with logarithmic count at least \(\tfrac12 r\log d\), where \(r\) is the number of entries. The construction has at most \(r\) interrupted child gaps in total across all depths. Each interruption has an exact geometric price in the child free basis. This reduces a possible superexponential lower bound to controlling the aggregate *price* of this sparse set of interruptions.

## Interleave naturally and concatenate on the outer bank

Take certified children \(L,H\) on disjoint alphabets. Write \(A_i^C,Q_i^C\) for their active words and suffix conjugators, \(Y_C\) for the outer product, and

\[
 N_j^C=\prod_{i=1}^j (Q_i^C)^{-1}A_i^C Q_i^C,\qquad N_0^C=1.
\]

Their individual weighted costs include the baseline \(Y_C^{-1}(Q_1^C)^{-1}\) and the terminal neutral \(Q^C_{|C|}\). Put the entire low child first on the outer bank. Interleave the natural orders, starting with a low run and ending with a high run. If there are \(q\) runs from each child, choose independently the \(q-1\) interior break gaps \(I_L,I_H\) of each child, retaining the original order inside each run. The [two-bank merge](two-bank-cohort-insertions-and-tree-pivots.md) with trivial pivots preserves every active. High suffixes stay literal; the new suffix of a low entry \(i\) after \(j\) high entries is \(Q_i^L N_j^H\).

Put \(d(a,b)=|ab^{-1}|\) and \(T(a,z,b)=d(a,z)+d(z,b)-d(a,b)\). In these supplied bases the exact inventory is

\[
\begin{aligned}
 W_{\rm mix}=W_L+W_H
  &+T(Y_H^{-1},1,Q_1^H)\\
  &+\sum_{i\in I_L} T(Q_i^L,1,Q_{i+1}^L)
   +\sum_{j\in I_H}T(Q_j^H,N_j^H,Q_{j+1}^H).
\end{aligned}
\]

Inside a run the suffix distances are the original ones. On crossing from low entry \(i\) to high entry \(j+1\), the new word length is \(|Q_i^L|+|N_j^H(Q_{j+1}^H)^{-1}|\) by disjointness of the alphabets. On crossing from high entry \(j\) to low entry \(i+1\) it is \(|Q_j^H(N_j^H)^{-1}|+|Q_{i+1}^L|\). Sum over switches and remove the two sets of replaced old neutrals. The last low suffix contribution cancels the old low terminal neutral. The first high entry contributes \(|Q_1^H|\), and the new baseline contributes exactly \(|Y_H|+|Y_L^{-1}(Q_1^L)^{-1}|\). This gives the formula. Each \(T\) is twice the distance from its middle point to the geodesic joining its endpoints in the free-group tree. A long child suffix can therefore occur at a zero-price interruption.

## Exact interruption prices at the next merge

At an interior child gap \(g\) denote its two interruption prices by \(\ell_g=T(Q_g,1,Q_{g+1})\) and \(\eta_g=T(Q_g,N_g,Q_{g+1})\). At any mixed gap after \(i\) lows and \(j\) highs the mixed natural prefix is \(MN\), where \(M=N_i^L\), \(N=N_j^H\). The prices obey the following update:

| Neighbours at the gap | Low interruption price | High interruption price |
|---|---:|---:|
| Two successive highs | \(\ell_j^H\) | \(\eta_j^H+2\lvert M\rvert\) |
| Two successive lows | \(\ell_i^L+2\lvert N\rvert\) | \(\eta_i^L\) |
| One of each, with high suffix \(p\) and original low suffix \(q\) | \(T(p,1,N)\) | \(T(q,M,1)\) |

In the first row the endpoints are high words, and inserting \(M\) between high words costs its full length at each side. In the second row both endpoints and the middle high-price point are right-translated by \(N\). In the last row the endpoints are \(p,qN\), whose distance is \(|pN^{-1}|+|q|\); evaluating the distances to \(1\) and \(MN\) gives the stated prices in either order. Empty words obey the same identities. A new mixed gap has zero low price exactly when \(1\in[p,N]\), and zero high price exactly when \(M\in[q,1]\).

The two new mixed gaps that interrupt an old high gap \(j\) have combined low price \(\ell_j^H+2|N_j^H|-\eta_j^H\). The two interrupting an old low gap \(i\) have combined high price \(\eta_i^L+2|N_i^L|-\ell_i^L\). For example, the first identity follows by adding \(T(Q_j^H,1,N_j^H)\) and \(T(Q_{j+1}^H,1,N_j^H)\). Finding one zero-price descendant does not bound the price at the other mixed gap.

## A stock with only linearly many interruptions

Give each of the \(m\) bins the same \(B\ge 2d+2\) distinct entries in increasing order. The balanced binary tree orders its leaves by bin index. At each node of two children of size \(s\), put \(u=\lfloor(s-1)/d\rfloor\), and make \(q=u+1\) alternating runs of each child by the rule above. At that node there are exactly \(\binom{s-1}{u}^2\) choices. The final outer order is the stable sort of the final natural word by bin. It recovers the entire natural bin word: all bin sizes are \(B\), so divide the outer order into its known consecutive groups of \(B\) ranks. Restricting the natural word to each node recovers its child switch sets. Consequently the local counts multiply exactly; there is no charge for names or insertion times.

Let \(r=mB\), with \(d\ge2\). At a node the two children together have \(2s\) entries. The number of interrupted gaps is \(2u\le2s/d\), so there are at most \(r/d\) per level and at most \(r\) in all. There are at most \(m-1\) additional initial switches/baseline terms. Since \(u\ge s/(2d)\) for these sizes, the elementary product estimate \(\binom{s-1}{u}\ge ((s-1)/u)^u\ge d^u\) gives

\[
 \log \#\{\text{distinct orders}\}
 \;\ge\; d\cdot\frac{r\log d}{2d}=\tfrac12 r\log d.
\]

For example, start each leaf in the prefix basis with unit cumulative products, total word cost \(O(r)\) over all leaves. The exact excess for the recursively merged charts is the sum of all the displayed detours. Child bases can also be changed before use provided their actual word cost and new detours are charged. An \(O(r)\) total for leaves, chart changes and detours on an \(\exp(\Omega(r\log d))\) stock would give the desired superexponential growth via the [sphere compiler and polynomial inverse](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md). Even \(o(r\log d)\) suffices. The switch count by itself does not establish either budget. In particular, if a dummy entry is placed to change a geodesic its active and both incident neutral words have to enter the same calculation.

The [verifier](verify_sparse_switch_portal_merge.py) compares the formula with the general physical cohort assembly for nonidentity children, decodes a full binary tree of switch choices from its stable permutation, and checks the entropy and interruption inequalities with exact counts.

## One common basis makes every selected interior detour at most two

Give each of the \(2^d\) leaves *two* consecutive bins and an even \(B\ge 64d\) entries, alternating between its upper and lower bin, starting in its upper one. Use the [bin-prefix certificate](repeated-sparse-enrichment-and-the-added-permutation.md#reusing-a-fixed-set-of-outer-bins). A data event \(t\) creates a fresh pointer \(x_t\) for its bin. Its active is \(x_{\rm previous}^{-1}x_t\), with the missing first pointer trivial. At any node \(v\), its suffix at an event of bin \(b\) is exactly the product of the current pointers in that subtree's bins above \(b\), in increasing bin order. Its natural prefix just after the event is the product of *all* current bin pointers in that subtree. These descriptions agree under the binary merges: a low suffix acquires the full high prefix, while a high suffix stays literal.

Reserve a different event as donor for each selected child gap, namely its preceding event within that child. Proceed upwards. For children of size \(s\), choose \(u=\lfloor s/(32d)\rfloor\) interruptions in each. In the high child any interior gap with unused donor is eligible; in the low child require in addition a descent of bin index between its adjacent entries. Previously selected gaps anywhere below a child number at most \(s/32\), by summing at most \(s/(32d)\) per internal level. Initially every leaf has \(B/2\) distinguished upper-to-lower adjacencies. Each selected interruption destroys at most one of these. Hence every child has at least \(s/2-s/32\) surviving such descents and at most \(s/32\) donors are already reserved. Both children have at least \(s/4\) candidates. There are at least \(\binom{\lceil s/4\rceil}{u}^2\) choices at every node, uniformly over its prior history. The leaf sizes and internal orders are known. The stable outer order still recovers the full input, so the total log count is \(\Omega(r\log d)\) with \(r=2^dB\).

At each selected high gap, after event \(t\), designate the word \(Q_tN_t^{-1}\). It is the inverse increasing bin prefix through the chosen bin, contains \(x_t^{-1}\) once, and otherwise uses only earlier pointers. At each selected low gap designate \(Q_{\rm next}\). Since the gap is a descent, the suffix at the next event includes the current bin pointer \(x_t\) once; its other letters are again older than \(t\). Even if entries of a different child intervene in the final natural order, they do not change these local words. All designated words have distinct donors. In final chronological order, one can therefore replace each donor by its designated word as a new free generator: solve for the old donor using its new variable and previously solved older letters. All unreserved pointers are unchanged.

In this common basis each selected high gap has \(d(Q_t,N_t)=1\), and at each selected low gap \(d(1,Q_{\rm next})=1\). The respective detours cost at most two. The realized substitutions can mix sibling alphabets. The previously displayed marginal formula remains an *upper bound* after a common substitution, because each use of length additivity on disjoint factors in its proof can instead use the triangle inequality; every unchanged in-run length and every removed child-neutral length is still exact. The sum of interior detours is thus \(O(r)\).

Each subtree begins with all pointers empty, so \(Q_1^H=1\) and the initial high-child detour is zero in every basis. The sole unpaid terms are the transformed leaf inventories. In particular if a selected word is \(Lx_tR\), the old pointer becomes \(L^{-1}z_tR^{-1}\) after evaluating the older letters. Charging the new unit \(z_t\) alone would omit the two side words and could also omit their later substitutions. The triangular basis bounds all interface charges on a sufficiently large stock. A comparable bound for the leaf words is open.
