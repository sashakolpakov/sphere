# Four occurrences per letter in the three-block square

Use the [three-block criterion](one-alternating-identity-in-three-imprimitive-blocks.md)
with rightmost-first permutations and left-to-right words.
The [verifier](verify_four_occurrence_square.py) uses the same two template numbers 0 and 7 as the proof.
All notation below is zero based.
On 12d names $(t,i)$ with $0\le t\le11$ and $i$ modulo $d$ write $t_i$
for that site. Choose an arbitrary permutation $\pi$ of the indices.
For both templates take
$$
 Y=(0,4)(1,5)(2,6)(3,7)(8,10)(9,11)
$$
with zero offsets. Take the perfect matching $M$ with pairs
$$
 (0_i,3_{i+1}),\quad(1_i,2_{i+b}),\quad
 (u_i,(u+1)_{\pi i})\quad (u=4,6,8,10).
$$
Put $S=M Z$. The following table specifies $Z$ by its list of images
and additive offsets in the *source* slots.

| Case | $b$ | Images | Offsets |
|---|---|---|---|
| 0 | 0 | 8,9,11,10,3,5,1,7,6,0,4,2 | 0,0,0,−1,1,0,0,0,0,−1,0,0 |
| 7 | 1 | 8,11,9,10,4,2,1,7,3,5,6,0 | 1,0,−1,0,0,1,−1,0,1,0,0,−1 |

Both $Y,Z$ pairs are connected and plane. Indeed on the twelve slots
alone they are transitive. In case 0 the cycles of $Z$ have total
offsets $-1,0,0,0,0$ (ordered by least element in each cycle).
The cycles of $Z Y$ have total offsets $-1,0,0$.
In case 7 the four $Z$ cycles have zero total offsets and the
four $Z Y$ cycles have totals $-1,0,1,0$.
Thus the full orbit condition and $cZ+c(ZY)=6d+2$ follow.
For reference, these are the $ZY$ cycles in their actual order.
Brackets contain a piece to be continued with the specified previous or next index.

* Case 0 has $[0_i,3_{i+1},7_{i+1},10_i,6_i,11_i]$ continuing at
  $0_{i-1}$, and the individual cycles
  $(1_i,5_i,9_i,2_i)$ and $(4_i,8_i)$.
* Case 7 has $[0_i,4_i,8_{i+1},6_{i+1},9_i]$ continuing at
  $0_{i-1}$ and $[3_i,7_i,10_i]$ continuing at $3_{i+1}$.
  There are also $(1_i,2_{i+1})$ and $(5_i,11_i)$.

## The group

Give $S$ arrows arbitrary labels $x_j$, keeping $Z,Y$ bare. Let
$M=S Z^{-1}$ carry the resulting labels $m_j=x_{Z^{-1}j}$. The
labelled equation $S^2=Y S Z$ is exactly the original square and its
group rows. It gives $M=S^{-1}Y S$, hence $M$ is involutive including
labels. The labelled equation can now be written
$$
                      Z M Z^{-1}= M Y M.
$$
Conversely these two conditions on $M$ suffice by substitution.
The displayed equation on underlying permutations holds in both
templates by tracing the six listed pairs of $M$ through $Z$.
On labels, the two sides at $Zj$ compare $m_j$ and
$m_{Z j}m_{Y M Z j}$. It suffices to use the six directed
representatives of $M$, since each reverse equation is the inverse.

Write $u_i,v_i,c_i,d_i,p_i,q_i$ on the six pairs in the indicated
order at the first end. The values at the other ends are the inverses.
In indices below put $j=\pi^{-1}i$. The right sides are as follows.

| Left | Case 0 | Case 7 |
|---|---|---|
| $u_i$ | $p_i q_i^{-1}$ | $p_{i+1} q_{i+1}^{-1}$ |
| $v_i$ | $p_j^{-1} q_j$ | $q_j^{-1} p_j$ |
| $c_i$ | $u_i^{-1} c_i$ | $c_i v_{\pi i}$ |
| $d_i$ | $v_i d_i$ | $v_{i-1} d_i$ |
| $p_i$ | $d_i u_{\pi i-1}^{-1}$ | $u_i^{-1}c_i$ |
| $q_i$ | $c_i v_{\pi i}$ | $d_i u_{\pi i-1}^{-1}$ |

In case 0 the middle two rows give $u_i=v_i=1$. In case 7 the
third gives $v_i=1$, so $p_i=q_i$ and then $u_i=1$. Both
presentations thus leave
$$
                  u_i=v_i=1,\qquad c_i=d_i=p_i=q_i=w_i
$$
with each $w_i$ free. Conversely all such choices satisfy the rows.
This proves the free group claim for every $\pi$.

## The remaining target

Take any $B\le ZY$ in shortest transposition length with $|B|=6d-1$
and $L=BY$ full. Then $Y,Z\le L$, since $L Y^{-1}=B$ and
$c(L Z^{-1})=c(B(ZY)^{-1})=12d+1-cZ$.
Conversely all allowed $L$ arise so.
For $K=S^{-1}Y L^{-1}Z$ the words in the three-block test are forward
products of $x$ along $K^{-1}=Z^{-1} (BM) Z$. These become the forward
products of $m$ along $BM$ on changing the names by $Z$.
Thus impose just one word per $BM$ cycle. Each $u_i$ in slot number
$u\in\{4,6,8,10\}$ contributes $w_i$ and each $(u+1)_{\pi i}$
contributes $w_i^{-1}$. Slots of numbers below four contribute nothing.

For fixed $B$ the permutations $S$ distinguish the choices $\pi$,
and the comparison in the three-block criterion bounds the successful
count by $144\cdot12d\, S_{72d}$. Even varying $B$ costs at most
$4^{12d}$ by the prefix condition.

## Removing the occurrences that always cancel

Write $F=ZY$, so $B$ preserves every $F$ cycle. In case 0,
the $F,M$ orbit at $5_{\pi i}$ consists of the two $F$ cycles
$$
        (1_{\pi i},5_{\pi i},9_{\pi i},2_{\pi i}),\qquad
        (4_i,8_i).
$$
Every crossing in the first direction reads $w_i^{-1}$ and
every crossing back reads $w_i$. All other steps are bare.
Thus every word on this orbit reduces freely to one.
On the large $F$ cycle there are just four occurrences per
letter, positive at $6_i,10_i$ and negative at $7_{\pi i},11_{\pi i}$.

In case 7 delete slots $1,2,5,11$ by first return in $BM$.
The first two give bare words on their own. At $4_i$ follow $M$
to $5_{\pi i}$. Whether $B$ fixes that position or swaps it with
$11_{\pi i}$ the next $M$ traversal cancels the first, going back
to $4_i$ or across to $10_i$. The same holds starting at $10_i$.
Thus on the two long $F$ cycles use $B$ restricted there, composed
on the right with the following permutation.
$$
 \begin{array}{c|l}
 \text{steps}&\text{values}\\\hline
 (0_i,\ 3_{i+1})&1\\
 (4_i,\ 10_i)\ \text{if }B(5_{\pi i})=11_{\pi i},
       \ \text{otherwise two fixed sites}&1\\
 (6_i,\ 7_{\pi i}),\ (8_i,\ 9_{\pi i})&
           w_i\text{ out and }w_i^{-1}\text{ back}.
 \end{array}
$$
This gives the full quotient on four occurrences per variable.
One can fix the subset of bare pairs $4_i,10_i$ at cost $2^d$,
retaining the condition on their images under $\pi$.

## The first template has an exponential bound

For case 0 the number of permutations $\pi$ that work for some
$B$ is at most $C^d$, even with only the binary group test.

Restrict to the large $F$ cycle. Put $V=B F^{-1}$ and $G=F M$,
so $BM=VG$. The $G$ cycles are the fixed sites $3_i$ and the
single cycle with consecutive portions
$$
    11_j,\quad 6_{\pi^{-1}j},\quad 10_{j-1},\quad
           0_{\pi(j-1)-1},\quad 7_{\pi(j-1)}
             \qquad(j\text{ decreasing}).
$$
Delete the fixed sites from $V$ by first return, obtaining $V'$.
It is a prefix in **both** of the following orders.

1. The inverse of the large $F$ cycle with the fixed sites of $G$
   removed. Indeed $B\le F$ implies $V\le F^{-1}$, and restriction
   preserves noncrossing partitions.
2. The inverse of the long $G$ cycle. Indeed $V,G$ are the pair
   $U,X$ of the [exact rank lemma](the-exact-rank-of-extra-words-in-the-twisted-square.md)
   conjugated by $Z$. In detail $ZUZ^{-1}=L Z^{-1}=B F^{-1}$
   and $ZXZ^{-1}=ZY M$. Thus they are plane in product convention.
   Deleting points fixed by $G$ discards leaves or entire peripheral
   components, so the pair with the long $G$ cycle is still plane.
   This is the claimed prefix.

On the long $G$ cycle give the five positions in portion $j$
the binary potentials
$$
                 0,\quad w_{\pi^{-1}j},\quad 0,\quad
                       w_{j-1},\quad w_{j-1}.
$$
The successive differences in $G$ order are precisely the binary
labels of $M$. If the potentials are constant on $V'$ cycles all
$BM$ words vanish. Indeed after skipping the bare $G$ fixed
points the words are read on $V'G$ and telescope. Hence the
identifications within the $V'$ cycles connect every variable to
zero. Otherwise assigning one to a component disjoint from zero
contradicts the binary test.

Record $V'$ separately in the two displayed numberings, costing
at most $4^{10d}$ pairs of noncrossing partitions. To identify
the numberings, start at the positions $11_j,10_{j-1}$, known
in both. Any identified position aligns its entire $V'$ cycle
using the cyclic direction. At an identified position of positive
type $6$ one learns $\pi^{-1}j$. At either of the last two
positions in a portion one learns $\pi(j-1)$. Either kind of
discovery of $\pi i$ aligns all three positions carrying $w_i$
across the records. Continue these two operations. Connectivity
to zero proved above recovers all of $\pi$. This proves the bound
without recording $B$ separately.
