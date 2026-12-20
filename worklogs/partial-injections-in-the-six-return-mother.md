# Partial injections and one order in the six-return mother

Use the six returns of the free mother $F(t,p,q)$ in
[a single walk group](a-single-walk-group-in-the-three-layer-action.md#the-mother-and-the-three-blocks).
The argument below permits the second pair of rotations to be disconnected.
It also gives a way to cut it down to the connected case in
[unique continuation on reachable lists](unique-continuation-on-reachable-lists-in-the-mother.md).

On $k\ge1$ indices choose $f$ and a fixed ordered list of $d\ge1$
partial injections $G_1,\ldots,G_d$. A partial injection has one
outgoing arrow at each index in its domain and at most one incoming
arrow at any index. For a full cycle $\pi$ use one letter $z_i$ per
index and impose
$$
                  W(G_j\pi;z)=1\quad(1\le j\le d).             \tag{1}
$$
Here $W$ uses just the closed cycles in forward order. A directed
path, including an isolated index, gives no word. Permutations act
rightmost first and labels multiply in traversal order.

The fixed graph has an incoming and an outgoing side at every index.
At $f$ separate the two sides into distinct vertices. Draw one directed
edge from $x$ to $G_j x$ for each defined arrow. The rotation at each
vertex lists the outgoing ends by increasing $j$ followed by the
incoming ends by decreasing $j$. Use the corresponding one side at
each of the two vertices over $f$. Require this graph to be plane on
each component, in the permutation Euler sense. Loops and parallel
edges are allowed.

If $b$ full cycles give the trivial group in (1), then with
$m=2k(d+1)$,
$$
                           b\le48m S_{2m}.                     \tag{2}
$$
The proof uses a single fixed initial rotation. There is no loss
for choosing cuts. Taking a fixed full $\sigma$, $G_j=F_j\sigma^{-1}$
and $\pi=\sigma K$ gives $W(F_jK;z)$. A layer $F_j=1$ for an
involution $K$ imposes $z_{Ki}=z_i^{-1}$ and $z_i=1$ at each fixed
point. This specialization still requires the stated plane condition
and $\sigma K$ full.

## The action

Use names $U_i,V_i,T_i^j,L_i^j$. Fix $a$ to pair $L_x^j$ with
$T_{G_j x}^j$ at defined arrows, fixing all other names. The cycles
of $b_0$ at $i\ne f$ are
$$
                (V_i,L_i^1,\ldots,L_i^d,T_i^d,\ldots,T_i^1,U_i).
$$
At $f$ split this into $(V_f,L_f^1,\ldots,L_f^d)$ and
$(T_f^d,\ldots,T_f^1,U_f)$. The incidence graph of $a,b_0$ with
rotations $a^{-1},b_0$ is the fixed graph with every edge subdivided
once and degree-one ends added. In particular each component is
plane, including when a side at $f$ has no defined ends.

If (1) gives the trivial group, the fixed graph is connected. Give
one free value $x$ to each component. Write $x_{T_i}$ for the value
at the incoming side and $x_{L_i}$ at the outgoing side. The assignment
$z_i=x_{T_i}^{-1}x_{L_{\pi i}}$ satisfies (1) by cancellation. Thus
these two values agree for every $i$. The arrows from the incoming
side of $i$ to the outgoing side of $\pi i$ make one path visiting
all vertices, since $\pi$ is full and only $f$ was split.

In the free mother take $p=a,q=b_0$ and
$$
          t=\prod_i(U_i\ V_{\pi i})\prod_{i,j}(T_i^j\ L_{\pi i}^j).
$$
By connected plane integration for the fixed pair, the $p,q,qp^{-1}$
returns normalize both sets of arrows to one after basing. Thus the
remaining label list $y$ satisfies exactly
$$
               W(t;y)=W(at;y)=W(b_0t;y)=1.                     \tag{3}
$$
The first list means paired labels are inverse. In the last list the
cycles are
$$
  (U_i,L_{\pi i}^1),\qquad (T_i^j,L_{\pi i}^{j+1})\quad(j<d)
$$
and one cycle containing all $V_i,T_i^d$. In the latter the $T_i^d$
follow $\pi$ starting at $f$ and the $V_i$ follow $\pi^{-1}$ starting
at $f$. These formulas follow by applying $t$ then $b_0$, including
at the two cut positions. Consequently $y_{U_i}=z_i$ forces
$$
 y_{T_i^j}=z_i,\qquad y_{V_{\pi i}}=y_{L_{\pi i}^j}=z_i^{-1}.
$$
The long product then cancels in reverse order.

The $U,V$ pairs in $at$ give no further equations. On a layer $j$
each directed path $i_1,\ldots,i_r$ of $G_j\pi$ gives the cycle
$$
      (T_{i_1}^j,\ldots,T_{i_r}^j,L_{\pi i_r}^j,\ldots,L_{\pi i_1}^j)
$$
with cancelling product. Each closed cycle instead gives two cycles,
one on the $T$ names in forward order and one on the $L$ names in
reverse order, yielding the word of (1) and its inverse. This proves
the exact group comparison. By the six-return count at most 48 choices
of colours and shore are lost, and fixing $a,b_0$ leaves at most $m$
renamings since the centralizer of a transitive action acts freely.
The pairs on the $U$ names recover $\pi$. This proves (2).

## Cutting to a connected second pair

For a passing $\pi$, let $Q$ count the closed cycles of the partial
maps $G_j\pi$ and $B$ the number of joint orbits of $at,b_0t$.
Then
$$
                            Q=k+B-1.                            \tag{4}
$$
One may delete one arrow from each of $B-1$ distinct closed cycles.
The surviving $k$ relations alone give the same trivial group, the
new fixed graph is connected plane, and the second pair is connected
plane as well. The cuts need not be uniform in $\pi$. If uniformity
is desired, the largest subfamily with fixed cuts loses at most
$2^{dk}$ by recording their original arrows.

To see this, make a graph on the $B$ joint orbits, with one edge per
closed cycle, joining the orbit of its $T$ word to the orbit of its
$L$ word. This graph is connected. Indeed joining the two ends of
each such edge connects $T_i^j$ to $L_{\pi i}^j$ also on closed
cycles, and they are already connected for paths. The short
$b_0t$ cycles then link all layers to the common component meeting
all $U,V$.

Over the rationals, the sum of the $at$ words on a component is zero
as a row in the $z$ variables by the $b_0t$ products. These sums are
the signed vertex incidence dependencies on the $Q$ rows of (1),
of rank $B-1$. Thus triviality implies $Q\ge k+B-1$. Conversely,
writing $e=\sum_j|\operatorname{dom}G_j|$,
$$
\begin{aligned}
 c(a)+c(b_0)&=m-e+k+1,\\
 c(at)+c(b_0t)&=(d+1)k-e+2Q+dk+1.
\end{aligned}
$$
The two pairs have the same relative permutation $b_0a^{-1}$.
The first is connected plane, so Euler for the second gives
$Q\le k+B-1$. Hence (4) and the second pair is plane on every orbit.

Choose a spanning tree in the graph on $B$ vertices and omit the
words of its edges. These words follow over arbitrary groups. On a
leaf component all vertex products except one already hold. Indeed
the missing edge gives just one $at$ word there and all $b_0t$ words
hold for every assignment of the $z_i$. The last vertex product follows
by the plane identity below, so both it and its inverse at the other
end hold. Strip leaves until all omitted words are recovered.

Delete any one arrow in each omitted cycle, turning exactly these
cycles into paths. The rotated graph only lost edges and is still
plane. It is connected by the component-value argument applied to the
remaining presentation. Formula (4) for the new system gives $B=1$,
as claimed.

### The plane identity

In a connected plane incidence graph whose rotations are $u,v^{-1}$,
assume all positive $u,v$ cycle words except one hold. Read the $v$
vertices in reverse order with inverse letters. Contract a spanning
tree towards the exceptional vertex. At each edge, rotate the two
words to $eA,e^{-1}B$ and eliminate the child word. This gives the
cyclic concatenation $AB$ up to cyclic order, with the exceptional
test preserved. Contraction joins the vertex cycles and deletes the
two edge ends from the face walks. At the last vertex with $s$ loops,
there are $s+1$ face cycles by Euler if $s>0$. Among $2s$ ends a
singleton face must occur, giving two consecutive inverse letters.
Removing this loop keeps the same equality, or leaves the empty word.
Induction proves the remaining word is one.

[Focused checks](verify_partial_injections.py)
