# Universal three-block actions with two involutions

In the [three-block family](character-defects-in-three-block-actions-of-the-commuting-mother.md)
take both exceptional transports $E,R$ of that note equal to
the identity. In this note $E,R$ instead denote the residual
flag permutations below. Use rightmost-first products. On
three copies of $d$ names take the action

| Generator | Swapped blocks | Transport both ways | Remaining block |
| --- | --- | --- | --- |
| $a$ | $0,1$ | $1$ | $H$ |
| $A$ | $0,1$ | $p$ | $1$ |
| $b$ | $1,2$ | $1$ | $1$ |
| $B$ | $1,2$ | $q$ | $p$ |

Here **both $p,q$ are fixed-point-free involutions**. Put
$J=qp$ and $X=qH$. Require $(J,X)$ connected plane, meaning
transitive together and
$$
                  c(J)+c(X)+c(JX)=d+2,
$$
where $c$ counts cycles. Require also that all $J$ cycles have
length two or three and that $JX$ is a fixed-point-free involution.

Call an action successful if its stabilizer quotient in
$\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle$ is trivial using
the three mixed returns $Ba,bA,bBaA$ and
[one lattice word per orbit](independent-lattice-words-on-the-two-commuting-pairs.md).
We allow only the following words, always taking the first positive
return of the letter on the specified orbit.

* On blocks $0,1$ use $a$. On block 2 use $a$ or $A$.
* On block 0 use $b$. On blocks $1,2$ use $b$ or $B$.

Let $L_d$ count successful actions up to simultaneous conjugacy
on the $3d$ sites, counting each action only once. There is an
absolute $C$ with
$$
                S_N\le C^N\sum_{d\le 10(N+1)}L_d .              \tag{1}
$$
Conversely each allowed letter return is primitive in its orbit
lattice. Their total length $s$ is at most $7d/2$, by summing
$d,d,d/2,d$ for the four regions above. Thus the cited transfer
gives
$$
 L_d\le 48\cdot 8^{12d}\sum_{0\le s\le 7d/2}S_{192d+4s}.
$$
In particular the exponential question for this restricted family
is equivalent to that for $S_N$. In the
[opposite-order bound](opposite-full-orders-in-three-block-actions-of-the-mother.md)
these actions have $|JX|=d/2$.

## Two tests on the residual flags

Use the [residual flag calculation](two-permutation-actions-on-the-residual-flags.md)
of an input with $N$ tetrahedra, choosing a tetrahedron tree.
On $6(N+1)$ names it gives $T,E,C$ with $T$ a product of
3-cycles, $E$ a fixed-point-free involution, and $C$ pairing
distinct $T$ cycles in reverse order. Set
$$
 R=TE,\qquad D=CT,\qquad H=DE=CR .
$$
Both $C,D$ are fixed-point-free involutions. The pair $T,E$
is connected plane and $R,C$ is plane on each joint orbit.
Call a $T$ cycle a face. The edges are the $(D,E)$ orbits.
Each edge consists of two $H$ cycles interchanged with reversal
by $D$, including when the two involutions agree on this orbit.

Use the graph with vertices the $(R,C)$ orbits, in which an
edge at $i$ joins the vertices of $i,Ti$. Indeed $D$ and $E$
both reverse those endpoints, by $TD=C$, $TE=R$. Thus the
two $H$ cycles belong to the endpoint vertices respectively.
The graph is connected by transitivity of $T,E$. Choose a
spanning tree. Select exactly one $H$ cycle at each non-tree
edge and none on the tree.

Here are the two group tests we will use. Products in reverse
order follow the inverse permutation.

1. Take $x_{Ti}=x_i$, $x_{Ci}=x_i^{-1}$ and impose the reverse
   product of $x_i$ on each **selected** $H$ cycle. This presents
   the native group.
2. Take $w_{Di}=w_{Ei}=w_i^{-1}$, set $w_i=1$ on the tree
   edges, and impose the reverse product of $w_i$ around each
   $T$ cycle. If the native group is trivial, these equations
   force $w_i=1$ everywhere.

For the first test one $H$ word implies the other on the same
edge by $D$ reversal. Under $C$ these cycles become $RC$ cycles,
and the reverse products become inverses of their forward
products. At a leaf of the tree of missing edges only one $RC$
word remains missing on that $(R,C)$ orbit. All others force
this word. In detail, with $R$ cycles as vertices and $C$ pairs
as edges, integrate the $x$ differences on a spanning tree.
Its complementary edges form a tree on the $RC$ cycles by the
plane identity, as in the residual flag calculation. Root this
dual tree at the missing word. Each other word, in order from
the leaves, forces its last unchecked edge to be the prescribed
difference. Hence the last word telescopes. Peeling the missing
edges now restores all the native relations.

For the second test use the connected plane pair $T,E$, with
vertices the $R$ cycles, edges the $E$ pairs and face cycles
$RE=T$. The same two-tree argument with reverse products gives
$$
                   w_i=h_{Ti}h_i^{-1},\qquad h_{Ri}=h_i .
$$
Now $w_{Di}=w_i^{-1}$ says
$h_i^{-1}h_{Ci}=h_{Ti}^{-1}h_{CTi}$. These differences represent
the native letters by the residual flag calculation. If they
are trivial, $h$ is constant on each $(R,C)$ orbit. Its equality
along the tree edges makes it constant everywhere.

## Changing signs with paired digons

Choose one face of each $C$ pair as positive and the other as
negative. We want every selected $H$ cycle to use only positive
faces. The incidences of a paired face are its three $D$ pairs.
Each such pair on a non-tree edge contributes exactly one
selected dart. Choose the signs by majority among these darts,
so at most one incidence per paired face needs correction.

For an incorrect selected dart $i$ set $i'=Di$. Add two
digon faces $(x\,y),(r\,s)$ to $T$, pair $x,r$ and $y,s$
by $D$, and use $C=DT^{-1}$. The old $E$ pairs $i,j$ and
$i',k$ become
$$
             (i,x),\ (y,j),\ (i',r),\ (s,k).
$$
If $j=i'$ replace the single old pair by
$(i,x),(y,s),(r,i')$. This is subdivision of one or two
$E$ edges in the graph on $T$ cycles. Connectivity is preserved,
$R$ cycles merely gain inserted names and the plane identity
is unchanged.

The old $H$ cycles now use $y,s$ instead of $i,i'$ respectively.
The new edge has $H$ cycles $(i\,r),(i'\,x)$. Keep the old
selections under the replacement and select $(i'\,x)$.
Declare $(x\,y)$ positive, so both new selections are correct.
The two tests are preserved exactly. In the first, the new
edge equation gives $x_x=x_{i'}^{-1}=x_i$, hence the letters
at $y,s$ agree with the old ones at $i,i'$. In the second,
$w_x=w_{i'}=w_i^{-1}$, and the digon gives $w_y=w_i$ and
$w_s=w_{i'}$. Thus both extensions are unique. The tree edges
are unchanged.

Repeat at all incorrect incidences, retaining the notation for
the enlarged permutations. This adds at most $4(N+1)$ names.
Every selected $H$ cycle now lies on positive faces. Each
non-tree edge has just one selected cycle, so the other cycle
lies entirely on negative faces by $D$.

## The action and its exact group test

On these $d\le10(N+1)$ names put
$$
       q=C,\qquad p=TC,\qquad H=DE,\qquad
       J=qp=T^{-1},\qquad X=qH=R.
$$
In particular $p$ and $D$ play different roles. The displayed
action commutes on both pairs and $JX=E$. The plane identity
and transitivity follow from $T,E$.

On block 2 use $a$ on selected $H$ cycles and $A$ on all other
cycles. For each positive face $U_0,\ldots,U_{m-1}$ in $T$
order write $V_j=qU_j$, so $TV_j=V_{j-1}$ with subscripts
modulo $m$. On blocks $1,2$ use $b$ on the pair $U_0,V_0$,
and $B$ on the other $q$ pairs. These choices are constant
on the required commuting-pair orbits.

For $P=b(Ba)b^{-1}$ and $Q=bA$, $Q$ carries block 2 to 1 with
unchanged names and visits all three blocks. The product $PQ$
restricts on blocks $0,1,2$ to $1,J,X$ respectively. Also
$c(P)=c(JX)$ and $c(Q)=d$ by following the three-step returns.
Thus $P,Q$ are transitive together and their three counts sum
to $3d+2$. The
[mixed-arrow presentation](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites)
therefore computes exactly the desired stabilizer quotient.
It has letters $g,h$ at the sites and equations
$$
       h_i g_{Ai}=g_i h_{a^{-1}i},\qquad
       g_i h_{Bi}=h_i g_{b^{-1}i}.                              \tag{2}
$$
The $a$ return uses the reversed $g$ product and the $b$
return the reversed $h$ product. The $A,B$ arrow labels are
$h_{Ai},g_{b^{-1}i}$.

Using $a$ on blocks $0,1$ and $b$ on block 0, write by block
$$
                  g=(u,u^{-1},t),\qquad h=(1,y,z).
$$
From (2) one gets
$$
 y_i=u_i^{-1}u_{pi}^{-1},\quad t_i=u_{pi}z_{qi},\quad
                z_i t_i=t_i z_{H^{-1}i}.                       \tag{3}
$$
On a $b$ pair the return gives $z_i=y_i^{-1}=u_{pi}u_i$.
On a $B$ pair it gives $t_i=u_{qi}$, whence
$z_i=u_{pqi}^{-1}u_i=u_{Ti}^{-1}u_i$. On every unselected
$H$ cycle the $A$ return gives $z_i=1$. On each selected one
the $a$ return is the reversed product of $t_i$.

All $z_{V_j}=1$. The $B$ equations at $V_j$ for $j>0$ give
a common value $u_{V_j}=L$ for all $j$. At $V_0$ the $b$
equation gives $u_{U_1}=L^{-1}$. At the positive face,
$$
 z_{U_0}=L u_{U_0},\qquad z_{U_j}=u_{U_{j+1}}^{-1}u_{U_j}
                         \quad (1\le j<m).
$$
It follows that
$$
 t_{U_j}=L,\qquad z_{U_0}z_{U_{m-1}}\cdots z_{U_1}=1.           \tag{4}
$$
The selected $a$ returns are precisely the first test with
$x_{U_j}=L,\ x_{V_j}=L^{-1}$. If the native group is trivial,
every $L=1$. Equation (3) then makes $z$ constant on each
selected $H$ cycle. Put $w_i=z_i z_{Di}^{-1}$. It inverts
under $D,E$ and is trivial on the tree. On positive faces it
equals $z_i$, and on the paired negative faces it gives the
inverse relations in reversed order. Thus (4) gives the
second test. This forces $w=1$, hence $z=1$ since at least
one member of each $D$ pair has trivial $z$. All remaining
letters are now one by the formulas above.

Conversely the quotient maps onto the native group. For its
first-test generators set $u_i=x_i^{-1}$, $t_i=x_i$ and
$h=1$. This satisfies both equations of (2) and every return
directly, and the images generate. Thus the tests agree on
triviality in both directions.

## Reading

The block of one site determines all blocks by transitivity and
the prescribed block action, so there are at most three choices.
Identify the three copies of the names by the $a,b$ swaps. The permutations recover
$T=pq$, $C=q$, $D=CT$, $E=DH$. Delete all digons by following
$E$ and, on reaching a digon, crossing it by $T$ and continuing
by $E$. This inverts all subdivisions including the one-pair
case. Restrict $T,C$ to the remaining triangles.

The original tetrahedron tree with ordered slots and its gluing
permutations costs at most exponentially many choices by a rooted
ordered tree code and bounded data per tetrahedron. It gives the
original named $T,E$ chart. Identifying it with the recovered
chart takes at most $6(N+1)$ choices by transitivity. The
recovered $C$ supplies all remaining face maps. This proves (1).

## Without digons, using one slope adjustment per selected cycle

There is also a version with $d=6(N+1)$ exactly and every $J$
cycle of length three. Keep the original $T,E,C$ and choose
the positive faces by majority as above. Use the same action.
A selected $H$ cycle $O$ now uses the lattice word
$$
               a^{|O|} A^{k_O},\qquad
       k_O=\#\{i\in O:i\text{ is on a negative face}\}.
$$
This is primitive because the lattice basis is $(|O|,0),(0,1)$.
The additional cost is at most $N+1$ altogether.

Where both faces of a pair follow the previous sign condition,
keep the same choices on blocks 1 and 2. Otherwise precisely one
negative dart is selected. Choose the indexing so it is $V_0$.
Then $U_2=DV_0$ is unselected, as are $V_1,V_2$. Use $b$ on
the pair $U_2,V_2$ and $B$ on the two other pairs. From
$z_{V_1}=z_{U_2}=z_{V_2}=1$ one gets
$$
 u_{V_1}=u_{V_0}=L,\qquad u_{U_2}=L^{-1},\qquad u_{V_2}=u_{U_0}^{-1}.
$$
Thus
$$
 \begin{aligned}
 t_{U_0}=t_{U_1}&=L,\qquad
 t_{V_0}=u_{U_0}=z_{V_0}L^{-1},\\
 z_{U_1}z_{U_0}&=L u_{U_0}=Lz_{V_0}L^{-1}.
 \end{aligned}
$$
On every selected cycle put $x_i=L$ on positive faces and
$x_i=L^{-1}$ on negative faces, with the letter of the relevant
pair. We have $t_i=z_i^{\delta_i}x_i$ where $\delta_i$ indicates
a negative face. Equation (3) implies
$x_i z_{H^{-1}i}=z_i x_i$. In the reverse product starting at
$i$, all $z$ factors therefore move to the front as $z_i^{k_O}$.
The new word gives precisely that reverse product of $t$ equal
to $z_i^{k_O}$, since the $a$ arrows read $t_{Hi}^{-1}$ and
$A$ reads $z_i$. This again gives the first test.

After $L=1$ on every pair, $z$ is constant on selected cycles
as before. On the exceptional pairs the second test now reads
$z_{U_0}z_{V_0}^{-1}z_{U_1}=1$, which is the displayed
$z_{U_1}z_{U_0}=z_{V_0}$. The rest of the argument and the
converse substitution are unchanged. In this version the
transfer size is at most $1240(N+1)$.

[Direct checks of the paired digons and the group equations](verify_universal_three_block_actions.py)
