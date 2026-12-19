# A centralizer on two prefixes in the six-step mother

In [test II](two-universal-imprimitive-lifts-of-fixed-slot-matchings.md)
three of the six readings of the long word can act trivially. A fourth
then imposes a commutator. This leaves a construction problem in one
wreath product per cycle length.

Permutations compose rightmost first. Fix a full cycle $L$ on $m$
names. Choose two prefixes $H,J$ independently, meaning
$$
        c(H)+c(LH^{-1})=c(J)+c(LJ^{-1})=m+1.
$$
Set $U=H^{-1}, V=LH^{-1}, X=JH^{-1}$. Choose any $T$ commuting
with $X$. It permutes the $X$ cycles of each length and chooses
a shift within each. With $k_b$ cycles of length $b$ this gives
$\prod_b b^{k_b}k_b!$ candidates.

Use one generator per cycle of $X$, writing $z_i$ for the generator
of the cycle containing $i$. Put $F=T^{-1}V^{-1}T$. Test triviality of
$$
   \left\langle z\ \middle|\
      \prod_{i\in C} z_i\quad(C\text{ a cycle of }TX),\qquad
      \prod_{i\in D} z_i z_{Fi}^{-1}\quad(D\text{ a cycle of }UF)
   \right\rangle .                                                \tag{1}
$$
Read each product in forward cyclic order. If $B_m$ sums over the
two named prefixes the numbers of successful $T$, then
$$
                  B_m\le 6m\,II_{6m}\le 13824m S_{576m}.           \tag{2}
$$
The prefixes cost at most $\mathrm{Cat}(m)^2$ choices. Thus unbounded
log count per name in this construction can be sought with one fixed
pair of prefixes at each size.

## The six blocks

Write group words in traversal order, so $x t$ acts as $TX$.
Both $P,R$ advance the six blocks. Use transports
$$
\begin{array}{c|rrrrrr}
 i&0&1&2&3&4&5\\ \hline
 P_i&1&1&1&1&1&t\\
 R_i&t^{-1}x^{-1}&xu^{-1}&u&x^{-1}t^{-1}&t x v^{-1}t^{-1}&t v .
\end{array}
$$
Here $x,t,u,v$ act by $X,T,U,V$. Contract the first five $P$
positions, leaving $t,r_0,\ldots,r_5$. Start the long word at its
$R$ run. Its six readings are $r_i r_{i+1}r_{i+2}$ followed by $t$
for $i=0,1,2$ and by nothing otherwise, with indices modulo six.
At $0,1,3$ the transport is the identity, so all single traversals
are imposed. They solve for $r_0,r_3,r_4$ in that order. Using
$x=r_1r_2$, $u=r_2$, $v=t^{-1}r_5$ gives the displayed table.
This change on the remaining arrows is invertible.

The other readings, in order $2,4,5$, are
$$
                 uv^{-1},\qquad t x t^{-1}x^{-1},\qquad
                 t v t^{-1}u^{-1}.
$$
The middle one acts trivially by the centralizer condition.
The short word, inverted to $RP^{-1}$, gives the five families
$$
                    x t,\quad xu^{-1},\quad u,\quad xv^{-1},\quad v,
$$
with $xt$ occurring twice up to rotation and inversion. This
calculation also works for arbitrary commuting $X,T$ and arbitrary
$U,V$ before the prefix specialization.

## Two successive tree eliminations

The incidence graph of $U,V$ has a vertex for each cycle and an edge
$i$ for each index. It is connected since $VU^{-1}=L$. The first
prefix equality makes it a tree. The $u,v$ returns replace each
directed cycle by a star of spokes, preserving all paths between
indices. The resulting graph is the subdivided tree. Pin it,
so all $u,v$ arrows now carry the identity. This also disposes of
$uv^{-1}$ and proves transitivity.

The $xu^{-1},xv^{-1}$ readings give positive words on the $x$ arrows
in the orders $U^{-1}X,V^{-1}X$. Their cycle counts are $c(J)$ and
$c(LJ^{-1})$, and their quotient
$(U^{-1}X)(V^{-1}X)^{-1}=U^{-1}V$ is full. Their incidence graph is
the second tree. Removing leaves kills every $x$ arrow.

The commutator now identifies the $t$ arrows at $i$ and $Xi$. The
$xt$ reading gives the first family of (1). Invert the final long
reading and start at the forward $t$ step. The path
$t v^{-1}t^{-1}u$ reads $z_i z_{Fi}^{-1}$ and goes to $UFi$.
This proves (1) in arbitrary groups.

Choose the origin of the forced six-block quotient of a resulting
pair and use $P$ to identify the first five transitions. Its sixth
transport and the $R$ list recover all four permutations as above.
Then $VU^{-1}$ must be the prescribed $L$, so fixing one name
determines the numbering. This gives $H=U^{-1},J=XH$ and the given
$T$ with at most $6m$ readings. The six-step bound proves (2).

## Counting actual exchanges

Let $\tau$ be the permutation induced by $T$ on the $X$ cycles,
$e=c(X)-c(\tau)$ and $k$ the number of joint orbits of $U,F$.
Over any field a pass requires
$$
                 e\le c(UF)-k\le k-1.                            \tag{3}
$$
Indeed every $\tau$ cycle contributes one cyclic word with a power
given by the order of the residual shift of $TX$ on a constituent
$X$ cycle after one circuit. All its first-return words agree up to
rotation. The difference rows sum to zero in each joint orbit. The
cycle inequality gives $c(UF)\le m+2k-c(U)-c(F)=2k-1$.
For a prime dividing the residual orders of $s$ of the $\tau$
cycles, the left side of (3) increases to $e+s$ by reducing modulo
that prime.

In particular, if $k=O(m/\log m)$ there are at most exponentially
many successes. A permutation of length $e$ is a product of $e$
transpositions and the shifts cost at most $\prod_b b^{k_b}\le 2^m$.
The two prefixes also cost only exponentially many choices. A large
construction needs the altered incidence graph to have many
components even though the initial graph is a tree.

## Exact criterion on the exchanged cycles

There is a stronger test. Build a bipartite graph $G$ whose vertices
are the orbits of $(X,U)$ on the left and of $(X,V)$ on the right.
There is one edge per $X$ cycle $a$ with endpoints $l(a),r(a)$.
This graph is a tree. Indeed it is connected since $U,V$ generate
a transitive action. Apply the cycle inequalities to $(X,U)$ and
$(X,V)$, using cycle counts of their differences. Since
$c(U)+c(V)=c(U^{-1}X)+c(V^{-1}X)=m+1$, their sum gives
$|V(G)|\ge c(X)+1$. Connectivity forces equality in both
inequalities and the tree assertion.

Keep the vertices and change edge $a$ to run from $l(a)$ to
$r(\tau a)$, obtaining $G'$. Write $d=c(X)$. A pass is equivalent
to all three conditions below.

1. $G'$ has exactly $e+1$ components.
2. The residual shift of $TX$ after one circuit of each $\tau$
   cycle is zero.
3. In each component of $G'$ the difference words of (1) normally
   generate the group of closed walks. Use all access paths.

For the third condition read $z_i$ as the oriented edge indexed by
the $X$ cycle of $i$. Each difference word is closed, since $F$ keeps
the new right endpoint and $U$ keeps the left endpoint. The rank
of the cycle space of $G'$ is its component count minus one.
Starting from $G$, each of the $e$ transpositions switching right
ends raises the component count by at most one. Thus the difference
rows have rank at most $e$. The positive rows have rank at most
$d-e$ and dropping even one modulo a prime is impossible on a
pass. This proves necessity of the first two conditions.

To see necessity of the last condition take any group labelling
of $G'$ satisfying the difference words. Change the label on $a$ to
$p_{l(a)}^{-1} z_a q_{r(\tau a)}$, writing $z_a$ for its old label.
This changes loop products by conjugacy. In each positive word the
insertions between consecutive labels are
$w_a=q_{r(a)}p_{l(a)}^{-1}$ before label $a$, up to a cyclic change
of base. These $w_a$ can be chosen independently since $G$ is a
tree. Set all but one per $\tau$ cycle to one and solve for the
last insertion. Thus the positive words can always be imposed
without destroying a nontrivial loop product.

Conversely, by condition 3 an assignment satisfying (1) has
$z_a=p_{l(a)}^{-1}q_{r(\tau a)}$ for some vertex labels. Its
positive rows say that the $w_a$ multiply to one around every
$\tau$ cycle. Form the incidence graph on the $G'$ components and
the $\tau$ cycles with edge $a$ joining its component $C_a$ to its
cycle. This is connected since the old edge $a$ joins components
$C_a,C_{\tau^{-1}a}$ of the new graph, and $G$ is connected.
It has $d$ edges and $(e+1)+(d-e)=d+1$ vertices, so is a tree.

Consequently there are labels $g_C$ of components satisfying
$w_a=g_{C_{\tau^{-1}a}}g_{C_a}^{-1}$. Start at one component and
extend around successive cycles. The positive words give consistency
and the tree prevents any further constraint. Using $g_C$ at every
vertex of $C$ now realizes precisely the given $w_a$ on $G$.
Any two such realizations on $G$ differ by common right multiplication
because it is connected. Thus all $z_a=1$, proving the criterion.

[Signed words and coset action checks](verify_six_step_centralizer.py)
