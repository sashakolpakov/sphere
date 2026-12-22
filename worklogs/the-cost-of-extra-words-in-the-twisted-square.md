# The cost of extra words in the twisted square

Use the [three-block action](one-alternating-identity-in-three-imprimitive-blocks.md).
Fix the numerical full cycle $L$ on $t$ sheets. The coefficients
$Y,Z$ are prefixes of $L$ in transposition length. The unknown
permutation $S$ satisfies
$$
               S^2=Y S Z .
$$
Write $c$ for cycle count and $o$ for joint orbit count. Use the
square rows on the letters $x_i$ and the additional rows
$$
 \begin{aligned}
       x_i x_{Si}&=x_{Zi},\\
       \prod_{i\text{ along }I}x_i&=1
          &&(I\text{ a cycle of }W=Z^{-1}L Y^{-1} S).
 \end{aligned}                                                     \tag{1}
$$
A pass here requires only zero nullity over the rationals.

There are at most $C^t$ passes with **$Y=Z$**, including all
cycle types, even counting the possible common coefficients.
More generally an additive solution of the square rows is called
a gradient if $x_i=w_{Si}-w_i$ for $w$ constant on the joint
orbits of $Y,Z$. Write
$$
 j=o(Y,Z,S),\quad h=o(Y,Z),\quad m=cY,\quad
 D=Z^{-1}S,\quad E=Z^{-1}L Y^{-1} Z,\quad b=o(D,E).
$$
Let $\beta$ be the dimension of the square solutions modulo
gradients, **before** imposing the additional rows. Then
$$
 \boxed{\ \beta+(m+1-j-b)+2g=m-h-\ell\ },                         \tag{2}
$$
where all terms on the left are nonnegative,
$2g=t+2b-cD-cE-cW$ and $\ell\ge0$ measures the unused rank
in the additional rows, defined below. In particular if
$Z\le Y$, every square solution must already be a gradient.
The additional rows can then remove exactly $cY-j$ dimensions.

## Rank on the sheets

Gradients satisfy the square since $S^2=Y S Z$. Their dimension
is $h-j$. Also $W=ED$, $S^2 D S^{-2}=Y$ and $cE=t+1-m$
by $Y\le L$. For any solution of the square put $a_i=x_{Zi}$.
Then
$$
                      x_i=a_i-a_{D i} .
$$
Thus every $D$ cycle has zero sum. Summing the additional rows
over each joint orbit of $D,E$ gives zero automatically.
Their rank on the square solutions is at most
$$
                      cW-b=b-1-2g .
$$
The cycle inequality on the pair $D,E$ gives $g\ge0$.
At a pass the rank on the square solutions equals their dimension
$h-j+\beta$. Define $\ell=(cW-b)-(h-j+\beta)$.

Use the bipartite graph on the $j$ orbits of $Y,Z,S$ and the
$b$ orbits of $D,E$, with one edge per $D$ cycle. There are
$m$ edges. The graph is connected since the joint group contains
$L=Z E Z^{-1}Y$. Hence $m+1-j-b$ is its nonnegative cycle rank.
Substitution gives (2). In particular $h=m$ forces this graph
to be a tree, forces $D,E$ to be plane in product convention on
every orbit and gives $\beta=\ell=0$.

## The price of identifying the cycles

Let $a_k$ bound the number of transitive triples $(Y,Z,S)$ up
to simultaneous conjugacy on $k$ sheets allowed as individual
components. With $m-h=\delta$ the total count is at most
$$
            C^t t^{4\delta}
             \max_{k_1+\cdots+k_j=t}\prod_{i=1}^j a_{k_i}.         \tag{3}
$$
Use the bipartite graph above and root a spanning tree in it.
At each vertex on the first side record the indicated transitive
triple. On the other side record a transitive pair $D,E$.
For such a pair on $l$ sheets apply the
[two-tree code for an identity](one-alternating-identity-in-three-imprimitive-blocks.md#counting-short-alternating-identities)
to the three factors $E,D,W^{-1}$, padding with identities if
desired. The excess there is $2g_i$ for the restriction to this
component. It costs at most $C_0^l l^{8g_i}$ choices up to renaming,
omitting the last origin for a numerical order. Indeed any full
cycle obtained from the first tree can be taken as the naming
order. The $g_i$ sum to $g$.

Order the rooted tree by the local orders of the $D$ cycles
in the chosen representatives. Mark the parent cycle and the
child cycles on each side. This costs bounded bits per site,
including the choice of rooted ordered tree and the sizes along
the traversal. Give the component records **in traversal order**.
There are $m+1-j-b$ edges off this tree, paired at cost at most
$t^{m+1-j-b}$. Each identified cycle costs only one phase since
both records prescribe $D$. The product of all cycle lengths
is at most $2^t$. Now the triple and $E$ recover $L$, and
returning to numerical $L$ costs at most $t$ origins.
Use (2) to obtain (3).

## Equal coefficients

Suppose $Y=Z$. On a single transitive component of $Y,S$ put
$$
                    J=S Y,\qquad J^2=S^3.
$$
This common power is central. Its cycles all have the same
size $r$ by transitivity. On the $d$ cycles use bars for the
induced permutations. Thus $\bar J^2=\bar S^3=1$ and
$\bar Y=\bar S^{-1}\bar J$. We claim
$$
                c\bar S+c\bar J+c\bar Y=d+2.                     \tag{4}
$$

Indeed (2) says every rational square solution on this component
is a gradient. To see it on one component extend by zero to the
others. On the $d$ names put additive labels $u_i$ on the arrows
of $\bar S$ and zero on $\bar Y$. Give the composite
$\bar J=\bar S\bar Y$ its induced labels $u_{\bar Y i}$.
Require zero sum along each cycle of $\bar S$ and each cycle of
$\bar J$. This gives a space of dimension at least
$d+1-c\bar S-c\bar J$ since the totals agree.

The labelled cube and square respectively now have zero labels,
so cancellation in $J^2=S^3$ gives the labelled square equation
on the quotient. Pulling these labels back gives a square
solution on the original component, hence a gradient. Average
its potential on each central cycle, which respects both
permutations and recovers $u$ as a gradient on the $d$ names.
The dimension of those gradients is $c\bar Y-1$ by transitivity.
Comparison proves the lower inequality in (4). The opposite one
is the permutation cycle inequality.

Consequently the connected pair $\bar S,\bar J$ has an exponential
code in $d$ by the preceding argument with zero excess, using
$\bar S^{-1},\bar J$ as the factors. Number the sites within
each central cycle in its own cyclic order. Each arrow of the two
permutations on the quotient lifts by a cyclic shift since it
commutes with the common power. This costs at most $r^{2d}$
choices, exponential in $rd$. Together with $\bar Y=\bar S^{-1}\bar J$
and $Y=S^{-1}J$, this bounds $a_k$ exponentially for $k=rd$,
including the choice of $r$. Formula (3) at $\delta=0$ proves
the asserted exponential bound.

[Checks of the rank identity, gradient spaces and quotient](verify_extra_word_ranks.py).
