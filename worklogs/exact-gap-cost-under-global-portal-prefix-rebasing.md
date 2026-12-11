# Exact gap cost after changing to the new outer prefix basis

Use the increasing portal assignment of a given high order, expressed in the free basis of **all its outer prefixes**. Insert an increasing cohort of \(m\) new least labels into any weak distribution of its outer gaps and change to the basis of **all the enlarged outer prefixes**. Every enlarged prefix again has length one, except the empty prefix. The precise cost of this rebase and all information needed for the next one admit a short recurrence. A gap occupied by a hundred consecutive new sites pays its old crossing price once.

On an order of size \(h\), let \(R_i\) be the selected set of outer positions for neutral \(i\), \(1\le i<h\). Between \(i,i+1\) include the positions strictly between their two outer positions whose label exceeds \(i+1\). Also include the position of \(i+1\) if it lies before \(i\). Let \(r_i\) count its runs of consecutive positions. In the global prefix basis the exact weighted cost of the certificate is \(W=4h-1+2\sum r_i\). Its conversion to physical green curves can lower this price. In particular this calculation always starts and ends in a specified common free basis for the entire tuple. [Run formula and geometric certificate](prefix-transport-on-portal-inflation-trees.md#a-sharper-certificate-for-all-baxter-orders)

Number the gaps \(0,\ldots,h\) by the number of entries to their left. Put \(u\) equal to the gap immediately before the high order's least entry. For an interior gap \(g\) let \(q_g\) count the old \(R_i\) that contain **both** neighbouring positions. Set \(q_0=q_h=0\). Insert positive multiplicities in the distinct gaps \(g_1<\cdots<g_s\), and put \(S=\{g_1,\ldots,g_s\}\). Define
\[
 b=
 \begin{cases}
 [g_s<u],&g_s\le u,\\
 1+\#\{g\in S:u<g<g_s\},&g_s>u .
 \end{cases}
\]
Then the exact enlarged cost is
\[
                W'=W+4m+2\left(s-1+b+\sum_{g\in S}q_g\right).
\]

Indeed each old selected set retains exactly its old high positions. Inserting at a gap strictly inside one of its runs splits that run once, whatever the multiplicity. For two successive new low labels the selected positions are precisely the highs between them. Such a row contributes one run just when the two low labels belong to different occupied gaps, giving \(s-1\) in total. Only the junction from the last new low to the least high remains. When \(g_s\le u\), its selected high interval ends immediately before that high and contains no low interruption. It is nonempty exactly when \(g_s<u\). When \(g_s>u\), its selected high interval includes the least high and ends just before the last low cluster. Each distinct occupied gap strictly between \(u\) and \(g_s\) splits the interval once. These cases give \(b\) above.

## The updated gaps

* Every gap that replaced an occupied old gap has \(q'=0\). This includes both outside gaps of each fresh cluster and all its internal ones, for \(m+s\) new zero-cost gaps altogether. All the new low labels are omitted from every internal selected set, including the junction.
* Every untouched old gap \(g\) persists, with the exact update
  \[
     q'_g=q_g+[g_1<g<g_s]+[\min(u,g_s)<g<\max(u,g_s)] .
  \]
  The first summand added counts a low-to-low run covering both old neighbours. These runs occupy disjoint high intervals. The second counts the low-to-high junction. Both are strict inequalities, including at an unoccupied gap \(u\).
* The new least label is the first low. Its preceding gap has index \(g_1\) in the enlarged order. Preserve the old left-to-right order of all the other gaps, accounting for the added multiplicities.

This is a closed update on \((W,u,(q_g))\), and it uses the actual new basis at every stage. In particular, any prescribed \(s\) among \(G\) eligible gaps of price at most \(D\) give exactly \(\binom{G}{s}\binom{m-1}{s-1}\) distinguishable choices after allowing all multiplicities. The new price is at most \(W+4m+2(2s-1+sD)\), since \(b\le s\). At the next step one can use the renewed \(m+s\) gaps, or older gaps to which the two open-interval updates assign small prices. Projecting the final permutation to labels by generation recovers the occupied gaps and multiplicities. With common size and cost budgets the ordinary polynomial native unmarking applies. [Registered sphere compiler and unmarking](geometric-normal-generation-for-paired-block-registers.md)

There is also a direct many-stage sufficient condition for using fixed **old** addresses. Choose an original interval of eligible gaps \(I_j\) for each batch, in a line with the original gaps named and their descendants kept in their respective places. Let \(I_0\) contain the initial least-label location. Use distinct original gap representatives at a stage, for instance the leftmost living descendant of each selected original gap. The two intervals charged in stage \(a\) project into the convex hull of \(I_{a-1}\cup I_a\). For any gap used at stage \(j\), its price is at most its original price plus twice the number of earlier such hulls containing its original gap. To prove this, follow its ancestor at each update. If the ancestor was divided, its new price was zero. Otherwise only the two displayed interval increments could raise its price. This estimate holds for every choice made earlier and can be used before specifying the histories. For example, a left-to-right list of disjoint ordered windows, with the initial least label at or before the first, incurs at most the original charge on each newly visited window. Such windows may scatter their placements throughout each predetermined interval over arbitrarily many stages. Multiple overlapping windows can instead be priced by their actual hull multiplicity. This condition does not give a uniform estimate for arbitrary overlapping windows.

The checker recomputes every enlarged selected set and every gap price from its literal outer order for 11,531 distributions. Across six further successive batches it directly constructs the common-basis face words, compiles their physical curves and compares the input word length with the recurrence, ending at 21 handles. Run `PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_global_portal_prefix_resets.py`. [Checker](verify_global_portal_prefix_resets.py)
