# Marked positive quartics in the four-return mother

Compose permutations rightmost first. Use $c$ for cycle count and
$\le$ for the prefix order in transposition length. On $k\ge1$
sites take $P,t$. Write
$$
     Y=Pt,\qquad U=P t P^3,\qquad C=U t.
$$
Require $t,U$ jointly transitive with $c(t)+c(U)+c(C)=k+2$.
Mark a subset $J$ of the sites. For each $j\in J$ join $j$ to $Yj$
on its $C$ cycle, understood as going from just after $j$ to just
before $Yj$. Require that these joins are internal to cycles and
noncrossing. In particular the two possible endpoints at the same site
occur in the order incoming then outgoing.

Put $\epsilon_i=0$ on $J$ and 1 elsewhere. Use the group test
$$
         r_i^{\epsilon_i}\ r_{P^2 Y i}\ r_{P Y i}\ r_{Y i}=1
                             \quad(i=1,\ldots,k).                 \tag{A}
$$
Require the presented group to be trivial. For a fixed $k$ and $|J|$
the number of passing triples $(P,t,J)$ up to simultaneous renaming
is at most $C_0^k S_{24(2k+|J|)}$ for an absolute $C_0$. Thus the
cost is at most $72k$ and superexponential growth in this test
would suffice, even allowing all $|J|$, by summation. The conditions
in $P,Y$ alone use $t=P^{-1}Y$, $U=Y P^3$, $C=Y P^2Y$.

The argument uses [arbitrary paths in the quartic hub test](arbitrary-paths-in-the-quartic-hub-test.md)
and gives an exact reduction of its group on the constructed inputs.

## Put in dummy slots

Insert a dummy $o_j$ fixed by $P$ immediately after each marked $j$
in $t$. Use bars for the enlarged permutations, including
$\bar U=\bar P\bar t\bar P^3$. This inserts $o_j$ after $P^{-3}j$
in $U$. To count cycles of $\bar C=\bar U\bar t$, write each cycle of
$C$ with two kinds of slots, $i$ immediately before its $t$ step,
and a secondary slot $ti$ immediately before its $U$ step.
At each marked $j$ exchange the followers of the ordinary slot $j$
and the secondary slot $P^{-3}j$, just before $U P^{-3}j=Yj$.
Then put a secondary dummy after the first slot and an ordinary dummy
after the second. These are exactly the transitions for
$\bar t,\bar U$ read alternately. The exchanged pairs of slots
are distinct and their noncrossing order is precisely the order of
the marked joins. Each swap therefore splits a cycle, including
when its two slots were consecutive. In fact all remaining joins
have both ends on just one side of the cut, giving induction.
Thus $c(\bar C)=c(C)+|J|$, so the plane equality persists.

There is a common full upper $s$ of $\bar t,\bar C$, with $sj=o_j$
on $J$. Indeed $B=\bar t^{-1}\bar C=\bar t^{-1}\bar U\bar t$.
Start with $\bar t$ and multiply on the right by transpositions between
different current cycles, using slots in one current cycle of
$B$ and avoiding $J$. Update $B$ by left multiplication by the same
transposition. To guarantee the merges, choose a spanning tree joining
the $\bar t$ cycles inside the initial $B$ cycles, omitting $J$.
Such a tree exists, since after applying $\bar t$ to all slots
this is connectivity between $\bar t$ cycles via $\bar U$ cycles,
using only non-dummy slots, just the original connected incidence.
More explicitly, first choose a bipartite spanning tree of the
$\bar t,\bar U$ cycle vertices using ordinary slots only, then pull
its edges back by $\bar t^{-1}$ to the $\bar t,B$ graph.
At each initial $B$ cycle
join its incident tree slots successively by adjacent transpositions
in the order inherited from that $B$ cycle. On a subsequence
$i_1,\ldots,i_b$ this takes $(i_1\,i_2)(i_2\,i_3)\cdots
(i_{b-1}\,i_b)$, the cycle on that subsequence and hence a shortest
factor prefix. All transpositions together give a tree on
the $\bar t$ cycles, hence merge, and decrease remaining distance
to $\bar C$ one at a time. Every marked outgoing step is retained.
The end order $s$ is full, with
$|\bar C^{-1}s|=|B|-c(\bar t)+1=c(\bar C)-1$ by the plane equality.

## Omit the dummy partners

In the partial permutation test take the $m=k+|J|$ indices above
with order $s$. The ordinary $k$ indices are $I$. Use the original
$P$ on $I$ with all dummies isolated, and use $\bar t$ with the
arrows $j\to o_j$ removed on $J$. Its range is $I$. Closing each
remaining path now splits each touched $\bar t$ cycle into consecutive
subsequences. Hence the closure is a prefix of $\bar t$, and so of
$s$, even when several marks use the same original $t$ cycle.

To verify the last noncrossing condition, temporarily use partners
$b_i$ on **all** indices with the completed $\bar P,\bar t$.
In the notation $p,q,G,F,Q$ of the partial test, the matching
$Q=qG pG pGq$ pairs
$$
                a_i\longleftrightarrow b_{\bar P^{-1}\bar C i}.
$$
Indeed the successive $b$ indices in the product starting at $a_i$
are $\bar t i,\bar P\bar t i,\bar P^2\bar t i,
\bar t\bar P^3\bar t i$. In $F$ order $b_{\bar P^{-1}i}$
immediately precedes $a_i$. Noncrossing follows from $\bar C\le s$,
since each cycle joins consecutive members of its support in $s$ order,
with the incoming endpoint just before the outgoing one.

Remove the $b_{o_j}$ partners to return to the partial test.
The $F$ order just skips them. For each $j\in J$, the two old
$Q$ pairs
$$
 (a_j,b_{\bar P^{-1}\bar C j}),\qquad
 (a_{\bar C^{-1}o_j},b_{o_j})
$$
become the pair $(a_j,a_{\bar C^{-1}o_j})$ and the fixed site
$b_{\bar P^{-1}\bar C j}$. All these changes have disjoint supports
since $\bar C j=\bar P\bar t o_j$ is ordinary.
To check the rule, $q$ now fixes $a_j$, and the next five steps
send it to $b_{P^{-3}j}$. The last $q$ sends that to
$a_{\bar t^{-1}P^{-3}j}=a_{\bar C^{-1}o_j}$. On
$b_{\bar P^{-1}\bar C j}=b_{\bar t o_j}$ the first $q$ reaches
$a_{o_j}$, fixed by $G,p$, giving the stated fixed site.
All other $a$ starts have all the former $b$ indices available
and their last $q$ step unchanged. In $F$ order each $b_{o_j}$
was immediately after $a_j$ by $s j=o_j$. Delete the first pairs
in the display and slide each second pair endpoint from $b_{o_j}$
back onto $a_j$. This preserves noncrossing simultaneously.

There are now $m+k=2k+|J|$ names in the hub test. The isolated
dummy rows give $d_{o_j}=1$ and every ordinary $i$ has the cycle row
$$
       d_{\bar t^{-1}i}\,d_{P^3 i}\,d_{P^2 i}\,d_{P i}=1 .
$$
At $i=tj$ this is exactly (A) with $r_i=d_i$ on ordinary sites.
Conversely adjoining the unit dummy values is unique. From the partial
input recover $I$ and the missing domain $J$ of the second injection.
Restore its missing steps by $j\to sj$ on $J$ and erase the dummies
to read $P,t,J$. This proves the claimed cost and recovery without
recording any choices of the spanning tree.

## Exactly the integral obstruction at fourth roots

Take $P^4=1$. At unimodularity every cycle of $P$ has length
exactly four. The untouched $t$ cycles (those avoiding $J$) are equal
in number to the $P$ cycles. With one row per untouched $t$ cycle and
one column per $P$ cycle, let $N$ be the matrix of their intersection
sizes. This matrix must be unimodular. Conversely these conditions
suffice for unimodularity, with the absolute determinant equal to
$\det(N)^2$ when the two counts agree and all lengths are four.

Indeed let $E$ contain the indicator columns of the $P$ cycles.
Use a diagonal matrix $D$ with entries $\epsilon_i$ and left
permutation matrix $T e_i=e_{ti}$. Write $R$ for the positive diagonal
of four divided by the lengths of the $P$ cycles. After row permutation
by $t$ and overall sign, the additive equation matrix is
$$
               M=A-E R E^\top,\qquad A=I-TD.
$$
If $M$ is unimodular put $X=M^{-1} E$, $H=I+R E^\top X$.
Then $AX=E H$. Since
$A+A^\top=A^\top A+(I-D)$ and $E^\top E=4 R^{-1}$, multiplication
on the left and right by $X^\top,X$ gives
$$
 (2H+I)^\top R^{-1}(2H+I)+2X^\top(I-D)X=R^{-1}.
$$
Every diagonal entry of $2H+I$ is an odd integer. Since the weights
are positive, the matrix is diagonal with entries $\pm1$ and all
marked rows of $X$ vanish. The column sums of $AX$ therefore vanish.
Those of $EH$ force $H=0$, and $R E^\top X=-I$ now forces $R=I$.
All columns of $X$ lie in $\ker A$, precisely the span of the untouched
$t$ cycle indicators, so there are at least as many untouched cycles
as $P$ cycles. There cannot be more by invertibility of $M$.
Thus $X=F X_0$ with $F$ the untouched cycle indicators and
$N^\top X_0=-I$, as claimed.

Conversely, at equal counts $b$ and $R=I$ consider the block matrix
$$
                   \begin{pmatrix} A&E\\E^\top&I\end{pmatrix}.
$$
Its determinant is $\det M$. Integer row and column operations of
determinant $\pm1$ on $A$ reduce it to an identity plus a zero
$b$-block, with the unresolved rows and columns precisely $F^\top,F$.
Indeed a touched cycle gives an invertible triangular system in
the order along each segment between marks; on an untouched cycle
use a path of consecutive differences and the one remaining sum.
Expanding on the zero block gives the claimed square determinant.

Continue assuming equal counts and all lengths four. There is also
a sufficient test over all groups. Start with every
untouched $t$ cycle live. If a live $t$ cycle meets just one still live
$P$ cycle and there just once, remove both cycles, and continue.
If this empties both lists the group passes. Write
$H_i=r_{P^3i}r_{P^2i}r_{P i}r_i$. The $H_i$ on a $P$ cycle are conjugates,
and (A) gives $r_{ti}=r_i^{\epsilon_i} H_{ti}$. Hence the product
of $H_i$ on every untouched $t$ cycle is one, proving $H=1$ in
the deletion order. Then the $r$ are constant on untouched cycles and
trivial on the others. Reading the $H$ products in reverse deletion order
kills the remaining $r$.

## A quotient forest and arbitrary dihedral coefficients

Write $W=P^4$. Suppose $t$ preserves the partition into $W$ cycles,
and its induced permutation $t_0$ there is involutive. If $W$ is
given in the fixed coordinates of $t,U$, then only exponentially many
$P,J$ can pass even binary rank. This holds with no invariance
requirement on $J$.

Write $P_0$ for the induced action on these packets; it has fourth
power one. Mark as touched each $t_0$ cycle with a packet containing
any marked site. Make one vertex per length-four cycle of $P_0$ and
one auxiliary vertex. For every untouched $t_0$ cycle make an edge
with one end at the vertex corresponding to each of its packets.
Use the auxiliary vertex for any packet in a shorter $P_0$ cycle
and also for a missing second end at a singleton.

This is a forest at binary full rank. Indeed an edge subset of
even degree at every vertex gives the assignment $r_i=1$ in
additive binary notation on all packets of those edges, zero
elsewhere. It is $t$-invariant and zero on $J$. Its sum over four
successive $P$ sites is zero, by even degree at length-four cycles
and automatic repetition on shorter ones. This solves (A) over the
binary field.

For recovery encode the joins of $J$ by noncrossing chords with
orientation on the $C$ cycles. The two possible positions at a site
are distinguished, so this takes only linearly many bits and supplies
$P$ on $t(J)$. As $P W=W P$, each such
value determines $P$ on the entire corresponding packet. Then
$$
                    Pt=U W^{-1}P
$$
gives $P$ on both packets of each touched $t_0$ cycle. In any
length-four $P_0$ cycle with just one packet still unknown, the known
three-step path determines $P$ at the last packet by $P^4=W$.
The decoder can use such paths without knowing the $P_0$ cycles
in advance. Whenever three successive $P$ images from a known site
can be read, the next must be $W$ of the starting site. Use the two
rules to exhaustion. A residual edge of the forest would give a leaf
other than the auxiliary vertex, hence another three-step deduction.
This proves recovery.

In particular suppose $t,U$ are both involutions. Then
$tWt=W^{-1}$ by $U^2=1$, and $U W U=W^{-1}$ by $U=P t P^3$.
Thus the packet hypothesis holds, and $W$ commutes with $C=Ut$.
The latter has at most two cycles by transitivity of the dihedral pair,
since its cyclic subgroup has index at most two in the generated group.
Giving $W$ on one site per cycle suffices. The connected pair $t,U$ has exponential inventory
by the plane equality, or just by the path and cycle components of
two matchings. Therefore this entire two-involution sector has
exponential inventory at binary full rank.

[Dummy insertions, noncrossing, group rows, determinants and packet recovery](verify_marked_quartic.py)
