# A spanning forest shortens historical matching adjacencies simultaneously

Insert the matching in natural order and let \(v_t\) be the outer slot used at time \(t\). A link is a pair of consecutive values in the descending list of all values seen at some time. For any set of links that forms an undirected forest on the \(r\) private letters, one free basis makes every traversal of those links telescope, including repeated traversals at different times. The remaining cost is bounded by the total number of traversals of omitted links. The historical graph has at most \(2r-3\) links for \(r\ge2\): the second insertion makes one link, and a subsequent insertion creates at most two. Its arcs above the outer order do not cross, since insertion only subdivides a current gap or extends an end.

## Which walks have to be shortened

Use the [two-bank matching words](permutation-matchings-from-cuts-of-an-expanding-path.md) without shearing the high basis at any intermediate time. Write \(H=2r+2\). An original active is \(x_{j-1}x_j^{-1}\), where \(x_0=1\). At time \(t\), let \(U_t=y_1\cdots y_{t-1}\) and let \(V_t\) be the chronological subword on earlier slots smaller than \(v_t\). The new active is the conjugate of \(y_t^{-1}\) by \(x_{v_t}V_t\). The two new neutrals are \(x_t U_t V_t^{-1}x_{v_t}^{-1}\) and its inverse. The baseline is \(x_H y_1\cdots y_r\). These formulas follow by multiplying the selected old bank prefixes by the singleton low prefix at each insertion. The [closed-word checker](verify_final_matching_words.py) compares them to the successive cohort construction.

Put \(z_t=V_t y_t V_t^{-1}\). In this triangular free basis, a chronological product on all earlier slots below any threshold reads as the corresponding \(z\)-letters in decreasing order of slot. Indeed, for \(v_t\) below the threshold, the previous descending word ends in \(V_t\). Appending \(y_t=V_t^{-1}z_tV_t\) inserts \(z_t\) at precisely its ordered place. For larger slots the product stays fixed. In particular \(Q_t=U_tV_t^{-1}\) is the decreasing word on previous slots strictly above \(v_t\). Put \(Q_0=Q_{r+1}=1\).

Change the original natural generators by \(x_t\mapsto x'_tQ_t^{-1}\). The two neutrals at \(t\) now have length two apiece, and the active at its outer slot is \(x_{v_t}z_t^{-1}x_{v_t}^{-1}\). The new pieces in the original active words are \(D_t=Q_{t-1}^{-1}Q_t\) for \(1\le t\le r+1\). In a rise from \(v_{t-1}\) to \(v_t\), the common larger prefix cancels, leaving the inverse decreasing list of previously seen slots strictly between them. In a fall the decreasing list includes \(v_{t-1}\) and all previously seen slots strictly between the two. The final \(D_{r+1}=Q_r^{-1}\) uses a single end interval. The baseline has one further decreasing list \(D_*\), on all slots.

Give a link weight two for each occurrence as a turn between consecutive letters of a \(D_t\), including inverse traversals, and one for each occurrence in \(D_*\). Let \(M\) be the weight omitted by a maximum-weight spanning forest of the historical adjacency graph. Zero-weight links may be ignored.

## The basis and its cost

Take disjoint oriented edges \(L_iR_i\) for the \(z_i\). For each selected link \(i,j\), with \(v_i>v_j\), add an edge from \(R_i\) to \(L_j\). The augmented graph is a forest: contracting the disjoint generator edges gives the chosen forest on the letters. Now contract the link edges instead. The result is a forest with exactly \(r\) generator edges. Root each component, put potential 1 at its root, and use a different new free generator \(p_a\) at each other vertex. Send \(z_i\) to \(p_{L_i}^{-1}p_{R_i}\). This is a free basis change because along each unique root path the edge differences recover the vertex potential, using the inverse for a backwards traversal.

Each positive selected adjacency cancels its common middle potential, and the inverse traversal cancels as well. A nonempty list with \(d\) omitted turns has length at most \(2(d+1)\) in the new basis. The old high letters contribute \(4H-2\) to the weighted inventory before including the \(D_t\). The new actives contribute at most \(8r\), their neutral pairs \(4r\), and the high letter of the baseline one. There are at most \(r+1\) active lists of weight two and one baseline list of weight one. Consequently

\[
              W\le 4H+16r+5+2M.
\]

The [sphere compiler](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md) then uses at most \(8(6(H+r)+1+W)\) tetrahedra. Thus a stock whose log cardinality divided by \(r+\max M\) diverges would suffice for superexponential growth. This calculation alone gives no such stock. The [forest checker](verify_historical_matching_forest.py) constructs the full basis substitution, compiles the physical disk systems, and independently compares the cotree weight with exhaustive forest choices at small rank.
