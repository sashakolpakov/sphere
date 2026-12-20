# Triangle returns in the six-column walk system

Here is a width-six family for the [single walk transfer](a-single-walk-group-in-the-three-layer-action.md).
Its input consists of a permutation of order dividing three and a
partition that is noncrossing in two orders. A short elimination test
reduces the full group to one relation per triangle, with a reflection
identifying opposite triangles. There is a passing example with two
pairs of triangles. No asymptotic lower gain is claimed here.

## The input

Take $m\ge5$ coprime to six. On $\mathbb Z/m$ write
$$
              T i=i+1,\qquad ri=-1-i,\qquad di=-2-i .
$$
Compose permutations rightmost first. Take $Y^3=1$, $rYr=Y^{-1}$.
Use $2m$ rows $e_i,o_i$. The following table gives involutions on
the rows. A pair in the middle column acts on the two banks separately.
A single entry in the last column gives the map of indices from the
even bank to the odd bank, with the inverse on the way back.

| Name | Preserve banks | Interchange banks |
|---|---|---|
| $a$ | | $d$ |
| $M$ | | $r$ |
| $S$ | $(r,T^{-3}r)$ | |
| $J$ | $(Yr,d)$ | |

Define
$$
 Z=JMJ,\qquad N=ZJZ,\qquad K=ZSZ,\qquad O=KZK,\qquad B=JaJ.
$$
The first test is that each of
$$
           Ja,\quad ZJ,\quad KZ,\quad aK
$$
is a full cycle on the rows. The following identities will also be
used.
$$
                M=aSaSa,\qquad KaK=B,\qquad O=aNaNa.       \tag{1}
$$
For direct verification, the indices of $Z,B,O$ from even to odd are
$T^{-1}Yr,\ Yr,\ T^{-1}Y^{-1}TYr$, respectively. The two banks of
$N,K$ have maps
$$
 N=(YT^{-1}Yr,T^{-1}YT^{-1}r),\qquad
 K=(YTYr,T^{-1}Y^{-1}T^{-1}r).
$$
Substitution gives (1) using only $Y^3=1$ and the two inversions
by $r$. Squaring the four cycles in the first test and restricting
to the even bank gives $YT,YT^{-1},YTY,T^{-1}Y^{-1}$ respectively.
Thus it suffices to check that $YT,YT^{-1}$ are full, since
$YTY$ is conjugate to $Y^{-1}T$.

Choose a permutation $\rho$ of the $m$ indices. Form a matching $A$
by pairing $e_i$ to $o_{\rho i}$. Require it to be noncrossing in
both cyclic orders
$$
        e_i,\ o_i,\ e_{P i},\ o_{P i},\ \ldots
                   \qquad(P=T^3,\ YT).                      \tag{2}
$$
Using the expanded orders specifies the orientation convention.

## The six columns

Use columns $0,\ldots,5$. The following lists specify the horizontal
matching of rows for each pair of columns.
$$
\begin{array}{c|ccccc}
  \text{column pair}&01&12&23&34&45\\ \hline
  \text{matching}&A&J&Z&K&a\\
  \text{type}&Q&R&Q&R&Q\\[2pt]
  \text{column pair}&02&03&14&25&35\\ \hline
  \text{matching}&M&S&B&N&O\\
  \text{type}&P&S&P&S&P
\end{array}
$$
For each matched row pair impose the rectangle on those two columns.
A fixed point contributes no rectangle. Order the slots at each
incidence by types $P,Q,S,R$, skipping absent entries. Use the same
order at both ends.

At each row this is the column table of the
[four-matching system](a-boundary-swap-in-the-four-matching-square-system.md)
for $n=3$, possibly with individual $R,S$ edges deleted. The $P,Q$
cycle remains. At columns 2 and 3 the $Q,R$ matchings form an
alternating path and $P=RQR$, $S=QRQ$. These are the full local
graphs in the same reference. At column 4 only $S$ is absent,
using $B=KaK$. At column 5 put $R=aNa$, so $S=aRa=N$ and
$P=RaR=O$ before deleting $R$. Here $aN$ is full, since
$N=ZJZ$ and the even bank of $(aN)^2$ is conjugate to $T$.
Thus these charts are connected and plane too. In this argument
two involutions whose product is full on an even set give an
alternating path, since on a closed even circuit their product
would have two orbits.

After removing $A$ the first two columns are paths as well. Their
products $MS$ and $BJ$ give exactly (2), by multiplication in the
table. The slots for inserting $Q$ lie after $P$ and before the
other type. Following the path face between successive such slots
crosses the other type and then $P$, skipping a missing step.
This gives $MS$ and $BJ$ respectively. Condition (2) therefore
checks both insertions.

There are $6m+4(m-1)=10m-4$ squares. Each of $J,K,S,N$ has two
fixed points by the alternating paths. Given the order of the
columns and a choice for $e_0$, the full $MS$ cycle names the
rows by (2). The matching $J$ then gives $Y$, and $A$ gives $\rho$.
Consequently the number of passing pairs is at most
$$
                  6!\,(2m)\,48\, S_{80m-32}.                \tag{3}
$$

## A group criterion

Use generators $x_i$ with $x_0=1$. Write
$$
       w_i=x_i^{-1}x_{ri},\qquad
       \Delta_i=w_i w_{Yi} w_{Y^2i}.
$$
Consider the presentation
$$
      x_i=x_{di}=x_{\rho i},\qquad \Delta_i=1
                                   \quad\text{for all }i.    \tag{4}
$$
This is always a quotient of the walk group. The following test
makes the two groups isomorphic.

* Use symbols $\delta_i$ and one symbol for each pair of distinct
  $Y$-orbits exchanged by $r$. Write $D_i$ for the symbol of the
  pair containing $i$. Omit $D_i$ if its orbit is preserved by $r$.
* Make a list of the $\delta_i$ on each $\rho$-cycle. Also make
  the list $\delta_i,D_i,\delta_{di},D_{di}$ for each $d$-orbit,
  using the displayed multiplicities even at a fixed point.
* Whenever a list has just one occurrence left, discard its
  symbol from every list. Require all symbols to disappear.

For example the quotient alone gives a padding restriction. Suppose
$Y$ has $k$ pairs of triangles, with the other points fixed. Over
$\mathbb F_3$ a fixed point contributes $3w_i=0$. Modulo $x_0=0$
and the $d$ identifications there are $(m-1)/2$ variables and at
most $m-c(\rho)+k$ further independent equations. A pass requires
$m-c(\rho)\ge(m-1)/2-k$.

### Reducing the group to a single lifted identity

Use edge labels from rows to columns in any group $G$. Pin column
zero and row $e_0$ to one. At a column with labels $g_u$ lift a
row matching $F$ by
$$
           (u,h)\longmapsto(Fu,h\,g_u g_{Fu}^{-1}).
$$
A rectangle says exactly that the lifts at the two columns agree.
At a fixed point use label one. Products of lifts made with the
same column labels lift the corresponding products. Conversely
any lifted alternating path with inverse labels on its two
directions and identity at fixed points gives unique column
labels normalized at $e_0$, by following the path.

Keep $M,S$ unlabelled, meaning their lifts have all labels one.
Write $x_i,z_i$ for the column 1 labels at $e_i,o_i$. Then
$z_{\rho i}=x_i$ by $A$. In the rest of this proof let the
matching names denote lifts. At column 1 lift $J$ and an auxiliary
copy of $a$ by these labels. Thus $B=JaJ$. At column 2 the path
$M,J$ determines the labels, forcing $Z=JMJ$, $N=ZJZ$. At column
3 the path $Z,S$ forces $K=ZSZ$, $O=KZK$. At column 4 the path
$B,K$ forces a lift $C=KBK$ of the underlying matching $a$.
Finally $C,N$ give a path at column 5. The last requirement is
exactly $O=CNCNC$ by (1). All the indicated products giving new
matchings are conjugations of earlier matchings, so the fixed
point convention holds throughout.

Conjugating this last equality by $K$ gives
$Z=B(KNK)B(KNK)B$. Multiply by $B$ on the right and conjugate by
$J$. Since $KNK=ZSJSZ$, the result is
$$
 L^{-1}=(L D)^2,\qquad L=aM,\qquad D=(JS)^3 S M.             \tag{5}
$$
This deduction is reversible. Here $D$ is a lifted permutation,
distinct from the list symbols $D_i$.

### The two sets of equations

Set
$$
 \xi_i=x_i z_{di}^{-1},\qquad
 \delta_i=z_i^{-1}x_i,\qquad H_i=x_i\Delta_i x_i^{-1}.
$$
The arrows of $L,D$ and their labels in traversal order are
$$
\begin{array}{c|c|l}
 &\text{arrow}&\text{label}\\ \hline
 L&e_i\to e_{i-1}&\xi_{i-1}^{-1}\\
 L&o_i\to o_{i-1}&\xi_{ri}\\
 D&o_i\to e_i&H_i\\
 D&e_i\to o_{i+3}&
 z_{ri} z_{i-1}^{-1} z_{r(i+2)} z_{i+1}^{-1}
 z_{r(i+4)} z_{i+3}^{-1}.
\end{array}                                                  \tag{6}
$$
Indeed $SM$ sends $o_i$ to $e_i$ and $e_i$ to $o_{i-3}$.
The three $JS$ steps act by $Y$ on the even bank and by $T^2$
on the odd bank. Only the $J$ steps have labels there.

Equation (5) implies $L,D$ commute, since $LD$ commutes with
its own square. Comparing the arrows from $o_{i+1}$ in (6) gives
$$
 H_{i+1}=\xi_{di} H_i \xi_i,\qquad
 w_{i+1}^{-1}\Delta_{i+1}w_{i+1}=\delta_i\Delta_i\delta_{di}.
$$
Cyclic shift and reflection give
$\Delta_{Yj}=w_j^{-1}\Delta_j w_j$ and
$\Delta_{Yrj}=\Delta_j^{-1}$. Thus the second equation is
$$
                  \delta_i\Delta_i\delta_{di}\Delta_{di}=1. \tag{7}
$$
A preserved $Y$-orbit has a point fixed by $r$ because its size
is odd. Starting at that point gives $\Delta=1$ since the other
two factors are inverses in a triangle. On a pair of orbits all
$\Delta$ values are conjugates of one value or its inverse.
The other lists correspond to the products of $\delta_i$ in
successive $\rho$ order, which telescope since $z_{\rho i}=x_i$.
The list test now forces every $\delta_i,\Delta_i$ to be one.

Hence $x=z$, $H_i=1$ and $\xi_{di}=\xi_i^{-1}$. Read (5) on
$e_i$ using (6). The label of $D$ there is now
$\xi_{i-1}^{-1}\xi_{i+1}^{-1}\xi_{i+3}^{-1}$. The equation,
inverted and cyclically shifted, becomes
$$
         \xi_{i-1}\xi_i\xi_{i+1}\xi_{i+2}\xi_{i+3}\xi_{i+1}=1.
$$
Thus a consecutive triple product is conjugate to the inverse
of the triple two steps later. The triple centred at $-1$ is
one by $d$ symmetry and $\xi_{-1}=1$. Stepping by two reaches
every triple. Then $\xi_i=\xi_{i+3}$, so all are one. This
proves (4) under the list test.

Conversely any solution of (4) with $z=x$ makes every label
in (6) one and satisfies (5), even without the list test.
The constructions assign words to the generators in both directions.
Reconstruction on the paths is unique and keeps the $x_i$.
This proves the quotient and isomorphism assertions.

## What the list test can certify

For inputs satisfying the list test, the walk group is trivial
**if and only if** $m=6k+1$ with $k$ pairs of triangles and a
single fixed point, and $m-c(\rho)=2k$. All passes certified by
this test together give at most exponentially many inputs.

To see the necessity, let $k$ count the paired triangles and
$h$ the pairs of distinct singleton orbits. There is just one
preserved orbit, containing the unique $r$-fixed point. It is a
singleton or a triangle. The $\mathbb F_3$ calculation above
applies in either case, since a preserved triangle contributes
no equation. The list at the fixed point $f=-1$ of $d$ cannot
be a pivot because each symbol occurs twice there. Discard it.
Each remaining list can supply at most one pivot. Thus
$$
 m+k+h\le c(\rho)+(m-1)/2,\qquad
 (m-1)/2-k\le m-c(\rho)\le(m-1)/2-k-h.
$$
This forces $h=0$. A preserved triangle would now give $3\mid m$,
so the stated equalities follow.

Conversely the incidence matrix of lists versus symbols is square
under these equalities. Order its rows and columns by the pivots,
choosing one at a time. Each pivot row has a single occurrence of
its own symbol and all its other occurrences are earlier symbols.
All rows are used.

Transpose this elimination. Put a variable at each $\rho$-cycle
and each nontrivial $d$-pair, and use the constant one for the
omitted $d$-fixed point. A $\delta_i$ column gives equality of the
two variables at $i$, with $\delta_f$ pinning the corresponding
$\rho$-cycle to one. A triangle column gives the word $\Delta_i$,
written with the variables at $d$-pairs. Indeed the indices of its
six letters are
$$
             i,ri,\ Yi,rYi,\ Y^2 i,rY^2 i .
$$
These are exactly the two opposite triangles. An occurrence of $f$
contributes one and is absent from the matrix. This presentation
is (4) based at $f$ instead of zero, since the other triangle words
are redundant by cyclic shift and reflection. Changing the pin
amounts to multiplying all $x_i$ on the left by the same factor.
In reverse order each column forces its pivot variable to be one
because there is only one occurrence left. This proves sufficiency
in arbitrary groups.

### Recovery for this particular test

Record the two cyclic orders in (2) separately, each with its own
noncrossing matching and even and odd positions. This takes $O(m)$
bits, for instance by recording opening and closing parentheses on
each list. On the first index set recover $T$ from $T^3$ by
coprimality. On the second write $q$ for its order on indices.
Record $d$ in each chart, at cost $O(\log m)$ since $d$ reverses
both $T$ and $q=YT$ and has a unique fixed point. Indeed
$d=T^{-1}r$ and $d(YT)d=T^{-1}Y^{-1}$.

It remains to reconstruct the bijection $\sigma$ from the first
index set to the second. It intertwines $d$ and $\rho$ in the two
charts and satisfies
$$
                (\sigma^{-1} q \sigma T^{-1})^3=1 .           \tag{8}
$$
Start with the $d$-fixed point. Propagate known matches and their
inverses along $d,\rho$. Also use every cyclic shift of (8) and
its inverse. When five of the six crossings are known along such
a path, the sixth is forced by closure. This scan needs no record
of choices because all updates hold in the original bijection.

The reverse elimination proves the scan completes. In that order,
a determined $d$-pair means both its positions are matched, and
a determined $\rho$-cycle means all its positions are matched.
A $\delta_i$ step determines the next row by propagation. A
triangle step has just one remaining occurrence among the six
letters above. The actual crossing indices of (8) in the first
chart are the three triangle positions $j$ and their predecessors
$j-1=d(rj)$. Hence either all crossings are known or only one is
missing. The scan can start immediately after the missing crossing
and trace the other five. This determines the next row in the
triangular order. All matches follow, so $Y$ is recovered as
$\sigma^{-1}q\sigma T^{-1}$ after naming the first chart from a
chosen origin. This proves the exponential estimate. It leaves
open the cases of (5) in which the list test stalls.

## Example

Use $m=13$ and the cycles
$$
 Y=(0\,3\,11)(1\,9\,12)(2\,4\,7)(5\,8\,10),
 \qquad \rho=(0\,3)(2\,12\,8)(7\,10).
$$
The list test succeeds. In (4) the identifications give
$$
 (x_i)_{i=0}^{12}=(1,u,1,1,u,v,v,u,1,1,u,1,1).
$$
Then $\Delta_0=u$ and $\Delta_2=u^{-1}v$, killing both generators. The [checker](verify_six_column_triangle_returns.py)
checks the two orders, all charts, both presentations and the
lift computations on noncommuting labels.
