# Opposite layer orders in the commuting registers

The [alternating construction](alternating-layer-orders-in-the-commuting-registers.md)
uses two different types of layer. Here the translated endpoints always
arrive in the opposite order in a single type of layer. For **two**
layers the abelian test is exactly unimodularity of one incidence
matrix. This holds also for disconnected inputs. There is an additional
nonabelian comparison with
[positive cyclic presentations](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md).

Compose permutations rightmost first, count their cycles by $c$ and
multiply labels in traversal order.

## Layer data and transfer

Use $m$ rows in a full order $S$ starting at $o$, put $T=S^{-1}$ and
index $h\ge1$ layers by $j$ modulo $h$. Take row permutations $G_j$.
Write
$$
 D_j=T G_j^{-1},\qquad B_j=T D_j^{-1}=D_j G_j D_j^{-1},\qquad
 M_j=B_{j-1}^{-1}D_j=T G_{j-1}^{-1}G_j^{-1}.
$$
Require
$$
          D_j\text{ full},\qquad c(M_j)+c(G_j)=m+1.             \tag{1}
$$
In particular $M_j G_j=D_{j-1}$ is full. Since $B_{j-1}M_j=D_j$
is also full, $c(G_{j-1})\le c(G_j)$, so the counts are equal
throughout. Omit one row per $G_j$ cycle and let $g_j(i)$ denote
the omitted row of the cycle containing $i$. Require $g_j(o)=o$.

Use values $x^j_i$ constant on $M_j$ cycles. Identify $x^j_o=t$
throughout, and impose
$$
          x^j_i x^{j+1}_{G_{j+1}i}
                    \text{ constant on each }G_j\text{ cycle}. \tag{2}
$$
For **one** layer $j$ impose the extra word
$$
       t\prod_{i=o,To,\ldots,T^{m-1}o}
                   (x^j_i)^{-1}x^j_{G_j i}=1 .                 \tag{3}
$$
This is the exact group test. For fixed $S,o,m,h$ the number of
named data sets including the omissions for which this group is
trivial is at most
$$
                   48n\cdot 6^{3n} S_{36n+8k+4},
             \qquad n=4mh,\quad k=4m-2.                       \tag{4}
$$

To verify it, give the $n$ names the full order $C$ listing the
layers in order and the rows within them in $S$ order. Use slots
$0,1,2,3$ per row. Write $X_i^j,Y_i^j$ for slots 0 and 3.
Use $\rho=C^k,\ \sigma=C^{k+1}$. Match $X_i^j$ with $Y_{D_j i}^j$
for $i\ne g_j(i)$ and let $U$ be this involution, fixing all other
names. The translates $\rho Y_i^j$ land at slot 1 of row $i$ in
layer $j+1$. For $i\ne o$, $\rho X_i^j$ lands at slot 2 of row
$Ti$ in layer $j+1$. The exception $\rho X_o^j$ stays in layer $j$
but $X_o^j$ is always fixed. Thus in layer $j+1$ the shifted matching
pairs slot 1 of $i$ with slot 2 of $B_j i$ with one omission per
$B_j$ cycle, namely
$$
                 b_j(i)=D_j g_j(D_j^{-1}i).
$$

Temporarily replace $C^{-1}$ in $F=\rho U\rho^{-1}C^{-1}$ by the
separate backwards orders on the layers, leaving $\rho$ unchanged.
Call this $F_0$ and put $\Delta_0=F_0 U$. Inside layer $j$ write
$B=B_{j-1}$. The first returns of $F_0$ on slots 0 and 3 are
$$
             X_i^j\longmapsto Y_{Ti}^j,\qquad
             Y_{B i}^j\longmapsto X_i^j.
$$
Indeed from $Y_{B i}^j$ one passes through slot 1 of $i$ to $X_i^j$
if $i$ is included in the shifted matching. Otherwise the path first
uses slot 2 of rows $B i,B^2 i,\ldots,i$. These paths use every
intervening slot once. The second return on the $X$ names reads
$B^{-1}T=D_{j-1}$, so $F_0$ has one cycle per layer.

The $\Delta_0$ returns use these same lists after $U$. On pairing
every $X_i^j$ with $Y_{D_j i}^j$ in the return formula, one would
obtain $M_j$ on the first set and $G_j$ on the second, both indexed
by $i$. Each actual omission exchanges the outgoing arrows there,
inserting a complete $G_j$ cycle into an $M_j$ cycle. Thus there
are $c(M_j)$ cycles and the values $d_s$ constant on them, in row
$i$ of layer $j$, read
$$
  \big(x^j_i,\quad x^j_i,\quad x^j_{b_{j-1}(i)},\quad
                            x^j_{g_j(D_j^{-1}i)}\big).
$$
Restoring $C$ joins the $F_0$ cycles and joins the $\Delta_0$ cycles
at $X_o^j$, fixed by $U$. Therefore $F$ is full, $\Delta=F U$
has $1+\sum_j(c(M_j)-1)$ cycles, $c(U)+c(\Delta)=n+1$ by (1),
and the only new identifications are $x^j_o=t$.

In the [register equations](free-by-cyclic-groups-of-the-commuting-registers.md)
$d_s d_{\rho U s}$ is constant on each $U$ cycle. At an included
pair the two products are
$x^j_i x^{j+1}_{D_j i}$ and
$x^j_{g_j(i)} x^{j+1}_{D_j g_j(i)}$, since
$b_j(Ti)=D_j g_j(G_j i)$. Since $M_{j+1}G_{j+1}=D_j$, this gives (2).
At $p=Y_{To}^j$ the primitive relation is
$d_p\prod_{a=0}^k d_{C^{-a}p}^{-1} d_{U C^{-a}p}=1$.
Here $d_p=t$, and the list goes backwards over the layer,
omitting only the fixed $X_o^j$. Write $H_i=(x^j_i)^{-1}x^j_{g_j(i)}$.
Each row contributes $H_{G_j T^{-1}i}^{-1}H_i$. Starting with row
$To$ and ending at $o$, using $H_o=1$, the ordered product becomes
the product of $H_i H_{G_j i}^{-1}=(x^j_i)^{-1}x^j_{G_j i}$ starting
at $o$. This proves (3). Numbering $C$ from any of $n$ possible
origins, the second returns of $F_0$ recover the $D_j$ and hence
all the data, including the omissions from $U$. The
[primitive word transfer](commuting-permutations-and-signed-packets-in-the-braid-mother.md)
now gives (4).

## Two layers and the exact abelian test

Put $A=G_0,\ B=G_1,\ d=c(A)=c(B)$ and write
$$
      M_0=T(AB)^{-1},\qquad M_1=T(BA)^{-1},\qquad
      K=M_0^{-1}M_1=AB A^{-1}B^{-1}.
$$
Let $N$ be the $d$-by-$d$ matrix of intersections between $A$ cycles
(rows) and $B$ cycles (columns).

**Theorem.** Under (1), the abelianization of (2)–(3) with the seam
identification is trivial exactly when $|\det N|=1$. It has rank
zero exactly when $\det N\ne0$. In the latter case it is the abelian
group on $A$ cycles with the columns of $N$ as relations.

Write $x_i=x_i^0,\ y_i=x_i^1$ and
$$
      p_i=x_i y_{B i},\qquad q_i=y_i x_{A i}.
$$
These are constant on $A,B$ respectively. In every group
$$
   x_{Ti}=x_{AB i}=p_i^{-1}x_i q_i,\qquad
   y_{Ti}=y_{BA i}=q_i^{-1}y_i p_i.                            \tag{5}
$$
Consequently $x_i y_i$ is carried by conjugation along $T$.
Whenever $t=1$ one has $y_i=x_i^{-1}$. In an abelian group (3)
already forces $t=1$ by cancellation.

Let $a$ count the joint components of $A,B$, and $l$ those of
$M_0,M_1$. Put $w=c(K)$ and $r=m+2-2d$. Form the bipartite
incidence graph of the two component partitions, with one edge
per $K$ cycle. This makes sense because $K$ belongs to both generated
subgroups. It is connected since $T=M_0 AB$ is full. Hence
$$
                 l+a-1\le w\le 2l-r .                          \tag{6}
$$
The second inequality is the permutation cycle bound
$c(M_0)+c(M_1)+c(M_0^{-1}M_1)\le m+2l$.
In particular $l\ge r+a-1$.

Over the rationals use $y=-x$ and allow arbitrary $x_o$ momentarily.
Then $x$ is constant on each joint $M_0,M_1$ component and (2)
is exactly
$$
                 (R x)_i=x_i-x_{Ai}-x_{Bi}+x_{Ti}=0.
$$
Indeed $x_{Ti}=x_{AB i}=x_{BA i}$. This equality also shows that
$R x$ sums to zero on every $A$ and every $B$ cycle. The space of
such outputs has dimension $m-2d+a$, since the two spaces of
cycle-constant vectors intersect in dimension $a$. If the abelian
rank is zero, constants are the full kernel before fixing $x_o$.
Then $l-1\le m-2d+a$, forcing equality throughout (6). Thus
$$
            w=m-2d+2a,\qquad l=r+a-1.                          \tag{7}
$$
The component incidence graph is a tree and the cycle bound for
$M_0,M_1$ is sharp. In the connected $A,B$ case, each $M_0,M_1$
component has just one $K$ cycle and its own cycle incidence graph
is a tree.

Write $B'=A B A^{-1}$. When (7) holds, every $K$-constant rational
vector is the sum of an $M_0,M_1$ component vector and an $A,B$
component vector, by dimensions and connectedness. On this space
replace $x_{Ti}$ in $R$ by $x_{AB i}$. The resulting operator
agrees with $R$ on the first summand and kills the second.
If the abelian rank is zero, its kernel is therefore precisely
the $A,B$ component vectors. Every vector constant on $B,B'$
components belongs to this kernel, since $K=B'B^{-1}$ and
$x_{AB i}=x_{B'A i}=x_{Ai}$. Thus $B,B'$ have the same components
as $A,B$. Their cycle bound is sharp by (7).

Conversely suppose $\det N\ne0$. If $x$ is rational and constant
on $B,B'$ components, $x_i$ and $x_{Ai}$ are both constant on $B$
cycles. Their difference sums to zero over each $A$ cycle, so it
vanishes by nonsingularity of $N$. Again the components of $B,B'$
are those of $A,B$. Applying the cycle bound to $B,B'$ gives
$w\le m-2d+2a$ while (6) gives the reverse. Thus (7) and the same
component and sharpness properties follow in this case too.

## Positive words and the role of the extra relation

Under these common properties there is an exact group calculation
after **imposing $t=1$ and leaving out (3)**. The result has a
letter $\lambda$ per $A$ cycle, with one positive product equal
to one in the forward order of each $B$ cycle.

Indeed $y_i=x_i^{-1}$ by (5), and $x$ is constant on $M_0,M_1$
components, with $x_o=1$. On $K$-constant assignments one has
$x_{B i}=x_{B'i}$ and $x_{BA i}=x_{AB i}$. Hence (2) amounts to
$$
         \lambda_i=x_i x_{Bi}^{-1}\quad
                              \text{constant on }A\text{ cycles}.
$$
The equality $\lambda_i=\lambda_{Ai}$ is equivalent to
$x_i^{-1}x_{Ai}=x_{Bi}^{-1}x_{BA i}$, giving the other equation
as well. The products on $B$ cycles telescope.

Conversely the positive products also hold on $B'$ cycles because
$\lambda_{Ai}=\lambda_i$. They determine values $x_i$ with
$$
                x_i x_{B i}^{-1}=x_i x_{B' i}^{-1}=\lambda_i
$$
uniquely up to a common right multiplier per $A,B$ component.
Here are details of the integration. Use one vertex per $K$ cycle
and one arrow $[i]\to[B i]$ labelled $\lambda_i$, where brackets
denote cycles. Its two families of directed circuits read the $B$
and $B'$ cycles because $[B i]=[B'i]$. The underlying graph has
$a$ components. Normalize the labels to one on a spanning forest
by vertex potentials. There remain $m-w+a=2d-a$ arrows. The
incidence of the two circuit families on these remaining arrows
is connected in each component. Indeed a proper cut of the
circuit incidence graph before removal has a nonempty set of
crossing arrows. These arrows have even degree at each vertex of
the arrow graph, by summing the selected circuits modulo two.
They cannot all be in the spanning forest. Thus the remaining
incidence graph is a forest with one tree per component, and its
leaf circuits force each remaining normalized label to one.
This gives the required potentials over any group. Finally adjust
the right multipliers so that $x$ is constant on each $M_0,M_1$
component and $x_o=1$. This is unique by propagation on the tree
of (6), starting with the edge containing $o$. Each step assigns
either a common component value or a right multiplier. This
construction and the forward substitution are inverse.

In particular over abelian groups this calculation applies to the
actual (3), which says exactly $t=1$. It proves the theorem, since
the abelian presentation has relation matrix $N$ and either
rational rank zero or nonsingularity of $N$ sufficed to justify
the calculation.

For general groups, imposing $t=1$ **in addition to** (3) gives
the positive presentation with one further relation. Choosing
$j=0$, this relation is
$$
              \prod_{i=o,To,\ldots,T^{m-1}o}\lambda_i=1.
$$
In fact $x_i^{-1}x_{Ai}=x_i^{-1}\lambda_i x_{Ti}$, so this follows
by telescoping. Triviality of this further quotient is necessary
for a pass. Unimodularity alone or triviality after imposing $t=1$
has not been shown sufficient for the original nonabelian test.

[Checks of the shifted matching, words, component counts and positive integration](verify_opposite_register_layers.py)
