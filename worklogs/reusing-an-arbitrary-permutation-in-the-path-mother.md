# Reusing an arbitrary permutation in the path mother

Use $F(t,p,q)$ with the returns $t,p,q,pt,qt,qp^{-1}$ and the
[permutation path calculation](double-cosets-along-permutation-paths-in-the-mother.md).
Fix the numerical long cycle $H$ on $n$ names. Write
$$
 \alpha=A,\qquad\beta=HA,\qquad
 g(A)=(n+1-c(\alpha)-c(\beta))/2.
$$
At $A$ take labels $x_i$ whose products on each $\alpha$ and $\beta$
cycle are one. A step to $B$ with labels $y_i$ requires the ordered
products of $y_i^{-1}x_i$ on $B^{-1}A$ cycles to be one. All assertions
about labels hold over arbitrary groups.

**Every permutation $A$ occurs at a specified time of a passing path
of at most $9n$ transpositions**, with both ends of defect $g=0$.
We will use the path split there into $L,R$ to give a lower bound
with no setup cost in the limiting rate.

## Three names in opposite orders

For a transposition step with unchanged $g$, one list of cycles
splits and the other merges. The relation on labels is a bijection.
Indeed on switching $i,j$ the change is
$x_i\mapsto x_i z,\ x_j\mapsto x_j z^{-1}$, and no other label changes.
In the split cycle $(i\,U\,j\,V)$ the two new words are
$x_i z V$ and $x_j z^{-1} U$ with the strings evaluated in order.
The first fixes $z$ and the second follows from $x_i U x_j V=1$.
The merged product holds for every $z$ by the reverse calculation.
Applying this argument backwards proves bijectivity.

Suppose $i,j,k$ lie on one $\alpha$ cycle and one $\beta$ cycle
and the induced cyclic orders are opposite. Put
$$
          B=A(i\,j),\qquad C=A(i\,k),\qquad D=B(i\,k).
$$
Then
$$
               g(B)=g(C)=g(D)=g(A)-1 .
$$
The first two changes split in both lists. After switching $i,j$,
the names $i,k$ are together in exactly one list by the opposite
orders, proving the third equality. Also $D^{-1}C=(j\,k)$.

The excursion
$$
                      B,\ A,\ C,\ D,\ B                         \tag{1}
$$
is the identity on all labels at $B$, with a unique internal solution
for each starting list. Indeed in going from $B$ through $A$ to $C$
each side joins two cycles, then splits the resulting cycle. In
each side the joint orbit on the affected names is connected, the
two end permutations each have two cycles there, and their relative
permutation has transposition length two. Thus both pairs for $B,C$
have the plane equality, including the unaffected cycles. Both
$B,A,C$ and $B,D,C$ have minimum transposition length. By
[interpolation](double-cosets-along-permutation-paths-in-the-mother.md#minimum-transposition-paths)
they give the same endpoint relation with unique intermediate labels.
The latter path is a composition of bijections. This proves (1)
including uniqueness at the marked visit to $A$.

## Reaching such a triple

Assume $g>0$. The incidence graph on $\alpha,\beta$ cycles with
edge set the names is connected, since $\beta\alpha^{-1}=H$.

1. Join the $\beta$ cycles until one remains. As long as there are
   two or more, connectivity gives a pair in one $\alpha$ cycle
   and different $\beta$ cycles. Switch this pair, preserving $g$.
2. Keep a distinguished $\beta$ cycle meeting every $\alpha$ cycle.
   If $\alpha$ has more than one cycle, take consecutive sites in
   the distinguished cycle belonging to different $\alpha$ cycles.
   A switch joins the latter and isolates a singleton of $\beta$.
   The rest of the distinguished cycle still meets every $\alpha$
   cycle. Repeat until $\alpha$ is full.

The distinguished cycle now has length $2g+1$. On its support $I$,
let $a$ be the induced order of $\alpha$ and $b$ that of $\beta$.
The first return of $H$ to $I$ is $b a^{-1}$, since $\beta$ fixes
the complement. Hence $b a^{-1}$ is full. In particular no successor
of $b$ agrees with the successor of $a$ at the same site. Take
$i\in I,\ j=bi,\ k=ai$. These three distinct names have opposite
orders, as needed in (1).

To build a passing path, start the recursion at the requested $A$.
At $g=0$ use just this state, whose two lists already force unit
labels by leaf elimination. Otherwise run steps 1 and 2 to $A'$,
and form (1) there with $A'$ in place of $A$. Recurse to obtain
a passing path marked at $B$. Insert (1) at that mark, and at $A'$
insert the reverse of steps 1 and 2 followed by their forward path,
marking the turn at $A$. Both insertions preserve the group by
unique extension. The unit labels extend by units.

The initial steps cost at most $2(n-1)$ switches one way. In every
recursive call after the first the input $B$ has two $\alpha$ cycles,
and the old distinguished $\beta$ cycle has split into two parts
with all other $\beta$ cycles singleton. The two parts meet a common
$\alpha$ cycle by connectivity. Indeed the other $\beta$ vertices
have degree one. Join just those two parts in one switch. The result
has three $\alpha$ cycles. Each meets the joined part by connectivity
and the degree-one property. Thus step 2 needs at most two more
switches. Counting both directions and the four switches per drop
costs at most $4(n-1)+10g(A)\le 9n$ switches.
For a zero-step construction use a stationary step when required
by the path transfer.

## Paying once

Split the constructed path at $A$ into $L,R$. In every group let
$\mathcal L$ be the set of lists attainable by $L$. Take a stock of
$b$ distinct numbered walks of length $d\ge1$ from $A$ to itself.
Steps may now be arbitrary jumps. The following suffices on each
walk over every group.

* If the initial list belongs to $\mathcal L$, then the last list
  also belongs to $\mathcal L$.
* For a solution starting in $\mathcal L$ and ending in the unit
  list every list on the walk is the unit list.

For example a walk giving an identity relation with unique extension
works independently of the chosen setup. There is no requirement
of existence for a nonunit starting list in the general test.

Insert any $r$ such walks, with repetition, between $L,R$. A solution
on the concatenation gives a solution of $L,R$ by using a fresh
witness for the last attained list. Hence this list and all of $R$
are trivial. The second condition propagates units backwards and
then the original solution on $L$ must also be trivial. The numerical
path retains all $r$ choices at known times. The path count gives
$$
 b^r\le48M_r S_{2M_r},\qquad
 M_r=(4rd+4k+6)n,\qquad k=|L|+|R|\le9n .
$$
Here the lengths count jumps. In particular
$$
          \limsup_{N\to\infty}\frac{\log S_N}{N}
                         \ \ge\ \frac{\log b}{8dn}
                 \quad (b\ge1).                               \tag{2}
$$
The setup may depend on the entire numerical permutation $A$.
Only the number of distinct walks **at one fixed $A$** enters (2).

[Checks of the construction and ordered products](verify_reuse_arbitrary_permutation.py)
