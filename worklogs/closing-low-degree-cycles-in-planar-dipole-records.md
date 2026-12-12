# Closing degree-two cycles in planar dipole records

For either $K=\mathbb F_2$ or $K=\mathbb Q$, the full-row-rank two-sided variable systems in the planar ribbon decoder can be registered using at most $\lfloor56M/113\rfloor$ global seeds for $M$ variables and an additional $O(n)$ bits. This gives a $56/113$ coefficient for planar dipoles and parallel-bundle forests, and $395/452$ for all compatible registrations of a fixed oriented plane map with $6n$ edges and $2n+2$ faces. The parameter in these coefficients is the map parameter $n$. The proof uses Lemma 1, the first random order of Theorem 1, and the unnamed decoders of [the two-sided localization bound](sub-half-dipole-cascade-and-sub-seven-eighths-planar-ribbon-bounds.md).

## The second order

Use that note's preprocessing, nonsingular column minor and degree-one peeling. Write $H$ for the rows of its surviving square nonsingular core of degree at least three, and $L$ for the remaining rows, all of degree two. Install all of $H$, then close under the rule that a triangle with one unknown band recovers that band. It suffices to take this closure using the selected core columns. Let $L_*\subseteq L$ be the remaining rows. Every core column touching $L_*$ has two or three entries there. Indeed, a singleton would propagate. At this stage a column touching two distinct residual variables contains one physical band of each and a known third band. The bridge columns with repeated unknowns were removed in preprocessing. A surviving column has zero on each degree-one row peeled earlier, and a third band on another unknown variable would have a nonzero entry on its row. Thus peeled rows do not obstruct propagation or supply unknown third bands in these columns.

Put $l=|L_*|$ and let $t$ count the columns touching these rows. Row independence gives $t\ge l$. The $l$ rows contribute exactly $2l$ incidences, while each of the $t$ columns contributes at least two. Hence $t=l$ and every touching column has precisely two entries on $L_*$. Interpret it as an edge between those two distinct rows. This gives a 2-regular multigraph, allowing two parallel edges as a cycle. Over $\mathbb F_2$, any nonempty component would give a zero sum of its rows. Thus $L_*=\varnothing$.

Over $\mathbb Q$, consider an edge $xy$ of one of these cycles. Its entries $s_x,s_y$ are in $\{1,-1\}$. The direct $U$-edge and the relay across its known third band match the two sides of $x$ to those of $y$ by

$$
 x^\epsilon\longmapsto y^{-s_xs_y\epsilon},\qquad \epsilon\in\{1,-1\}.
$$

This is the single-column side calculation in Lemma 1(2) of the linked note. If the product of these transition signs round a component were $+1$, transporting a starting sign would give coefficients $a_x\in\{1,-1\}$ with $a_xs_x+a_ys_y=0$ for every edge. Extending by zero gives a dependence among the core rows. Consequently each cycle swaps the starting side with its partner. Following its successive direct or relay edges from either starting side gives a path to the other side of the same variable. It visits one side of each other variable once. Paths obtained from distinct components have disjoint sides. Once the endpoint pair is identified, one band on this pair fixes the variable. Ordinary one-unknown-band propagation now closes the whole cycle.

## Reading the paths without naming variables

At initialization the decoder knows the side dart sets $D_u$, the edge involution $U$, and the mask of cycle darts. Write $\delta(u)$ for the number of marked darts at $u$. At each directed path step out of side $u$, record one cycle dart $d\in D_u$ and one bit specifying the next side, either $\operatorname{side}(Ud)$ or $\operatorname{side}(U T(Ud))$. Store all pointers in one mask on the concatenated $2\delta(u)$ slots in the known side order. A side has at most one outgoing pointer. Mark path starts and ends with two side masks. At each end mark the actual mate of the first dart (in fixed dart order) on its starting side. These last marks use one mask on the disjoint side dart sets. Thus every root offset is available even when the two sides originally had unnamed cyclic alignment. The additional length is bounded by $2|\mathcal S|+2\sum_u\delta(u)+\sum_u |D_u|=O(n)$, using $|\mathcal S|\le2n+2$, $\sum_u\delta(u)\le6n+6$ and at most $12n$ ambient darts.

Install the ordinary seed and localization headers and exhaust all ready old rules. From each marked start, follow its pointers to the marked end, suspending a path whenever a relay needs a still-unknown value of $T$. At a completed path, the start and end mark give one actual band. Install it and continue propagation and retries. On a valid record every available step reads a true edge, and every fully read certificate installs a true band. The original preprocessing localizations, the global high seeds and the chosen closure inside the core can all be replayed without the new paths. At that point every third band required by a recorded relay is known. Thus no valid path remains suspended permanently. Already installed bands may be checked for consistency. A malformed or stuck record may be rejected. This argument requires the selected minor and its logical faces only on the encoding side. No list of cycle orders, named columns, or global endpoint pairs is transmitted. Following core closure, the ordinary reverse peeling recovers the deleted rows.

## Coefficients

For $h=|H|$ and $l_0=|L|$, the new order costs at most $h$ global seeds. The first order of the linked theorem costs in expectation at most $16h/35+8l_0/15$. The weighted mean of the first bound (weight $8/113$) and the random-order bound (weight $105/113$) is $56(h+l_0)/113$. Choose the cheaper realization. The preprocessing steps costing one or two seeds eliminate at least three or five variables respectively, and both costs per variable are below $56/113$. The resulting integral bound is $\lfloor 56M/113\rfloor$. Empty path masks cover the old random-order branch.

The dipole and bundle-forest decoders have $M=n+1$. On an arbitrary fixed map the four-colour cover decoder registers $n+1-|I|$ cover entries and leaves $|I|\ge(n+2)/4$ two-sided variables, so the two factorial sizes sum to at most

$$
 n+1-\left\lceil 57|I|/113\right\rceil
 \le \left\lfloor(395n+338)/452\right\rfloor.
$$

The additional path masks are exponential in $n$. Therefore the fixed-map logarithmic upper bounds are $(56/113)n\log n+O(n)$ for dipoles and bundle forests and $(395/452)n\log n+O(n)$ for all compatible full-rank registrations over either field, including sphere registrations. These estimates leave the original-size unrestricted sphere upper bound unchanged.
