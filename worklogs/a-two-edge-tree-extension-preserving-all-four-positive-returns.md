# A two-edge tree extension preserving all four positive Schreier returns

Write \(W(Q;x)\) for the set of words obtained by reading the letters \(x_i\) around each cycle of \(Q\). Products of permutations act on the rightmost argument first. Let \(S,R\) be vertex rotations of a bipartite tree, so the sites are its \(h\) edges and \(T=RS\) is one cycle. For any \(P\) on these sites, use all four return families of the [four-positive mother action](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md) on one alphabet,
\[
        W(P;x),\quad W(TP;x),\quad W(SP;x),\quad W(RP;x).
\]
The following operation keeps the entire presented group and gives trivial presentations with both opposite-pair defects linear in the number of sites.

## The extension

Choose distinct sites \(t,u\) in one cycle of \(F=SP\). Add new sites \(e,f\). In the black rotation \(S\), insert \(e\) after \(v=Pu\) and fix \(f\). Extend the white rotation \(R\) by \((e\,f)\). This attaches a two-edge branch in a specified corner of the tree, so \(T'=R'S'\) is a full clock. Extend \(P\) by inserting \(f,e\) in that order after \(t\).

**Proposition.** The four new return systems present the original group. Their cycle counts, in the displayed order, increase by \(0,0,1,1\).

Indeed \(R'P'\) has a singleton at \(f\), so write \(x_f=1\). Put \(z=x_e\) and \(y_t=x_t z\), keeping \(y_i=x_i\) on other old sites. The modified cycles in \(P'\) insert \(f,e\) after \(t\). Those in \(R'P'\) insert \(e\) after \(t\) and add the singleton. In \(T'P'\), insert \(e\) after \(t\) and \(f\) after \(u\). Thus all three families on surviving letters read the old rows with letters \(y\).

In \(S'P'\) the old arrows at \(t,u\) change to
\[
             t\longmapsto f\longmapsto F u,\qquad
             u\longmapsto e\longmapsto F t .
\]
Write their common old cycle word as \(y_t L\,y_u M\). Its two new rows are
\[
                  y_t z^{-1}M,\qquad y_u z L .
\]
The first eliminates \(z=M y_t\). The second then reads a cyclic shift of the original word. This is a Tietze equivalence even when either intervening segment is empty.

The same-orbit condition is essential to this proof. If the two old \(SP\)-orbits are different, the modified presentation maps onto \(\mathbb Z\) by \(z\mapsto 1\) in additive notation and \(y_i\mapsto0\). The merged row sees \(z\) and \(z^{-1}\) once each.

**Marked inverse.** Given the ordered new sites, the move determines its old input including \(t,u\). Read \(t=(P')^{-1}f\) and \(v=(S')^{-1}e\), delete \(f,e\) from all three cycle notations, and take \(u=P^{-1}v\). With corner \(v\) fixed in a given input, every one of the \(|\mathrm{orb}_{SP}(u)|-1\) choices of \(t\) therefore gives a different marked output on the very same extended comparison tree. Counting a run of moves on unmarked outputs also requires bounding the number of admissible inverse histories.

## Both opposite defects can grow linearly

Reversing black rotations gives another complementary chart
\[
               P^\vee=SP,\qquad S^\vee=S^{-1},\qquad R^\vee=R.
\]
It has the same incidence tree. The four row permutations in the new chart are \(SP,RP,P,TP\) in that order. This chart change is an involution. Write
\[
  2g_0=h+1-c(P)-c(TP),\qquad 2g_1=h+1-c(SP)-c(RP),
\]
where \(c\) counts cycles. The ordinary branch extension increments \(g_0\) and preserves \(g_1\). Performing it in the reversed chart and returning increments \(g_1\) and preserves \(g_0\).

Start on three sites with \(T=P=(1\,2\,3)\), \(S=(1\,2)\), \(R=(1\,3)\). Then \(SP=(2\,3)\) and \(RP=(1\,2)\). Their singleton rows kill \(x_1,x_3\), and either adjacent pair kills \(x_2\). Here \((g_0,g_1)=(1,0)\). At every move the transposition length \(h-c(Q)\) increases by at least one for each of the four systems, in their original positions after undoing the chart change. Both \(SP\) and \(P\) consequently have a nonsingleton orbit whenever the corresponding move is needed. After \(j\) moves on each diagonal, in any order, the result has
\[
                h=4j+3,\qquad g_0=j+1,\qquad g_1=j
\]
and trivial filled group. In particular, the large complementary row-pair ranks required by the [crossing test](crossing-parity-between-two-noncrossing-schreier-comparisons.md) occur simultaneously with nonabelian normal generation. The construction establishes existence at these ranks. Growth of the number of unmarked inputs depends on inverse multiplicities across successive extensions.

The [direct verifier](verify_positive_tree_branch_extension.py) reconstructs the input and compares all four multisets of cyclically reduced words after the actual substitutions. It tests all 2,110 eligible directed extensions through old degree four at a fixed numerical clock and alternating chains through degree 123.
