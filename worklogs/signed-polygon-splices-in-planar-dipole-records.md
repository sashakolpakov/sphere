# Combining the planar dipole cascade with signed polygon reconstruction

On a fixed oriented plane map with $6n$ edges and $2n+2$ faces, the logarithm of the number of admissible rational-homology planar-dipole registrations, or of parallel-bundle forest registrations, is at most
\[
                      \frac{4216}{8799}\,n\log n+O(n).
\]
Over all the compatible planar ribbon registrations $\mathcal X_K(G)$ of that map, the coefficient is $30613/35196$ using four colours and $39412/43995$ using five colours, both with remainder $O(n)$. These hold for $K=\mathbb Q$ and $\mathbb F_2$. They are estimates on the fixed-map sets defined in PR #10. The bound at the original unrestricted tetrahedron size uses a different normalization. [Fixed-map hypotheses and inverse](sub-half-dipole-cascade-and-sub-seven-eighths-planar-ribbon-bounds.md) · [Unrestricted tetrahedron bound](directed-polygon-dependencies-in-the-sphere-upper-bound.md)

## A polygon on actual darts

Use PR #10's two-sided variables. Each variable pairs two disjoint named sides. Knowing the side pair and one true dart mate registers the entire variable. The fixed edge involution $U$, the closed-triple dart mask and previously known bands of $T$ are available. Each selected triangle has an actual alternating circuit of six darts, with three $U$ steps and three $T$ steps. Different selected triangles have disjoint darts.

Use PR #10's preprocessing, select a nonsingular square minor, and peel degree-one rows as in its Theorem 1(2). The remaining core has $m$ rows and $m$ columns. Every column has two or three nonzero coefficients $\pm1$, on distinct active variables. Matrix signs are the oriented crossings of these variables along the six-dart circuit, with arbitrary fixed orientations for the variables and the columns. A third band outside the two active variables in a two-row column is already known when the core is reached. Indeed a bridge column with repeated unknowns was removed in preprocessing, and a column retaining two distinct nonzero variables cannot contain a repeated variable that cancels. The selected core columns have zero coefficient on all the degree-one rows previously put aside. If $K=\mathbb F_2$, its nonsingular signed integer minor is also nonsingular over $\mathbb Q$.

Join triangles across each core variable occurring twice, giving a graph $D$ whose edges are those degree-two rows. Let $h$ count the remaining rows, of degrees $d_i\ge3$. Choose a spanning forest in $D$. Regard the six-dart circuits as the boundaries of separate abstract polygonal disks. For each tree edge glue the two occurrences of its variable band, matching the ends on the same side. Tree gluing leaves one abstract disk per component, with one boundary circuit. This can also be seen by splicing two separate cyclic words into one at each tree edge. Orient each resulting polygon. Its signed vector is the sum of its triangle columns with the signs chosen to cancel every tree row.

The splices can be read **before their variables are registered**. On each of the two sides of a tree variable, mark the two actual darts of its two occurrences. Whenever a boundary trace would cross one of these bands, it jumps to the other marked dart on that same side and follows $U$. At every unspliced band the trace uses the true $T$ when available. The two conventions are unchanged on reversing the boundary orientation. One dart mask on the whole fixed map suffices because no side belongs to two variables. There is no need to send the identities of the dual triangles or the tree.

The submatrix on the low rows has independent rows. On a component of $D$ with $v$ triangles, the forest supplies $v-1$ independent low rows. Its perpendicular in the column coefficient space is a line of triangle signs. A residual low row either vanishes on this line or evaluates to $\pm2$. Row independence implies that each component is either a tree or a tree with one further row evaluating to $\pm2$. Call the latter its distinguished chord. A tree component contributes its polygon sum, supported on high variables. These sums on high variables have rank $h$. Indeed annihilating all low rows leaves the tree sign lines on tree components and zero on chord components. The original matrix has rank $m$, so its image on that kernel has dimension $m-(m-h)=h$.

## Recovering high variables with a linear number of bits

Choose a nonzero determinant term matching every high variable $i$ to a different tree polygon on which its signed coefficient is nonzero. For this match, let $Q_i$ include **all** high variables visited by the raw polygon boundary, including any whose signed coefficient cancels. Each variable $a$ belongs to at most $d_a$ such sets, since the polygons use disjoint original triangles. Run independent exponential clocks of rates $w_a=d_a^{-2}$, and read their times in decreasing order. If $i$ is last in $Q_i$, call it a success. By Cauchy–Schwarz,
\[
  \mathbb E(\#\text{successes})
   =\sum_i\frac{w_i}{\sum_{a\in Q_i}w_a}
   \ \ge\ \frac{(\sum_i1/d_i)^2}{\sum_i\sum_{a\in Q_i}w_a}
   \ \ge\ \sum_i1/d_i.
\]
The empty high set needs no clocks. Choose an order attaining the bound, and freely register the high variables other than its successes.

On the polygon of a successful $i$, all other band variables can be assumed registered in that order. The band for $i$ may appear several times. Since its signed sum is nonzero, some interval between consecutive occurrences goes from one of its sides to the opposite side. Otherwise the traversals of $i$ around the boundary would alternate in sign. Mark the actual starting and terminal darts of one such interval. Start just after crossing $i$, follow $U$, use known $T$ or a marked splice at internal turns, and stop just before the next crossing of $i$. This identifies the opposite side. Mark one actual mate of the starting dart on the terminal side to recover any internal cyclic offset. After all the high variables are installed, a chord polygon has just its chord unknown, with signed coefficient $\pm2$. The very same interval construction installs that chord. The remaining degree-two rows form the selected forest. Its leaves now close by one-unknown-band propagation. Degree-one rows from the preprocessing close in reverse as before.

Start, terminal, mate and splice marks are a fixed number of bits per dart or side. There is at most one marked recovery interval per polygon, and distinct polygons use disjoint darts. A paused trace therefore cannot encounter a different trace's terminal upon resumption. Mate marks at a terminal side are unique because each variable is recovered at most once. A decoder alternates available traces with the earlier localizations and triangle implications; an unavailable $T$ lookup suspends a trace. All lookups installed on a valid record are true. The exhibited preprocessing and success order ensures that exhaustive retry recovers every intended variable. This costs $O(n)$ bits even when a side has unbounded degree. In particular the minimum number $s$ of unrestricted core registrations with this additional record satisfies
\[
                         s\le h-\sum_{d_i\ge3}1/d_i .
\]
This uses the weighted counting argument from the native reconstruction and a different way to read its paths. The dart splices pay for the full paths without a local degree cutoff. [Native signed-polygon argument](signed-polygon-walks-for-the-sphere-upper-bound.md) · [Unbalanced pair cycles](closing-low-degree-cycles-in-planar-dipole-records.md)

## Combining the two orders

The square core has at most $3m$ entries. Its degree-two rows use $2(m-h)$, leaving $\sum_{d_i\ge3}d_i\le m+2h$. For every integer $d\ge3$ the inequality $1/d\ge(7-d)/12$ follows from $(d-3)(d-4)\ge0$. Therefore
\[
                  s\le(m+7h)/12 .
\]
PR #10's first random order on this very core gives $s\le(16/35)h+(8/15)(m-h)$. A bit chooses the decoder. Mixing the polygon estimate with weight $32/277$ and the random-order estimate with weight $245/277$ cancels $h$ and gives $s\le400m/831$. The earlier preprocessing spends at most one unrestricted seed per three removed variables or two per five. Both rates are smaller than $400/831$. Thus the entire $M$-variable input uses at most $\lfloor400M/831\rfloor$ freely matched pairs. Its other data still cost $O(n)$ bits.

For the general fixed-map class use the independent-set charts of PR #10. With an independent set of size $k$, the existing cover record uses at most $n+1-k$ free pairings before the $k$-variable residual system, for a combined bound of $n+1-\lceil431k/831\rceil$. Four colours give $k\ge(n+2)/4$ and five colours give $k\ge(n+2)/5$ in that construction. The resulting leading coefficients are $(3+400/831)/4$ and $(4+400/831)/5$. The sign test, actual dart splices and constants have a [separate verifier](verify_planar_dipole_polygon_splices.py).

## Removing the exceptional bowtie before taking the random order

The common seed coefficient over $\mathbb F_2$ and $\mathbb Q$ improves to $E=4216/8799$. In the reduced square core, consider two triangle columns on $\{u,w,y_1\}$ and $\{u,w,y_2\}$ and a two-row column on $\{y_1,y_2\}$. By condition (R3) of PR #10 the rows for the two hinges $u,w$ are proportional on these three columns (both vanish on the third). The three columns are independent because they belong to a nonsingular minor. Removing row $u$ leaves a nonsingular three-by-three matrix on $w,y_1,y_2$. Its columns each have two entries of magnitude one. Such a matrix is singular over $\mathbb F_2$ by its even column sums, so the configuration can arise only over $\mathbb Q$.

Register $u$. Each of the three columns now has two unknown bands and a known third band. In the original two-row column the third band was already known before the provisional degree-one peeling. Indeed a surviving minor column has zero coefficient on every provisionally peeled row, and a third band on a different unknown would give a nonzero coefficient there. A repeated unknown in a non-self-adjacent variable would cancel, leaving at most one nonzero row. The three columns consequently give the triangle cycle of two-sided transitions on $w,y_1,y_2$. Its nonsingularity forces the product of its transition signs to be $-1$. From either side of $w$ one full traversal reaches its opposite side using direct edges and relays through known bands. One local dart mate installs $w$, after which its two wing variables follow by triangle propagation. This is the signed-cycle rule proved in [the degree-two recovery note](closing-low-degree-cycles-in-planar-dipole-records.md).

For the preprocessing ledger, use the ordinary reductions on the actual unknown variables, then examine a square minor after provisional degree-one peeling. If the configuration occurs, perform the one-seed, four-variable step on the actual system and repeat from its new unknown set. A provisional peel used to find a configuration spends no seed and commits no deletion. Only the last minor and its peels are needed for the final core argument. Each new step removes four previously unknown variables permanently. Across all such steps the marked triangle paths have disjoint variable sides, since each involves only the three variables removed with its hinge. Their direct/relay pointers and terminal dart mates use a single set of the linear-size masks of the degree-two recovery note, separate from the polygon masks. A relay waiting for an earlier known band resumes under the same deterministic retry rule. Thus neither the number of reductions nor the order of the successive minors incurs a factorial charge. The preceding reductions that spend seeds still cost at most one per three or two per five removed variables.

The final core has no exceptional wing-pair column in Lemma 2(2c) of [PR #10's localization proof](sub-half-dipole-cascade-and-sub-seven-eighths-planar-ribbon-bounds.md). Its random-order costs after discharging, grouped by degrees $2,3,\ge4$, are bounded respectively by

\[
                  a_2=8/15,\qquad a_3=16/35,\qquad a_d=31/70\quad(d\ge4).
\]

Indeed a degree-two hinge receives at most one charge $1/60$ from its companion and had raw cost at most $31/60$. A degree-three hinge paying that charge now has raw cost at most $397/840$, so its discharged cost is at most $383/840<16/35$. A degree-three hinge with a companion of degree at least three has raw cost at most $19/42<16/35$. The other degree-two and degree-three cases have the displayed bounds directly. The only positive charges directed at larger degrees in the localization proof were the wing charges from the removed configuration. A vertex of degree at least four therefore retains the bound $31/70$ from Lemma 2(1), including when it pays hinge charges.

Mix this order with weight $x=375/419$ and the polygon estimate with weight $1-x=44/419$. Write $b_2=0$, $b_d=1-1/d$ for $d\ge3$, and $c_d=xa_d+(1-x)b_d$. Then $c_3=E$ and $c_2<E$. For each integer $d\ge4$ direct substitution gives

\[
 (d-2)E-(d-3)c_2-c_d
 =\frac{(d-8)(32d-231)}{17598d}\ \ge\ 0.
\]

Since $\sum_i d_i\le3m$, the degree-two rows supply at least $\sum_{d\ge4}(d-3)e_d$ units, where $e_d$ is the number of rows of degree $d$. Group each row of degree $d\ge4$ with $d-3$ degree-two rows and apply the displayed inequality. Every leftover degree-two or degree-three row costs at most $E$. Hence one of the two orders uses at most $\lfloor E m\rfloor$ free registrations on the final core. The paid preprocessing ratios $1/4,1/3,2/5$ are all below $E$. Adding the ledger yields at most $\lfloor E M\rfloor$ free registrations over the full $M$-variable system, with $O(n)$ further bits.

For fixed oriented plane maps on $6n$ edges and $2n+2$ faces, this gives the logarithmic upper bounds $E n\log n+O(n)$ on the planar-dipole and parallel-bundle-forest classes, and $(30613/35196)n\log n+O(n)$ on the full fixed-map ribbon class over both fields. The latter follows by substituting $E$ in the four-colour expression $(3+E)/4$ above. The five-colour counterpart is $(39412/43995)n\log n+O(n)$. The normalization here is the map parameter $n$.
