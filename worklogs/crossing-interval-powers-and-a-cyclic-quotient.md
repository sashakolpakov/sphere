# Crossing interval powers with a cyclic quotient of order two

The [free subgroup test](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md)
admits an arbitrary sequence of intersecting intervals with independent
signs. Its action always has stabilizer quotient $C_2$. Passing to
index two gives trivial quotient. The only outstanding price for a
lower bound from this family is a **word length**.

## Input and cost

Let $q\ge2$ be even. Match $1,\ldots,2q$ in pairs $(i,j)$ with
$i<j$, writing $\beta$ for the matching involution. Require that
$T\beta$ is a full cycle, where $T$ is cyclic successor. There
are at least $q!/2^{q/2}$ such matchings. Indeed start with any
bijection from the first $q$ positions to the last $q$. Swapping
the endpoints at positions $1,2$ or $3,4$ and so on independently
allows a nonsingular binary crossing matrix by the
[adjacent-swap determinant argument](two-block-orders-and-a-noncrossing-matching.md#arranging-the-two-orders).
Each swap class has $2^{q/2}$ elements. The crossing matrix test
is exactly fullness of $T\beta$.

Use free generators $b_1,\ldots,b_{2q}$, written in **any one
free basis**. Start with the list
$$
                          b_1\cdots b_{2q}.
$$
Visit the pairs in any order. At $(i,j)$ read the current subword
from the original $b_i$ through the original $b_j$ inclusive, with
all insertions strictly between them. Let $a_i$ be this product
raised to either $+1$ or $-1$, independently. Insert $a_i$
immediately before $b_i$ and $a_i^{-1}$ immediately after $b_j$.
These are operations on named factors, so reduction for evaluating
a product does not lose the endpoints. In a gap containing both
a closing and an opening, the closing precedes the opening.
Measure
$$
                    L=\sum_h |b_h|+\sum_{i<\beta i}|a_i|.        \tag{1}
$$

For any set of $F$ distinct matchings achievable with $L\le L_0$
there is a bound
$$
                F\le \sum_{M\le C(q+L_0)}48(2M)(2M-1) S_{4M}     \tag{2}
$$
with an absolute $C$. In particular $\log F/(q+L_0)$ unbounded
suffices. The order of the operations, signs and basis can be
chosen separately for each matching. This statement counts the
matchings only. It gives no automatic saving on (1).

## Two equal products

Append six positions $s_0,\ldots,s_5$ to the $2q$ positions,
calling the resulting list $A$. Make a second list $B$ in the same
order and let $R$ interchange corresponding positions. Include
a position $0$ fixed by $R$. Let
$$
 U=(0,A,B),\qquad m=4q+12.
$$
In $U$ order after zero the positions are numbered $1,\ldots,m$.
Define $\lambda$ to fix zero, to act by $(i\ j\ Ri\ Rj)$ for
each $i<j=\beta i$, and by $(s_h\ Rs_h)$ for each extra position.
Then $P=U\lambda$ is a full cycle. First omit zero. On identifying
the two lists the action is $T\beta$ with the six extra positions
inserted before the first. In one pass through this cycle the list
type changes parity $q+6+1$ times, counting the $q$ changes by
$\lambda$ at the larger ends, six more at the extras and one by
cyclic successor. This is odd, so both lists are traversed in one
cycle. Inserting zero subdivides one step. Write
$P=(0,\pi_1,\ldots,\pi_m)$. Knowing $\pi$ recovers $\lambda$
and the original matching.

Work in the free group on $m$ generators $k_i$ for $i\ne0$.
Use $k_{Rh}=b_h$ at the $2q$ ordinary positions of $B$.
Write $K_A,K_B$ for the ordered products of the $k$ letters
on the two lists, including extras. Put
$$
 k_0=(K_A K_B)^{-1},\qquad x_0=1,\qquad x_{Ui}=x_i k_i.
$$
These give another free basis $x_1,\ldots,x_m$, as
$k_i=x_i^{-1}x_{Ui}$. Define
$$
 y_i=
 \begin{cases}
 K_A^{-1},& i=0,\\
 k_i,&i=s_h\text{ or }Rs_h,\\
 k_{\lambda i}k_i,&\text{otherwise}.
 \end{cases}
$$
Put $d_i=y_{\lambda i} k_i y_i^{-1}$. For $i\ne0$ this is
$k_{Ri}$, while $d_0=(K_B K_A)^{-1}$. Thus
$\prod_U d_i=1$, starting at zero.

Put the insertions of (1) into the gaps before the $d$ letters
in $U$ order. Specifically, insert $a_i$ before $d_i$ and
$a_i^{-1}$ before $d_{Uj}$ for $i<j=\beta i$. Keep the stated
closing-before-opening convention. Also insert
$$
             v=(k_{Rs_1}k_{Rs_2})^{-1}
$$
before $d_{s_1}$ and $v^{-1}$ before $d_{s_3}$. The extra $s_0$
keeps these insertions separate even if $j=2q$. Write $w_i$
for the product inserted in the gap before $d_i$, or one in
an unused gap. Then
$$
                  \prod_U w_i d_i=1,\qquad \prod_P w_i=1.       \tag{3}
$$
The first follows because each insertion conjugates a product
by a power of itself. For the second, $P i=Uj$ for an opening
$i$. Hence every $a_i$ is immediately cancelled in $P$ order,
including when $Uj$ is itself an opening. The other pair cancels
along $s_1\to Rs_2\to s_3$.

Set
$$
                     W_i=y_{U^{-1}i}^{-1} w_i y_{\lambda i}.
$$
The product of all $W_i$ in $P$ order is one by telescoping
and (3). The product of all $x_i W_i x_i^{-1}$ in $U$ order
is also one, since cyclically regrouping gives the first product
in (3). Removing the initial $W_0$ in both products gives
$$
          W_{\pi_1}\cdots W_{\pi_m}
                    =\prod_{i=1}^m x_i W_i x_i^{-1}.          \tag{4}
$$

## The full group

Impose $W_i=1$ for $i\ne0$. This also gives $W_0=1$ by the
$P$ product. Set $c=y_0$. Along $P$ the value just before $i$
is $y_{U^{-1}i}$ and the value after it is $y_{\lambda i}$,
obtained by multiplying on the left by $w_i^{-1}$. Between a
paired opening and closing the value is its inverse opening
times $c$. Thus every $y$ equals $c$ except
$$
                  y_j=a_i^{-1}c\quad(i<j=\beta i),\qquad
                  y_{Rs_1}=y_{s_2}=v^{-1} c.                  \tag{5}
$$
This description also holds for touching pairs, since closing
comes first. On the extras $k=y$, so
$v=(v^{-1}c^2)^{-1}$, forcing $c^2=1$.

In each four-cycle we now have
$$
 k_j=c k_i^{-1},\qquad k_{Rj}=k_i^{-1}c,\qquad
 k_{Ri}=c^{-1}k_i c,\qquad
 a_i^{-1}c=k_{Ri}k_j=c^{-1} k_i c^2 k_i^{-1}=c .
$$
Thus every $a_i$ is one. Its defining word then forces the
unmodified interval $k_{Ri}\cdots k_{Rj}=1$, regardless of
insertion order or sign. Since $k_{Rh}=c^{-1} k_h c$ also
for a larger end $h$, we obtain $k_i\cdots k_j=1$.

Write $z_h=k_1\cdots k_{h-1}$ for $1\le h\le2q+1$. For a pair
$i<j$ the resulting identities are
$$
                 z_{j+1}=z_i,\qquad z_{i+1}=z_j c .
$$
These steps are $T\beta$ with its edge into $1$ redirected to
$2q+1$. They form a single path starting at $z_1=1$.
Consequently all the ordinary $k$ letters lie in $\langle c\rangle$
and $z_{2q+1}=c^q=1$. In $K_A$ the six extra factors are
$c$ except for $k_{s_2}=v^{-1}c$. Since $c=K_A^{-1}$ this
forces $v=c$. All generators lie in $\langle c\rangle$.

Conversely take $c$ the nonidentity element of $C_2$, use the
path to define the $z_h$ and set $k_h=z_h^{-1}z_{h+1}$ and
$k_{Rh}=k_h$ on ordinary positions. On extra positions use
$k=c$ except $k_{Rs_1}=k_{s_2}=1$. Then $v=c$, $K_A=c$, and
all original intervals are one, so every $a_i=1$ inductively.
Direct substitution gives (5) and every $W_i=1$. This proves
that the quotient is exactly $C_2$.

## Cost, index two and recovery

Apply the [free subgroup calculation](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md)
to (4), with $A_i$ there equal to $W_i$ and $u_i=x_i$. The
subgroup is the entire free group because of the $x_i$. The
neutral words $B_i$ there are $k_i$ for $i=1,\ldots,m$, and
$Z=W_0 k_0$ since the two products including zero are one.
For $K=\sum_{i=1}^m|k_i|$ and $J=\sum_{i<\beta i}|a_i|$,
the charged length satisfies
$$
 d\le 2K+\sum_{i=0}^m |W_i|\le 10K+2J .
$$
Indeed $\sum |y_i|\le3K$, $|v|\le K$ and $|k_0|\le K$.
One may use **any** free basis on all $m$ letters for this
estimate. Extending the basis in (1) by the remaining $k$
letters gives $K+J=L+2q+12$. The degree of the
[signed order action](signed-words-between-two-orders-with-neutral-letters.md)
is $M=8m+2+d$.

Let $H$ be the point stabilizer in the free mother and $N$ the
normal subgroup of $H$ generated by all based first returns of
its six words, with arbitrary access paths. The calculation gives
$H/N=C_2$. Pass to the action on cosets of $N$, of degree $2M$.
Every based first return downstairs already belongs to $N$.
Its return time upstairs is therefore unchanged, since it cannot
decrease under projection. This holds for every access path.
The set of based first returns is stable under conjugation by
$H$ by including the access paths. It therefore generates $N$
as a group, so the new stabilizer quotient is trivial.

The [four-colour transfer](signed-words-between-two-orders-with-neutral-letters.md#the-group-and-the-inverse)
gives size $4M$ and at most 48 readings of the new action.
Choose a lift of the designated reading position $C_0[0]$ of
the old action and its other sheet in at most $(2M)(2M-1)$
ways. Translates of this pair recover every fibre by transitivity,
so the old action and designated position are known. The signed
order inverse recovers $\pi$, hence the matching, proving (2).

[Checks of the two orders, power insertions, quotient, degree and basis changes](verify_crossing_interval_powers.py)

## Counting the signs and the relative times of crossing pairs

In (2) one can replace $F$ by the number of distinct triples of

* a matching,
* the signs of the powers, and
* an acyclic orientation of the crossing graph, from earlier to
  later insertions.

Here a triple must achieve the stated cost. Every acyclic
orientation can be scheduled by a linear extension. Two schedules
with the same orientation and signs give the same powers. Indeed
incomparable insertions can be exchanged by adjacent swaps. Their
intervals are disjoint or nested. For disjoint intervals the
gap convention makes the operations independent. In a nested pair
the inner operation preserves the entire product used by the
outer one, whose insertions are exterior to the inner calculation.

For recovery the signed orders recover the **kernel** of the map
on the named symbols $W_i,x_i$ in (4) to the free group, by the
[free subgroup calculation](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md#counting).
There the identification with the free subgroup only uses the
rank assumption, so this applies before the index-two step.
Since the $x_i$ are a basis, the kernel determines each $W_i$
uniquely in that basis. Hence it gives the $k$ letters, the
$y$ words and $w_i=y_{U^{-1}i}W_i y_{\lambda i}^{-1}$ for
$i\ne0$. Scanning the openings in increasing **position** order,
each possible preceding closing in the same gap is already known.
Thus every $a_i$ is recovered.

For an opening $i$ let $e_i$ be the indicator vector of
$[i,\beta i]$ on the $b$ coordinates. Write $[a_i]$ for the
exponent vector and $\epsilon_i$ for the power sign.
Abelianization gives
$$
  e_i=\epsilon_i[a_i]-
      \sum_{h\text{ earlier and crossing }i}\eta_{ih}[a_h],
$$
where $\eta_{ih}=1$ if the opening $h$ is inside the interval
and $-1$ if the closing $\beta h$ is inside. Noncrossing pairs
contribute zero. The $e_i$ are independent by their distinct first
positions. Thus the $[a_i]$ are independent as well, and the unique
coefficients above give all the claimed data.

## A fixed matching and an exact price in new coordinates

In particular take $\beta i=q+i$ for $1\le i\le q$.
The permutation $T\beta$ is a shift by $q+1$ on $2q$ letters
and is full for even $q$. All pairs cross, so the same matching
alone gives $2^q q!$ distinct kernels **before imposing a length
cutoff**. Let $r_i$ be the time of pair $i$, with times numbered
from $1$ to $q$, and $j(t)$ the pair at time $t$.

Use a free basis
$$
                    m_1,\ldots,m_q,\ z_2,\ldots,z_q,\ z_* ,
                    \qquad z_1=1 .
$$
Define, in increasing order of $t$,
$$
  L_i=\prod_{t<r_i,\ j(t)<i}m_t^{-1},\qquad
  H_i=\prod_{t<r_i,\ j(t)>i}m_t^{-1}.
$$
Set
$$
  p_{i-1}=L_i z_i,\qquad p_q=z_*,\qquad
  p_{q+i}=H_i m_{r_i}^{\epsilon_i} z_i
                     \quad(1\le i\le q).
$$
Then the exact price (1), in any common free coordinates, is
$$
       \sum_{h=1}^{2q}|p_{h-1}^{-1}p_h|
              + \sum_{i=1}^q |z_i^{-1}m_{r_i} z_i|.            \tag{6}
$$

To prove this write $p_h$ initially for the original prefix
$b_1\cdots b_h$ and $P_h$ for its current version, including
a closing after $b_h$ but excluding an opening before $b_{h+1}$.
At time $r_i$, just before the insertion, take
$$
        z_i=P_{i-1},\qquad
        m_{r_i}=P_{i-1}a_i P_{i-1}^{-1}
                =(P_{q+i}P_{i-1}^{-1})^{\epsilon_i}.
$$
This operation multiplies every $P_h$ with $i-1<h<q+i$
on the left by $m_{r_i}$. The other prefixes stay fixed,
including both ends. Thus undoing the earlier updates to these
two prefixes gives precisely the displayed formulas for $p$.
Conversely starting with those formulas and $b_h=p_{h-1}^{-1}p_h$
recovers the chosen $z_i,m_{r_i}$ in chronological order. The
middle original prefix is free and is never an endpoint.
These inverse substitutions prove that this is a free basis,
and give (6).

In particular one may choose a basis only on the $m_t$ letters
and leave the $z$ letters untouched. At each $1\le i<q$, take
the times strictly between $r_i,r_{i+1}$ in increasing order.
Form two products of $m_t^{-1}$ on these times, $A_i$ retaining
$j(t)<i$ and $B_i$ retaining $j(t)>i+1$. In this choice of basis,
(6) is at most a constant times
$$
              q+\sum_t |m_t|+\sum_{i<q}(|A_i|+|B_i|).         \tag{7}
$$
Indeed the common prefixes cancel in $L_i^{-1}L_{i+1}$ and
$H_i^{-1}H_{i+1}$, leaving these products or their inverses
with at most one additional endpoint factor in each. The two
terms at the middle prefix cost $O(1+\sum_t |m_t|)$.
Thus a family of $\exp(\Omega(q\log q))$ schedules admitting
(6) or (7) of size $o(q\log q)$ would suffice.
