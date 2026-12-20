# Free products at the crossings of a permutation and its inverse

Take **any** permutation $t_1,\ldots,t_m$ of $1,\ldots,m$,
$m\ge2$, and its inverse $s$. Write $[u:v)$ for the integer
interval from $\min(u,v)$ inclusive to $\max(u,v)$ exclusive.
On $m-1$ free basis elements $z_i$ form the words
$$
 q_k=\prod_{\substack{i\in[s_k:s_{k+1})\\
                  k\in[t_i:t_{i+1})}}^{\text{decreasing }i} z_i,
                       \qquad 1\le k<m .                       \tag{1}
$$
These are the two tests of the
[permutation shear](dyadic-products-for-the-two-clock-matching-shear.md),
with one word per spatial gap. All letters are positive in
these coordinates. Measure the words in **any other common free
basis**, paying
$$
                     B=\sum_i|z_i|+\sum_k|q_k| .                 \tag{2}
$$
Let $R(m,b)$ count the permutations achievable at $B\le b$.
Then for an absolute constant $K$
$$
              R(m,b)\le K^b\sum_{1\le j\le Kb}S_{4j}.            \tag{3}
$$
Thus a common free basis with price $o(m\log m)$ on
$\exp(\Omega(m\log m))$ permutations suffices. The basis may
depend on the permutation. One can exchange the roles of
$t,s$ throughout. In particular no invertibility of the binary
matrix of (1) is required. For $t=(2,4,1,3)$ its first and
last rows are identical.

There is a stronger price below. In a group of rank $2m-2$
it is equivalent, up to absolute factors, to the price of
a single traversal of the row with one vacancy.

## Row with one vacancy

Use $m$ positions. Initially leave $t_1$ vacant and put an
independent factor at each other position. At time $i<m$
insert a fresh factor $u_i$ at $t_i$, then remove the initial
factor $v_i$ at $t_{i+1}$. This is possible since each position
is visited just once. Write $J_i$ for the product on the open
interval strictly between those positions in increasing spatial
order. Put
$$
                     L=\sum_{i<m}(|u_i|+|v_i|+|J_i|).
$$

For any common free basis for the $2m-2$ factors, this gives
the [insertion and deletion test in the six-return mother](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
with $n=2m-2$ pairs and price at most $5L$. Insert the initial
factors left to right and delete the final factors left to right.
Moving to the initial vacancy costs, with the installation,
at most twice the initial inventory. Between insertion and
deletion at step $i$ cross the intervening product and either
the new or the old factor. The cursor is then at the next
vacancy. Final repositioning costs at most the final inventory.
For recovery specify $t_1$, label the initial factors by their
positions and follow the partners of the next $m-1$ deletions.
They give $t_2,\ldots,t_m$. The extra $m$ choices are absorbed
in (3).

## Changing the direction of reading

Write $i$ for the time just before filling $t_i$, including
the final state with vacancy $t_m$. Put $P_{i,k}$ equal to
the product from the vacancy to spatial gap $k$, which is the
gap after position $k$, $0\le k\le m$. Use inverse products
for travel to the left. Thus
$$
                  P_{i,t_i-1}=P_{i,t_i}=1.
$$

The vertical differences
$V_{i,k}=P_{i+1,k}P_{i,k}^{-1}$ are constant except at the
two changed positions, since the other horizontal steps agree.
Write $a_i,c_i,b_i$ for their three values in spatial order.
In particular $c_i$ is the value on $[t_i:t_{i+1})$.
Taking differences at the two changed positions gives
$$
\begin{array}{c|ccc}
 &u_i&v_i&J_i\\ \hline
 t_i<t_{i+1}&a_i^{-1}c_i&c_i b_i^{-1}&c_i^{-1}\\
 t_i>t_{i+1}&c_i^{-1}b_i&a_i c_i^{-1}&c_i .
\end{array}                                                     \tag{4}
$$
For example at $t_i$ the horizontal step in row $i$ is
trivial with both $P$ values one. The step in row $i+1$ is
therefore the inverse of the preceding vertical value times
the following vertical value. At $t_{i+1}$ the roles reverse.

Conversely these triples of vertical differences are realizable
precisely when at each $1\le k<m$
$$
        \prod_{i\in[s_k:s_{k+1})}^{\text{decreasing }i}V_{i,k}=1 .
                                                                    \tag{5}
$$
Indeed both required ones at the gap are in rows $s_k,s_{k+1}$.
Condition (5) makes them consistent. At each exterior gap
only one row has a prescribed value. Propagate vertically
from those ones. The horizontal differences at any position
are constant until the vacancy arrives and constant after it
leaves. At the vacancy the difference is one. Hence the
propagation gives exactly the prescribed row process with
entries (4). This proves the two directions in any group.

## Solving every vertical equation

Set $A_1=B_1=1$ and use variables $A_i,B_i$ for the other
indices. At gap $k$ take
$$
 X_{i,k}=\begin{cases}
          A_i& k<t_i,\\ B_i&k\ge t_i.
         \end{cases}
$$
Write
$$
              V_{i,k}=X_{i+1,k}
                   z_i^{\mathbf1_{k\in[t_i:t_{i+1})}}
                   X_{i,k}^{-1}.                                \tag{6}
$$
Every possible triple of values occurs exactly once in these
coordinates. Indeed the first and last values determine
$A_{i+1}=a_i A_i$ and $B_{i+1}=b_i B_i$. The middle one
determines $z_i$. Substituting (6) into (5) now gives just
$$
       B_{s_k}= A_{s_{k+1}}\,q_k^{\operatorname{sign}(s_{k+1}-s_k)}.
                                                                  \tag{7}
$$
On a rise in $s$ the product is $A_{s_{k+1}}q_k B_{s_k}^{-1}$.
On a fall it is $B_{s_k} q_k A_{s_{k+1}}^{-1}$.

The pairs of variables in (7) are disjoint. No pair contains
both pins at time one. Use the $m-1$ independent $z_i$, assign
one fresh generator at one end of each unpinned pair and
at each unpaired unpinned variable, and solve (7). This adds
$2m-2-(m-1)=m-1$ generators. By the preceding inverse
constructions these $2m-2$ free generators and the entries
$u_i,v_i$ are related by mutually inverse word substitutions.
In particular the row entries really form a free basis. No
rank test on the $q_k$ has entered the argument.

## Both prices

The stronger price is
$$
                  T=\sum_i(|a_i|+|b_i|+|c_i|) .                  \tag{8}
$$
Use any common free basis of the full rank $2m-2$ group.
By (4), $L\le3T$ and $T\le3L$. Thus the minimum price in
(8) is equivalent to the minimum row price. In particular
one may use very long $A_i,B_i$ in (6) if their successive
differences and the middle terms remain short.

For (2), simply extend the chosen basis for the $z_i$ by
the $m-1$ fresh generators. Then
$$
 \sum_i(|A_i|+|B_i|)\le 2(m-1)+\sum_k|q_k|,\qquad
 T\le 4\sum_i(|A_i|+|B_i|)+\sum_i|z_i|\le 9B .
$$
The estimate on $T$ follows by reading its three values from
(6). This proves (3) via the row calculation and the six first
returns of $F(t,p,q)$.

[Noncommutative checks of the two inverses, lengths and matching](verify_permutation_crossing_coordinates.py)

## Only the crossing generators need be independent

There is no need to optimize over the additional $m-1$ independent
generators in (8). Work in $F_{m-1}$ on the $z_i$. Choose **arbitrary**
$A_i,B_i$ in this group subject to the two pins and (7). They can
depend on every crossing. Let $T_0$ be the minimum of (8) in
this version, over those choices and the basis measuring length.
Let $T_*$ be the minimum with all $2m-2$ generators as above. Then
$$
                 T_0\le T_*\le T_0+6(m-1).                     \tag{9}
$$

For the second inequality, take a minimizer in the smaller group.
For each unpinned pair in (7) multiply both values on the left
by its own fresh letter. Do the same for unpaired unpinned values.
These new parameters form a free basis together with the $z_i$,
since each multiplier can be recovered using only the corresponding
parameter and words on the $z_i$. Equation (7) persists. Each of
the three values in (6) gains at most two letters.

For the first inequality, use any metric on the larger group
and the right coset action for $H=\langle z_1,\ldots,z_{m-1}\rangle$.
Choose a spanning tree in the Schreier graph of that action and
read paths by recording just the oriented non-tree edges. Write
$[W]$ for this reading on the path from $H$ labelled $W$.
The loop readings of the $z_i$ are a free basis of the graph
group by the Schreier correspondence. Set
$$
         \bar A_i=[A_i^{-1}]^{-1},\qquad
         \bar B_i=[B_i^{-1}]^{-1}.
$$

The inverse of (7) reads a loop $q_k^{-\operatorname{sign}(s_{k+1}-s_k)}$ followed by
$A_{s_{k+1}}^{-1}$. Thus (7) holds with the bars and the new
crossing basis. The pins are unchanged. To price a word
$V_{i,k}$ from (6), start at the coset $H X_{i+1,k}^{-1}$.
Its first part reverses the path from $H$ labelled by
$X_{i+1,k}^{-1}$. The possible $z_i$ is then a loop at $H$,
followed by the path labelled $X_{i,k}^{-1}$. Erasing tree
edges gives exactly the expression (6) with the bars and the
loop readings. Each resulting length is bounded by the length
of its original vertical word, since free reduction of a path
preserves its reduced non-tree reading. This proves (9).
In particular arbitrary changes of the two sets of representatives
in the smaller free group are available at linear overhead.
