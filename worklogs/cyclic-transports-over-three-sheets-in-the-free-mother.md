# Cyclic transports over three sheets in the free mother

Use the [ordinary group](sheet-tree-normalization-in-the-free-mother.md)
of a transitive action of a free mother. The test is triviality of
the point stabilizer modulo the normal closure of all based first
returns of the listed words. We count rooted actions up to renaming.
All products of letters and arrow labels below are in traversal
order, so $ab$ means first $a$ then $b$.

## Three transport lists

Fix $s\ge1$ and take the indices cyclically modulo $s$. The following
tests on $m$ sheets all transfer to the ordinary two-word test
$x, yxy^{-1}xy$ on $3sm$ sheets. In the table the letters are the
free generators, and every displayed word is taken for each $i$.
The last column is the total length of the whole list.

| Letters | Returns | Length |
|---|---|---|
| $T_i,R_i$ | $T_i,\ T_iT_{i+1}R_i^{-1},\ R_{i+1}R_i^{-1}$ | $6s$ |
| $T_i,R$ | $T_i,\ T_iT_{i+1}R^{-1}$ | $4s$ |
| $T_i$ | $T_i,\ T_{i+1}T_{i+2}T_{i+1}^{-1}T_i^{-1}$ | $5s$ |

There is no single-letter $R$ or $R_i$ return. For each list of
length $d$ the number of rooted passes is at most
$$
                      96dm\,S_{4dm}.                            \tag{1}
$$
This sharper cost uses the direct rotations below. To get an
unbounded normalized logarithm it suffices to obtain one for the
number of these passes divided on the log scale by $sm$.

### The three-sheet action

Start with $x=(0\ 1)$ and $y=(0\ 2\ 1)$. Lift each arrow using
a permutation between equally sized fibres. Identify the fibres by
the tree arrows $x_0,y_0$, and name the remaining transports
$$
                   a=x_1,\quad b=x_2,\quad c=y_1,\quad d'=y_2 .
$$
Reading the two base returns of $x$, then the three returns of
$yxy^{-1}xy$ from $0,2,1$, gives
$$
                 a,\quad b,\quad bc,\quad
                 d'a c^{-1}a,\quad c(d')^{-1} b d'.             \tag{2}
$$
The ordinary group of the lift is exactly that of these returns
on the fibre. Indeed the lifts of the two tree arrows form a
forest. Contract them in the generator graph. Each remaining arrow
is an arrow of the free mother on $a,b,c,d'$, and an original first
return is precisely a first return of one of (2). Pin a remaining
spanning tree to obtain the same based presentation.

Choose the action of $c$ to be $b^{-1}$. Then $bc$ has a return
at each site, eliminating all $c$ arrows by $c=b^{-1}$, including
their labels. Make the free basis change
$$
          t=ab,\qquad q=(d')^{-1}b,\qquad
          a=t b^{-1},\quad d'=b q^{-1}.
$$
Up to cyclic starts the remaining words are
$$
                   b,\quad t b^{-1},\quad t^2 q^{-1},
                         \quad b^{-1}q b q^{-1}.               \tag{3}
$$
In particular $d'a b a=d't^2b^{-1}$ is cyclically $t^2 q^{-1}$.

Use $s$ layers of $m$ sites. The generator $b$ advances one layer
with identity transport. From layer $i$, $t$ advances one layer
with transport $T_i$, and $q$ advances two with transport $R_i$.
Pin the first $s-1$ layers of $b$ arrows and use its returns to
kill the remaining $b$ labels. The next two words of (3) give
$T_i$ and $T_iT_{i+1}R_i^{-1}$. The last word started in layer
$i+1$ gives $R_iR_{i+1}^{-1}$, the inverse of the last return
in the first list.

Choosing all $R_i$ to be a common permutation makes those last
returns identify their arrows across all layers. This gives the
second list. Instead choosing $R_i=T_iT_{i+1}$ as permutations
eliminates all $R_i$ using the middle returns, giving the third list.

Transitivity is equivalent throughout. In the inverse, the root
specifies the image $0$ in the three-sheet action. Equivariance
then specifies the whole projection by following generator arrows.
Use the same tree to recover $a,b,c,d'$ and hence $b,t,q$. The
projection onto the layers is likewise forced by the root layer
zero and the increments of $b,t,q$. The $b$ arrows identify the
layers and recover the input on the root layer. No sheet factorial
is lost.

## Two chains with a common end condition

There is a useful exact free basis for the first list. Extend
$T_i,R_i$ periodically and put
$$
 \begin{aligned}
 P_i&=T_0\cdots T_{i-1}, & C_i&=T_iT_{i+1}R_i^{-1},\\
 U_i&=P_i T_i P_i^{-1}, & F_i&=P_i C_i P_i^{-1},\\
 H&=P_s=U_{s-1}\cdots U_0 .
 \end{aligned}
$$
The empty prefix is one. Extend the new letters by
$U_{i+s}=H U_i H^{-1}$ and $F_{i+s}=H F_i H^{-1}$.
These conventions apply also when a subscript runs through the
cut twice. From $P_{i+1}=U_i P_i$ one recovers the prefixes, then
$T_i,C_i$ and $R_i=C_i^{-1}T_iT_{i+1}$. Thus the $2s$ new letters
are free generators. The returns in them are
$$
              U_i,\quad F_i,\quad
              F_{i+1}^{-1}U_{i+2} F_i U_i^{-1}.                \tag{4}
$$
In fact the third word is $R_{i+1}R_i^{-1}$ conjugated by $P_{i+1}$.
The third list is the specialization $F_i=1$, with returns
$U_i,U_{i+2}U_i^{-1}$. For even $s$ the two parity chains of
successive differences have no common letter except through
the conjugations at the cut.

For another specialization set $s=2r$ and write
$A_j=U_{2j}$, $B_j=U_{2j+1}$, $K_j=B_j A_j$. Choose $F_{2j}=1$,
and $F_{2j+1}=A_{j+1}A_j^{-1}$ as permutations. The even pure
$F$ returns and the even third returns of (4) make both equations
identities on the labels. The odd third returns become
$K_{j+1}K_j^{-1}$. Take all $K_j$ to act by a common $K$.
The interior differences identify all their labels. The last
difference is freely trivial since $H=K^r$. This leaves
$$
      A_j,\qquad K A_j^{-1},\qquad A_{j+1}A_j^{-1},
                 \qquad A_r=K^r A_0 K^{-r}.
$$
Taking all $A_j$ to act alike again identifies the interior
arrows. With $a=A_0$ and $b=K a^{-1}$ the result is the ordinary
two-letter test
$$
               a,\qquad b,\qquad (ba)^r(ab)^{-r}.             \tag{5}
$$
The last word is $K^r a K^{-r}a^{-1}$. All specializations
preserve the rooted reading by the stated substitutions.

## Direct rotations

Index positions in a word from zero. At every target use the
reverse of its source order. These orders are for the
[turn graph](sheet-permutations-at-the-turns-of-a-free-mother.md),
in which the terminal end of an occurrence is joined to the
initial end of the following occurrence.

For either of the first two lists let $C_i$ denote its three-letter
word and let $J_i=R_{i+1}R_i^{-1}$ for the first list. Write $p_i$
for the pure occurrence of $T_i$. The source orders are
$$
 \begin{array}{ll}
 T_i & (p_i,C_i[0], C_{i-1}[1]),\\
 R_i & (C_i[2],J_i[1],J_{i-1}[0]),\\
 R   & (C_0[2],C_1[2],\ldots,C_{s-1}[2]).
 \end{array}
$$
Only use the applicable $R$ row. If $v_i,u_i$ are the source
and target of $T_i$, the links give a ring in order
$v_0,u_0,v_1,u_1,\ldots$. For the second list the $v_i$ have
spokes to the source of $R$ on one side and the $u_i$ to the
target on the other. For the first list replace each central node
by a polygon, keeping the cyclic order of its spokes. The $i$th
$R$ source is adjacent to $v_i$ and the $i$th target to $u_{i+1}$.
This realizes exactly the displayed rotations on a connected
plane graph.

For the third list denote its four-letter word by $E_i$. Use
$$
            (p_i,E_i[3],E_{i-1}[0],E_{i-1}[2],E_{i-2}[1]).
$$
There is one polygon on the $v_i$ and one on the $u_i$, joined
by the links $v_i u_i$ and double links $v_i u_{i-1}$. These fit
between the polygons in their common index order, with the double
links reversed at their ends. Polygons of one and two sides here
and above are a loop and a parallel pair. This proves (1) by the
ordinary count.

For (5) a direct count likewise uses length $4r+2$. Name the long
word's occurrences $b_i,a_i$ for its positive pairs and
$\beta_i,\alpha_i$ for the negative pairs $b^{-1},a^{-1}$,
all indices now running from $1$ to $r$. Put
$$
  L=(\alpha_1,a_{r-1},\alpha_2,a_{r-2},\ldots,\alpha_{r-1},a_1,
         \alpha_r),\qquad
  f(a_i)=b_{i+1},\quad f(\alpha_i)=\beta_i .
$$
At $r=1$ use $L=(\alpha_1)$. At the **target** of $a$ take
$(\mathrm{pure},a_r,L)$ and at the **source** of $b$ take
$(\mathrm{pure},b_1,\mathrm{reverse}(f(L)))$. Use opposite orders
at the remaining ends. The turns from the $a$ target to the $b$
source form the parallel bundle $L$ matched to $f(L)$. In the
other bundle the $a$ source uses the reverse of
$(a_r,L\text{ without its final entry})$. At the $b$ target
the corresponding ports are $f(L)$ without its first entry,
followed by $b_1$. The matching is $b_i\leftrightarrow a_i$
and $\beta_i\leftrightarrow\alpha_{i-1}$ for $i\ge2$. These
orders too are opposite by the formula for $L$. After replacing
the bundles by single edges the four vertices have the plane
rotation of $K_4$, with the pure links joining opposite ends
of each letter. This gives the same bound (1) with $d=4r+2$.

[Word, layer and rotation checks](verify_cyclic_three_sheet_transports.py)
