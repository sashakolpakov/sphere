# Untwisting six-slot returns in the Klein mother

The [consecutive powers comparison](all-consecutive-powers-in-the-klein-mother.md)
at $s=2$ carries the full counting problem even if the unknown
permutation has cycle lengths only **one, three and six**. The
coefficient involution may have fixed points. The six-site paths
below are needed in this construction, so the result does not
reduce the question to $X^3=1$.

Permutations act rightmost first. Labels multiply in traversal
order. Write $c$ for cycle count, including fixed points.

## The precise count

Fix an involution $D$ and a permutation $P$ on $n$ sites, both
prefixes in transposition length of a full cycle. Let $K_n$ be
the maximum over these fixed data of the number of $X$ of the
indicated cycle lengths satisfying
$$
               D X D=X^{-1},\qquad X^2 P=D P D X,                \tag{1}
$$
for which the only labels on $X$ preserving (1) with $D,P$ bare
are trivial over every target group. For an absolute $C_0$,
$$
 K_n\le 48 n S_{8n}\quad(n>6),\qquad
 S_N\le C_0^N\max_{144N\le n\le152N} K_n.                       \tag{2}
$$
The first inequality is the four-block test at $s=2$. Although
the consecutive powers note states it with fixed-point-free $D$,
the same test works for any involution. Its two uses of $D$ are
transports **between** different blocks, so the block matching
remains free. The return count uses just the prefix equality for
$D$, and the label calculation uses $D^2=1$. The fixed full cycle
still bounds the centralizer by $n$.

Here is a direct substitution valid also with labels. Put
$$
 V=D X^2,\qquad F=P^{-1} V P .
$$
Then $V$ is an involution and $V P=P D X$, so $X=D F$. The
identity $V=D X^2$ becomes $V=F D F$, giving
$$
      D=F V F,\qquad P D P^{-1}=V P V P^{-1}V,\qquad X=F V .
$$
Conversely $V^2=1$ and $D=F V F$ suffice since $X=D F$ is
inverted by $D$ and the substitutions reverse. Write $v_i$ for
the labels of $V$. The full test is therefore
$$
          v_{Vi}=v_i^{-1},\qquad v_i v_{P V i}=v_{P i}.           \tag{3}
$$
At a fixed point of $V$ the second relation forces $v_i=1$.
Equivalently for $b_i=v_{P i}$ the labels are inverse on $F$
pairs, one on $F$ fixed points, and
$$
                     b_i b_{Vi}^{-1}= b_{P^{-1} i}.             \tag{4}
$$
A single equation at either end of each $V$ pair suffices.

## The four-colour input

Use a connected bipartite Schreier graph of four matchings
$a,b,c,d$ from $m$ black sites to $m$ white sites. Subscripts
$ab$ and so forth denote **the colours traversed**. Thus $c_{ab}$
is the number of alternating $a,b$ circuits, and $o_{abc}$ the
number of components on the three indicated colours. Require
every three-colour component on $2h$ sites to have the sum of its
three circuit counts equal to $h+2$. Each $ac$ circuit has two
black sites. Require the four-colour group test. In every group,
an assignment of labels to the directed edges, taken inversely
backwards, whose products on all two-colour circuits are one,
is a gradient. That is, the labels have the form $p_i^{-1}p'_j$
on edges from black $i$ to white $j$.

For (2) use the [four-colour flag action](pure-triple-origamis-encode-sphere-triangulations.md#a-four-colour-construction-with-no-fixed-sheets)
with $(a,b,c,d)$ changing ranks $(0,1,3,2)$. This gives $m=12N$,
the two-black-site property by commuting ranks 0 and 3, and
$c_{bd}=m/3$ by the rank 1 and 2 action. The
[flag equations](universality-of-the-pure-twisted-square-in-the-flag-mother.md#the-two-trees-on-a-coloured-flag-action)
give the three-colour equalities. The labelled test is exactly
triviality after filling two-colour returns. The four-colour
action recovers the input.

Use two connected bipartite incidence graphs.

* The $ac$ circuits are edges between their $abc$ and $acd$
  components. Choose a spanning tree $T_{ac}$.
* The $bd$ circuits are edges between their $abd$ and $bcd$
  components. Choose a spanning tree $T_{bd}$ of size
  $t=o_{abd}+o_{bcd}-1$.

Connectivity follows by walking in the original graph. We will
use a basic consequence of the three-colour equality. In one
such component it is enough to know all but one circuit product
is one to conclude that all are one and the labels form a
gradient. To see this, normalize the labels to one on a spanning
tree of the component by vertex changes. The graph of circuits
joined by the remaining edges is connected. Otherwise a proper
union of circuits has boundary supported on the tree over
$\mathbb F_2$, necessarily empty. All circuits meeting a site
would then share membership, impossible by connectivity. The
remaining graph has $h+2$ vertices and $h+1$ edges, hence is a
tree. Removing leaves towards the exceptional circuit kills every
remaining label. In particular missing products on $T_{ac}$ can
be restored, one leaf at a time using $abc$ or $acd$, when all
other products are known. Likewise for $T_{bd}$.

## Signed slots and cuts

Use triples of slots at every site. The permutation $C$ on the
$6m$ slots has cycles
$$
             (x_i\, y_i\, z_i),\qquad (y'_j\, x'_j\, z'_j).
$$
Use both signs of each slot. Begin with $F$ exchanging signs,
$V$ pairing $+u$ with $-Cu$, and a permutation $\sigma$ pairing
$x_i$ with $x'_{a i}$ and $y_i$ with $y'_{c i}$, with remaining
arrows $z_i\to z'_{b i}$ and $z'_{d i}\to z_i$. Put
$$
 q=\sigma C^{-1},\qquad
 P^{-1}(+u)=+q u,\qquad P^{-1}(-C u)=-q u.
$$
Then $F=P^{-1} V P$. Use slot names also for $b$ on positive
slots in (4), taking inverses on negative mates. The equation at
$+u$ is $u\,(Cu)=q u$. Before modifications the equations are
$$
\begin{array}{ll}
 x'_{a i}= y_i z_i, & x_i=z'_{a i}y'_{a i},\\
 y'_{c i}= z_i x_i, & y_i=x'_{c i}z'_{c i},\\
 z'_{b i}= x_i y_i, & z_i=y'_{d i}x'_{d i}.
\end{array}                                                       \tag{5}
$$

A cut with target $q u$ replaces the $V$ pair at $+u,-Cu$ by
two fixed sites. Thus $F$ fixes both signs of the target.
The effect in (5) is to **drop** the corresponding equation and
set its target variable to one. Negating an uncut equation right
multiplies $P$ by the transposition of the signs of its target.
This keeps $F$ and $V$ unchanged and inverts the target in (4).

Choose one black $i$ in each $ac$ circuit. Cut the equation
targeting $x'_{a i}$. On $T_{ac}$ also cut the reverse equation
targeting $x_i$. Off $T_{ac}$ negate that reverse equation instead.

Finally choose one black $i$ per circuit of $T_{bd}$. For each,
adjoin a singleton slot $t_i$ with both signs, initially exchanged
by $F,V$ and fixed by $P$. Right multiply $P$ by the two
transpositions exchanging $t_i$ with $z'_{b i}$ sign by sign.
They commute with $F$ and leave $V$ alone. The equation
$z'_{b i}=x_i y_i$ is replaced by
$$
                        t_i=x_i y_i,\qquad z'_{b i}=t_i^2.       \tag{6}
$$
This completes the permutations, taking $D=F V F$.
The size is $n=12m+2t$. On each ordinary triple the alternating
$F,V$ graph was a six-cycle. A cut on one side of an $a$ edge
removes one link from each of its two triples. With a double cut
each triple splits into two three-site paths. The extra signed
singletons remain separate two-site pairs with $F=V$.
Consequently $X=F V$ has only lengths $3,6,1$. In particular this
construction uses fixed points of $D$, in the same number as
those of $V$.

## Restoring the missing $b$ equations

In an arbitrary group put
$$
 H_i=y_i z_i x_i,\qquad H'_j=x'_j z'_j y'_j .
$$
The first two lines of (5) give equality across $c$ and across
every unmodified $a$ edge. These still connect each $ac$ circuit.
In particular $H_i=H'_{a i}=H'_{c i}$ everywhere.
Define
$$
 L_i=x_i,\quad M_i=y_i^{-1},\qquad
 L'_j=(x'_j)^{-1},\quad M'_j=y'_j .
$$
Let $g,h$ denote the gradients of $L,M$ respectively, so
$g_{ij}=L_i^{-1}L'_j$ and $h_{ij}=M_i^{-1}M'_j$. We have
$$
             h_c=H_i,\qquad g_a=H_i^{e_i},
 \quad e_i=\begin{cases}
 -1 &\text{ordinary},\\
 +1 &\text{selected off }T_{ac},\\
  0 &\text{selected on }T_{ac}.
 \end{cases}                                                      \tag{7}
$$
Indeed on an ordinary $a$ edge $x'_{a i}x_i=H_i$. At a single
cut $x'_{a i}=1$ and $x_i=(z'_{a i}y'_{a i})^{-1}=H_i^{-1}$.
At a double cut both are one.

Let $A_i=L_i H_i L_i^{-1}$ and $B_i=M_i H_i M_i^{-1}$ with
the same definitions on white sites. By (7), $A$ is constant
across $a$ and $B$ across $c$. At every $b$ edge still using
(5), with $j=b i$ and $k=d^{-1}j$, direct multiplication gives
$$
          A_i^{-1} A'_j=z_i^{-1} z_k,\qquad
          B_i (B'_j)^{-1}=z_i z_k^{-1}.                           \tag{8}
$$
In fact $A_i=x_i y_i z_i$, $A'_j=z'_j z_k$,
$B_i=z_i x_i y_i$, $B'_j=z_k z'_j$.

First put labels $A_i^{-1}A'_j$ on $b$ and one on $a,d$.
The $ab$ circuits have product one by the gradient of $A$,
the $ad$ circuits trivially, and the $bd$ circuits off the tree
by telescoping (8). For the second system put $B_i (B'_j)^{-1}$
on $b$ and one on $c,d$, using the gradient of $B^{-1}$ on
$bc$. Take a leaf of $T_{bd}$. At an $abd$ leaf use the first
system, at a $bcd$ leaf the second. In either case the last
$bd$ circuit product at that leaf must also be one. Only one
edge there lacks (8), so the applicable equality in (8) holds
at that edge too. Substitution gives $z'_j=x_i y_i$ and then
(6) gives $t_i=z'_j=1$. Both equations in (8) now hold at the
restored edge. Continue to the root. The whole last line of
(5) is restored with one $z'$ pinned on every tree circuit.

## Removing the twist and killing the labels

The restored equations give
$$
        h_b=g_b H'_{b i},\qquad h_d=H_i g_d .
$$
Assign $\gamma=g$ on $a,b,d$ and $\gamma=1$ on $c$.
Its circuits on $a,b,d$ have product one. On $bc$ these are
the labels of $h$ with every white potential right multiplied
by $(H'_j)^{-1}$. On $cd$ they are the labels of $h$ with
every black potential right multiplied by $H_i$. Thus all these
products also vanish. The $ac$ circuits off $T_{ac}$ have the
two exponents $+1,-1$ of the **same** $H$, so their products
are one as well. Restore those on the tree by the
three-colour argument. Their two exponents are $0,-1$, forcing
$H=1$ there.

By the input test $\gamma$ has potentials $p_i,p'_j$. Put
$J_i=p_i H_i p_i^{-1}$ with the analogous definition on white.
Then $J$ is constant across $a,c$ by (7) and pinned to one on
$T_{ac}$. The labels $p_i h_{ij} (p'_j)^{-1}$ form a gradient.
On $b$ they are $J'_j$, and on $d$ they are $J_i$. Hence the
assignment with $J_i^{-1}J'_j$ on $b$ and one on every other
colour has trivial $bd$ products, by a cyclic shift of those
gradient products. Its $ab,bc$ products are one by constancy
of $J$ on $a,c$. It too is a gradient, say of $U$. Now $U$
is constant on $acd$ and $U J^{-1}$ is constant on $abc$.
The tree $T_{ac}$ identifies these two lists of constants, so
$J=1$ everywhere. This kills all $H$.

Finally $g=\gamma$ on $abd$ and $h=\gamma$ on $bcd$. Thus
$L p^{-1}$ is constant on each $abd$ component and $M p^{-1}$
on each $bcd$ component. At a pinned $z'_{b i}=1$ we have
$x_i y_i=1$, hence $L_i=M_i$. By $T_{bd}$ all those constants
agree. Now $L=M$, constant across both $a$ and $c$ by (7).
Every $ac$ circuit has $x'_{a i}=1$ somewhere. This kills $L,M$,
then all the other variables by (5) and (6). The proof used
ordered products throughout.

## Connectedness and the prefix equalities

First $\langle P,V\rangle$ is transitive. It contains $F$.
Before adding the singleton slots, the only local triples split
under $F,V$ are the two ends of a double cut. There the two parts
at black and white are respectively
$$
 \{+x,\pm y\},\ \{-x,\pm z\},\qquad
 \{+x',\pm z'\},\ \{-x',\pm y'\}.
$$
The $a$ links via $P$ join the first parts to each other and
the second parts to each other. The $c$ links do likewise,
using the two images of $\pm y$ and the two images of $\pm y'$.
At an unsplit triple its two parts are already joined. Hence
the whole $ac$ circuit is connected since it includes an uncut
$a$ edge. The $b,d$ links connect these circuits as in the input.
The singleton insertion only subdivides two $P$ arrows.

In fact $\langle P,D\rangle$ is transitive. For potentials $u_i$
constant on its orbits, $v_i=u_i^{-1}u_{V i}$ satisfies (3)
by $V P V=P D P^{-1}V P$. Triviality forces each orbit to be
$V$-invariant, proving the assertion.

For $R=P D=V P V P^{-1}V P$ consider
$c(P)+c(R)+c(V)$, with $c(V)=c(D)$. The initial counts are
$$
\begin{aligned}
 c(P)&=c_{ab}+c_{ac}+c_{cd}+c_{bc}+c_{ac}+c_{ad},\\
 c(R)&=4m+2c_{bd},\qquad c(V)=6m.
\end{aligned}
$$
Indeed the two signs of $P^{-1}$ give the cycles of
$\sigma C^{-1}$ and $\sigma C$ respectively. Following
$\sigma C^{-1}$ from $x,y,z$ alternates the colours $ba,ac,cd$,
and following $\sigma C$ gives $ca,bc,ad$. The initial $R$
interchanges signs, with its square on the positive slots
conjugate to $\sigma^{-2}$. The sum of the three counts is
$12m+2(c_{ac}+o_{abd}+o_{bcd})$ by the two three-colour
equalities on $abd,bcd$.

Each first cut increases $c(V)$ by one and affects $R$ by
three transpositions, so loses at most two in total.
Next process the reverse directions. Just before changing the
reverse at $j=a i$ there is a path in $R$
$$
                    +z'_j\ \longrightarrow\ +y_i\
                           \longrightarrow\ -y'_j .
$$
This follows from $R=P F V F$ after the first cut, and reverse
changes at other selected sites do not affect these steps.
Negating the reverse right multiplies $P$ by the sign exchange
at $x_i$, so left multiplies $R$ by $(+z'_j,-y'_j)$. This
splits a cycle, compensating any loss in $c(P)$. For a double
cut use that same transposition to change $V$. In
$R=V P V P^{-1} V P$ changing the leftmost $V$ first splits
a cycle. The other two changes cost at most two and $c(V)$
increases by one. Again there is no net loss.

Each signed singleton adds four to the sum before its two
transpositions on $P$. Those transpositions change $P$ and
$R=P D$ by two transpositions each, hence cost at most four.
In total
$$
       c(P)+c(R)+c(D)\ \ge\ 12m+2(o_{abd}+o_{bcd})=n+2.
$$
Transitivity gives the opposite inequality. This proves the
prefix requirement by the [common cycle construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions),
since $c(R)=c(P^{-1} D)$.

## Recovery

Recover $V=D X^2$ and $F=P^{-1} V P$ on the numbered data.
Mark the signs, slot types, cuts and signed singletons. Remove
the last by bypassing them in $P$. Undoing a negative wire can
also be read locally, since its two targets in $P^{-1}$ are
an $F$ pair. Read the connected parts of each triple by $F,V$.
At each split the two sets displayed above have distinct marks.

For clarity, retain the first sets at every site, separating them
by marks even in an unsplit triple. The images under $P$ of
$+x'$ and $+y$ give respectively the $a$ and $c$ links between
the first sets. On the second sets use the images of $-x'$ and
$+y'$ respectively. These give two copies of the same $ac$
circuits. The $F,V$ paths in an unsplit triple identify the
corresponding nodes of the two copies. Every circuit has such a
node, so propagation by its $a,c$ links identifies all its parts.
Now $P$ gives the $b,d$ links of the recovered triples. Only a
constant alphabet of marks was used per site.

Normalize the common full cycle to a prescribed order. There are
at most exponentially many pairs $P,D$ of its prefixes and only
linearly many sizes, since $0\le t\le c_{bd}=m/3$ for the flag
input. This proves the second inequality of (2).

[Checks of the signed permutations, cuts, label equations and inverse](verify_untwisting_six_slots.py)
