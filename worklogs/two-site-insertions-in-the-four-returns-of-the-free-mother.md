# Two-site insertions in the four returns of the free mother

Use the conventions of [One common insertion](one-common-insertion-in-the-four-returns-of-the-free-mother.md).
A transitive pair $p,y$ acts on $m$ sites, with rightmost permutation first.
Write
$$
 A=py,\qquad B=p^{-1}y,\qquad
 \epsilon=c(p)+c(y)+c(A)+c(B)-m-3.
$$
The first-return quotient $G$ uses all four systems. A pass here means
$G=1$. The insertion below preserves the whole group and $\epsilon$.
No parity or marked-site hypothesis is needed. It does not in general
preserve the special common insertion at a previously marked site.

For a fixed starting pair, allow $r$ operations, choosing either mixed
system afresh each time and any two eligible corners. The number of
outcomes, up to renaming the new sites, is at most
$$
                2^{6r}\binom{2m+6r}{2r}^{\!2}.                 \tag{1}
$$
In particular the logarithmic cost is $O(r\log(2+m/r))$ for $r>0$,
even when both mixed orders have very long cycles. The history itself
need not be recoverable.

## The two orders on corners

Let $P_i,Y_j$ be the positions immediately after $i$ in $p$ and after
$j$ in $y$. Use the same physical names in both mixed orders. Their
successors are
$$
\begin{array}{c|cc}
   &P_i&Y_j\\ \hline
 A&Y_{pi}&P_{yj}\\
 B&Y_i&P_{p^{-1}yj}.
\end{array}
$$
Reading only the $Y$ positions gives exactly $A,B$ on their subscripts.

Choose $P_i,Y_j$ on a **common cycle** of the acting order. Insert
fresh sites $e,f$ after $j$ in $y$, in the order $e,f$. After $i$ in
$p$ insert $f,e$ for an $A$ operation or $e,f$ for a $B$ operation.
Transitivity is preserved.

In the acting order, replace the two positions by the barred pairs
below, cut both bars and close the two arcs separately. Add the fresh
two-corner cycle in the fourth column. In the other order expand both
positions in place as indicated.
$$
\begin{array}{c|cc|c|cc}
  &P_i&Y_j&\text{fresh cycle}&P_i\text{ in other}&Y_j\text{ in other}\\ \hline
 A &P_i|P_e&Y_j|Y_f&(P_f,Y_e)&P_e,Y_e,P_i&Y_j,P_f,Y_f\\
 B &P_f|P_i&Y_j|Y_f&(P_e,Y_e)&P_i,Y_e,P_f&Y_j,P_e,Y_f
\end{array}                                                       \tag{2}
$$
Indeed substitution in the successor table exchanges the successors at
the two bars and gives exactly these other successors. This includes
adjacent positions and $i=j$. Hence the acting mixed cycle count grows
by two and the other count is unchanged. Both pure counts are unchanged.

## Nonabelian verification

After the pure returns the graph has the cycles of $p$ and $y$ as
vertices and oriented edges $i$ from the former to the latter.
An old spanning tree still works after insertion. A mixed cycle is
read in its $Y$ order with factor $x_j x_{yj}^{-1}$ at $Y_j$, writing
$x_i=1$ on tree edges. In the acting system the new two-corner cycle
reads $x_e x_f^{-1}$, so set $x_e=x_f=w$. In the opposite system
$Y_e$ now contributes the identity and the old $Y_j$ factor becomes
$$
        x_j w^{-1}\cdot w x_{yj}^{-1}.
$$
Its two factors are consecutive in the cyclic word. This recovers all
the opposite relators.

In the acting system the same two factors occur on opposite sides of
the cut at $Y_j$. The two closed arcs therefore give two relators,
one with $w$ once and one with $w^{-1}$ once. Rotate each to put
this occurrence first. Eliminating $w$ leaves the concatenation of
the remaining arcs, precisely the old mixed word up to cyclic shift.
All other acting relators are unchanged. These are reversible
presentation moves over arbitrary groups.

## No chronological record is required

Build one ordered forest for each mixed order. Start with the old
corners as roots, grouped by their initial cycles, with fixed starting
positions. A split position becomes a binary node, whose children have
the displayed left and right order at its bar. An expansion becomes a
ternary node. Each fresh two-corner cycle starts a separate pair of
roots, in the displayed order. In particular a middle child of an
expansion can be a corner of the other generator.

Within one root cycle, read each tree recursively, placing a binary
node's bar between its two child lists. The partners of these bars are
noncrossing in the resulting order. At the first cut its two arcs
become separate cycles. Every subsequent expansion is within a single
position, and later cuts take both ends in one current cycle. Induction
on the two arcs proves the assertion. In a linearization of that root
cycle, one opening or closing bit at each bar therefore suffices.
Process root cycles in a queue, initially the old ones. For every
matched pair in a processed cycle, append its fresh two-root cycle to
the queue in opening-bar order. This specifies the attachments without
naming any new site or recording any permutation of the fresh cycles.

At replay every current physical position has one pointer in each
forest. Whenever both ends of a matched binary pair are exposed, the
corresponding two positions are known. Their opposite pointers are at
ternary nodes. Insert two new sites and update both sets of pointers by
(2), including the roots attached to that pair. In particular the fresh
middle positions in the opposite order are assigned by the *same*
operation that exposes the two new roots.

To justify arbitrary tie breaking, regard each position as consumed
once, with new positions born at the operation even when the subscript
is retained. The first remaining event of a true history is always
exposed. An exposed pair later in that history has both input positions
already present. All intervening operations use disjoint positions and
none can use an output of this later event. The substitutions in the
two generator lists at distinct positions commute, including at adjacent
positions. Their updates of forest pointers also commute. Moving the
exposed event to the front therefore gives the same final lists after
renaming the new sites. This argument concerns decoding only. It does
not require testing common-cycle legality in a reordered history.

Each forest ends with $2m+4r$ leaves and has $2r$ internal nodes.
In preorder, record the internal positions and their binary or ternary
types. The known initial queue and subsequent appended pairs determine
the parse. Across the two forests the number of binary nodes is $2r$,
so the partner bits cost $2r$ more bits. This proves (1).

## What a join must cost

If the two chosen corners are on different acting cycles, the same
substitution joins them and adds the fresh two-corner cycle. Thus
$\epsilon$ drops by two. After $x_e=x_f=w$, the joined word is a
product of one old word with a conjugate of the other by $w$ or
$w^{-1}$, with suitable cyclic starting points. Consequently the new
group surjects onto $G*\mathbb Z$, by imposing the two old words
separately. Legal double insertions alone can never repair this.

There is a stronger obstruction to repairing a join while leaving all
old cycles unsplit. For any passing pair and any nonempty subset $E$
of sites let $c_D(E)$ count the cycles of $D$ meeting $E$. Then
$$
          c_p(E)+c_y(E)+c_A(E)+c_B(E)\ \ge\ |E|+3.            \tag{3}
$$
For a proof take binary $z_i$ supported on $E$ with sum zero on each
cycle of $y,A,B$. Each of these three families sums to the same
nonzero functional on the available coordinates. Hence the solution
space has dimension at least $|E|-c_y(E)-c_A(E)-c_B(E)+2$.
The $y$ equations give $z_i=t_i+t_{yi}$ for some edge labels $t_i$.
The other two families say exactly that the mixed returns of $t$
vanish. By the pass the edge labels are vertex differences, as is
seen by making all tree edges zero by a change of vertex potentials.
Thus
$$
              z_i=h_{[i]_p}+h_{[yi]_p}.
$$
On the graph of $p$ cycles joined by the steps $i\to yi$ for $i$
outside $E$, the function $h$ is constant per component. Every component
meets a $p$ cycle touched by $E$. Otherwise it has no outgoing $y$
step to its complement, contrary to transitivity. The dimension is
therefore at most $c_p(E)-1$, giving (3).

Take $E$ to be the original sites of a pair with $\epsilon=0$. If the
pure orders restrict to the originals after skipping all new sites,
the final mixed cycles touching $E$ must number at least
$c(A_{\rm old})+c(B_{\rm old})$. A permanent join of old mixed cycles
without a permanent split somewhere in these projected lists is
impossible. This holds even if entirely new pure cycles are allowed.
For example, if $a$ old $A$ cycles are lost on projection, the $B$
projection must gain at least $a$ cycles.

A join *can* be paid for by moves of a different kind if a permanent
split in the other projection is allowed. Start with
$p=(0\ 2\ 1), y=(0\ 1\ 2)$, which passes since $A=1$ identifies the
three parallel edges. Join at $P_0,Y_0$ by the $A$ double insertion
with $e=3,f=4$. Insert just site 5 at $P_0,Y_4$, then just site 6 at
$P_1,Y_2$, each after the stated subscripts in the current pure orders.
Each single insertion splits both systems. Finally
$$
\begin{aligned}
 p&=(0\ 5\ 4\ 3\ 2\ 1\ 6),& y&=(0\ 3\ 4\ 5\ 1\ 2\ 6),\\
 A&=(0\ 2)(1)(3)(4)(5\ 6),& B&=(0\ 4)(1\ 3\ 5\ 2)(6).
\end{aligned}
$$
The old $A$ singletons 0 and 2 are still joined. The original full
$B$ cycle now projects to two cycles. To check the group, put
$z_i=x_i x_{yi}^{-1}$. The products on $y,A,B$ are one. Successively
these force $z_i=1$ at $i=1,3,4,0,2,5,6$. All edges agree since $y$
is full, and one tree edge fixes the common value. This example is
only a balance check. After renaming old site 0 as 5 it can also be
built by a legal $B$ insertion $(e,f)=(6,0)$ at $P_1,Y_2$ followed by
a legal $A$ insertion $(e,f)=(3,4)$ at $P_5,Y_0$.

[Direct checks of successors, free words, paired bars and the balance example](verify_f2_two_site.py)
