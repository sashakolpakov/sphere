# Adding all cycle products to a cubic lift by ternary insertions

Compose rightmost first. Write $W(P;u)$ for one product of the $u_i$
in forward order around each cycle of $P$. Put $F\le L$ for a shortest
transposition prefix, so for a full cycle $L$ this is
$c(F)+c(LF^{-1})=m+1$.

On $m\ge1$ names take $Y,Z,K,J$ with
$$
 K^2=YKZ,\qquad L=JZ^{-1}Y^{-1}\ \text{full},\qquad
 Y^{-1}\le L,\qquad JY^{-1}\le L.                              \tag{1}
$$
Count the roots $K$ that satisfy
$$
 \left\langle u_i\ \middle|\
      u_i u_{Ki}=u_{Zi}\ \text{for all }i,\quad
      W(J^{-1}K;u)=1\right\rangle=1.                            \tag{2}
$$
In particular **all the original cubic equations are retained**.
For fixed numerical $L$ the number of passing tuples is at most
$$
                     C^m\sum_{28m+2\le N\le56m+4} S_N.          \tag{3}
$$
The two prefixes in (1) determine $Y,J,Z$, so it would suffice to get
an unbounded logarithmic rate in $K$ on a sequence of fixed inputs.

This uses the [general four-list test](two-ternary-orders-for-the-four-returns-of-the-free-mother.md),
with $r=14m+2$ pairs. In particular $r$ is even, outside the
[balanced minimum-return chart](a-balanced-ternary-tree-and-one-paired-square-system.md).
The [three-block twisted square](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three)
uses $Y,Z$ themselves as two prefixes and gives the cubic equations
alone. Here the prefix convention, the size, and the quotient all
change. In [independent return replacements](independent-return-replacements-in-the-cubic-mother.md)
a fixed-site pin deletes a cubic equation. Here even a singleton of
$J^{-1}K$ just adds its pin. No transitivity assumption on $Y,Z$ is
needed in (1). In cycle counts the two prefix equalities are
$c(Y)+c(JZ^{-1})=m+1$ and $c(Z)+c(JY^{-1})=m+1$.

## Extension and universality

Let $b_m$ be the maximum number of roots $K$ passing (1),(2)
for fixed $Y,Z,J$ with $L=(0,\ldots,m-1)$. The construction and
the extension below give absolute constants $C_0,C_1$ with
$$
 S_N\le C_0^N\max_{360N\le m<420N} b_m,\qquad
 b_m\le C_1^m\sum_{28m+2\le N\le56m+4} S_N.                      \tag{4}
$$
Only the first inequality uses the prior
[universality theorem for the pure square](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
That theorem uses $Y,Z$ transitive and both prefixes of a common
full cycle $L_0$. These imply
$$
                      c(Y)+c(Z)+c(Y^{-1}Z)=m+2 .
$$
Indeed, in transposition length the triangle inequality via $L_0$
gives $|Y^{-1}Z|\le 2m-2-|Y|-|Z|$. The reverse inequality follows by
concatenating shortest factorizations of $Y,Y^{-1}Z,Z^{-1}$.
The transposition graph is connected by transitivity. At least
$m-1$ edges join previously disjoint graph components and hence
merge permutation cycles. Since the total product is the identity,
the same number of splits is necessary.

Now $a=Y^{-1}$ and $b=Y Z^{-1}Y^{-1}$ generate the same group as
$Y,Z$, and $a^{-1}b=Y^2 Z^{-1}Y^{-1}$ is conjugate to $Y Z^{-1}$,
with the same cycle count as $Y^{-1}Z$. Construct a **new** common
full extension $L$ of $a,b$, as in the
[clock lemma](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
In detail, factor $a^{-1}b$ into $c(a)+c(b)-2$ transpositions.
On the $a$ cycles the factor edges are connected, since they and $a$
generate a group containing $b$. Select $c(a)-1$ of these edges
giving a tree. Move the selected factors to the front preserving
their relative order, by replacing adjacent $t,u$ by $u,u^{-1}tu$
when $u$ is selected and $t$ is not. Thus none of the selected
factors changes. Multiplying $a$ by these front factors merges its
cycles to one $L$. The remaining $c(b)-1$ steps must all split to
reach $b$, so $a,b\le L$.

Set $J=L Y Z$. Then $JZ^{-1}Y^{-1}=L$ and
$JY^{-1}=L b^{-1}\le L$, the last prefix equality following from
$|Lb^{-1}|+|b|=m-1$. This proves (1) without changing $K$.
Everything through the choice of $J$ depends only on $Y,Z$.
All old passing roots satisfy (2), since one only adds equations.
A single conjugation taking $L$ to numerical order preserves their
distinctness. Consequently $b_m$ dominates the pure-square maximum
at the very same $m$ even with the old cycle-length restrictions.
This gives the first inequality of (4). In the opposite direction,
the construction below uses no old restrictions on lengths.
In particular applying both directions consecutively to an input
at parameter $N$ of the old universality theorem uses at most
$56(420N-1)+4$ tetrahedra per resulting action.

## Two operations on positive lists

Use the full end orders $A,B$ of the ternary test, with matching
between positive and negative ends. The first order $A$ is numerical
and starts with a positive root. In the identity matching the consecutive
pairs can be written $+i,-i$. Write $T$ for successor on pair names
in $A$ and use $B(+i)=-U^{-1}i,\ B(-i)=+Vi$. A matching from $+i$
to $-\pi i$ gives the four positive systems
$$
                      W(\pi),\ W(T\pi),\ W(U\pi),\ W(V\pi).
$$
For the initial tree use one ternary node of bit zero and two pairs.
Keep the first pair as a dummy so that no expansion touches the root.
The second pair is the initial pivot.

At any nonroot positive leaf $+i$ replace it in $A$ by
$+j,-j,+i$ with $j$ fresh. In $B$ use these three ends in this order
or in reverse order. For the identity matching this inserts $j$
immediately before $i$ in $T$ and in exactly one of $U,V$, fixing $j$
in the other. Indeed the ordinary order inserts it in $V$ by the
negative-to-positive successor, while reversal inserts it in $U$ by
the negative-to-positive predecessor. Call these the two colours.
A child pivot obtained by inserting $j$ before $i$ in colour $U$
and then $k$ before $j$ in colour $V$ has two private cycles.
Its $U$ cycle is new and its $V$ cycle meets only the auxiliary $j$.
Thus marked contacts inserted before $k$ in any desired sequence of
colours form a consecutive list in $T$ after skipping dummies.
In either colour the marked contacts of that colour have just their
own cyclic order in the list. The same rule works for the initial
pivot. Several child lists may be inserted in any gaps of the initial
list without mixing their monochromatic orders.

Take disjoint pairs $X,Y_*$ of old contacts, each pair in a single
colour, with $X$ on the initial list and $Y_*$ on a child list.
Use every contact once. Expand each $+X$ once more by the operation
in its colour, with new name $z$. This time switch the two mates
at $z,Y_*$, so $\pi$ is the product of these disjoint transpositions.
The $\pi$ equations kill all other letters and give
$x_{Y_*}=x_z^{-1}$. Write $x_z$ at the $X$ contact and $x_z^{-1}$
at the $Y_*$ contact. Denote the contact pairing by $h$.

* On the $T$ list both contacts are active. On each colour list
  only the pairs of that colour are active.
* For an active pair, before applying the transposition there is
  a fresh $z$ immediately before $X$. The transposition exchanges
  the successors of $z$ and $Y_*$. Mark $z$ as the occurrence at $X$
  and $Y_*$ as the other occurrence.
* For a passive pair, $z$ was fixed. The transposition inserts $z$
  immediately after $Y_*$, cancelling the consecutive factors
  $x_{Y_*}x_z$. These factors may be erased.

Consequently, for $D$ the old $T$ order on the contacts, and $E$
the union of the two old colour orders restricted to their respective
contacts by first return, the exact remaining cyclic words are those
of $Dh$ and $Eh$ in the contact letters. To see this simultaneously,
erase the passive pairs first. On each active order, taking first
returns to its marked positions commutes with exchanging successors
there. Old $X$ positions themselves are unmarked and have trivial
letters. A cycle missing all marks contributes an empty word.

## The centre and the stations

Use $m$ stations, each with four contacts $a_i,b_i,c_i,d_i$
in this order, of colours $U,V,U,V$. On a separate centre list
use one contact of the same colour for each of these $4m$ contacts,
paired to its namesake. Station lists use the child pivots and the
centre uses the initial pivot. Put
$$
                p=K,\qquad q=Y^{-1}K,\qquad S=KJ^{-1}.
$$
In the centre order $C$ each index $i$ in $L$ order contributes
$$
              a_{Si},\quad d_i,\quad b_{qp^{-1}i},\quad
                                       c_{pqp^{-1}i}.             \tag{5}
$$
Here
$$
 qp^{-1}=Y^{-1},\qquad S^{-1}pqp^{-1}=JY^{-1},\qquad
 S^{-1}q^{-1}pqp^{-1}=L.                                         \tag{6}
$$
For the last equality use $K^{-2}YK=Z^{-1}$. Conversely one may
start with $p,q,S$, define $L$ by the last equality, and impose
fullness and the two prefix tests on the first two expressions.
Taking
$$
 K=p,\quad Y=pq^{-1},\quad Z=p^{-1}qp,\quad J=S^{-1}p
$$
gives (1), since $YKZ=pq^{-1}p\,p^{-1}qp=p^2$ and
$JZ^{-1}Y^{-1}=S^{-1}q^{-1}pqp^{-1}$. These changes are inverse.

In each colour the two occurrences of a station at the centre form
a noncrossing pair in the centre order restricted to that colour.
Indeed an alternating list $l_i,r_{Fi}$ in $L$ order with mates
$l_i,r_i$ is noncrossing exactly when $F\le L$. Multiplying the
list cycle by its matching gives $F$ and $LF^{-1}$ on the two types.
The maximum $m+1$ cycles is equivalent to noncrossing, since a
crossing pair applied first makes a split and then a join, and
successive adjacent pairs of a noncrossing matching always split.
For the $V$ list use $F=qp^{-1}$, and for $U$ index $a_{Si}$ as
$l_i$ and $c_{Si}$ as $r_i$.

The $Eh$ words therefore just give the same centre letter at the
two contacts of each station in each colour. In detail, with $H$
the restriction of $C$ to a colour and $M$ the matching there of
the two contacts of each station, the first returns to the centre
are $HM$. If the centre letters are $t_i$, the factor at a visit
to $i$ is $t_i t_{Mi}^{-1}$, since the next contact is its satellite
mate. An adjacent pair with $H i=M i$ gives a singleton return at
$M i$ forcing equality. Remove those two positions. The factor at
$i$ has also become trivial, and suppressing it leaves the smaller
return system, as the predecessor of $i$ now goes to $H M i$.
For the last pair both factors are trivial after equality. Conversely
equal letters satisfy every such word. This proves equality of the
relations over arbitrary groups. Write the centre letters at $a_i,c_i$
as $x_i^{-1}$ and at $b_i,d_i$ as $y_i^{-1}$. The station letters
are $x_i,y_i$ respectively.

## Combining the lists and reading the words

First keep the centre and the stations separate. On station slots
write $D_0$ for the order
$$
                 a_i\to b_i\to c_i\to d_i\to a_{Si}.
$$
The first return of $(C\sqcup D_0)h$ to the centre is $CD_0$,
with station and centre identified by name. At a centre contact $e$
the two-step word is $v_e^{-1}v_{D_0e}$, where $v_e=x_i$ or $y_i$
is its station letter. By (5) and (6) the cycles are exactly
$$
                   (d_i),\qquad (a_i,c_{pi},b_{qi}).             \tag{7}
$$
Indeed $C a_{Si}=d_i$, $C b_i=c_{pi}$, $C d_{pi}=b_{qi}$ and
$C c_{qi}=a_{SLp q^{-1}p^{-1}qi}=a_i$.

For each $S$ cycle select one $i$. Immediately before centre $d_i$
insert that cycle's whole station list, beginning at station $a_{Si}$
and ending at station $d_i$. This specifies the single old $T$ order
$D$ on contacts. Equivalently exchange the two outputs centre $d_i$
and station $a_{Si}$ in $C\sqcup D_0$. The exchange also acts on
the outputs after multiplying by $h$. These positions formed precisely
the two-cycle for $(d_i)$ in (7), so it becomes two singletons.
Different exchanges are disjoint and no triple is changed.

The resulting relations from the $d$ positions say
$y_i=x_{Si}$ everywhere and $x_{Si}=1$ for each selected $i$.
Now put $w_i=x_i^{-1}y_i=x_i^{-1}x_{Si}$. The triples give exactly
$$
                      w_i w_{pi}=w_{qi}.
$$
The only integration conditions for the $w_i$ are $W(S;w)=1$.
Indeed start at each pinned $x_{Si}$ and propagate
$x_{Sj}=x_j w_j$ once around the cycle, then set $y_j=x_{Sj}$.
This also works for singleton cycles. Finally put $u_j=w_{Kj}$.
Using $i=Kj$ in the triples gives
$$
 u_j u_{Kj}=u_{K^{-1}qKj}=u_{Zj}.
$$
The product order becomes $K^{-1}SK=J^{-1}K$. Conversely,
$w_i=u_{K^{-1}i}$ gives the triples and the integration products
from (2). The original four lists and (2) thus have isomorphic
presentations by the given eliminations, with no spare generators.

## Size and recovery

There are two initial pairs, $2m$ auxiliary pairs for private pivots,
$8m$ contact pairs and $4m$ final expansions. Thus $r=14m+2$.
The construction uses general ternary bits, independently at every
expansion. The first order determines the numbering of the leaves
and $\pi$ from the final matching.

Mark the fresh positive $z$ names as centre positions and the old
positive $Y_*$ names as station positions, with the four slot types.
Their order in the first contour is the required interleaving, since
each $z$ was introduced directly before its $X$. The mate of $+z$
is $-Y_*$, the end following $+Y_*$ in the first order. Thus the
marks and matching recover the contact bijection. The maximal station
runs are precisely the inserted $S$ cycles. Each reads consecutive
whole stations in $a,b,c,d$ order. Give these stations temporary
distinct names, closing the runs to obtain $S$. Delete the runs
and read the centre in blocks (5), with the name at $d_i$ indexing
the block. This recovers $L, qp^{-1}, pqp^{-1}$ and therefore
$p,q$ and the input of (1). Returning to numerical $L$ requires at
most $m$ choices of origin. The marks cost only a fixed alphabet
per pair. The number of possible bit-labelled trees is exponential
in $r$. Applying the general ternary count over its sizes
$2r-2\le N\le4r-4$ gives (3).

## A strict change to the group

On $0,\ldots,4$ use
$$
 Y=(1\,2)(3\,4),\quad Z=(0\,3\,4\,1),\quad
 K=(0\,2\,3\,4),\quad J=(3\,4).
$$
Then $L=(0\,1\,2\,3\,4)$, $Y^{-1}=Y$ and $JY^{-1}=(1\,2)$
are the two required prefixes. The cubic equations alone give
$u_3=1$, $u_0=u_1^2$, $u_2=u_1^{-2}$, $u_4=u_1^{-1}$, leaving
$u_1$ freely generating an infinite cyclic group. Since $J^{-1}K$
fixes $1$, the added words kill the group. Here the construction
uses 72 pairs including the two initial pairs.

[Direct verification of the lists, both substitutions and recovery](verify_ternary_cubic.py)
