# Two ordered prefix products in the free mother

The mother is $F(t,p,q)$ with the six first returns of
$t,p,q,pt,qt,qp^{-1}$. The following input is one permutation
and one choice of free basis. It comes from the
[matching test](two-free-factors-on-a-matching-in-the-six-return-mother.md).
Only the two lists in (1) are charged.

Take a permutation $\sigma$ of $0,\ldots,d-1$ for which the arrows
$i+1\mapsto \sigma(i)$ form a path from $d$ to 0. There are $(d-1)!$
choices. Take any free basis $T_0,\ldots,T_{d-1}$ of $F_d$, with
reduced lengths measured in a common free basis. For a set $I$ write
$T(I)$ for the product in **increasing** index order. Define
$$
 S_j=T(\{i:i<j\}),\quad R_j=T(\{i:\sigma(i)<j\}),\quad
 L_j=T(\{i:i<j,\ \sigma(i)<\sigma(j)\}).
$$
Write $N(d,b)$ for the number of the permutations admitting
$$
                \sum_{j=0}^{d-1}
                  \left(|L_j S_j^{-1}|+|S_j R_{j+1}^{-1}|\right)\le b. \tag{1}
$$
Then
$$
                  N(d,b)\le 48\sum_{m=1}^{43d+3b} m S_{2m},        \tag{2}
$$
where $S_{2m}$ on the right counts unmarked sphere triangulations.
In particular unbounded $\log N(d,b)/(d+b)$ suffices. Neither the
individual basis lengths nor the two sets of prefix lengths occur
separately in the price.

## Path identity and its dual

Label the path vertices by $v_j$ so that $v_0=0,\ v_d=d$ and
$v_{\sigma(i)}=v_{i+1}-1$. On $0,\ldots,d-1$ let $\delta$ be the
permutation given by $\delta(v_j)=v_{j+1}-1$.
Use free words $A_i,B_i$ and the identity
$$
       \prod_{i=0}^{d-1} A_i B_i
                =\prod_{i=0}^{d-1} B_i A_{\delta^{-1}i}.          \tag{3}
$$
The following two changes of variables are inverse over **any**
group. Starting with (3), let $D_i$ be the inverse of the first
$i$ factors on the left times the first $i$ factors on the right.
In particular $D_0=D_d=1$. Put
$$
    C_i=A_i^{-1}D_i,\qquad Z_i=B_i^{-1}C_i B_i.
$$
Then $D_{i+1}=Z_i A_{\delta^{-1}i}$ and $D_i=A_i C_i$. Following
the vertices in the order $v_0,\ldots,v_d$ gives
$$
 \begin{aligned}
  \widehat R_j&=C_{v_{j-1}}\cdots C_{v_0},&
  \widehat S_j&= Z_{v_j-1}\cdots Z_{v_1-1},\\
  A_{v_j}&=\widehat S_j\widehat R_{j+1}^{-1}\quad(0\le j<d),&
  \widehat S_d&=\widehat R_d.                                    \tag{4}
 \end{aligned}
$$
The products at $j=0$ are empty. Indeed at each interior vertex,
$A_{v_j}C_{v_j}=Z_{v_j-1}A_{v_{j-1}}$. Conversely, starting from
the last identity of (4) and the $C_i,B_i$, these same formulas
give the $A_i$ and the $D_i$, including both end conditions, so
give (3).

Thus $\langle A,B\rangle=\langle C,B\rangle$, and in this group
the normal closures of $A$ and $C$ agree. Killing the $A_i$ makes
the two partial products defining $D_i$ equal. Killing the $C_i$
makes all $Z_i$ and hence all $A_i$ trivial.

## Explicit solution

Use the permutation and free basis in (1). For $0\le i<d$ put
$$
 C_{v_{\sigma(i)}}=L_i T_i L_i^{-1},\qquad
 B_{v_{\sigma(i)}}=L_i S_i^{-1}.
$$
The $C$ words form a basis by successive conjugations using earlier
letters. Also $Z_{v_{i+1}-1}=S_i T_i S_i^{-1}$, hence
$\widehat S_j=S_j$.

For every $k$ and $j$, the product of the $C_{v_l}$ with $l<j$
and $l\in\{\sigma(0),\ldots,\sigma(k-1)\}$, in decreasing $l$
order, is
$$
                    T(\{i:i<k,\ \sigma(i)<j\}).
$$
Prove this by induction on $k$. Inserting the next letter at
$\sigma(k)<j$ puts it immediately before the old factors at
$l<\sigma(k)$. Their product is $L_k$ by induction, so the insertion
appends $T_k$ on the right of the total product. For $j\le\sigma(k)$
the product is unchanged. Taking $k=d$ now gives $\widehat R_j=R_j$.

Since $S_d=R_d$, (4) gives a solution of (3). Its $A,B$ together
generate $F_d$, the $A$ normally generate, and the total reduced
length of the $A,B$ is precisely (1).

## Removing the common prefixes

There is another useful form of exactly the same minimization.
Take $Y_i=S_i T_i^{-1} S_i^{-1}$, again an arbitrary free basis
by an invertible triangular change. Use increasing index order
for $Y(I)$. The two words charged at $j$ become
$$
 Y(\{i:i<j,\ \sigma(i)>\sigma(j)\}),\qquad
 Y(\{i:i\ge j\})\,Y(\{i:\sigma(i)>j\})^{-1}.                        \tag{5}
$$
Indeed $T(\{i:i<k,\ \sigma(i)<h\}) S_k^{-1}$ starts at one.
Increasing $k$ by one leaves it unchanged when $\sigma(k)<h$ and
otherwise appends $Y_k$. Apply this first at $k=j,h=\sigma(j)$
and then at $k=d,h=j+1$. Finally $S_j S_d^{-1}=Y(\{i:i\ge j\})$.
No condition is placed on lengths of the $Y_i$ individually.

## The matching and subgroup test

The following works for any solution of (3) satisfying these two
generation conditions. Form the list
$$
      (A_0 B_0\cdots A_{d-1} B_{d-1})
      (B_0 A_{\delta^{-1}0}\cdots B_{d-1} A_{\delta^{-1}(d-1)})^{-1}
$$
of formal symbols, matching opposite uses of each symbol by
$\lambda$. The full successor $U$ times $\lambda$ is full.
Indeed on the cyclically numbered $2d$ positions of type $A$,
the $A$ matching $E$ pairs $v_j$ with $-v_{j+1}$ modulo $2d$
for each $0\le j<d$. The $B$ matching in its own numerical order
is $i\mapsto -1-i$. Thus $(U\lambda)^2$ on $A$ positions is $rE$
for $r(i)=-i$. The alternating steps of $E,r$ give the path
$$
             0,-v_1,v_1,-v_2,v_2,\ldots,-v_d
$$
with the two ends fixed by $r$, so $rE$ is full. Conversely the
rooted matching recovers this path and therefore $\sigma$.

Use $F_d\times F_d$ labels $(1,A_i)$ and $(x_i,B_i)$ with the
$x_i$ a basis of the first factor. The first product in list order
cancels by reversal and the second by (3). The generated subgroup
maps onto the second factor. Conjugating the $(1,A_i)$ inside it
therefore gives the whole second factor by normal generation.
This leaves every $(x_i,1)$ as well. Apply the
[direct product bound](two-free-factors-on-a-matching-in-the-six-return-mother.md)
with $g=d$ and $L=d+b$ to get (2).

[Exact word substitutions and matching checks](verify_two_ordered_prefixes.py)

## Arbitrary insertion order and independent powers

The index order in (1) is optional. Take any total order $\prec$
on the indices. Write products in that order and still use the
same sets $i<j$ and $\sigma(i)<j$ to define $S_j$ and $R_j$.
Let
$$
  G_j=T(\{i:i\prec j,\ i<j\}),\qquad
  H_j=T(\{i:i\prec j,\ \sigma(i)<\sigma(j)\}).
$$
At every index take an independent integer $e_j$. Replace the
two words charged at $j$ in (1) by
$$
             H_j T_j^{e_j}G_j^{-1},\qquad S_j R_{j+1}^{-1}.       \tag{6}
$$
The bound (2) holds even if the permutation may choose its best
order, powers and free basis simultaneously.

Indeed assign $C_{v_{\sigma(j)}}=H_j T_j H_j^{-1}$, and put
$B_{v_{\sigma(j)}}=H_j T_j^{e_j}G_j^{-1}$. These give
$Z_{v_{j+1}-1}=G_j T_j G_j^{-1}$. Apply the insertion proof to
the $\sigma$ positions and separately to the numerical positions,
inserting in $\prec$ order in both. This gives $\widehat R=R$ and
$\widehat S=S$ as before. The $C$ words form a basis by triangular
substitution in $\prec$ order. The matching still recovers the
permutation irrespective of the auxiliary choices.

Equivalently, write $F_j=T(\{i:i\prec j\})$ and
$Y_j=F_j T_j^{-1} F_j^{-1}$. The two charged words are
$$
\begin{aligned}
  &Y(\{i:i\prec j,\ \sigma(i)>\sigma(j)\})\,
      Y_j^{-e_j}\,Y(\{i:i\prec j,\ i>j\})^{-1},\\
  &Y(\{i:i\ge j\})\,Y(\{i:\sigma(i)>j\})^{-1},
\end{aligned}
$$
all in $\prec$ order. This follows from the same complement rule
as (5), applied at the insertion of $j$ and at the end. In the
abelianization the first row has one signed entry at each earlier
inversion neighbour of $j$, with a freely chosen diagonal. The
second rows form an integral basis. Indeed their coefficient of
$Y_i$ is
$\mathbf1_{i+1>j}-\mathbf1_{\sigma(i)>j}$. These are the sums
of incidence rows on upper intervals of the given directed path.
They differ by a unitriangular row change from its incidence matrix
with the row at 0 removed.

## The contribution at a cut is set by its last crossing

Think of index $i$ as the arrow $a=i+1\to b=\sigma(i)$.
Insert arrows in $\prec$ order, keeping
$$
  P(k)=Y(\{i:i+1>k\}),\qquad Q(k)=Y(\{i:\sigma(i)>k\})
$$
over the inserted arrows only. A cut $k$ separates $\le k$ from
$>k$. Before inserting $i$ the first word at that index is
$Q(b)Y_i^{-e_i}P(a)^{-1}$. At the end the second word at $k$
is $P(k)Q(k)^{-1}$.

Choose $e_i=\operatorname{sign}(a-b)$ and independent free basis
letters $z_i$. Make the following triangular substitution.
$$
 Y_i=\begin{cases}
 P(a)^{-1}z_i Q(b)& a>b,\\
 Q(b)^{-1}z_i P(a)& a<b .
 \end{cases}
$$
It makes the first word $z_i^{-e_i}$. Every cut is crossed by at
least one arrow because the arrows form a path through all vertices.
Let $i$ be the **last** arrow crossing $k$. Then the second word
at $k$ equals
$$
             P(k)P(a)^{-1}\,z_i^{e_i}\,Q(b)Q(k)^{-1},              \tag{7}
$$
evaluated just before inserting $i$. Indeed, crossing $k$ appends
$Y_i$ on exactly one list. Every subsequent arrow appends the
same word on both or neither, leaving the difference unchanged.

The two differences in (7) can be calculated locally using
noncommuting labels. At the insertion of each earlier arrow $s\to t$
save $p_s=P(s)Y_{s-1}P(s)^{-1}$ and $q_t=Q(t)Y_{s-1}Q(t)^{-1}$
with the then current products. For a missing endpoint use one.
Then $P(k)=p_{k+1}\cdots p_d$ and $Q(k)=q_{k+1}\cdots q_{d-1}$
by induction. Consequently for $a>b$ formula (7) is
$$
           (p_{k+1}\cdots p_{a-1})\,z_i\,(q_{b+1}\cdots q_k).
$$
For $a<b$ it is
$$
       (p_{a+1}\cdots p_k)^{-1}\,z_i^{-1}\,
                         (q_{k+1}\cdots q_{b-1})^{-1}.
$$
Only earlier endpoints strictly inside this last interval enter
these products. Their saved labels can themselves be long. One
must still measure the freely reduced products in a common basis.
