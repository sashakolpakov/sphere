# A permutation at the end of the interval moves

The [closed-move test](closed-interval-moves-in-the-free-mother.md)
can keep a permutation $\tau$ of the slots as a **first return** in
the free mother. In particular, the count can use $\tau$ alone,
regardless of whether the individual moves are recoverable.

Start with $n$ slots in order $C=(0,1,\ldots,n-1)$. Use rightmost-first
products. Write $k=c(\tau)\ge2$ for the number of cycles of $\tau$.
Make $k-1$ moves. In a move cut a nonempty proper interval $B_i$,
possibly cyclically shift it, then reinsert it anywhere. Require the
final cyclic order to be $\tau^{-1} C\tau$.

Give each cycle $D$ of $\tau$ a generator $x_D$. Require the following
presentation to give the trivial group. Use $B_0=C$.
$$
              \prod_{s\in B_i} x_{[s]}=1\quad(0\le i<k),\qquad
             [s]=\text{cycle of }\tau\text{ containing }s.            \tag{1}
$$
There is another equivalent test with generators $z,u_1,\ldots,u_{k-1}$.
Write $V_s$ for the product of the $u_i$ of positive-time moves
containing slot $s$, in time order. Require triviality of
$$
                    \prod_{s\in D} (z^{-1}V_s)=1
                  \quad(D\text{ a cycle of }\tau),                 \tag{2}
$$
reading in forward $\tau$ order.

Put $M=n+\sum_{i>0}|B_i|$. At fixed $n,M$ the number of different
numbered permutations admitting a successful schedule is at most
$$
                              576 n S_{24M}.                        \tag{3}
$$

## Why the twist works

The sites are occurrences $(s,i)$ with $s\in B_i$. The action of
$q$ cycles each packet in order. For $p$, advance to the next
occurrence at the same slot until its list ends, then go to
$(\tau s,0)$. Both generators have $k$ cycles. The action is
transitive since every $p$ cycle meets $B_0$.

Suppose either test succeeds. Their exponent matrices are transposes
up to signs, so both have binary rank $k$. Form a bipartite graph on
two copies of the $\tau$ cycles, with the edge for $e$ going from
the outgoing cycle of $e$ to the incoming cycle of $qe$. These are
$p$ cycles. Use rotations $p$ and $q^{-1}p^{-1}q$ on the two shores.
The graph is connected. A bit constant on components gives a solution
to (1) over the two-element group by taking the difference between
the two values of each name. Rank makes all differences zero, and
the full initial order connects all names.

To compute the rotation equality expand to $r=2(k-1)$ phases of
$n$ sites each. Include the initial full permutation, the two-cycle
permutation at each cut and every intermediate full permutation.
The final permutation is the initial one read through $\tau$.
Extend $p$ by advancing one phase, applying $\tau$ across the last
gap. Extend $q$ by using the phase permutations $P_i$. We still
have exactly $2k$ vertices. On phase $i$ the permutation
$p^{-1}q^{-1}p q$ acts by $P_{i+1}^{-1}P_i$, including at the
last phase since $P_r=\tau^{-1}P_0\tau$. Each difference is one
transposition. Thus there are
$$
                  rn-r=rn+2-2k
$$
cycles. The expanded graph is connected since it contains the
retained one. Its rotations are plane. Removing the unused edges
restricts the rotations by first return, because the selected sites
are a union of $q$ cycles. This proves
$c(p^{-1}q^{-1}p q)=M+2-2k$ on the retained sites.

By the [return calculation](individual-cycle-thinning-in-the-commutator-mother.md#the-return-words),
(1) presents the point stabilizer in $F(p,q)$ modulo the based first
returns of $p,q,[p,q]$. Interchanging $p,q$ leaves that quotient
unchanged. The same rank test gives connectivity after interchanging
them and the commutator cycle count is the same. This gives (2),
with the time-zero letter written as $z^{-1}$.

The unique longest $q$ cycle has length $n$. Number it in its forward
order with any of $n$ origins. The first return of $p$ on this cycle
is exactly $\tau$, independently of all move lengths and insertions.
The [free-mother transfer](origami-sphere-lifts-on-one-four-cube-base.md)
gives (3).

## An exact test for the separate swaps

Take $n=2m+1$ and let $\tau$ pair all sites except 0, so $k=m+1$.
For each pair exchange its two entries in the cyclic list, in any
order of the pairs. This takes one move per pair. Indeed
$$
                     a\,U\,b\,V \longmapsto b\,U\,a\,V
$$
uses the packet $aU$, rotated to $Ua$ and inserted after $b$.
One may use $bV$ instead, so the charge is the shorter circular
distance between the paired positions. The list of **names** at
the positions never changes.

On the $n$ gaps just after the slots draw the edges of the two
matchings $\tau$ and $C^{-1}\tau C$, ignoring fixed points. If there
are $h$ components, the group (1) for this schedule is free of
rank $h-1$. Since the two matchings each have one unmatched gap and
these are distinct, success is exactly the condition that the
alternating path uses every gap.

Indeed put a variable $y_i$ on the gap after position $i$, with
$y_0=1$. The full word permits the change of variables
$x_{[i]}=y_{C^{-1}i}^{-1}y_i$, keeping the equalities of the
two expressions at each pair. The packet equation at $a,b$ now
identifies $y_{C^{-1}a}$ with $y_{C^{-1}b}$ by telescoping.
Equality of the two expressions identifies $y_a$ with $y_b$.
Conversely those two identifications imply both equations. This
proves the rank formula over ordinary groups.

## A factorial supply with an explicit insertion rule

For odd $m\ge3$ let $a=(1,\ldots,m)$ and choose an $m$-cycle $b$
such that $D=b^{-1}a$ is full. Use the two linear lists
$1,\ldots,m$ and the order $b$ ending at $m$. Put them after 0 and
pair equal entries. Contract the edges of $\tau$ in the gap test.
The remaining edges run from $i-1$ to $b^{-1}i$ for $1\le i\le m$,
since the second list starts after the first copy of $m$. They give
the full $D$ cycle cut at the departure from $m$, starting at 0
instead. The separate swaps therefore succeed.

Start at $m=3$ with $b=a^{-1}$. To increase $m$ by two put
$x=m+1$, $y=m+2$. Choose any two distinct old letters, ordered
$j,k$ as they occur in $Dm,D^2m,\ldots,m$. Set
$$
             a'=a(m\,x\,y),\qquad b'=b(j\,x)(k\,y).
$$
Extend old permutations by fixing $x,y$. Then
$(b')^{-1}a'=(j\,x)(k\,y)D(m\,x\,y)$ is full. The last factor
inserts $x,y$ after $m$ in $D$ and the two left transpositions
have alternating endpoints, so one splits and the other rejoins.
The two insertions into $b$ are recovered by deleting $x,y$.
The numerical matching recovers $b$ from the second list. Thus
the number of successful permutations is at least
$$
           \prod_{\substack{3\le t<m\\t\ {\rm odd}}}\binom{t}{2}
           = \frac{(m-2)!}{2^{(m-3)/2}}\quad\text{for odd }m\ge3.
$$
For this equality the product multiplies the consecutive factors
$2,3,\ldots,m-2$ once.

The direct schedule costs at most $m^2$ beyond the initial word.
In fact the sum of the shorter circular distances for the two-list
family is always quadratic. For instance the middle half of the
first list lies at distance at least $m/4-O(1)$ from the second.
The gain in (3) is that one may seek **any** other successful
schedule for the same permutation. It would suffice to achieve
$o(m\log m)$ total length on $\exp(\Omega(m\log m))$ distinct
permutations, by grouping the outputs by length. The separate
swaps by themselves do not achieve this saving.

[Verification of the two groups, twist, insertion and recovery](verify_twisted_interval_moves.py)
