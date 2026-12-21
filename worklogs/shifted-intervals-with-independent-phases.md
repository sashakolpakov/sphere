# Independent phases at a shifted interval boundary

Use the consecutive-block test of
[the two matchings](two-matchings-with-one-conjugator-and-a-positive-cycle-test.md).
Write products rightmost first. The following bound does not require
the putative matching on packet slots to be involutive.

There are $n$ labels, one block per label in the inverse order of
a full $g$. There are $q$ slots altogether. Use a permutation $P$
on the labels preserving block width, and a permutation $A_0$ of
the slots taking block $i$ to block $Pi$ by a cyclic shift, chosen
independently for every label. Write $S_i,O_i$ for the last and first
slots. On all first slots apply $g^{-1}$ after $A_0$, obtaining $A$.
Thus the image of a width-$k$ block consists in cyclic order of
slots $2,\ldots,k$ of $Pi$, then slot $1$ of $g^{-1}Pi$.
Write $p=cP$ and call the cycles of $P$ packets.
Assume every $A$ cycle meets $S$ and write $\eta$ for the first
return on $S$. Assume $\eta\le g$, as required by the two matchings.
Require the binary words on the $A$ paths from each last slot up to,
but excluding, the next last slot to have nullity at most $b$.
This permits changing up to $b$ rows of a nonsingular test, including
the one extra pin described in
[positive products](positive-products-along-a-sequence-of-permutations.md).

The number of such data up to names is at most
$$
     \exp(O(q)) q^{O(b+\min(c\eta-1,n-c\eta))}.
$$
The same bound holds for $g$ fixed on given names. In particular all
choices of independent phases preserving the full first return $g$
cost only exponentially many possibilities. The packet width and
degree need not be bounded. For general individually prescribed lifts
of $P$ on slots, charge in addition their description in local packet
coordinates.

## Compress to two markers

Use a separate first and last marker for a singleton by inserting
a dummy $O_i$ immediately before $S_i$, with weight zero and label
$i$. Direct the local incoming arrow to $O_i$ and add $O_i\to S_i$.
This makes the first-slot action on the dummy $O$ track equivalent
to the original action, even when it moves between a singleton and a
larger block. All genuine slots keep weight $z_i$ for their block
label $i$.

Let $\alpha$ be first return of the local lift $A_0$ to the two
tracks of markers. It is known from local packet data and preserves
packets. Rotating the output of a first return at marked sites gives
the first return of the rotated action. Hence
$$
 M=(1\oplus g^{-1})\alpha
$$
is the compressed $A$, with tracks ordered $S,O$. We have $cM=c\eta$.
Use binary labels $t_i$, and set
$$
 z_i=t_i+t_{Pi},\qquad \omega_i=t_i+t_{g i}.
$$
The path from $S_i$ to $S_{\eta i}$ has weight
$$
 t_i+t_{\eta i}+\sum_{O_j\ \text{on this path}}\omega_j.        \tag{1}
$$
Indeed every local step telescopes, including the dummy. On arrival
at $O_j$ the local target $O_{g j}$ has been replaced by $O_j$.
The space of $t$ annihilating (1) has dimension at most $p+b$,
since the kernel of $t\mapsto z$ consists of packet constants.

## First return full or close to full

Put $r=c\eta-1$ and $\lambda=g\eta^{-1}$. The prefix equality gives
$|\lambda|=r$. Set
$$
   \alpha'=(\lambda\oplus1)\alpha,\qquad
   D=(g^{-1}\oplus g^{-1})\alpha'=(\eta^{-1}\oplus1)M.
$$
Every $D$ cycle contains exactly one $S$, and its $O$ markers are
exactly those of the corresponding path in (1). Replace the first
two terms of (1) by $\omega_i$. This changes the matrix by rank at most
$r$, since $g$ and $\eta$ differ by $r$ transpositions.
Consequently the modified rows have nullity at most $p+b+r$ on $t$.

Take the joint orbits of $P,\lambda$ as clusters. Their number $w$
is at least $p-r$, and $\alpha'$ preserves clusters. Work initially
in anonymous cluster coordinates, so $g$ is unknown but $\alpha'$
is available. While $\alpha'S_i=S_j$, we must have $g i=j$ since
$D$ has only one $S$ per cycle. If more than one label remains,
$j\ne i$. Record this known arrow and delete label $i$ in both
tracks by first return. The new $g$ is obtained by splicing out $i$,
and the new local permutation is the first return of
$$
               ((i\ j)\oplus(i\ j))\alpha'.
$$
Indeed the modified local permutation equals $((i\ j)g\oplus(i\ j)g)D$,
where $(i\ j)g$ fixes $i$. This proves the update without any
knowledge of the incoming $g$ arrow. No cluster is lost, $D$ still has
one $S$ per cycle and in the modified equations on $\omega$ we have
just imposed $\omega_i=0$ and deleted it from its other row.

The one-label case needs no extra information. Otherwise, on stopping,
the local permutation interchanges tracks by known maps $x:S\to O$,
$y:O\to S$. From now on use $g$ for its remaining first return.
Every $D$ cycle has one $S$ and one $O$. Thus
$$
        R=g^{-1}x,\qquad R^{-1}=g^{-1}y,\qquad R^2=y^{-1}x.
$$
The modified equations on $\omega$ now say that $\omega$ is constant
on $R$ cycles. Extend by zero at deleted labels. Imposing one total
sum zero makes $\omega$ integrable on the original full clock, with
one free constant. This gives at least $cR$ dimensions on $t$.
We conclude $cR\le p+b+r$.

## Counting the roots

On each cluster the orbits of $R^2$ are known ordered slots.
Each even $R$ cycle pairs two slots of equal size, with a cyclic offset
determining the interleaving. An odd $R$ cycle is determined by the
one slot it uses. Regard pairs as edges on the clusters. These edges
connect the clusters because $x$ is local and $xR^{-1}$ is full.
There are at most $cR-w+1\le b+2r+1$ edges off a spanning tree.

For explicit coding, mark the support of $\lambda$ within the packet
lists and store its at most $2r$ targets in local cluster coordinates.
Each cluster consists of an ordered list of packets and each packet
is described by its cyclically ordered labels with widths and shifts.
The total cost of these lists is $O(q)$ bits. Mark slots as parent,
child, odd, or off-tree. Root the tree and traverse child slots in
their intrinsic order, supplying the next cluster description upon
first arrival. Parent slots are marked in the arriving cluster.
This records the tree without naming any clusters in advance.
Pair the remaining edge slots explicitly, at $O((1+b+r)\log q)$
bits. All offsets together cost $O(q)$. This reconstructs $R$,
then $g=xR^{-1}$ and all deleted arrows by reinsertion in reverse
order, always inserting $i$ immediately before $j$.
Naming a prescribed full clock costs at most $n$ choices.

## First return close to the identity

Let $a$ be the number of $M$ cycles disjoint from $O$. Each is a
local cycle, contributes a whole number of turns round its packet
to its single row and hence yields at most one dimension of row
rank per packet. Thus $a\le p+b$.
First-return $\alpha,M$ on $O$ to obtain $L,g^{-1}L$. Then $cL\ge p$
and $c(g^{-1}L)=c\eta-a$. Since $g$ is full, putting
$s=n-c\eta$ gives
$$
  0\le n+1-cL-c(g^{-1}L)\le 1+s+b,\qquad
  cL-p\le 1+s+b .
$$
The transitive rotation pair bound for full clocks in
[two involutions](two-involutions-in-the-four-permutation-test.md)
or its referenced proof encodes $g,L$ up to names at cost
$O(n+(1+s+b)\log n)$ bits. Group the $L$ cycles into packets
explicitly using at most $1+s+b$ merges. For each packet store its
local data in anonymous cyclic order. These determine $L$ locally.
Identify the local $L$ cycles with the prescribed ones, paying
one offset each and arbitrary matching only on packets with multiple
cycles. There are at most $2(1+s+b)$ such cycles in total. This gives
the second bound.

## Intermediate first returns with alternating markers

Suppose the compressed local permutation interchanges the marker
sets, by $x:S\to O$ and $y:O\to S$. Both act inside the packets.
Put
$$
 R=g^{-1}x,\qquad \eta=yR,\qquad J=x^{-1}y,\qquad
 a=|J|+|R^2|-|JR^2|.
$$
For **any** first return $\eta\le g$ the number of inputs with
$a\le u$ is at most
$$
                      \exp(O(q))\,n^{O(b+u)}.                   \tag{2}
$$
In particular both $R^2$ and $J$ may move linearly many sites if
their product loses only $O(n/\log n)$ transpositions.

For the proof, write $w=o(y,R)$ and $e$ for the number of even
cycles of $R$. The $t$ equations from (1) are
$$
                   t_i+t_{xi}=t_{Ri}+t_{yRi}.
$$
Restrict $t$ by $t_{xi}=t_{yi}$, leaving $c(J)$ dimensions.
Then $v_i=t_i+t_{xi}=t_i+t_{yi}$ sums to zero on all $w$
joint orbits. It suffices that $v$ be constant on even $R$ cycles
and zero on odd ones. These $e$ dimensions lie in the same space
of sums zero, so imposing the condition costs at most $n-w-e$.
Thus
$$
                   c(J)-n+w+e\le p+b .                         \tag{3}
$$

Since $g=xR^{-1}$, prefix equality gives
$c(\eta)=n+1-c(JR^2)$. The pair $y,R^{-1}$ has cycle deficit
$$
                2h=n+2w-c(y)-c(R)-c(\eta)\ge0 .
$$
To combine the orbits with the packets, consider the bipartite
incidence graph on the $p$ packets and the $w$ orbits, with one
edge per $y$ cycle. It is connected since $x$ acts within packets
and $R$ acts within orbits, and $xR^{-1}$ is full. Its cycle rank
is $s=c(y)-p-w+1$. By (3),
$$
 2h+s=w+c(JR^2)-c(R)-p
   \ \le\ n-c(J)-c(R^2)+c(JR^2)+b=a+b ,
$$
using $c(R^2)=c(R)+e$.

To encode this graph, list the $y,R^{-1}$ actions at the orbit
vertices up to names by the [rotation pair estimate](two-involutions-in-the-four-permutation-test.md#two-counts-for-the-unrestricted-number-of-cycles).
Together these cost $O(n+h\log(2n))$ bits. At packet vertices
record the local cycles of $P$ with their widths and shifts as
above. This gives $x,y$ locally. On either side each incident edge
now has a slot specified by a local $y$ cycle. Traverse a rooted
spanning tree in depth-first order of these local slots, marking
the parent and off-tree slots and supplying the vertex descriptions
in order of arrival. Supply the remaining $s$ pairings explicitly.
One cyclic offset on each edge finishes the identifications, with
linear total cost since the cycle lengths sum to $n$. Recover
$g=xR^{-1}$ and use at most $n$ choices to name the full cycle.
This proves (2).

[Checks](verify_shifted_phase_blocks.py) compare marker returns
and character dimensions, including the two deficits in (2).
