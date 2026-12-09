# Height slices and horizontal subdivisions of the monotone cap chart

Process the nonsentinel rows 3,4,...,g-1 in increasing index and consider a nonterminal record sector with successive original rows r,r+1. Along a column edge I where r is deleted the predecessor is the largest previously processed permanent row on I, with baseline floor 2. The common unprocessed successor is r+1 until the sentinel closure. All columns with a fixed predecessor and deleting r give consecutive runs in the column line; their paired caps can be suspended as in the [polygon normal form](paired-record-fans-and-the-baseline-row-polygon.md). For a fixed red interval J and predecessor p, consecutive occurrences over r produce a long row with sectors J*[r,r+1]. Its blue rim closes by the two short edges connecting the first and last levels to p. Whole-slope time refinements use only original row edges. Those edges are physically unique: a row deletion creates a shortcut between the two sides of the deleted row, never another edge between consecutive original labels. The parameter suspension exchanges retain the original edges on their boundary wherever they remain in a long row. At I0 their protected fixed working sectors remain.

As the row height increases, a new nonsentinel permanent occurrence updates only the original column edges carrying it. Splitting the old equal-predecessor runs at those changes or temporarily removing the selected rows produces only O(1) new run ends per such occurrence. For the single-mark three-spaced family there are O(m+g+t) actual interval bars. Across a common column endpoint a long-side bank match over an integer height interval is the physical overlap of those bars, using the same original row coordinates on both banks. Short closing sectors, working cells and changes on the exceptional terminal/sentinel layers must still be retained or separately reconstructed. No guillotine partition of this drawing is itself a face-pairing prescription for a sphere.

## A slicewise path does not imply cheap complete forest refinement

Here is a limitation on a particular reconstruction proposal for general interval bars. Use n unit-width columns and height interval [0,n+1]. In each column i make its one internal horizontal cut at an integer h_i in {1,...,n}, with all h_i distinct. Regard each rectangular piece as a vertex. Join two vertices in adjacent columns exactly when their vertical intervals overlap with positive length. At every generic height the encountered vertices and contacts form the single spatial path. The full contact graph has two vertices per column.

Suppose one refines this partition only by further horizontal cuts within individual rectangles until the entire contact graph is a forest. For each i choose sufficiently small epsilon>0 that no height of a cut lies strictly between h_i-epsilon and h_i+epsilon except h_i itself; the refinement is finite. At both these heights follow the paths from the first column to the last. These are simple paths. At column i they use different vertices. They cannot use common vertices at both a smaller and a larger spatial column: the two subpaths between those common vertices would be different simple paths in the purported forest. The column order is common to both subpaths, so their different vertices at i certify that difference. Thus the paths are separate at every column to the left of i, or at every column to its right. This requires a horizontal cut exactly at h_i at all columns on the chosen side. No other original column had that cut. The required added cuts are at least

    sum_i min(i-1,n-i) = floor((n-1)^2/4).

This argument concerns opening every cycle in the geometric bar contact graph by horizontal cuts. It does not apply to weighted threshold reconstruction, allowing some cyclic contacts to remain, or to a three-dimensional relative filling for a whole union of bars. It also does not assert that every two-storey diagram above is itself the output of the special cap normalization.

Root independently checked the finite-refinement argument. Choose the
two test heights after all cuts have been specified. If their spatial
paths meet both before and after column i, their different vertices
at i give two distinct simple paths between common vertices, which a
forest forbids. Thus one entire side must differ, forcing a cut exactly
at h_i in each column on that side. Distinct h_i give distinct required
cuts, proving the displayed sum. The result concerns this reconstruction
rule on general bar diagrams, not the count of sphere triangulations.
