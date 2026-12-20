# Two prefixes and three cubes in the conjugation mother

Here is a specialization of the [three conjugations](four-coefficients-from-exchanging-all-paired-products.md#three-conjugations).
Compose permutations rightmost first. Write $c$ for cycle count
and $V\preceq G$ for a prefix in transposition distance. For a
full order $G$ on $m$ names, this means
$c(V)+c(V^{-1}G)=m+1$. Equivalently $V$ consists of noncrossing
cycles in their induced orders.

## A free choice of the second order

Take permutations $S,U,T$ on $m$ names satisfying
$$
 U^3=1,\qquad G=SU\ \text{full},\qquad T\preceq G,\qquad
 c(T^{-1}S^2)+c(TU^{-1}S)=m+1 .                                 \tag{1}
$$
Use one letter $p_i$ per name. The exact group test is
$$
 y_i=p_{U i}^{-1}p_{U^{-1}i}^{-1},\qquad
 p_i=y_{S^{-1}T i}^{-1}y_{T i}^{-1}y_i.                        \tag{2}
$$
In particular the second order $T$ can move letters in the
middle of the relations. For group order $d<\infty$ the number
up to simultaneous renaming is at most
$$
                       K^m (288md)^d S_{576md}                  \tag{3}
$$
for an absolute $K$.

On two banks $R_i,L_i$ take three matchings and a permutation.
Specify a matching on the $R$ bank and extend by involutivity.
$$
 \begin{array}{c|cc}
     & R_i & L_i\\\hline
     B & L_{G i} &\\
     Q & L_i &\\
     Y & L_{S i} &\\
     D & L_{T i} & R_{T G^{-1} i}
 \end{array}
$$
Then $D B D^{-1}=Q$. The square of $D$ on $R$ is $T G^{-1} T$,
a full cycle. In fact $T$ and $N=T^{-1}G$ are jointly transitive
and $c(T)+c(N)=m+1$. Their cycle incidence graph, one edge per
name, is a tree. Hence $T N^{-1}$ is full, by removing leaf
edges or by the permutation pair inequality.

Use the coefficient $C=D B$ and put
$$
          X=Y B Y,\qquad Z=Y C Y,\qquad A=Z X Z^{-1}.
$$
The matching product $Y B$ acts by $U$ on $R$ and has cube one
on both banks. Hence $Y=X B X$ and $A=Y Q Y$ numerically.
These are precisely the three conjugations. The coefficients
are transitive since they generate $D$. The last coefficient
word $A B^{-1} C^{-1}=A D^{-1}$ has the two cycle counts
of the last equation of (1). Indeed $A R_i=L_{S^2 i}$, so
$D^{-1}A$ uses $T^{-1}S^2$ and $G T^{-1} S^{-2}$, the latter
having the count of $T G^{-1} S^2=T U^{-1} S$. Also $C$ has
$m+1$ cycles by $T\preceq G$. This gives exactly the required
coefficient equality.

For labels start with an unknown labelled matching $X$ and use
the labelled definitions $Y=X B X$, $Z=Y C Y$. Write $P=X B$,
so the numerical permutation of $P$ on $R$ is $U^{-1}$.
Write $p_i$ for its outgoing label at $R_i$. These are precisely
the independent matching letters, as $B$ interchanges the banks
and each $X$ pair does too. Write $y_i$ for the label of $Y$ at
$R_i$. Since $Y=P^2 B$, its label at $B R_i$ gives
$y_{U i}^{-1}=p_i p_{U^{-1}i}$, as in (2).

The labelled identity $Y X Y=P^3 B$ transforms $A=Z X Z^{-1}$
into
$$
                      Y A Y=D B P^3 D^{-1}.
$$
Both sides are labelled matchings over $Q$. At $D R_i$ the
left label is $y_{S^{-1}T i}^{-1}y_{T i}^{-1}$ and the right
label is $p_i p_{U^{-1}i}p_{U i}=p_i y_i^{-1}$. This yields
precisely the remaining rows in (2), one per $Q$ pair. The
cube of $P$ has only been set to one as a permutation.

To recover, mark the two banks, form $D=C B$ and $Q=D B D^{-1}$,
and use $Q$ to identify the name sets. Then $B,Y,D$ on $R$
give $G,S,T$ and hence $U$. This proves (3).

## Splitting the product links into two colors

Let $\sigma$ be a full cycle on $n>0$ indices. Take $\beta$
such that the links
$$
                            o_i\longleftrightarrow e_{\beta i}
$$
can be colored red and blue, separately noncrossing in the order
of pairs $(e_i,o_i)$ around $\sigma$. Use any such coloring.
The numerical requirement on a permutation $\pi$ is just
$$
             \pi^3=(\beta\pi)^3=(\sigma\pi)^3=1 .                \tag{4}
$$
Write $\rho=\beta\pi$, $\omega=\sigma\pi$.

Here are all the inputs to the nonabelian test (2) for these
choices. Write $F$ for the full order of the $e,o$ positions
and $M$ for the matching $e_i\leftrightarrow o_i$. Use $P$ locally
for the permutation acting by $\pi$ on $o$ and $\rho$ on $e$.
On $m=4n$ names take
$$
 \begin{array}{c|cc}
      &a_j&b_j\\\hline
    G & b_j & a_{F j}\\
    S & b_{P j} & a_{M P^{-1}j}\\
    U & a_{P^{-1}j} & b_{P M F j}
 \end{array}
$$
Then $G=S U$ and $U^3=1$. Indeed $M F$ acts by $\sigma$ on
$o$ and fixes $e$. The square of $S$ pairs $a_{e_i}$ to $a_{o_i}$
and $b_{o_i}$ to $b_{e_{\beta i}}$. Use the given colors on
the $b$ links, and color each $a$ link opposite to the $b$ link
at $b_{e_i}$. This is the only $b$ link crossing that $a$ link,
since $b_{e_i}$ is the sole intervening position in $G$.
Thus $S^2=T N$ with $T$ the red and $N$ the blue matching,
both fixing unused sites and both prefixes of $G$. They have
disjoint supports, so
$$
           c(T^{-1} S^2)+c(T G^{-1} S^2)
                   =c(N)+c(G^{-1}N)=m+1 .
$$
This proves (1). The second row of (2) is simply
$$
   p_i=\begin{cases}
     y_{S i}^{-1} y_{S^2 i}^{-1} y_i & i\text{ on a red link},\\
     y_{S^{-1} i}^{-1} & i\text{ on a blue link}.
   \end{cases}
$$
Marking the four roles along $G$ recovers the indices,
$\sigma,\pi,\rho$, hence $\beta$, and the colors. The loss
over (3) is at most exponential in $n$.

For example one can partition the $\sigma$ order into consecutive
blocks of four with optional singletons. On each block use
$\beta=(1\ 3)(2\ 4)$ in local numbering, putting the two
directions of the first transposition in one color and those
of the second in the other. More generally on any even block
one can take the inverse cyclic shift, coloring alternating
destinations differently. Indeed successive links of this
backward shift cross only at consecutive destinations cyclically.
A two-site block has nested links. All these choices combine
on disjoint consecutive blocks.

## The exact quotient on the three cube actions

In this two-color construction impose $p_i=y_i$ in (2).
This gives exactly one letter $x_i$ on each original index and
the following relations for each of three permutations.
$$
       x_i x_{W i} x_{W^2 i}=1,\qquad
                         W\in\{\pi,\rho,\omega\}.           \tag{5}
$$
The list is taken with multiplicities, using one row per cycle.
A fixed site gives a cube. In fact the second row of (2) now
means $p_{S i}=p_i^{-1}$. Write $x_i=p_{a_{o_i}}$. Then
$p_{a_{e_i}}=x_i$ and $p_{b_{P j}}=p_{a_j}^{-1}$. The
first row of (2) reads $p_i p_{U^{-1}i} p_{U i}=1$. On the
$a_o,a_e$ roles this gives the orientations $\pi,\rho$.
On $b_{P e_i},b_{P o_i}$ it gives $\rho,\omega$, by
transporting $P M F$ back by $P$. This proves (5).

Consequently the full group always maps onto $C_3$ by taking
all $x_i$ equal to its generator. For the full group to be
finite, **exactly three sites in total must be fixed** in the
three systems, counting multiplicities. Furthermore each pair
of the three systems must be transitive.

To see this, let $f$ be the total fixed count. Additive rational
solutions of (5) satisfy the orbit sums. The $n+2f/3$ rows have
at least two dependencies, comparing their totals across the
three systems. Use the fixed-site sum once rather than three
times here. Finiteness forces $f\ge3$. If two systems have $o$
joint orbits, there are $o$ such comparisons between them, and
one further comparison using the third, even if some systems
coincide.

For the reverse bound take a primitive complex cube root $\zeta$
and send $x_i$ to the affine map $v\mapsto\zeta v+a_i$. Each
nonfixed cycle gives one homogeneous linear constraint
$a_i+\zeta a_{W i}+\zeta^2 a_{W^2 i}=0$, and fixed cycles
give none. A finite image requires all $a_i$ to be the same,
since a pair of distinct maps gives a nonzero translation by
composing one with the other's inverse. Thus at least $n-1$
constraints are necessary, and their count is $n-f/3$. This
gives $f\le3$ and forces $o=1$ above. Both rank tests concern
a quotient. The test for the full group remains (2).

[Verification of the three conjugations, signs, two-color charts and quotient](verify_three_cube_prefixes.py)
