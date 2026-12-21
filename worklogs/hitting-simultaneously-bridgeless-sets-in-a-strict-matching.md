# Double merges as a hitting number on the dual graphs

Use a [strict matching with connected projections](connecting-both-projections-of-a-strict-matching.md).
Its two graphs $G_P,G_R$ have vertices the cycles of $P,R$
respectively, and one edge for each pair of the matching
$E=Q$. They are connected plane graphs with the given rotations.
Let $G_P^*,G_R^*$ be their plane duals. In permutation terms the
dual vertex lists are the cycles of $PQ,RQ$ and the edge labels
are still the pairs of $Q$. Write $h$ for the minimum number
of [double merges](sorting-double-merges-in-the-free-mother.md)
over all orders of these pairs.

A nonempty subset $F\subseteq E$ will be called a stopping set
if both dual graphs restricted to the edges in $F$ have no
bridges. Then
$$
 h=\min\{|S|: S\subseteq E,\ S\cap F\ne\varnothing
                       \text{ for every stopping set } F\}.      \tag{1}
$$
Thus a sharp obstruction to paying few seeds is a family of
simultaneously bridgeless subsets with large hitting number.

## Bridge deletion

At a step with remaining edges $F$, a given edge $e\in F$
merges two cycles on the $P$ side exactly when its ends are
in different components of $G_P[E\setminus F]$. Equivalently,
$e$ is a nonbridge of $G_P^*[F]$. Indeed an edge between two
components crosses a cut disjoint from all previously used
edges, and that cut is an even set of edges in the dual, so
$e$ lies on a remaining dual cycle. Conversely any dual cycle
gives a cut in the primal. The equivalence also follows by
reading the word backwards from $PQ$, where a forward merge
is a reverse split, and using plane equality on the dual.

The first edge taken from any stopping set must therefore be
a double merge, since adding edges keeps a nonbridge a
nonbridge. The set of double merges in an order meets every
stopping set. Conversely take a hitting set first in any order.
Thereafter every nonempty set of remaining edges has a bridge
in at least one dual. Repeatedly choosing such an edge incurs
no further double merges. This proves (1).

## A smaller inventory than all complementary trees

Let $\mathcal B$ consist of the colourings of $E$ in which the
red edges are a spanning tree of $G_P$ and the blue edges are
a spanning tree of $G_R$. Write $T=|\mathcal B|$. This family
is nonempty. For example the two reduced oriented incidence
matrices stacked together have nonzero determinant by the group
test and $c(P)+c(R)=m+2$. Expanding by one bank gives a pair of
complementary tree minors.

Define $N$ to be the smallest size of a nonempty subfamily
$\mathcal A\subseteq\mathcal B$ satisfying the following
condition. For each member and each inclusion-minimal stopping
set $F$, there is another member differing from it only on
edges of $F$. Then
$$
             h\le \lfloor\log_2 N\rfloor
                   \le \lfloor\log_2 T\rfloor .                 \tag{2}
$$
The first estimate follows by [minority isolation](counting-double-merges-by-complementary-tree-choices.md). Query an
edge where the surviving members disagree, retaining a less
frequent colour, with either choice in a tie. This isolates
one member in at most $\lfloor\log_2 N\rfloor$ queries. The
queried set must meet every minimal stopping set, since the
other member promised on a missed set would still survive.
Now apply (1).

For existence of such a family it suffices to take all of
$\mathcal B$. Here is the exchange proof. At a chosen colouring
draw an arrow from a red edge to a blue edge whenever the red
edge lies on the unique red tree path joining the ends of the
blue edge in $G_P$. Use the opposite colours with $G_R$ for
the other arrows. In any stopping set $F$, each blue edge has
an incoming arrow from within $F$, since its ends are not
connected by $E\setminus F$ in $G_P$. The symmetric assertion
holds at red edges. Hence $F$ contains a directed cycle.

Take a shortest such cycle. Among its vertices the only arrows
are its own, since any further arrow shortens the cycle.
Exchange the colours on the cycle. On the $P$ side express
the edge incidence columns in the basis of the red tree over
the binary field. Each blue column is the indicator of its
tree path. On the rows of the departing red edges the incoming
blue columns form a permutation matrix, by the absence of
further arrows. So the replacement gives another spanning
tree. The same argument on the $R$ side proves the claim.

One may thus start with one colouring and, whenever necessary,
adjoin just a shortest exchange partner on a missing minimal
stopping set. Every family completed this way gives a valid
upper bound in (2).

## Exponentially many choices with only one paid step

Fix $k\ge3$, take $m=2k$, and use cyclic subscripts modulo
$k$. Use $4k$ names and let $Q$ pair $a_i,A_i$ as edge $e_i$
and $b_i,B_i$ as edge $f_i$. Take the following cycle lists.
$$
 \begin{array}{c|cc}
   &\text{one cycle per }i&\text{one more cycle, descending indices}\\
 P &(a_i\,b_i)&(\ldots\, A_i\,B_i\,A_{i-1}\,B_{i-1}\,\ldots)\\
 R &(a_i\,b_i\,B_{i-1})&(\ldots\, A_i\, A_{i-1}\,\ldots).
 \end{array}
$$
All three pairs are connected plane. The $P$ graph is a
doubled star and the $R$ graph a wheel, with spoke $e_i$ at
vertex $i$ and rim edge $f_i$ from $i$ to $i+1$. One can
also check the cycle counts directly. Both $P,R$ have $k+1$
cycles, as do $PQ,RQ$, and $P^{-1}R$ has $2k$ cycles. For
example its cycles are the $k$ singletons $a_i$ and the $k$
triples $(b_i\, A_{i-1}\, B_{i-1})$.
The positive group is trivial. The $P$ words kill each
$a_i b_i$, so the $R$ words kill each $B_{i-1}$ and the
remaining letters follow.

For strictness, if $J$ of the matching edges contains $d$
whole pairs $\{e_i,f_i\}$, then $r_P(J)=|J|-d$. At the full
set both ranks are $k$. When $0<d<k$ the $d$ corresponding
spokes and at least one rim edge from their indices to an
outside vertex give $r_R(J)\ge d+1$. The same bound holds
for nonempty $J$ with $d=0$. This gives the strict rank
inequalities.

The complementary red tree must choose one edge from each
pair $\{e_i,f_i\}$. The blue choices give a tree exactly
when at least one spoke is blue. Indeed from each rim vertex
follow the chosen outgoing edge toward the hub or the next
vertex. The only possible obstruction is the entire rim.
Consequently $T=2^k-1$.

But any first edge permits an order with just one double
merge. Its partner in $\{e_i,f_i\}$ already splits on the
$P$ side. The two edges together connect the hub to $i+1$
on the $R$ side, so $e_{i+1}$ splits on that side. Continue
around the wheel. By (1) every singleton meets all stopping
sets, so the only stopping set is $E$ itself. Any two
different colourings now meet the subfamily condition.
Hence $N=2$ and $h=1$ for these strict full-group examples.

## A linear hitting number under both strictness and the group test

There are also connected strict matchings with
$$
            m=5k,\qquad h=k,\qquad T=3^k(2^k-1)
                     \qquad(k\ge3).
$$
At each cyclic index $i$ use five pairs of names, denoted by
the lower and upper cases of $b,x,y,z,w$. Let $Q$ pair them
and set
$$
\begin{array}{c|l|l}
 &\text{cycles for each }i&\text{one cycle, descending indices}\\ \hline
 P &(b_i\,Y_i\,x_i),\quad (X_i\,y_i\,w_i\,Z_i)
          &(\ldots\, B_i\, z_i\, W_i\, B_{i-1}\,\ldots)\\
 R &(b_i\,B_{i-1}\,x_i),\quad (X_i\,y_i\,Z_i),\quad(Y_i\,W_i)
          &(\ldots\, z_i\,w_i\,z_{i-1}\,\ldots).
\end{array}                                                       \tag{3}
$$

The $P,R$ pair is connected. The long $P$ cycle meets every
first and third local $R$ cycle, and the long $R$ cycle.
The remaining local $P$ cycles meet these, and cover the
remaining $R$ cycles. The difference $P^{-1}R$ has cycles
$$
    (x_i),\quad(X_i),\quad(Z_i),\quad
    (b_i\,W_i),\quad(B_{i-1}\,Y_i\,z_i\,y_i\,w_i).
$$
With $c(P)=2k+1$ and $c(R)=3k+1$ this gives plane equality.

For the group test upper-case letters are inverses. Comparing
the second $P$ and second $R$ words gives $w_i=1$, and the
third $R$ word then gives $y_i=1$. The first $P$ and second
$R$ words now give $b_i=z_i=x_i^{-1}$. The first $R$ word
reduces to $x_i^{-1}x_{i-1}x_i$. All generators vanish.

The two graphs have the following edges. Write $p_0,r_0$
for the two long-cycle vertices, $s_i,t_i$ for the local
$P$-vertices, and $u_i,v_i,d_i$ for the local $R$-vertices
in the displayed orders.
$$
\begin{array}{c|ccccc}
       & b_i&x_i&y_i&z_i&w_i\\ \hline
 G_P &s_i p_0&s_i t_i&t_i s_i&p_0 t_i&t_i p_0\\
 G_R &u_i u_{i+1}&u_i v_i&v_i d_i&r_0 v_i&r_0 d_i .
\end{array}                                                       \tag{4}
$$
Both are connected. Their rotations are plane, as also follows
by tracing $c(PQ)=3k+1$, $c(RQ)=2k+1$.

For strictness, let $J_i$ be the selected edges at $i$. Let
$p_i$ be the graphic rank there in the first row of (4) and
$r_i$ the rank in the second row ignoring $b_i$. Then
$$
                 p_i+r_i-|J_i|\ge0,
$$
with equality only for
$\varnothing,\{b_i\},\{b_i,y_i,z_i,w_i\}$ and the full five.
Here is a direct check. Suppress the index, let
$L=J_i\cap\{x,y,z,w\}$ and let $t$ count the nonempty
parts of $L$ in $\{x,y\}$ and $\{z,w\}$. Then
$$
   r_i=|L|-\mathbf1_{\{y,z,w\}\subseteq L},
   \qquad p_i=\min(2,t+\mathbf1_{b\in J_i}),
$$
which gives the asserted list.

The $p_i$ add to the full first rank, since the local graphs
meet just at $p_0$. The $r_i$ add to the second rank before
putting the selected $b_i$ back. In the equality case
$u_i$ is joined to the hub at this stage exactly where
$J_i$ is full. If a nonempty but nonfull equality case occurs,
its $b_i$ joins an isolated $u_i$ to a different vertex.
If all choices are full or empty and both types occur, the
last $b_i$ before an empty index also raises the second rank.
Thus the sum strictly exceeds $|J|$ for every proper nonempty
selection. On the whole set it equals $5k$. This proves
strictness.

For each $i$ take $F_i=\{x_i,y_i,z_i,w_i\}$. After contracting
all edges outside $F_i$ on either side, no edge of $F_i$
becomes a loop. In the first graph $t_i$ is still separate.
In the second $v_i,d_i$ are still separate, with $u_i$
connected to the hub through other indices. Thus $F_i$ is a
stopping set by bridge deletion. They are disjoint, giving
$h\ge k$. Start instead by paying for the $z_i$. Read all
$w_i$ free on the first side by parallelism, then $y_i$ free
on the second, $x_i$ free on the first and finally $b_i$
free on the first. Thus $h=k$.

To count complementary trees choose the red tree of the first
row in (4). It is a tree locally at each index. If $b_i$ is
red there is one additional red edge. It can be $y_i,z_i$
or $w_i$, since choosing $x_i$ would give a blue triangle.
Each allowed choice makes the local blue edges a tree joining
$u_i,v_i,d_i$ to the hub. If $b_i$ is blue, choose one red
edge from each of $\{x_i,y_i\},\{z_i,w_i\}$. The sole forbidden
choice is $y_i,w_i$ together, which isolates $d_i$ on the
blue side. Each of the other three choices gives a local
two-component blue forest, one component containing $u_i$
and the other the hub. Contract the local blue forests. Each
blue $b_i$ then continues from $i$ to the next index, with
red-$b$ indices identified with the hub. This is a tree exactly
when not all $b_i$ are blue. There are three independent
choices at each index in every allowed pattern, proving
$T=3^k(2^k-1)$.

Here $N=2^k$, so the first inequality in (2) is sharp even for
linear $h$ under the full group test. One may start by choosing
either $z_i$ or $w_i$ independently at every index, then use
the same free steps as above. Thus every stopping set meets
every such transversal. It must contain both $z_i,w_i$ at
some common index, since otherwise one could choose a
transversal avoiding it. Take the $2^k$ complementary trees
with every $b_i$ red and either $z_i$ or $w_i$ red there.
Exchanging those two colours at the indicated index supplies
the required alternative on the stopping set. The lower bound
on $N$ is (2).

[Checks](verify_stopping_h.py) compute the double-merge
minimum by subset recursion and separately find the minimum
hitting sets. They test strictness, the complementary counts,
the existence of exchange partners on every minimal stopping
set and the local rank table. The checks use 38,208 subsets,
including the fifteen-pair case of (3), and verify the larger
cycle identities through twenty indices.
