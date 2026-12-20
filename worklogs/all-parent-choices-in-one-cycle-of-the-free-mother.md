# All parent choices in one cycle of the free mother

Use $F(t,p,q)$ with the six first returns of
$t,p,q,pt,qt,qp^{-1}$. The input consists of independent choices
$$
                0\le k_j<j\qquad (1\le j\le m).
$$
There are $m!$ choices. They all pass the free group equations
and give distinct full cycles. The length of **two lists of
words in one common basis** is the remaining price. In particular
a subfamily can be used with its own price bound.

## One full cycle between two rows

Write $n=m+1$ with indices $0,\ldots,m$. Fix a full cycle
$\sigma$. In $F_m$ take $D_0=1$, and $D_i,u_i$ with joint
generation and normal generation by the $D_i$. Require
$$
       \prod_{i=0}^m D_i u_i=\prod_{i=0}^m D_{\sigma i}u_i.         \tag{1}
$$
Put $u_m=1$ by cancelling the final factor. Charge
$b=\sum_i(|D_i|+|u_i|)$. The number of cycles passing with
price at most $b$ is bounded by
$$
                        E_{n,b+2n-1}                              \tag{2}
$$
in the [one-walk count](one-walk-in-a-free-group-for-the-unrestricted-mother.md).
Indeed adjoin a fresh $z$ and take a source $i$ followed immediately
by a target $\sigma i$ at each time $i$. Use pair words $D_i z$.
Both visits have the same walk value $P_i$, starting at $P_0=1$
with step $z^{-1}u_i$ to $P_{i+1}$. The two products agree by
(1) after discarding the same final suffix. The pair words normally
generate because $D_0 z=z$. For joint generation the walk gives
all $P_i P_{\sigma i}^{-1}$, hence all $P_i$ because $\sigma$
is full. The conjugated source words therefore give all $D_i z$,
hence $z$ and all $D_i$. The steps recover the $u_i$. This proves
(2), since the oriented matching recovers $\sigma$.

The general test (1) already captures unrestricted growth.
Take the [rank one less test](a-single-cycle-of-comparisons-in-the-free-mother.md#a-test-in-rank-one-less)
and number by the successful order $\delta$ starting at the fixed
index $o$ where $d_o=1$. Put $\sigma=\delta^{-1}\tau\delta$
in this numbering, viewing $\delta$ as a list indexed from zero.
Write $d_i,h_i$ in the new numbering and set
$$
                  D_i=d_i,\qquad u_i=d_{\sigma i}^{-1}h_i h_{i+1}^{-1}
$$
with cyclic subscripts. Both products are one. Recover all $h$
from one empty $h$ and the successive differences. After
discarding the final $u$, the missing difference is still
determined since their cyclic product is one. The price is at
most $2\sum(|d|+|h|)$. Recover
$\delta$ by following $\sigma$ from zero, assigning the labels
$o,\tau o,\tau^2 o,\ldots$ successively. Rotate the recovered
order to start at $1$ if desired.

## A basis solution for every cycle

For the construction take $D_1,\ldots,D_m$ to be any free basis,
measured in another common free basis. Start with the one-site
cycle on $0$, an array $p_0=1$, and $f_0=1$. To insert $j$ after
$k=k_j$ in the current cycle take
$$
      a_j=\sigma k,\qquad f_j=p_k,\qquad B_j=D_jD_{a_j}^{-1}.
$$
Before moving to the next step make precisely these changes.
$$
\begin{split}
   \sigma k&\gets j,\qquad \sigma j\gets a_j,\\
   p_i&\gets f_j B_j f_j^{-1}p_i\qquad(k<i<j),\\
   p_j&\gets f_j B_j .
\end{split}                                                       \tag{3}
$$
The $f$ values once taken are permanent. At the end use
$$
              u_{j-1}=D_{j-1}^{-1}f_{j-1}^{-1} f_j
                 \quad (1\le j\le m),\qquad u_m=1.               \tag{4}
$$
This proves that the following price suffices in (2).
$$
       b=\sum_{j=1}^m |D_j|+
           \sum_{j=1}^m |D_{j-1}^{-1} f_{j-1}^{-1} f_j| .         \tag{5}
$$
One may instead upper bound it by twice the basis inventory
plus $\sum_j|f_{j-1}^{-1}f_j|$. Recover every choice by erasing
the largest site repeatedly and taking its predecessor before
each erasure. Hence if $C(m,b)$ counts parent sequences admitting
(5) at most $b$, any unbounded $\log(1+C(m,b))/(m+b)$ suffices
by (2). The count $m!$ is before the price cutoff.

To check the construction, keep a temporary final factor
$u_j=D_j^{-1} f_j^{-1}$ at stage $j$, starting with $u_0=1$.
Maintain that both rows multiply to one and that $p_i$ equals
the product of the second row strictly before $i$. At step $j$
multiply the old last $u_{j-1}$ on the right by $f_j$ and
append the new column. This makes (4) permanent at $j-1$.
The first row stays trivial. Write the old second row as
$f_j D_{a_j} W=1$. The new one is
$$
       f_j D_j W f_j D_{a_j} D_j^{-1} f_j^{-1}=1 .
$$
Thus the new prefix before $j$ is $f_jD_jD_{a_j}^{-1}$,
and the other changed prefixes have exactly the multiplier
in (3). This proves the invariant. Removing the temporary last
factor gives (1). In particular the two rows in the final
construction both multiply to $f_mD_m$.

## Direct count of unmarked outputs

Restore the final $u_m$ making both products one. In (4) this
is just $(f_mD_m)^{-1}$. Write $d$ for the sum of the lengths
including this word, so $d\le2b$. Set $M=8m+2+d$. The number
of different full cycles passing at this $m,d$ satisfies
$$
                   \#\{\sigma\}\ \le\ 48(m+1) M S_{2M}.           \tag{6}
$$
In particular (5) gives $C(m,b)\le \sum_{M=8m+2}^{8m+2+2b}
48(m+1) M S_{2M}$.

Use the [signed orders](signed-words-between-two-orders-with-neutral-letters.md)
on the rows in (1) with $m+1$ neutral symbols $u_i$ and $m$
active symbols $D_i$, omitting the dummy $D_0$. Match slots
by free cancellation separately in the two rows.

We check the hypotheses of the
[corner argument](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md#the-free-group-read-from-the-matched-slots).
Write $P,Q$ for the rows. On starts of active positions
the neighbouring neutral ends identify $i$ with $\sigma i$,
and on finishes the neighbouring neutral starts do likewise.
The missing dummy splices the two circuits at zero. Indeed
one row directly joins the preceding neutral end to the next
neutral start at position zero, and the other does this at
$\sigma^{-1}0$. The resulting single endpoint walk transfers
at the starts of active symbols in cycle order and at their
finishes with inverse transports in reverse order. Thus the
endpoint transport is trivial for all assignments.

As in the corner argument, the free group $H$ of the graph
of alternating components is generated by the formal symbol
loops. Its rank is at most $m$. Indeed put $P_i=u_0\cdots u_{i-1}$
in these formal symbols and $P_0=1$. Cancelling the common
neutral product on the right gives a two-product identity in
$H$ with factors $P_iD_iP_i^{-1}$ for $1\le i\le m$ and
conjugators $P_{\sigma^{-1}i}P_i^{-1}$. The conjugators recover
all $P_i$ by the path obtained by deleting the arrow into zero
from $\sigma$. Then all $D_i$ and the first $m$ neutrals are
known, and the last neutral follows from either row. The
nonsingular alternating form in the two-product argument
therefore bounds the rank by $m$. The original labels map $H$
onto $F_m$ by joint generation. Thus this map is an isomorphism.

For any solution $y_i$ of the signed presentation, put $y_0=1$.
The [integration argument](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md#integrating-the-alternating-words)
now applies with $2m+1$ symbols, one endpoint circuit and
rank $m$. It gives vertex values with $F_Q=y_i^{-1}F_P$
across the corners of $D_i$ and equal values across neutrals.
Let $a_i,b_i$ be the values immediately before and after the
active position $i$ in $P$, so $a_0=b_0$. The neighbouring
neutrals give
$$
        a_i=y_{\sigma i}^{-1}a_{\sigma i},\qquad
        b_i=y_{\sigma i}^{-1}b_{\sigma i}.
$$
Thus $a_i^{-1}b_i$ is constant and is one. Reading differences
of vertex values along edges gives a homomorphism from $H$
killing every $D_i$. Normal generation makes it trivial.
Every neutral is a loop too, so $b_i=a_{i+1}$ cyclically.
All $a_i$ coincide, forcing all $y_i=1$.

This proves a pass. There are $m+1$ choices for the position
of the dummy in the second row. For each, both vectors of
list sizes are fixed, so the signed count gives (6).

## Reducing the price

For the words of (5) join $x$ to $-y$ at every consecutive
pair $x,y$, with both ends of each word padded by a zero.
Take any set $S$ of signed letters containing $a$ and missing
$-a$. Fix $a$, and on the other letters substitute
$$
                  x\mapsto a^{-[{-x}\in S]}x a^{[x\in S]} .
$$
This is an automorphism since reversing the two exponents
inverts it. The length change after reduction equals the
number of edges cut by $S$ minus the degree of $a$. Indeed remove
each occurrence of $a^{\pm1}$ and put the indicated boundary
powers at every letter, including the removed ones. A single
power survives precisely at a cut edge. No other letter cancels,
since between an inverse pair separated only by powers of $a$
the original nonzero power is unchanged.

The [verifier](verify_all_parent_choices.py) tries minimum cuts
and repeats while a saving is found. One 48-step example takes
the cost in (5) from 2018 to 259. This checks the mechanism on
an individual input. Including the final neutral gives $d=286$
and the resulting action has degree $672$. The verifier builds
$t,p,q$, reads back the cycle, and checks abelianization of the
alternating relations. The proof of triviality uses the full
group argument above. The lower bound needs control of the
price on a family.
