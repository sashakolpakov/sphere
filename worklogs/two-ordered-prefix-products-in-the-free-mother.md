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
