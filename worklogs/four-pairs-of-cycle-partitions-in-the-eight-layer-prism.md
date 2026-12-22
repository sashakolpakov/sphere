# Four pairs of cycle partitions in the eight-layer prism

Use rightmost-first permutation products and group words written
from left to right. Write $c(P)$ for cycle count, $|P|=n-c(P)$
on $n$ names, and $P\le R$ if $|P|+|P^{-1}R|=|R|$.

Here is an exact group reduction for **mixed** steps of the
[eight-layer test](two-orders-determined-by-the-eight-layer-prism.md).
A special choice of its four pairs realizes every contracted
three-generator pass on $n$ names inside eight layers on $2n$
names. In particular the exponential bound for these eight layers
is equivalent to the exponential bound in the contracted free
mother. Each pass of the latter is recoverable by choosing one of
the two shores.

## Two pairs at each step

Take four [matching layers](matching-layers-in-the-prism.md)
alternating with four full cycles, written $M_i,L_i$ for
$i=0,1,2,3$. Identify their two shores by $M_0$. Write
$m_i$ for the bijection of $M_i$ from the first shore to the
second, and $x_i,y_i$ for the two restrictions of $M_i L_i$.
Thus $m_0=m_4=1$. Use also
$$
             v_i=m_i x_i m_{i+1}^{-1},\qquad
             w_i=m_i^{-1} y_i m_{i+1}.
$$
For a pass, each of the lists $x,y,v,w$ has product one in
increasing order, generates transitively, and has total length
$2(n-1)$. These are the two pairs of restrictions in the
eight-layer test. The two lengths at each adjacency obey
$$
              |x_i|+|y_i|=|v_i|+|w_i|=n-1.                      \tag{1}
$$
We apply the reduction assuming these conditions. Connectivity
of the union of matchings need not be imposed separately.

On second-shore names define
$$
 R_i=m_i x_i m_i^{-1}y_i,\qquad D_i=m_{i+1}m_i^{-1}.
$$
The first permutation is the two-step return of $L_i$ on this
shore, so is full. We have
$$
  y_i,v_i\le R_i,\quad D_i=v_i^{-1}R_i y_i^{-1},\qquad
  m_i x_i m_i^{-1}=R_i y_i^{-1},\quad
  m_i w_i m_i^{-1}=y_i D_i.                                    \tag{2}
$$
Indeed $R_i v_i^{-1}$ is conjugate to $y_i D_i$ by
$R_i y_i^{-1}$. This proves the prefixes by (1). Conversely,
given $y_i,v_i$ with these two prefixes of a full $R_i$,
(2) defines successive $m_i$, then $x_i,w_i$, and gives (1).
When $m_4=1$ the product of $x$ equals that of $v$ and the
product of $w$ equals that of $y$. To recover $L_i$, multiply
the permutation with restrictions $x_i,y_i$ on the left by $M_i$.

## The reduced group equations

For every group take functions $u_i$ constant on $x_i$ cycles
and $t_i$ constant on $w_i$ cycles. Impose
$$
\begin{aligned}
 K(s)&=u_i(s)t_i(s)^{-1} &&\text{independent of }i,\\
 1&=\prod_{i=0}^3
       u_i(m_i^{-1}j)u_i(m_{i+1}^{-1}j)^{-1} &&\text{for each }j.
\end{aligned}                                                    \tag{3}
$$
The exact test is that all $u_i,t_i$ are constant functions.
In particular the first line uses just the four incidence graphs
of the cycle partitions of $x_i,w_i$.

Here is the product integration used for this assertion.
Suppose $p_0,\ldots,p_3$ generate transitively, have product one
and total length $2(n-1)$. Put $P_i=p_0\cdots p_{i-1}$. If
$$
        \prod_{i=0}^3 g_i(P_i^{-1}j)g_i(P_{i+1}^{-1}j)^{-1}=1
                  \quad\text{for every }j,
$$
then $g_i(s)=a(s)b_i(s)$ with $b_i$ constant on $p_i$ cycles.
The converse is immediate by cancellation.

To prove it, on the graph of names use the edge
$s\to p_i^{-1}s$ with label $g_i(s)g_i(p_i^{-1}s)^{-1}$.
These labels have product one on the cycles of each colour and
on the $n$ displayed walks. Each edge occurs once in each
of the two lists. The graph of incidence of these lists is
connected since the walks meet along colour cycles according
to the permutations $P_i p_i P_i^{-1}$, which generate the
same group as the $p_i$ by induction. Make vertex changes to
set the labels of a spanning tree on names to one. The other
edges still connect the incidence graph. Otherwise a nonempty
cut there would consist of tree edges and would have even
degree at each name, by adding the walks on one side modulo
two. This contradicts the tree property. There are $3n+1$
other edges and $\sum_i c(p_i)+n=3n+2$ vertices of the
incidence graph. Thus the remaining edges form a tree.
Eliminating at leaves makes all changed labels one.
Consequently the original labels are $a(s)a(p_i^{-1}s)^{-1}$
and $a(s)^{-1}g_i(s)$ is constant on $p_i$ cycles as asserted.

In the matching test the labels at layer $i$ have the form
$f_i(s)$ on the first shore and $f_i(m_i^{-1}j)$ on the second.
Writing $X_i,Y_i$ for prefixes of $x,y$, the four product tests
are
$$
  \prod_i f_i(s)=\prod_i f_i(m_i^{-1}j)=
  \prod_i f_i(X_i^{-1}s)=
  \prod_i f_i(m_i^{-1}Y_i^{-1}j)=1 .
$$
Use the first equation to write
$f_i(s)=g_{i-1}(s)^{-1}g_i(s)$ with cyclic indices.
Cyclically shift the first factor to the end in the third and
fourth equations. Product integration applies to $x$ and $w$,
since the prefixes of $w$ are $Y_i m_i$. It gives
$g_i=a u_i=b t_i$ and hence $K=a^{-1}b$ in (3).
The second equation now gives the second line of (3).
Conversely set $g_i=u_i=K t_i$ to reverse the construction.
If every $f_i$ is constant then $g_i(s)=g_0(s)c_i$ with
constant $c_i$. Thus $u_0$ is invariant under every $x_i$ and
$t_0$ under every $w_i$, so both are constant by transitivity,
and all the other functions are constant as well. This proves
the exact test.

## Positive words on the other two lists

Suppose $K$ is constant. Then the remaining test in (3) is
equivalent to the following positive presentation being trivial.
Use one letter $d_{i,j}$ for every step and second-shore name.
Take the words
$$
       \prod_{j\in H} d_{i,j}=1
              \quad(H\text{ any cycle of }y_i\text{ or }v_i),
       \qquad
       d_{0,j}d_{1,j}d_{2,j}d_{3,j}=1 .                           \tag{4}
$$
Read each cycle in its forward order. In particular (4) must
always be trivial for a pass, since $K=1$ is allowed.

Indeed we can take $t_i=u_i$ when $K$ is constant.
By (2), invariance of $u_i$ under $x_i,w_i$ says exactly that
$h(j)=u_i(m_i^{-1}j)$ is invariant under $R_i y_i^{-1}$
and $R_i v_i^{-1}$. Thus the factor in (3) is
$$
   d_{i,j}=h(j)h(D_i^{-1}j)^{-1}
          =h(j)h(R_i j)^{-1}
          =h(j)h(y_i j)^{-1}=h(j)h(v_i j)^{-1}.
$$
This gives (4), and if the letters are all one then each
$u_i$ is constant because $R_i$ is full.

Conversely, if $p\le R$ with $R$ full, a list with product one
on the cycles of $p$ has product one in $R$ order. Moreover
between $j$ and $p j$ in this order the open interval has
product one. Indeed the cycles of a prefix follow $R$ order
and are noncrossing, as seen by splitting $R$ successively by
transpositions. The open interval consists of whole cycles
whose products cancel from the innermost outwards. This also
covers $p j=j$ by going once around the circle. Integrate the
row of (4) as $d_{i,j}=h(j)h(R_i j)^{-1}$, first taking any
one value of $h$. The interval identity for $p=y_i,v_i$ gives
$h(R_i j)=h(p j)$ for each. We recover $u_i$ as required.

## Realizing a contracted triple

Take a [contracted triple](removing-every-parallel-class-in-the-free-mother.md)
$A,B,C$ on $n$ names. Thus $c(A)+c(B)+c(C)=n+2$, the three
pairs are transitive with
$$
    c(A^{-1}B)=c(C),\quad c(B^{-1}C)=c(A),\quad c(A^{-1}C)=c(B),
$$
and the positive words in the cycles of $A,B,C$ force every
letter to be one. The pair $A^{-1}C,B^{-1}C$ is transitive too.
Use
$$
 \begin{aligned}
       y&=(A,C^{-1},1,C A^{-1}),\\
       v&=(B,C^{-1},C B^{-1},1).                                 \tag{5}
 \end{aligned}
$$
Both lists are transitive, have product one and total length
$2(n-1)$. The positive test (4) now recovers precisely the
original presentation. The last two rows consist of identity
letters by their singleton cycles. The first two rows are
mutually inverse site by site. The $C^{-1}$ words on the
second row are therefore the inverses of the $C$ words
on the first row.

We need to choose the four full cycles in (2) so that $m_4=1$
and the first line of (3) already forces $K$ constant.
By [the simultaneous tree lemma](common-trees-for-opposite-pairs-of-the-free-mother.md)
there is a prefix $U\le B A^{-1}$ of length $c(A)-1$ such that
$U A$ and $U C B^{-1}$ are full. Put
$$
                  Z=C^{-1} U^{-1} B.
$$
This is full since $Z^{-1}$ is conjugate to $U C B^{-1}$.
Choose a shortest factorization
$$
                     Z=Q_3 Q_2 Q_1                              \tag{6}
$$
in which $Q_1,Q_2,Q_3$ respectively join the cycles of
$C,B^{-1}C,A^{-1}C$ into one cycle. Their lengths are
$c(C)-1,c(A)-1,c(B)-1$.

Here are the details of the choice. For any permutation $P$ write
$E_P$ for the space of vectors of sum zero on each cycle of $P$,
and let $F_P$ sum coordinates over the cycles of $P$, dropping
one root cycle. Work over the rationals. On the space of total
sum zero, $F_C$ has rank $c(C)-1$, while
$(F_{B^{-1}C},F_{A^{-1}C})$ is surjective by transitivity of
the two permutations. Indeed the only functions constant on
both sets of cycles are the constants. The two ranks sum to
$n-1$. Apply the
[noncrossing selection lemma](two-orders-of-one-red-and-blue-matching-in-the-free-mother.md#a-noncrossing-selection-lemma)
to $Z^{-1}$ with these two maps. It chooses a prefix $Q_1^{-1}$
on whose difference space $F_C$ is an isomorphism, leaving
$E_{Z Q_1^{-1}}$ mapped isomorphically by the combined map.
Here inversion leaves a permutation's difference space unchanged.
On this remaining permutation apply the
[separate cycle version](two-orders-of-one-red-and-blue-matching-in-the-free-mother.md#arbitrary-cycle-lengths-and-complementary-choices)
with the two maps of the combined isomorphism, in the order
$F_{A^{-1}C},F_{B^{-1}C}$. This gives $Q_3,Q_2$.
In each case the isomorphism means that the transpositions
of a shortest expression project to a tree on the prescribed
cycles, so their product joins those cycles into one.

Set
$$
 P_1=Q_1,\qquad P_2=C Q_2 C^{-1},\qquad P_3=C Q_3 C^{-1},
$$
and take
$$
 \begin{aligned}
 R_0&=U A,& R_1&=P_1 C^{-1},\\
 R_2&=C B^{-1}P_2,& R_3&=P_3 C A^{-1}.                           \tag{7}
 \end{aligned}
$$
All are full. Indeed $R_2$ is conjugate to $B^{-1}C Q_2$
and $R_3$ to $Q_3 A^{-1}C$, and $Q_1$ joins the cycles of
$C^{-1}$ too. Each contains both required prefixes in (5).
For $R_0$ this uses
$|R_0 B^{-1}|=|B A^{-1}|-|U|=c(B)-1$.
For the others it follows directly by the lengths in (6).

The successive transports $D_i$ in (2) are
$$
                B^{-1} U,\quad C P_1,\quad P_2,\quad P_3 .
$$
Thus $m_4=P_3P_2 C P_1 B^{-1}U=C Z B^{-1}U=1$.
The list $x$ contains a full cycle at step 2 and $w$ at
step 3, giving the remaining transitivities. Both lists have
the required total lengths by (1).

At step 1, both $x_1,w_1$ equal $m_1^{-1}P_1m_1$. At step 2,
$u_2$ is constant and $w_2=m_2^{-1}P_2m_2$. At step 3,
$t_3$ is constant and $x_3=m_3^{-1}P_3m_3$. Thus $K$ is
invariant under all three $m_i^{-1}P_i m_i$ for $1\le i\le3$.
In $m_1$ coordinates these generate exactly the group of
$Q_1,Q_2,Q_3$, since
$m_2 m_1^{-1}=C Q_1$ and $m_3m_1^{-1}=C Q_2 Q_1$.
Their product in (6) is full, proving constancy. By (4),(5)
the prism therefore passes.

The two shores are the two joint orbits of the $M_i L_i$.
Choosing the second recovers $A,C$ from the first two $y$
entries and $B$ from $v_0$, using $M_0$ to identify names.
Hence at most two contracted classes give the same ordered list
up to simultaneous conjugacy. The converse counting implication
uses the [prism transfer](two-planar-products-for-all-prism-layers.md)
at $b=8,h=2n$ and the
[free mother count](removing-every-parallel-class-in-the-free-mother.md).
The construction gives a comparison of growth questions. It
does not supply a superexponential stock of either list.

[Checks of the reductions and the full-cycle choices](verify_four_pairs_eight_layer_prism.py).
