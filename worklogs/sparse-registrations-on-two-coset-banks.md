# A sparse two-bank registration on a fixed list of permutations

The [opposite clocks](two-independent-orders-on-opposite-clocks.md)
can use a fixed number of times while leaving a whole cyclic order
as the unknown registration. The resulting test uses products in
both orders of a row-by-cycle incidence matrix. It works over
groups and admits the
[primitive rational slopes](primitive-rational-slopes-on-coset-cycles.md).
Below is a family of passes with four nonterminal times. This does
not show a superexponential number of passing registrations.

## Input and exact group

Use $I=\{0,\ldots,n-1\}$ with $n>1$. Take permutations
$B_1,\ldots,B_d,B_{d+1}=1$, reading the indices cyclically. Require
that the $B_{s+1}B_s^{-1}$ generate a transitive group and that
$$
                \sum_s |B_{s+1}B_s^{-1}|=2n-2                    \tag{1}
$$
where $|g|=n-c(g)$ counts transposition length. Choose a full cycle
$\tau$ on $I$ and set $A_s=\tau B_s$. Require $A_1 0=0$.
Thus $A_{d+1}=\tau$. Compositions are rightmost first.

For $1\le s\le d$ use a primitive integer pair $(p_J,q_J)$
per cycle $J$ of $A_s$, except the fixed $0$ at $s=1$.
Different times give distinct cycles even if they have
identical entries. Take letters $z_i$ with $z_0=1$, and $D_{s,i}$
for $1\le s\le d$ with $D_{1,0}=1$. Impose
$$
\begin{aligned}
   D_{s,A_s i}&=z_{A_s i}^{-1} D_{s,i} z_{A_s i},\\
   D_{s,i}^{p_J} Z_{s,i}^{q_J}&=1,\qquad
       Z_{s,i}=z_{A_s i}z_{A_s^2 i}\cdots z_{A_s^{|J|} i}
                           &&(i\in J),\\
   D_{1,i}D_{2,i}\cdots D_{d,i}&=1 &&(i\ne0).
\end{aligned}                                                     \tag{2}
$$
Use the first two equations on the specified cycles only.
One power relation per cycle suffices by the first equation.

For $p_J=1$ eliminate all $D$ letters directly. The rows on
the $z_i$ are the products of $Z_{s,i}^{-q_J}$ in time order.
For example, writing $N$ for the incidence of the nonzero indices
with the cycles, the additive matrix is
$-N\operatorname{diag}(q_J)N^t$. A repeated cycle with opposite
$q_J$ in consecutive positions cancels even before abelianization.

There is also an exact positive test. Mark any cycles with
$(p_J,q_J)=(0,1)$ and take $(1,0)$ on the others. Triviality in
(2) is equivalent to triviality of both presentations below.

* Take one letter per nonzero index and read its positive occurrence
  in each marked cycle, in cycle order.
* Take one letter per marked cycle and read these letters at each
  nonzero index in increasing time order.

Indeed setting all $D$ to one gives the first quotient and setting
all $z$ to one gives the second, since $D$ then becomes constant
on each cycle. Conversely the first presentation kills all the
$z$ directly, leaving just the second.

### Removing the distinguished fixed point from the input

One can start on $n-1$ indices without $0$ or a specified fixed
point, requiring just (1), transitivity and fullness of $\tau$.
Fix one old index $j$. Extend $A_s$ by fixing the new index zero
for every $s\le d$, and insert zero immediately after $j$ in the
full cycle $\tau$. Thus, extending permutations by fixed points
before multiplication, the new last cycle is $\tau(0\ j)$.
The new $B_s$ for $s\le d$ are $(0\ j) B_s$, specified without
knowing $\tau$. Each of the two differences incident to the last
time gains one unit of transposition length. Indeed on the $A$
side it inserts zero into a cycle of the old difference. All
old orbits are still connected and zero joins one of them.
Hence both hypotheses persist. Give every new singleton at zero
after time one and before the last time the pair $(1,0)$. Its
$D$ value is one, so (2) is just the original system on the
$n-1$ indices, without any distinguished letter.

## Transfer and recovery

Let $E(p,q)$ denote the number of subtractions in Euclid's
algorithm on the absolute values until one entry is zero.
The cost parameter is
$$
                    M=n(d+1)+\sum_J E(p_J,q_J).
$$
For any fixed list $B_s$ the number of full registrations $\tau$
and primitive pairs giving a trivial group in (2) at cost $M$ is
bounded by $K^M\sum_{j\le K M}S_{4j}$ for an absolute $K$.

Use sites $(+i,s),(-i,s)$ for $1\le s\le d+1$. The row permutation
$R$ increases time cyclically on positive sites and decreases it
on negative sites. Set $C_s=1$ for $s\le d$ and $C_{d+1}=\tau$.
At time $s$ put
$$
              P(+i)=-A_s i,\qquad P(-C_s i)=+i.
$$
Replace the exchange at $(\pm0,1)$ by two fixed sites.

Before the replacement, $RPRP^{-1}$ acts within each time and
sign by $C_{s-1}^{-1}C_s$ and $A_{s+1}A_s^{-1}$ on the positive
and negative sites respectively. The two sums of transposition
lengths are $2n-2$ by fullness and (1). There is one joint orbit
on each sign by the same hypotheses. The replacement multiplies
$RPRP^{-1}$ on the right by the exchange at time one and on the
left by its $R$-conjugate. These join two separate pairs of cycles
of opposite signs, since $d+1\ge2$. Thus the coefficient pair
$R,PRP^{-1}$ is connected and satisfies the plane equality.

Write $W_j=x_{Rj}x_j^{-1}$. On a $P$-cycle of length $2l$
write $L_j=W_j^l\prod^P x$ starting at $j$. Use the squares
$W_{Pj}=x_j^{-1}W_jx_j$ and the following additional words.

* At the two fixed sites of time one take integer shifts $1,0$
  on the positive and negative site respectively.
* At each of the first $d$ times every other $P$-cycle comes from
  a cycle $J$ of $A_s$, with $l=|J|$. Impose
  $W_j^{p_J}L_j^{q_J}=1$.
* At time $d+1$ use $L_j=1$ at $j=+i$ for $i\ne0$, and $W_j=1$
  at $j=+0$. These are separate two-cycles.

The exponents in the unshifted product coordinates for $J$ are
$(p_J+l q_J,q_J)$. Each addition of the second coordinate to
the first increases $E$ by at most one, also for opposite signs:
when the smaller absolute value crosses zero the first Euclidean
step on either pair leads to the same unordered absolute pair.
Thus the cost in the primitive transfer is $O(M)$.

Root at $(+0,1)$. Signs and times propagate from there by $R,P$,
since $P$ changes sign except at fixed sites. Identify the row
indices on both signs using $P(-i)=+i$ at time one away from the
fixed pair. This reads all $A_s$ in the same names, hence the
$B_s=\tau^{-1} A_s$. Their difference group is transitive, so
there is only one identification with the prescribed list
respecting index zero. All the chosen powers are recovered from
the transferred data.

## Nonabelian elimination

At any time write
$$
 u_i=x_{(+i,s)},\quad v_i=x_{(-i,s-1)},\quad
 a_i=x_{(+i,s+1)},\quad b_i=x_{(-i,s)} .
$$
The outputs $a,b$ are the next inputs $u,v$. The squares off
the fixed sites are
$$
               u_i v_{A_s i}=a_i b_{A_s i},\qquad
               v_{C_s i}u_i=b_{C_s i}a_i .                       \tag{3}
$$
At time one the fixed words give $a_0=b_0=1$, making their squares
automatic. During the first $d$ times, $v_i u_i=b_i a_i=z_i$
is constant for $i\ne0$ by (3). It is one for $i=0$ starting on
exit from time one, up to and including entry to the last time.

On the first $d$ times off the fixed sites put
$D_{s,i}=u_i^{-1}a_i$. The first equation of (3) becomes the
first equation of (2) after using $v_i=z_i u_i^{-1}$ and
$b_i=z_i a_i^{-1}$. At $j=+i$ we have $W_j=u_i D_{s,i}u_i^{-1}$.
Shifting the negative letters in the product gives
$$
             L_j=\prod_{r\in J}^{A_s} u_r v_{A_s r}
                 =u_i Z_{s,i}u_i^{-1}
$$
with the first factor at $i$. This gives the second equation of
(2).

At the last time, for $i\ne0$ the two-cycle words give
$u_i v_{\tau i}=a_i b_{\tau i}=1$. The remaining word gives
$a_0=u_0$ and hence $b_{\tau0}=v_{\tau0}$ by (3). At $j=\tau0$
the equality $b_j a_j=v_j u_j=z_j$ holds by the intervening
first $d$ times, so $a_j=u_j$. Continuing in $\tau$ order
gives $a=u,b=v$ everywhere. This proves the last equation of
(2) for each $i\ne0$.

Conversely the entrance to the last time is forced by
$$
                u_0=D_{2,0}\cdots D_{d,0},\qquad
                u_{\tau i}=u_i z_{\tau i}\quad(i\ne0).
$$
The latter equations can be read backwards from zero because
$\tau$ is full with one step omitted. Set $v_i=z_i u_i^{-1}$
and copy the inputs to the outputs at this time. These values
satisfy (3) and every last-time word. On the other times propagate
$a_i=u_i D_{s,i}$ and $b_i=z_i a_i^{-1}$ except at the two fixed
sites where $a_0=b_0=1$. The formula for $u_0$ and the last
equations of (2) ensure closure. This inverts all substitutions
and proves the claimed group identification.

## Four nonterminal times with rational coefficients

Take $n=2k+2$, $k\ge1$, let $N=2k+1$, and use the following
permutations:
$$
\begin{aligned}
 \tau&=(0\ 1\ \cdots\ N),\qquad A_1=A_2=(1\ 2\ \cdots\ N),\\
 A_3&=(1\ 2)(3\ 4)\cdots(N-2\ N-1),\\
 A_4&=(2\ 3)(4\ 5)\cdots(N-1\ N).
\end{aligned}
$$
The distances in the closed list ending with $\tau$ are
$0,k,2k,k+1,1$. Indeed deleting the disjoint adjacent pairs
from the long cycles gives the two prefix distances, the two
pair lists together form an alternating path so their product
is full on $1,\ldots,N$, and the last change inserts zero.
That product and the last change give transitivity. Conjugating
all differences by $\tau$ has no effect on the test.

Use $(1,r),(1,1-r)$ on the two long cycles, for any integer $r$,
and $(1,-1)$ on every pair of times three and four. Use $(1,0)$
on the remaining cycles. Let $Y_i$ be the cyclic product of the
$z$ letters after $i$ through $i$ in the long order. Let $B_i$
and $C_i'$ be the products after $i$ through $i$ on its pair
at times three and four, or one if unpaired. Then (2) gives
$$
                         Y_i=B_i C_i'\qquad(1\le i\le N).
$$
Along the step $i\to i+1$, $Y$ transports by conjugation by
$z_{i+1}$. If the step belongs to the first pair list the same
holds for $B$, so it holds for $C'$ as well. This is symmetric
for the second list. Since $C_1'=B_N=1$, both lists are trivial.
It follows that the $z$ alternate inverses along an odd list,
and $Y_N=1$ kills the common remaining letter. Thus the whole
group is trivial. The cost is $O(n+|r|)$, independent of the
product $n|r|$. The repeated long cycles give inverse factors
in (2) up to one copy, so the parameter alone adds no factorial
number of choices.

[Checks of the sparse cycle words and closing equations](verify_sparse_two_bank.py)
