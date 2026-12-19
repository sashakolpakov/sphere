# Sixth-order registrations and the currents on their triples

Use the [twisted cube in the flag mother](four-active-sites-per-copy-in-the-flag-mother.md#a-twisted-cube-with-two-common-prefixes). On $n$ sites take a numerical solution
$$
                    t^3=y t^2 z,\qquad t^6=1.
$$
Products act rightmost first. The passing test assigns $g_i$ to $i\to ti$ and requires the only group-valued solution of
$$
           g_i g_{ti}g_{t^2i}=g_{zi}g_{tzi}                         \tag{1}
$$
to be the trivial one. Let $k$ be the number of $t$-cycles of length six. Then for fixed $y,z$ the number of passing $t$ is at most
$$
                              C^n(2k)!
$$
at each $k$, with an absolute $C$. The coefficients need no prefix hypothesis. In particular, arbitrarily many transposition and triple orbits, with only $O(n/\log n)$ six-cycles, permit only exponential growth.

## A graph determined up to one matching

Put $A=t^3$, $S=t^2$, $V=\operatorname{supp} A$, $U=\operatorname{supp} S$. These permutations commute, $A^2=S^3=1$, $A=ySz$, and $t=A S^{-1}$. Form a graph with one vertex per triple of $S$. For each $A$-pair $(i,j)$ with **both** $zi,zj\in U$, add an edge with endpoints the triples of $zi,zj$. Allow loops and parallel edges. Let $B$ on $U$ exchange the two sites $zi,zj$ on each of those edges and fix all other sites of $U$.

Write $\beta$ for the cycle rank of this graph, including its isolated vertices. We show
$$
                                \beta\le 2k.                        \tag{2}
$$
Consider binary labels $a$ on the $A$ arrows and $b$ on the $S$ arrows. First put zero on their fixed sites, assign the same value to the two copies of each $A$-edge, and require the three $b$ values on each triple to sum to zero. Impose $a_i=b_{zi}$. This kills any $A$-edge missing the support on either side, and any $S$ site registered from outside $V$. The labels left are precisely the binary edge assignments of even sum at each graph vertex. They have dimension $\beta$.

To make these the arrow labels of commuting lifts of $A,S$ impose
$$
                         a_i+b_{Ai}=b_i+a_{Si}.                      \tag{3}
$$
This is automatic on $t$-orbits of size 1, 2 or 3, where at least one of the permutations is the identity and its labels vanish. On a hexad (a six-cycle of $t$), the equations repeat at $i,Ai$. Sum the equations at $i,Si,S^2i$: the $a$ terms cancel, and the two $b$ triple sums vanish. Thus each hexad costs at most two dimensions.

For a choice satisfying (3) let $\widehat A,\widehat S$ be the resulting lifts to permutations of the two copies of every site, and $\widehat t=\widehat A\widehat S^{-1}$. Then $\widehat A^2=\widehat S^3=1$ and the lifts commute, so $\widehat t^3=\widehat A$, $\widehat t^2=\widehat S$. The equality $a_i=b_{zi}$ and the numerical equation give $\widehat t^3=y\widehat t^2z$ with bare $y,z$. This is (1), and any nonzero current left after (3) makes $\widehat t$ nontrivially labelled. This proves (2).

## Recovering the registration

Record the two support sets and the subset of $V$ used by the graph edges. Any other $A$-pair has an endpoint $i$ with $zi\notin U$, where $Ai=yzi$ is known. Hence $A$ is known except on the indicated pairs. **The product $SB$ on $U$ is known everywhere.** At an edge site $j$, $SBj=y^{-1}z^{-1}j$. At a fixed point of $B$ it is $Sj=y^{-1}Az^{-1}j$, with the needed $A$ arrow already known.

Keep a spanning forest of the graph and record the $\beta$ omitted transpositions of $B$. If their product is $b$, put $B'=Bb$. The product $SB'=(SB)b$ is known. Each transposition in $B'$ joins two distinct current cycles of $S$ when applied in any order, because the retained edges form a forest on the original cycles. Thus
$$
                         |SB'|=|S|+|B'|.
$$
There are at most $4^{|U|}$ possibilities for $S$ as a prefix of this known permutation. Then $A=ySz$ and $t=AS^{-1}$. Recording the omitted transpositions costs a bitmap for their endpoints and $(2\beta-1)!!\le 2^\beta\beta!$ ways to pair them. Together with (2) and the support bitmaps this proves the count.

In particular, for $k=0$ the signed graph must itself be a forest. In the disjoint-support construction with arbitrarily chosen pairs of an involution and triples of a cubic rotation, the individual arrows are then recoverable up to the exponential prefix count.

## What the full binary test adds on pure six-cycles

Suppose $n=6k$ with all $t$-orbits of length six. The graph now has $2k$ vertices and $3k$ edges. Write $c$ for its number of components. Introduce an unknown $h_P$ for the holonomy of $t^6$ on each $t$-packet $P$. The full binary conditions before commutation are $a_i=b_{zi}$ and
$$
 a_i+a_{Ai}=h_{[i]_t},\qquad b_i+b_{Si}+b_{S^2i}=h_{[i]_t}.         \tag{4}
$$
For each graph component $H$ and each packet $P$, define $M_{H,P}$ in $\mathbf F_2$ as the number of triples of $P$ in $H$ plus the number of $A$-pairs in $P$ whose registered edge lies in $H$. The local system (4) is solvable for given $h$ exactly when $Mh=0$. Indeed first choose one of the two incidence values on each edge; the other differs by its prescribed $h_P$. The equations at the vertices then form the ordinary graph incidence matrix. On summing in each component the edge contributions are exactly the stated edge terms, yielding the compatibility matrix.

The solution dimension of (4) before (3) is $k-\operatorname{rank} M+(k+c)$. Equation (3) still costs at most two dimensions per packet. Its equations at $i,Ai$ agree by the first identity in (4), since $i,Si$ are in the same packet. In the triple sum of (3), the $b$ sums on the two triples now both equal the same $h_P$.

These conditions give the entire binary test. Indeed they say that the two lifts commute and $\widehat A^2=\widehat S^3$. For commuting group elements with this equality, $(\widehat A\widehat S^{-1})^2=\widehat S$ and $(\widehat A\widehat S^{-1})^3=\widehat A$, even with nonzero $h$. Thus a pass requires $\operatorname{rank} M=c$. When $c=k$, the matrix must be nonsingular and the $2k$ commutator rows must have full rank on the $2k$-dimensional space of currents. These binary conditions allow the remaining nonabelian words to be tested on substantially fewer candidates.

[Verification of the recovered permutation and the native binary rank formulas](verify_sixth_order_currents.py)
