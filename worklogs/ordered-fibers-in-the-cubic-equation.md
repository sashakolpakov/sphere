# Ordered fibers in the cubic equation of the free mother

The [paired chord test](arbitrary-paired-noncrossing-chords-in-the-mother.md)
allows the coefficient permutations in the
[cubic extension](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
to be replaced by functions. Two ordered lists per fiber keep track
of the ports. There is no choice of a further permutation within a
fiber after these data have been specified.

## Two noncrossing lists

Fix a full order $f$ on $n\ge 1$ sites. For a function $h$ on the
sites write its fiber at $i$ as two consecutive ordered lists
$L_i,R_i$ with concatenation listing each element of $h^{-1}(i)$
exactly once. Both lists may be empty. Read in $f$ order the packets
$$
                        q_{L_i},\ w_i,\ q_{R_i} .
$$
The notation $q_L$ means the list of marks $q_j$ for $j\in L$, in
order. Require the matching of $w_j$ to $q_j$ to be noncrossing.
Use another such input $t$ with lists $\bar L,\bar R$ in the same
order $f$.

Vary a permutation $K$ satisfying
$$
        \bar L_{K i}=K^2 R_i,\qquad \bar R_{K i}=K^2 L_i .       \tag{1}
$$
Apply permutations to lists entry by entry, preserving order.
In particular
$$
                             t K^2=K h .                         \tag{2}
$$
The list equations are the ordered version of (2), including
the interchange of the two sides. Use the full group test
$$
             G(K,h)=\langle z_i\mid z_i z_{K i}=z_{h i}
                                    \text{ for all }i\rangle=1. \tag{3}
$$

For any fixed first input, count named $K$ for which (3) holds
and the second input determined by (1) is noncrossing. Then
$$
                        \# K \ \le\ 48(4n) 2^{O(n)}S_{16n+4}.    \tag{4}
$$
In particular the same estimate holds with both inputs fixed.
Conversely the number of possible second inputs in the fixed
order is only exponential. Record the $2n$ list lengths summing
to $n$ and a noncrossing matching on $2n$ positions. The outgoing
positions are now known, and the other endpoint of each such pair
names the corresponding entry in its list.

## The red star and its contraction

In the paired chord test take $H$ to read the following packets
in $f$ order:
$$
                  p_i,\ q_{L_i},\ w_i,\ q_{R_i},\ u_i .
$$
The red chords join $p_i,u_i$, and the blue chords join $w_j,q_j$.
Match the blue chord $i$ to red chord $K i$. With rightmost-first
composition the permutations of the test are
$$
                 P=\prod_i(p_{K i}\ w_i\ u_{K i}\ q_i),
                   \qquad D=P H .
$$
Name the letters by their red chords. Cutting before a packet,
the red running product is $z_i$ throughout the blue marks of
packet $i$ and is one again at the next packet. Thus the blue
equation for $i$ is $z_{K i}=z_i^{-1}z_{h i}$, exactly (3).

Set $\tau=\prod_i(p_i\ u_i)$, $R=\tau H$ and
$$
           N=P\tau=\prod_i(p_{K i}\ q_i)(u_{K i}\ w_i).
$$
Then $D=N R$. The rotation $R$ consists of one central cycle on
the $u_i$ in $f$ order and the leaf cycles
$(p_i,q_{L_i},w_i,q_{R_i})$. Contract the star links
$(u_{K i}\ w_i)$. Along the central cycle the place of $u_{K i}$
is replaced by the list starting immediately after $w_i$,
namely
$$
                        q_{R_i},\ p_i,\ q_{L_i}.
$$
The new rotation $R'$ is a single cycle on the remaining $2n$
marks. If $N'$ pairs $p_{K i}$ with $q_i$, then
$c(D)=c(N'R')$. Indeed the latter is first return to the remaining
marks. After a step reaching $u_{K i}$ by $R$, take the link to
$w_i$ and continue at the first leaf mark. After a step reaching
$w_i$ by $R$, take the link to $u_{K i}$ and continue at the
next leaf. No circuit can be entirely deleted, since every $w_i$
has its next $R$-mark retained.

For a pairing on a single order $R'$, $c(N'R')=n+1$ exactly
when the pairing is noncrossing. In fact the $n$ transpositions
must all split cycles. Two alternating pairs, if present, could
be applied first to force a join. For a noncrossing matching
successively cutting one pair leaves separate noncrossing
submatchings in the two intervals and all steps split.

In the contracted order name $p_i$ as the outgoing mark at site
$K i$, and rename $q_j$ by $K^2 j$ since its mate $p_{K j}$
is the outgoing mark at that site. This gives precisely the
second input (1). The calculation proves equivalence of its
noncrossing condition with the cycle test, and different $K$
give different bijections on the same original input. The paired
chord bound proves (4).

## Recovering the coefficient permutations

Take $h=Z$ bijective with every incoming mark before its outgoing
mark. Then the first matching is noncrossing exactly when $Z$
is a noncrossing prefix of $f$. For the rotation on the packets
$(q_{Z^{-1}i},w_i)$, following the rotation then the matching
acts by $Z$ on the incoming marks (named by their source) and
by $Z^{-1}f$ on the outgoing marks. Thus
$c(Z)+c(Z^{-1}f)=n+1$ is exactly the condition.

The second input has incoming marks after the outgoing marks.
Exchanging incoming and outgoing marks replaces $t$ by its
inverse. Thus $Y=t^{-1}$ is a noncrossing prefix of $f$ as well,
and (2) becomes $K^2=Y K Z$ with exactly the group from the cubic
mother. Any connected pair satisfying
$c(Y)+c(Z)+c(Y^{-1}Z)=n+2$ admits such a common order. Here is
a direct construction. Put $F=Y Z^{-1}$. Choose a spanning tree
on the cycles of $Z,F$ with one edge per common site. Rotate the
selected sites in each $F$-cycle in its own order, fixing all
unselected sites. This gives $A$ with $|A|=c(Z)-1$ and
$|F A^{-1}|=|F|-|A|$, where $|T|=n-c(T)$. Indeed the chosen
subcycle splits each $F$-cycle at those sites upon multiplication
by its inverse. The tree joins all $Z$-cycles in $f=A Z$, so $f$
is full. Finally $|f Y^{-1}|=|A F^{-1}|=c(Y)-1$. This proves the
two prefix conditions even when the two cycle counts differ.

## Which images suffice to reconstruct a pass

Every $K$-cycle must meet $\operatorname{im}h$ on a pass. Otherwise
assign the nonidentity value in the group of order two on that
cycle alone. Each product in (3) is one and so is each right side.

With both inputs fixed, it therefore suffices to know $K$ on
$\operatorname{im}h$. This bijection to $\operatorname{im}t$
already gives $K^2$ from (1). Starting at each known $i\mapsto K i$,
the known square gives the next site after $K i$, then the next,
until all cycles have been traversed. In particular each fiber
of size $d$ with split $(l,d-l)$ must be assigned to a fiber
with split $(d-l,l)$. This may give many assignment choices
even though the labels on the other sites are forced.

## A family with nonbijective coefficients

Split the order into nonempty consecutive blocks and let $h$
send each block to its first site. List the entire fiber before
the outgoing mark, in reverse block order. Take $K=f$. The first
input is noncrossing by the nesting within each block. For a block
starting at $b$ of length $d$, the second input places the incoming
marks after the outgoing mark at $f b$, in order
$$
             f^{d+1} b,\ f^d b,\ \ldots,\ f^2 b .
$$
They pair in reverse order to the next $d$ outgoing positions,
ending at the outgoing mark of the next block's packet with
nonempty fiber. Thus the packets form noncrossing intervals,
including the case of a single block.

The group passes exactly when some block has odd length. Indeed
within a block the recurrence
$z_{f i}=z_i^{-1}z_b$ alternates between $z_b$ and one, beginning
with $z_b$ at its first site. At the next block the value is one
if $d$ was odd and is $z_b$ otherwise. One odd block forces all
values to one around the cycle. When all lengths are even one
free letter remains. This example checks nonbijective inputs
and the order of the ports. It provides only one $K$ per choice
of these blocks.

[Checks of the lists, the contraction and the group](verify_ordered_fiber_cubic.py)
