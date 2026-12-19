# A fixed four-block quotient for both order-four generators

In the [order-four mother](two-rotations-on-a-cubic-graph-of-squares.md) let $F=C_4*C_4$ and fix the regular cyclic quotient sending both $a,b$ to $1\in\mathbb Z/4$. Write $H$ for its kernel. Already among actions induced from this **one fixed index-four subgroup**, sphere growth is superexponential if and only if it is superexponential without the block constraint. One of the two coarse $ab$ returns can even have identity transport on every sheet.

More precisely, take any transitive pair of permutations $p,r$ on $d$ sheets. There is an induced transitive $F$ action on $4d$ sites whose filled point stabilizer is the point stabilizer of the free pair filled at the first returns of
\[
                           p,\qquad r,\qquad [p,r].
\]
Here the words are written in the abstract generators as well as for their permutation images. Every $a,b$ cycle in the induced action has length four. At most four simultaneous conjugacy classes of the input pair yield one simultaneous conjugacy class of the output pair. The [full-product pure-pair construction](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) then proves the forward growth implication. In the reverse direction, [the order-four sphere transfer](two-rotations-on-a-cubic-graph-of-squares.md) costs at most 48 readings per sphere and uses exactly $4d$ tetrahedra here.

## Four edge voltages and the six coarse words

Both cyclic factors act freely and transitively on the four quotient sites. The Bass–Serre coset graph of $H$ has one black vertex for the first factor, one white vertex for the second, and four parallel edges $e_0,e_1,e_2,e_3$ oriented toward white. Giving all four edges transports between $d$ black and $d$ white sheets defines precisely a graph covering and an action of $H$ on a fibre. Set the transport of $e_0$ to one by naming the white sheets through that edge. Products in this section are **path words**, read in the displayed order by a right action.

The cyclic order at each coarse vertex advances the edge index by one. The $ab^{-1}$ returns are the four digons $e_i e_{i+1}^{-1}$, up to reversal or cyclic starting point. The $ab$ returns go forward twice in edge index and give
\[
        e_0 e_1^{-1} e_2 e_3^{-1},\qquad
        e_1 e_2^{-1} e_3 e_0^{-1}.
\]
First returns upstairs are exactly the first returns of these six words on the $d$ sheets. Take all access paths in $H$. This includes the returns based at the other three coarse sites since the coarse list already includes every orbit of both words.

Use three freely chosen voltages $p,r,w$ and put
\[
                       (e_0,e_1,e_2,e_3)=(1,p,pwr,r).
\]
This is a change of free basis in $H$. Up to conjugacy or inversion, the six words become
\[
                   p,\quad r,\quad pw,\quad wr,\quad w,\quad
                              p r^{-1} w^{-1} p^{-1} r.                 \tag{1}
\]
For example the second digon is $p r^{-1}w^{-1}p^{-1}$ and the first quadrilateral is $w$. Formula (1) also applies to nonidentity $w$.

Set the permutation of $w$ to the identity. Its one-step returns at every sheet now kill the full normal closure of $w$ in the ambient free group, inside the fine stabilizer. Indeed every conjugate by an ambient word is an access path to some sheet followed by its one-step return and the reverse access. The remaining fine stabilizer is the preimage stabilizer in $H/\langle\!\langle w\rangle\!\rangle=F(p,r)$, with the other five families reduced to $p,r$ and their repetitions, and $[p,r^{-1}]$. The latter is conjugate to the inverse of $[p,r]$. This proves equality of the full based groups.

Because $H$ is fixed and normal of index four, restricting an $F$-conjugacy class of these stabilizers to $H$ gives at most four $H$-conjugacy classes. In each, the marked quotient onto $F(p,r)$ recovers its simultaneous permutation class. For transitivity note that $p,r$ occur on two of the edges directly. The order of each factor on any fine site must be four, since it is already four on each coarse site.

## Switching one pair of sheets

Equation (1) permits a local comparison even for a nontrivial fourth voltage. Take $w$ to be a transposition on sheets $u,v$. Fill the $w$ returns and kill all $p,r$ returns first. The new $w$ arrows consist of a single invertible connection $t:u\to v$. This description is in the groupoid on the $d$ sheet vertices, with an inverse arrow on the return edge and with the fixed-site arrows killed.

If $u,v$ lie in different $p$ cycles then the joined $pw$ return adds no relation, since it traverses both already trivial full $p$ cycles connected by $t,t^{-1}$. In the same $p$ cycle the two $pw$ returns impose exactly $t=P_{uv}$, where $P_{uv}$ is the oriented $p$ arc from $u$ to $v$. For example the return going around that arc and back by $t^{-1}$ gives the equation directly, and the complementary arc is already its inverse. The identical statement for $wr$ uses the oriented $r$ arc $R_{uv}$, since $wr$ is conjugate to $rw$. Thus when both pairs of endpoints are on common cycles these five families eliminate $t$ and add the single comparison $P_{uv}=R_{uv}$. The remaining family in (1) can be treated by the same cutting operation.

Put $Q=p^{-1}r p r^{-1}$, a cyclic resection of the old commutator family. The last word in (1) is cyclically $w^{-1}Q$. Take $w$ to be a product of disjoint transpositions. Suppose the following three tests hold.

* On $Q$, every pair has both endpoints in the same cycle and all its pairs are noncrossing in that cyclic order.
* On $p$, the pairs with both ends in one cycle are noncrossing there. The other pairs form a forest on the $p$ cycles, including isolated vertices.
* The same test holds on $r$.

Then the new group is the old pure-pair filled group with the following additional relations in its based path groupoid. For every pair $u,v$ in the same $p$ cycle impose $P_{uv}=Q_{uv}$. For every pair in the same $r$ cycle impose $R_{uv}=Q_{uv}$. Each arc is taken in the positive direction of its named cycle. Comparisons in a point stabilizer use a common access from the base point to $u$ and the reverse access after closing the arc difference.

For $Q$ the graph of a cyclic orbit together with its matching chords is a cyclic polygon with noncrossing diagonals, allowing a chord parallel to a side. The $w^{-1}Q$ walks are exactly the boundaries of all the pieces obtained by successively cutting along the chords. Equivalently, an innermost pair gives a boundary reading the old arc followed by the inverse chord arrow. This identifies that arrow with the arc. Substituting in the other boundary removes the chord and restores the old cycle there. Repeating recovers the whole original $Q$ return and all its asserted arc identifications. Thus the $w$ arrows are all eliminated.

To do the $p$ comparison, temporarily keep the $w$ arrows as symbols. After filling the $p$ cycles and their internal chords as separate polygons, a pair joining different cycles adds just one invertible connection. Their joining graph is a forest. More explicitly, the graph of all $p$ and $w$ steps is a rotation diagram with one vertex disk per $p$ cycle, one band per transposition of $w$, and with the fixed $w$ loops already filled. Attach the internal bands first. Each splits one boundary by noncrossing. Each band of the forest then joins different components. The complementary $pw$ walks are exactly its boundary circuits. Filling them leaves all path differences within each component trivial: contracting the joining tree leaves noncrossing loops, whose successive innermost boundary relations kill their generators. Consequently the only required identifications beyond the $p$ returns and invertibility of $w$ are the internal chord comparisons. These comparisons suffice because contracting the paths through each $p$ orbit leaves just the joining forest on its external chords. The $r$ argument is identical. Substituting the $Q$ arcs now proves the comparison formula for the full group, also when several chords share an orbit.

Thus a nontrivial pure group can be repaired on the same fibre if these particular comparisons normally generate it. The order-four action retains the original $p,r,w$ with at most the four subgroup readings. The certificate does not establish a superexponential stock with the required comparisons.

[Check of the literal lifted path words, a switched transposition and a noncrossing matching with a joining forest](verify_four_block_order_four_returns.py).
