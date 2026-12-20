# Projecting two gap words through arbitrary cuts

Fix a permutation $t_1,\ldots,t_m$ of $1,\ldots,m$, with $m\ge2$.
The [two gap calculation](two-gap-products-at-a-shuffle-in-the-free-mother.md)
can start with the time words of the **final** order. Then it works
for every splitting of the value interval, even when an earlier
interleaving has already separated the ends of a switch. Only the
final time words and one product per consecutive pair of values
enter the price.

## Orders of multiplication

Use the [permutation crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
in the free mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$.
Write $x_i$ for the label on the time edge between positions
$i$ and $i+1$, oriented from the smaller to the larger **value**.
The $x_i$ form a free basis of rank $m-1$. In the crossing test
the time labels in forward time are consequently
$$
                  z_i=x_i^{\operatorname{sign}(t_{i+1}-t_i)} .
$$
The crossing word $q_k$ uses the crossing $z_i$ in **decreasing**
time order between the two positions of $k,k+1$. Orient the
result from $k$ to $k+1$, writing $y_k=q_k$ if $k$ comes first
and $y_k=q_k^{-1}$ otherwise. These conventions agree with the
[arbitrary interleaving formulas](arbitrary-cuts-in-the-permutation-crossing-test.md).

Restrict time order to the positions whose values lie in a
nonempty integer interval $I$. Keep the original time indices.
For consecutive surviving positions $a<b$, set
$$
 \begin{aligned}
 D_I(a,b)&=\prod_{\substack{a<i<b\\t_i<\min I}}^{\text{increasing }i}
                              x_{i-1} x_i^{-1},\\
 C_I(a,b)&=\prod_{\substack{a<i<b\\t_i>\max I}}^{\text{increasing }i}
                              x_{i-1}^{-1}x_i .
 \end{aligned}                                                    \tag{1}
$$
The identities of words below hold in any group. The basis
hypothesis is used to apply the counting test.

On every gap the words determine each other by
$$
                  D_I(a,b)=x_a C_I(a,b) x_{b-1}^{-1}.             \tag{2}
$$
Indeed the interior indices partition into those below and
above $I$. For $a<i<b$ put $\delta_i=1$ below and $0$ above.
Set $\delta_a=\delta_b=0$. Expanding $D_I$ in increasing time
combines the two powers at each interior time edge and gives
$$
              \prod_{i=a}^{b-1} x_i^{\delta_{i+1}-\delta_i}
$$
in increasing order. Expanding $C_I$ in the same order gives
the same formula with the endpoint indicators set to one,
because its interior exponents come from the complementary
indicators and the opposite signs. This proves (2), including
$b=a+1$ when both products in (1) are empty.

## Projecting either way

Start with $D=C=1$ on each gap in the full permutation. Split
$I$ into adjacent lower and higher intervals $L,H$. For a gap
$a<b$ in a child let $a=i_0<i_1<\cdots<i_r=b$ be the complete
list of positions of $I$ in that stretch. Then
$$
 \begin{aligned}
 D_L(a,b)&=\prod_{j=0}^{r-1} D_I(i_j,i_{j+1}),&
 C_L(a,b)&=x_a^{-1} D_L(a,b) x_{b-1},\\
 C_H(a,b)&=\prod_{j=0}^{r-1} C_I(i_j,i_{j+1}),&
 D_H(a,b)&=x_a C_H(a,b) x_{b-1}^{-1}.
 \end{aligned}                                                    \tag{3}
$$
Use the appropriate line for the child, multiplying in increasing
$j$. For $L$, none of the newly removed positions belongs to
the lower set in (1). For $H$ none belongs to the upper set.
This proves both product formulas, and (2) supplies the other
coordinate. The products include **both boundary gaps** of a
removed run. Their contributions can be nontrivial when earlier
cuts have already intervened there. For an inherited adjacency
in the projection, $r=1$ and both words stay unchanged.

These equations agree with (1) regardless of the sequence of
restrictions. In particular one can project to each $[k,k+1]$
separately. One fixed binary tree need not contain all those
overlapping intervals as nodes.

## Recovering the crossings

Write $D_k,C_k$ for the unique gap of $[k,k+1]$, with $a<b$
the time positions of those two values. Then
$$
\begin{array}{c|cc}
 &\multicolumn{2}{c}{y_k}\\\hline
 t_a=k   &D_k^{-1}x_a&x_{b-1}C_k^{-1}\\
 t_a=k+1 &D_k x_{b-1}&x_a C_k
\end{array}                                                       \tag{4}
$$
For the sign check set $\eta_i=\mathbf 1_{t_i\le k}$ on
$a\le i\le b$. The forward time step crossing upwards at $i$
contributes $x_i$, a downward crossing contributes $x_i^{-1}$,
and a noncrossing contributes one. Inverting the decreasing-order
product in the crossing test therefore gives
$$
 q_k^{-1}=\prod_{i=a}^{b-1}x_i^{\eta_{i+1}-\eta_i}
         =x_a^{-\eta_a}D_k x_{b-1}^{\eta_b}
$$
in increasing order. In the interior $\eta_i=\delta_i$, since
neither $k$ nor $k+1$ occurs there. Inverting this last expression
when $k$ comes first gives the first column of (4). Equation
(2) gives the second.

One can also obtain all $m-1$ outputs in a **single** binary
tree of cuts. At the node splitting $I$ between $k$ and $k+1$,
write $a=i_0<\cdots<i_r=b$ for the positions of $I$ from one
endpoint to the other. Form $D_k$ by multiplying the
$D_I(i_j,i_{j+1})$ in order, inserting $x_{i_j-1}x_{i_j}^{-1}$
at each intermediate position $i_j$ in $L$, between its two
adjacent gap words. For $C_k$ take the $C_I$ words, inserting
$x_{i_j-1}^{-1}x_{i_j}$ at each intermediate position in $H$.
Indeed the interior $L$ positions have values below $k$, the
interior $H$ positions have values above $k+1$, and the other
omitted positions were already counted in (1). The split
separating each pair of consecutive values is unique. Thus
each node can emit its one value word by (4) before sending
the gap words (3) to its two children.

## Prices

Use reduced lengths in any common basis. Put
$$
 X=\sum_i |x_i|,\quad Y=\sum_k|y_k|,\quad
 M=\sum_k\min(|D_k|,|C_k|).
$$
For all $D_k$ the correcting time edge in (4) is incident with
the position of $k$. For all $C_k$ it is incident with the
position of $k+1$. Thus each time edge occurs at most twice in
either fixed column. If the column is chosen separately at each
$k$ the multiplicity is at most four. The triangle inequality
now gives
$$
 \left|\sum_k |D_k|-Y\right|\le2X,\qquad
 \left|\sum_k |C_k|-Y\right|\le2X,\qquad
              X+M\le3(X+Y),\qquad X+Y\le5(X+M).
$$
In particular the number of permutations admitting $X+M\le b$
is at most $K^b\sum_{1\le j\le Kb} S_{4j}$ for an absolute $K$,
by the direct crossing price $X+Y$. No intermediate gap
length is charged. The comparison is with the direct price,
and makes no claim about the minimum with additional endpoint
gauges.

## The single-use case

For the [single-use construction](two-gap-products-at-a-shuffle-in-the-free-mother.md)
write the runs at one node as $L_0H_0\cdots L_sH_s$. Here all
switches survive as actual adjacencies in the final order, so
their two gap words are trivial. Denote the final oriented
switch labels by $p_j$ between $L_j,H_j$ and $r_j$ between
$H_j,L_{j+1}$. On projecting across $H_j$ the product of
the internal $D$ words is $d_j$, and (3) gives
$g_j=p_j^{-1}d_j r_j$ for the new $C$ word. Across $L_{j+1}$
the product of the internal $C$ words is $c_j$, and the new
$D$ word is $h_j=r_j c_j p_{j+1}^{-1}$. These are exactly the
two inverse equations in that construction. Each cut pair now
has consecutive values and increasing time order, so (4) gives
its label as $d_j^{-1}p_j$ in $L$ or $p_{j+1}c_j^{-1}$ in $H$.

For $s>0$ the central pair occurs in descending time order.
Write $a$ for the position of $\min H$, $b$ for that of
$\max L$ and $u=a-1$ for the last position of $L_0$.
The product of the projected $C$ words along $L$ from $u$
to $b$ is $\prod_{j<s}g_j c_j$. Its upper omitted sites are
exactly the upper omitted sites of the central gap, together
with $a$. Hence by (1) it equals $x_u^{-1} x_a C_{\max L}$.
As $x_u=p_0$, the central label in (4) is
$p_0\prod_{j<s}g_j c_j$. For $s=0$ the two sites are neighbours
and the central label is simply $p_0$.

[Checks of repeated cuts, both orientations, costs and the single-use formulas](verify_projected_gap_words.py)
