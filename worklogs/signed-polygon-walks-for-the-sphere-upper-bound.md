# Recovering sphere face pairings along signed sums of triangles

Let $H_N$ be the number of unlabelled generalized triangulations of rational homology three-spheres with $N$ tetrahedra, and $S_N$ the count for $S^3$. At the original tetrahedron count,
\[
 \log S_N\le \log H_N\le\gamma N\log N+O(N\log\log N),\qquad
 \gamma=\frac{6\beta E}{E+D},\quad E=\frac{10}{33},\quad
 \beta=\frac{3+64\log2}{972},\quad D=7\beta-\frac13 .
\]
This gives $\gamma=0.285066822260027\ldots$, down from $0.285482711410564\ldots$. The number $10/33$ bounds a fraction of the **remaining external bundles** here. The displayed $\gamma$ is the coefficient for the tetrahedron count. The argument uses the signs of the group relations before abelianization to orient the cycles in the patch graph. It then needs only the full rational rank of those cycles, with the stated exceptional columns. [Original-size patch inverse](patch-potentials-and-external-bundles.md) · [Previous planar estimate](homological-degree-one-peeling-and-sub-two-sevenths-seed-bound.md) · [Signed forest argument](mod-two-forest-closure-for-degree-two-sphere-bundles.md)

## A counted recovery rule

Use the split patch graph $G$ of a complete meridian diagram of genus $g$. An edge of $G$ is a bundle of matched spots between two different patches. The local classes in each patch are already named. Once two partner classes are known, the recorded serials and orientations give all their pairings. Each patch has at most $B$ spots, so an instruction to follow a specified class from the current patch uses $O(\log(2+B))$ bits. The local transition points at both ends of every installed bundle are known.

In particular, to install an edge from an already marked source class, it suffices to give a walk on installed edges from its source to its destination and one local class index at the destination. For many such instructions mark their source classes and concatenate the individually delimited walks in the fixed order of the marks. The decoder executes any instruction whose walk is already installed. Accepted instructions only add true registrations. A successful ordering of all instructions guarantees that this deterministic procedure finishes, even though its ordering was never encoded. Separate a constant number of phases by marks if desired. Instructions of total length $O(g)$ cost $O(g\log(2+B))$ bits, including destinations, delimiters and marks. A rational circulation containing an edge $f$ with nonzero coefficient gives a walk between its endpoints avoiding $f$, using only other edges of its support. Otherwise $f$ would be a bridge of that support and summing the circulation on one side of the cut would give a nonzero net flux.

## Projecting the degree-two rows

Orient the edges of $G$. Keep one good oriented triangle per occupied triple of patches. Its signed boundary in the edge coordinates of $G$ is its projected meridian column. The omitted $b$ bad circuits leave row corank at most $b$. Repeatedly remove a row of degree one with its sole triangle. Its edge can be installed in reverse when the other sides of that triangle are known. Set aside and seed the resulting $e_0$ zero rows. Write $e$ for the remaining number of edges, $M$ for the residual matrix, and $b'=b-e_0$. The row corank of $M$ is at most $b'$. Write $d_i$ for the number of triangles at edge $i$. There are $h$ high rows, those with $d_i\ge3$. The others have $d_i=2$. There are at most $g$ triangle columns, one per selected blue circuit. Empty cores require only the zero-row seeds.

Join two triangle columns by a dual edge for every degree-two row they share. Each component of this dual graph has a spanning tree. Propagate triangle coefficients $+1,-1$ along that tree to cancel each tree row. The component is balanced if the resulting signed sum also cancels every remaining low row in the component. Otherwise retain one chord of the tree on which the coefficient is nonzero, necessarily $\pm2$. The tree rows and the retained chord, when present, form a basis of the low rows on that component. Indeed annihilating the tree imposes a one-dimensional space of sign multiples, and the retained chord kills it. Seed the other low edges outside those bases. Their total number is at most $b'$.

For each balanced component $P$ form the signed sum of its original oriented triangles, denoted by $v_P$. These circulations have support only on high edges. Moreover
\[
       \dim\langle v_P\rangle
       = \operatorname{rank}M-\operatorname{rank}M_{\rm low}
       \ \ge\ h-b'.
\]
Indeed the kernel of the map onto the low coordinates of the column span has the displayed dimension. At the level of column coefficients, the kernel of the low matrix is precisely the span of the component sign vectors for balanced components, with zero on the unbalanced components. This proves the assertion even if some component sums vanish or are dependent.

Choose a nonsingular minor of rank $k\ge h-b'$ in the matrix of the $v_P$ on the high rows. A nonzero determinant term pairs $k$ distinct high edges $i$ with distinct components $P_i$ containing them with nonzero coefficient. Let $Q_i$ be the support of $v_{P_i}$. For every high edge $a$, the number of these supports containing $a$ is at most $d_a$, since the components have disjoint triangle sets.

## How many high edges are recoverable?

Give every high edge $a$ an independent exponential clock of rate $w_a=d_a^{-2}$. Read edges in order of decreasing clock time, so the last in a given support is the one with the minimum clock there. A matched edge $i$ is last in $Q_i$ with probability $w_i/\sum_{a\in Q_i}w_a$. When this happens, it can be installed by a walk on earlier high edges from the circulation $v_{P_i}$. Seed every high edge except these successes. Because each $P_i$ is used at most once, even a very large component is charged once. All these walks together have length at most three times the number of triangles in the balanced components.

Set $A=\sum_{d_a\ge3}1/d_a$ and $A'=\sum_{i\ {\rm matched}}1/d_i$. Then $\sum_i\sum_{a\in Q_i}w_a\le\sum_a d_aw_a=A$ and $A'\ge A-b'/3$. Cauchy–Schwarz gives, for $A>0$,
\[
 \mathbb E(\text{successes})\ \ge\ \frac{(A')^2}{A}
       \ \ge\ A-2(A-A')\ \ge\ A-2b'/3 .
\]
When $A=0$ there are no high rows. Some order attains at least this expectation. Once all high edges have been installed, use each unbalanced component's tree sign sum to recover its retained chord along known edges. Its other surviving low coefficients occur only on seeded chords. The total length of these extra walks is at most three times the triangle count of the unbalanced components. All the walks in both phases therefore fit in $3g$ steps. Ordinary triangle propagation recovers the low forest by leaf deletion and subsequently the degree-one rows in reverse. If $s$ is the minimum number of freely paired seeds under this decoding budget, we have proved
\[
                s\le\sum_{d\ge3}(1-1/d)e_d+O(b), \tag{1}
\]
where $e_d$ denotes the number of residual bundles of triangle-degree $d$. No choice of a forest, independent minor, or clock order is sent.

## A complementary estimate for the same degrees

The greedy vertex-order decoder from the earlier planar argument uses no walk instructions, so its bounds apply to the same minimum $s$. Let $K$ be the number of components of the residual local quotient links. Splitting each residual patch vertex by these components preserves all triangle boundaries. The resulting graph has $K$ vertices. On its $c$ connected components the rank of the boundaries is at most $e-K+c$, so $K-c\le b'$. Every component has at least four vertices, since one edge lies in two distinct triangles with different third original vertices. Thus $K\le 4b'/3$. [Link splitting and rank](mod-two-forest-closure-for-degree-two-sphere-bundles.md)

Write $p(r)=1/((r+1)(r+2))$. Greedy maximum-adjacency growth of a local link component from a root assigns every other vertex $r\ge1$ earlier neighbours. Its expected contribution to a seed count is at most $p(r)$, with $1/2$ for the root. For each integer $t\ge1$ such an order satisfies
\[
 \sum_{\rm nonroots}G_t(d,r)\le0,\qquad
 G_t(d,r)=(d+t+1-2r)\mathbf1_{r\le t}-(t+1),
\]
with $d$ the vertex degree. To see this, among vertices with $r\le t$, subtract their incoming edges from their outgoing edges. The excess must terminate at vertices with $r>t$, each of which can receive at most $t+1$ edges from earlier such vertices by greedy maximality. [First-occurrence argument and greedy inequality, Proposition 2](homological-degree-one-peeling-and-sub-two-sevenths-seed-bound.md)

Use just six of these inequalities. Set $\mu_1=1/30$, $\mu_t=(p(t)-p(t+1))/2$ for $2\le t\le6$, $\mu_7=0$, and $\lambda_t=\mu_t-\mu_{t+1}$ for $1\le t\le6$. All weights are nonnegative. Put $c_2=0$, and $c_d=7/60-p(d)$ for $3\le d\le7$. The following rational inequality holds for $2\le d\le7$ and $r\ge1$:
\[
 p(r)\le\tfrac16-\tfrac12c_d+\sum_{t=1}^6\lambda_tG_t(d,r).
\]
It can be checked by direct substitution for $1\le r\le7$, since the right side is constant and $p$ decreases for $r\ge7$. For an unrestricted degree use $\min(d,7)$ and then use monotonicity of $G_t$ in $d$. Summing over nonroots, restoring $O(K)$ for roots and counting both ends of each bundle gives
\[
                   s\le e/3-\sum_{d\ge3}c_{\min(d,7)}e_d+O(b). \tag{2}
\]
For $3\le d\le7$ the inequality $c_d\ge(1-1/d)/10$ reduces to $(d-3)(d^2+12d-4)\ge0$ after clearing positive denominators. For $d>7$ it follows from $c_7=37/360>1/10$. Combining (1) with weight $1/11$ and (2) with weight $10/11$ cancels the degree-dependent terms as an upper estimate. This yields $s\le(10/33)e+O(b)$.

## Returning to the tetrahedron count

The planar-core inequality for the same residual core gives $s\le 6\beta g-De+O(b)$, since at most $2g$ raw spots remain and $K=O(b)$. Mix it with $s\le Ee+O(b)$ using weights $E/(E+D)$ and $D/(E+D)$ respectively. The terms in $e$ cancel, giving $s\le\gamma g+O(b)$. In the original-size reconstruction use degree cap comparable to $\log N$ and patch size limit $B$ comparable to $(\log N)^6$. Then $g=N+O(1+N/\log N)$ and $b=O(N/(\log N)^2)$. All walks and local records together use $O(N\log\log N)$ bits. Freely pairing the marked seed ends costs at most $\log(2^s s!)\le s\log N+O(N)$ nats. This proves the stated inequality. Its positive $N\log N$ coefficient still allows an unbounded exponential rate per tetrahedron. [Planar-core inequality (3)](homological-degree-one-peeling-and-sub-two-sevenths-seed-bound.md) · [Original-size inverse](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale) · [Exact-rational verifier](verify_signed_polygon_sphere_seed_bound.py)
