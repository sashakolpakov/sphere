# Reading a bank assignment from anonymous open-interval endpoints

An increasing-run family gives a register inverse even when the stored data contain no separate spatial naming row. The statement is about the endpoint record described below. In particular, the choice of including or excluding the destination guard is consequential.

Fix $q\ge2$ and $k\ge1$. Order $q+k+q$ distinct keys numerically. The first $q$ are lower endpoints, the middle $k$ are payload keys, and the last $q$ are upper endpoints. Use $q$ successive temporal runs. Give each run its own prescribed lower and upper endpoints, with key $q$ starting the first run and key $q+k+1$ ending the last. Assign each payload key independently to a run. Each run visits its lower endpoint, the assigned payload keys in increasing order, and its upper endpoint. There are exactly $q^k$ such linear visit orders. Empty runs have both endpoint visits.

Take anonymous prefix names $U_0,\ldots,U_{k+2q}$ at the numerical cuts. For every transition between $i<j$, in either chronological direction, the word for the **open** interval of intervening guards $e_{i+1}\cdots e_{j-1}$ has prefix expression
$$
                            U_i^{-1}U_{j-1},
          \qquad e_t=U_{t-1}^{-1}U_t .
$$
Record the two prefix names at their respective endpoints, the temporal order, and the roles of the endpoint and payload visits. Names can be permuted together. If needed, give each transition its direction by one bit. This uses a fixed marking alphabet. For the exact $q^k$ inventory keep both formal factors also when they cancel. To avoid any dependence on these empty products, use $q\ge4$, assign successive numerical payload keys to different runs, exclude the first run for the smallest payload key, and exclude the last run for the largest payload key. At least $(q-2)^k$ assignments survive by sequential choice. Then no transition is between adjacent numerical keys. For $k=1$ these restrictions exclude at most two runs.

**Exact inverse.** At each payload visit $x$, the two incident transitions are increasing. The incoming edge labels that endpoint by $U_{x-1}$ and the outgoing one by $U_x$. Take the directed pair of names in this order. The pairs over all payload visits form precisely the directed path
$$
                      U_q\to U_{q+1}\to\cdots\to U_{q+k}.
$$
Starting at its unique source recovers the numerical rank of every payload visit, hence its assigned run. This uses only equality of the names, and it distinguishes all the assignments above. A half-open clockwise interval ending in $e_j$ instead yields $U_i^{-1}U_j$ and does not give this inverse.

**Degree of the graph of interval comparisons.** Form a separate undirected multigraph on the $U$ names with one edge per temporal transition, joining its two interval labels. A loop counts twice. Temporarily close the time path, including the last upper-to-first lower transition. Set $d_i=1$ at lower endpoints, $-1$ at upper endpoints and zero at payload keys. In this cycle the number of neighbors of key $i$ larger than it is $1+d_i$. Thus the degree at an interior $U_i$ is
$$
                    (1+d_i)+(1-d_{i+1})=2+d_i-d_{i+1}.
$$
Only $U_q$ and $U_{q+k}$ have degree three, and all other interior vertices have degree two. $U_0$ and $U_{k+2q}$ are unused. Opening the artificial temporal edge at its original seam removes exactly one incidence from each degree-three vertex. Hence the actual comparison graph is 2-regular on the interior prefix names. Its individual components are cycles, also allowing loops and double edges.

In particular $k=q^2$ and the family avoiding empty intervals give logarithmic inventory at least $q^2\log(q-2)$ on $q^2+2q$ visits. Both the temporal record and its abstract comparison graph have linear size. Applying this to spheres requires a single native array simultaneously retaining the two distinct endpoint labels and the temporal pairing used in the inverse, presenting the trivial group, and controlling the size of all auxiliary relations and their compatible occurrence rotations. The degree bound concerns just the comparison edges. No estimate for these additional costs follows from that degree bound.

The [verifier](verify_open_interval_bank_inverse.py) reconstructs assignments after scrambling the prefix names, checks all degrees and tests the restriction preventing empty intervals.
