# Virtual packets at the first label in the flag mother

For the original flag mother $\Gamma=A_4*_{C_3}S_3$ the
unrestricted counts satisfy
$$
                  S_N\le H_N\le C^N N^{599N/4000}.
$$
Here $599/4000=0.14975$. The proof uses full return rank over
a field. It adds two steps to the [degree-six argument](a-second-paid-step-after-a-degree-six-disclosure.md).
One can always pay for a second disclosure immediately and
take *all* its projected binary joins. Also, if no pair of
disclosures is sufficiently profitable, averaging the rank
in a random order gives a deficit in the number of rows.

## The stopped state

Use the [original-index records and packet counts](counting-the-slots-of-independent-flag-packet-relations.md)
and the [two-walk code](identifying-signed-classes-by-two-walks-in-the-flag-mother.md).
There are $n=N+1$ independent columns after the common tree
is disclosed. At a stopped state all permitted walk reductions
and overweight disclosures have been taken. Use the fixed
walk bound $12(4R+1)$ with $R=100000$. Write

* $d$ for the current number of classes and $j$ for the cumulative
  number of genuine binary joins,
* $K=n-d-j$ for the other dimension losses,
* $T$ for the number of distinct remaining ternary supports and
  $e=2d-T$.

Each support has three distinct classes. Different supports meet
in at most one, and a repeated support has the same turns and
signed row up to cyclic order and reversal. The $T$ rows have
rank $d$. By the [turn quotient](quotienting-by-the-turn-sum-in-each-flag-row.md)
and its [degree-six extension](a-second-paid-step-after-a-degree-six-disclosure.md#corner-circuits-at-degree-six),
$$
 e\le K \text{ at maximum degree at most five},\qquad
 e\le K+90d/R \text{ at maximum degree at most six}.           \tag{1}
$$
Degree counts different supports, so the degree sum is $3T$.
The estimates below use (1) only at the end of a stage. We need
no version of (1) between the two disclosures in a pair.

## Four-row relations

For a class $x$ of degree $h$ write its incident supports
$R_i=\{x,y_i,z_i\}$, $1\le i\le h$. All $2h$ neighbors are
different. Choose the local pole names so the three turns are
$$
                     x^+ y_i^+,\quad x^- z_i^+,\quad y_i^- z_i^- .
$$
The [local exclusions](a-second-paid-step-after-a-degree-six-disclosure.md#a-local-choice-of-a-pair)
use no degree bound. No other support contains a $y_i$ and a
$z_j$. Any turn between two $y$ classes uses their plus poles,
and the same holds for two $z$ classes. Thus no other support
contains more than two neighbors of $x$.

Form a simple graph $J_x$ on $1,\ldots,h$, joining $i,j$ if
there are two supports
$$
          U_{ij}=\{y_i,y_j,w_{ij}\},\qquad
          V_{ij}=\{z_i,z_j,w_{ij}\}.
$$
Call $R_i,R_j,U_{ij},V_{ij}$ a virtual packet. We use the term
for this four-row pattern even when no original packet has
these rows. Its six labels are distinct by the exclusions.
Linearity gives at most one witness $w_{ij}$ for a given edge.
The following additional properties will be needed.

1. The four rows have a relation with all four coefficients
   in $\{1,-1\}$. In $U_{ij}$ one pole of $w_{ij}$ meets $y_i^-$
   and the other meets $y_j^-$. In $V_{ij}$ the same two poles
   must respectively meet $z_i^-$ and $z_j^-$, since otherwise
   the turn $y_i^- z_i^-$ completes a length-three disclosure
   of $w_{ij}$. Thus the signs agree with the four oriented
   triangles on formal vertices $a,b,i,j$, assigning
   $x=ab$, $y_t=at$, $z_t=bt$ and $w_{ij}=ij$.
   Indeed the poles of each label correspond to its two endpoints,
   and all turns join equal endpoints. Traversing a triangle
   therefore gives its signed edge vector, up to reversing it.
   The alternating sum of the four increasing triangles is zero.
2. For fixed $x$ the $w_{ij}$ on different edges are **all
   different**. For two edges sharing an endpoint this follows
   from linearity on the two $U$ supports. For disjoint edges,
   a common witness would join some $y_i^-$ of the first to
   some $y_k^-$ of the second by a path of length two on one
   witness pole. Their plus poles are joined through $x^+$.
   The two-walk rule would merge $y_i,y_k$.
3. The same packet appears at every one of its six labels.
   At any such label the two incident rows in the packet
   have two pairs of neighbors. The remaining two rows each
   meet both of those pairs, so by the exclusions they join
   the two labels of one bank and the two of the other,
   with the same witness. Consequently if $p_R$ is the number
   of virtual packets containing $R$, this is the degree of
   $R$ as a vertex in $J_x$ for **every** $x\in R$.

## Taking both disclosures

A support $R$ with class degrees $a,b,c$ permits two paid
disclosures with a total dimension loss of
$$
                          a+b+c-p_R.                            \tag{2}
$$
This includes the binary joins they supply. Choose $R=R_i$
in the notation above with $a=h$. Disclose $x$ and make the
$h$ binary joins $y_j,z_j\mapsto m_j$. These joins are disjoint.
Before any further reductions every other support remains a
triple of distinct classes. For the second disclosure take $m_i$.
In this intermediate state it occurs in exactly $b+c-2-p_R$
different supports. Indeed the common $R_i$ is gone, and a
duplicate after projection can arise only from one row through
$y_i$ and one through $z_i$. Two other unchanged labels would
violate old linearity. There is room for only one more neighbor
of $x$ in the row, so the duplicates are precisely the two
rows $U_{ij},V_{ij}$ for each $ij\in J_x$.

Take one row per such projected support through $m_i$. After
dropping $m_i$ the pairs in this list form a **forest**.

* A vertex $m_j$ in this list has degree at most one. Two
  possible preimages are $\{y_i,y_j,w\}$ and $\{z_i,z_j,w'\}$.
  The two poles of $w$ meet $y_i^-,y_j^-$, and the poles of
  $w'$ meet $z_i^-,z_j^-$. The old turns $y_i^-z_i^-$ and
  $y_j^-z_j^-$ give two length-three walks between corresponding
  sides. If $w\ne w'$ this was a merger. If $w=w'$ there is
  only one projected pair.
* Every other vertex on a cycle would occur with both $y_i$
  and $z_i$ before projection, by linearity. For an edge of
  the cycle from $\{y_i,s,t\}$, both $s,t$ therefore occur
  with $z_i$. Apply the local exclusions at center $y_i$.
  Any neighbor there co-occurring with $z_i$ must be in the
  same bank as $z_i$. But $s,t$ are in opposite banks at
  $y_i$. The argument is identical for a row through $z_i$.

Thus all pairs can be used as genuine binary joins in any order.
There is no need to simplify the state between the two paid
steps. For the second step pay an explicit mate even if the new
class is overweight. Only actual binary joins are prescribed
in this intermediate state, each using the two shortened turns
of its own original row. Their costs are charged to disjoint
ports, independently of the current class weights. Even when
the two preimages of a projected support have different signs,
one chosen representative suffices. On a forest either sign
of a new binary identification gives an injective restriction
of assignments. The other rows continue to be available for
the ordinary walk reductions. No row used in the first round
of joins appears in the second, and in the whole procedure
a binary row used for joining remains internal to one class
until that class is disclosed. This gives $1+h+1+b+c-2-p_R$
as claimed and justifies the use of $j$ in (1).

## Averaging at the earliest class of a row

For a finite simple graph $J$ write $m(J)$ for the following
expectation. Take $s$ uniform in $[0,1]$. Independently keep
each vertex with probability $s^2$, then independently keep
each edge between retained vertices with probability $s$.
Count the components including isolated retained vertices.
The empty graph contributes zero.

At every stopped state,
$$
                            d\le\sum_x m(J_x).                  \tag{3}
$$
Give the classes independent uniform priorities on $[0,1]$.
Assign each row to the class of smallest priority in it. Process
the blocks of rows in **decreasing** order of that minimum.
Condition on the priority of $x$ being $1-s$. For $R_i$ to be
assigned to $x$ requires $y_i,z_i$ both later in increasing
priority, independently for the $h$ rows. On such assigned
rows, retain the edge $ij$ of $J_x$ if $w_{ij}$ is later too.
The witness property gives exactly the independent edge law
above. In this event both $U_{ij}$ and $V_{ij}$ have already
been processed. The four-row relation identifies $R_i$ and
$R_j$ up to sign modulo the earlier span. Hence the rank
increase of the block is at most the number of components.
Summing and averaging proves (3) over the original field.
There is no order to transmit in the encoding.

## Three finite inequalities

Let $H=4,5,6$ bound the maximum degree. If no support gives
a two-step loss of at least $2H+3$, then
$$
                     a+b+c\le 2H+2+p_R                         \tag{4}
$$
at every support. The following table gives a certificate for
using (3) and (4) together. For each $H$ use the listed integers
$L,t,b_*,c_0,\ldots,c_{H-1}$.

| $H$ | $L$ | $t$ | $b_*$ | $(c_0,\ldots,c_{H-1})$ |
|---|---:|---:|---:|---|
| 4 | 72 | 60 | 144 | $(4,3,0,0)$ |
| 5 | 100 | 59 | 212 | $(5,3,3,0,0)$ |
| 6 | 10000 | 6337 | 25135 | $(419,243,206,204,0,0)$ |

For every simple graph $J$ on $h$ vertices, $1\le h\le H$,
with degrees $p_i$, the finite inequality is
$$
 t\,m(J)+\frac{Lh}{3}
       +\sum_i c_{p_i}(2H+2+p_i-3h)\le b_* .                  \tag{5}
$$
Here is the full enumeration rule for (5). For each subset
of $k$ vertices inducing $m$ edges and each subset of $r$ of
those edges, multiply its component count on the $k$ vertices by
$$
   \sum_{\alpha=0}^{h-k}\sum_{\beta=0}^{m-r}
    \frac{(-1)^{\alpha+\beta}
    \binom{h-k}{\alpha}\binom{m-r}{\beta}}
         {2k+r+2\alpha+\beta+1}.
$$
This is the integral of $s^{2k+r}(1-s^2)^{h-k}(1-s)^{m-r}$.
Sum to get $m(J)$. Starting with the empty graph, adjoin a
vertex with every possible neighborhood and remove isomorphic
duplicates at each size. This includes every graph by deleting
any vertex in reverse. The numbers at sizes one through six
are $1,2,4,11,34,156$. The exact maxima of the left side of (5)
are $144,212,75404/3$ respectively for the three bounds $H$.
The [standalone verifier](verify_virtual_packets.py) supplies
the finite computation with integer and rational arithmetic.

Sum (5) over the classes. The first two terms sum to at least
$t d + L T$ by (3). At a row the three corrections sum to
$3c_{p_R}(2H+2+p_R-a-b-c)\ge0$ by (4). This proves
$$
           e\ge \left(2-\frac{b_*-t}{L}\right)d.
$$
Combining with (1) gives the following stopping bounds.
$$
  H=6:\ d\le\tfrac{42}5 K,\qquad
  H=5:\ d\le\tfrac{100}{47}K,\qquad
  H=4:\ d\le\tfrac65 K.                                      \tag{6}
$$
For $H=6$ the coefficient before subtracting $90/R$ is
$1202/10000$, leaving $1193/10000>5/42$.

## Encoding cost

Use five successive stages followed by the one-fifth finish.
The average losses per paid disclosure guaranteed by the
stages are the first five entries of
$$
           (q_1,\ldots,q_6)=(15/2,7,13/2,6,11/2,5).
$$
Before every choice exhaust the free reductions as in the
two-walk code. At threshold $q_i$ first use a single paid
disclosure whenever one plus the degree reaches $q_i$, taking
all its binary joins. For a half-integral threshold also use a
pair from (2) whenever its loss reaches $2q_i$. Continue until
neither choice applies. At the three half-integral stops the
maximum degrees are at most $6,5,4$ respectively and (6)
applies. At the other two stops the maximum degrees are at
most $5,4$, so $3T\le5d,4d$ respectively and (1) applies.
Thus the successive stops have $d\le r_i K$ with
$$
                 (r_1,\ldots,r_5)=(42/5,3,100/47,3/2,6/5).
$$

Let $s_i$ count paid disclosures during stage $i$ and set
$s_6$ equal to a fifth of the remaining dimension. Let $f$
count all losses before the finish other than paid disclosures
and genuine binary joins, including overweight disclosures
outside paid pairs. At stop $i$ the value of $K$ is at most
$f+\sum_{j\le i}s_j$. The remaining dimension must accommodate
all later losses. Hence
$$
  f+\sum_{j=1}^6 q_j s_j\le n,\qquad
  \sum_{j>i} q_j s_j-r_i\left(f+\sum_{j\le i}s_j\right)\le0
                         \quad(1\le i\le5).
$$
Multiply the first inequality by $599/4000$ and the next five
by $10^{-6}$ times $(4861,8136,10010,12338,14925)$ and add.
Each $s_j$ then has coefficient at least one and $f$ has
coefficient at least $1/40$. This proves
$$
                    \sum_j s_j+f/40\le 599n/4000.
$$

Use the [two-walk cost and stopping rule](identifying-signed-classes-by-two-walks-in-the-flag-mother.md#stopping-at-a-prescribed-state)
with weight threshold $L_0=\varepsilon\log_2(2n)$, increased
to one when necessary. The cost is at most
$$
 \left(\sum_j s_j\right)\log_2(2n)
   +O_R\big(n+(n/L_0)\log_2(2n)+L_0 f\big).
$$
Indeed the terminal piece uses the existing one-fifth bound
on the remaining side trees. The walk bound and all constants
in the earlier piece are fixed before choosing $\varepsilon$.
Choose it sufficiently small for $f\log_2(2n)/40$ to cover
the last error. The other errors and the initial records are
linear. Since $n=N+1$ this gives the claimed estimate.

### Independent finite check

The [labelled calculation](verify_labelled_packet_links.py) also
checks (5) without using a graph isomorphism test. On the complete
edge set take the subset Möbius transform of the number of
components minus $h$ on all $h$ vertices, including isolated ones.
For each edge subset $F$ let $v(F)$ count its distinct ends.
The probability that $F$ survives is the integral of
$s^{2v(F)+|F|}$, which is $1/(1+2v(F)+|F|)$. Multiply the
transformed coefficients by these probabilities and sum over
all subsets of each labelled graph. Adding $h/3$ for the expected
number of retained vertices yields $m(J)$, by linearity of
expectation and subset inversion. This gives the same three maxima.
