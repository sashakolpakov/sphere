# Two gap products at a shuffle in the free mother

There is a direct calculation for the [sparse shuffles](ancestor-products-for-sparse-shuffles-in-the-free-mother.md)
that permits unrestricted changes of basis. At each split it keeps two
words per gap. Each is passed unchanged inside runs. Between runs
the new pair contains **one whole product from the other child and
one free generator**. A prefix comparison between the two lists of
generators is part of the price.

## Recursion

Keep the order $L_0 H_0 \cdots L_k H_k$ and the rule that only
unused pairs can be cut. Start at the root with two identity words
$(D,C)$ on every gap between consecutive time positions. For $0\le j<k$
write
$$
         d_j=\prod_{\text{inside }H_j}D,\qquad
         c_j=\prod_{\text{inside }L_{j+1}} C                  \tag{1}
$$
in increasing time order. Products use only internal gaps of
the indicated runs. At this node choose independent generators
$$
                         p_0,\quad g_j,h_j\ (0\le j<k).
$$
In each child retain the two words on every internal gap of every
one of its runs. Assign the new gaps as follows.

| New gap | $D$ | $C$ |
|---|---|---|
| $L_j$ to $L_{j+1}$ | $d_j$ | $g_j$ |
| $H_j$ to $H_{j+1}$ | $h_j$ | $c_j$ |

Compute the words
$$
           r_j=d_j^{-1} p_j g_j,\qquad
           p_{j+1}=h_j^{-1}r_j c_j.                             \tag{2}
$$
Use an additional generator at every ultimately uncut leaf. The
total rank is $m-1$ on $m$ entries. Work in any common free basis.
The following is the exact list of final crossing words assigned
to the node, oriented from smaller to larger as in the earlier test.

| Kind | Words |
|---|---|
| Time switches | $p_0,\ldots,p_k,\ r_0,\ldots,r_{k-1}$ |
| Value edges inside cut pairs | $d_j^{-1}p_j,\ p_{j+1} c_j^{-1}$ for $j<k$ |
| Central value edge | $p_0\prod_{j<k}g_j c_j$ |

Each ultimately uncut leaf uses its generator on both edges.
This calculation needs only ordered products. In particular it makes
no assumption about a median, tree of attachments or separation
of alphabets.


## Verification

Use the strict ancestor words $U(x)$ and $T(x)$ on a position $x$,
the products of the $V$ and $W$ letters respectively, in root
to node order in the [ancestor formula](ancestor-products-for-sparse-shuffles-in-the-free-mother.md#assigning-the-words).
On the gap from $x$ to $y$ put
$$
                   (D,C)=(U(x)U(y)^{-1},T(x)T(y)^{-1}).
$$
At the root the words are trivial. On passing to $H_j$ only $U$
changes, by appending $V_j$. On passing to $L_j$ only $T$
changes, by appending $W_j$. This proves inheritance within a
run. Both $U,T$ agree across each switch at the present node,
because its ends stay adjacent in every strict ancestor.

Write $U_j^-,U_j^+$ for the first and last values of $U$ in
$H_j$, and $T_j^-,T_j^+$ for the corresponding $T$ values in
$L_j$. Then
$$
        d_j=U_j^-(U_j^+)^{-1},\qquad
        c_j=T_{j+1}^-(T_{j+1}^+)^{-1}.
$$
Consequently across the gap just created in $L$ the $D$ word
is $d_j$, and in $H$ the $C$ word is $c_j$. Call the other two
words $g_j,h_j$, respectively. Thus
$$
 \begin{aligned}
      g_j &=T_j^+ W_j W_{j+1}^{-1}(T_{j+1}^-)^{-1},\\
      h_j &=U_j^+ V_j V_{j+1}^{-1}(U_{j+1}^-)^{-1}.
 \end{aligned}
$$
Here and below $P$ denotes the original local central letter.
The **final** oriented switch words are
$$
 \begin{aligned}
       p_j&=U_j^- V_j P W_j^{-1}(T_j^+)^{-1},\\
       r_j&=U_j^+ V_j P W_{j+1}^{-1}(T_{j+1}^-)^{-1}.
 \end{aligned}
$$
Multiplication proves (2). For the lower cut's value word the
larger endpoint is adjacent to the end of $H_j$, replacing
$U_j^-$ by $U_j^+$ in $p_j$. For the higher cut the smaller
endpoint is adjacent to the start of $L_{j+1}$, replacing
$T_{j+1}^+$ by $T_{j+1}^-$ in $p_{j+1}$. Finally the central
edge has word $U_0^- V_0 P W_k^{-1}(T_k^+)^{-1}$, exactly
the stated product after telescoping.

All $d_j,c_j$ use only generators from strict ancestors.
At each node the substitution (2) and its inverse
$$
                  g_j=p_j^{-1} d_j r_j,\qquad
                  h_j=r_j c_j p_{j+1}^{-1}
$$
identify the parameters bijectively with its time words, given
the earlier ones. Since the time words form a basis, this proves
the asserted independence and allows any choice of their common
metric. The leaf generators here are the final time words of the
uncut leaves. Neither they nor any descendant letters enter an
earlier formula.


## Separating the prefix charge

Put
$$
          A_i=\prod_{0\le j<i} d_j h_j,\qquad
          B_i=\prod_{0\le j<i} g_j c_j .
$$
Equation (2) gives $p_i=A_i^{-1} p_0 B_i$. A price equivalent up
to absolute factors to the sum of all crossing lengths is the
sum of the uncut leaf lengths and, over all internal nodes, of
$$
  \sum_{j<k}(|d_j|+|c_j|+|g_j|+|h_j|)
       +\sum_{i=0}^k|A_i^{-1}p_0 B_i|.                          \tag{3}
$$
Indeed the table and (2) bound all the crossing lengths by a
constant times (3), using $|p_0 B_k|\le |p_0|+\sum(|g_j|+|c_j|)$.
For the converse use the time and cut value words to recover
each $d_j,c_j$ with two factors. The inverse of (2) then recovers
$g_j,h_j$, with bounded total multiplicity even at the ends.

There is also a sufficient estimate with no exposed prefix sum.
In place of $g_j,h_j$ prescribe
$$
         \alpha_j=g_j c_j,\qquad \beta_j=d_j h_j.
$$
These are independent generators by substitution in ancestor
order. In a common basis take all the successive nonempty
prefix products of each local $\alpha$ list and each local
$\beta$ list as unit letters, together with the $p_0$ and
uncut leaves. Successive differences recover the two lists.
This gives $|p_i|\le3$ and
$$
              |g_j|\le 2+|c_j|,\qquad |h_j|\le2+|d_j|.
$$
In this basis only the products (1) require an estimate beyond
linear cost. More generally (3) allows cancellation across
the two prefixes even when each has large length.

At total price (3) including leaves at most $b$ the number
of distinct orders is at most $K^b\sum_{1\le l\le Kb}S_{4l}$
by the [crossing comparison for the six-return mother](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md).
In using this inequality the parameter choices are witnesses
for an order, with no separate contribution to its count.

[Checks against the crossing definition, both parameter changes and the prefix charge](verify_shuffle_gap_products.py)
