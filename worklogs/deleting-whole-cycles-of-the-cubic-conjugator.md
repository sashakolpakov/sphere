# Deleting whole cycles in the cubic coset action

In the [pinned comparison in the free mother](two-prefixes-one-cubic-pin.md)
write $T=w^{-1}u$ for the fixed numerical full cycle on $k$ sites,
$u^3=w^3=1$, and $P\le T$, $Q=u^{-1}Pu\le T^{-1}$. The pin $o$
is a fixed point of $u$. Let
$$
 b=k+1-c(u)-c(w),\qquad p=k-c(P),\qquad a=\#\{\text{nonsingleton cycles of }P\}.
$$
At fixed $k,b,p,a$ the number of named choices passing even the
**binary** test is at most
$$
                      K^k\min\{a,\lfloor b/2\rfloor,k-1-2p\}! .       \tag{1}
$$
In particular the full group count is bounded by
$K_1^k\lfloor(k-1)/6\rfloor!$. Indeed $b=(k+3-2f)/3$ where $f$
counts fixed points in the two permutations with multiplicity,
and $f\ge2$ as in the [flow calculation](the-square-determinant-at-the-cubic-cycle-rank.md).
The bound $k-1-2p$ is the [three-permutation estimate](the-three-permutations-determining-the-cubic-conjugator.md)
whose reconstruction uses only binary rank.

The factor of two comes from registering a whole cycle whenever its
coordinates have rank at least two. Two noncrossing matchings
suffice to finish the reconstruction.

## Reconstructing a matching with prescribed blocks

On $2k$ slots let $F$ be a known permutation. Partition the slots
into two sets of size $k$. On each set prescribe a permutation,
$P$ on the first and $Q$ on the second. Seek a matching $J$
between the two sets intertwining $P,Q$. A block means the edges
at the members of a single $P$ cycle. One edge specifies its
entire block.

Make a graph with one vertex per cycle of $V=FJ$, with the two
ends of every $J$ edge on their respective cycles of $V$. Let
$\mathcal L$ be the binary flow space, the vectors on the edges
summing to zero at every vertex, with loops counted twice.
Put $b=\dim\mathcal L$. Suppose the only flow constant on
each block separately is zero.

Start with all blocks present. Whenever the current flow space
restricts to dimension at least two on a block, remove that entire
block. Equivalently take the subspace of current flows that vanish
there. Each such removal costs at least two dimensions. Stop when
all remaining restrictions have dimension at most one. If this
can be done with $s$ removals, then the number of possible $J$
is at most
$$
                                   K_0^k s! .                    \tag{2}
$$
In particular $s\le\min(a,\lfloor b/2\rfloor)$ for any such procedure.
The decoder does not have to determine the ranks during the search.

## Two sets of noncrossing pairs

First supply both sets of removed cycles and their correspondence.
For a matched pair of cycles of length $l$ one offset among $l$
specifies all the images. The cycle subsets and offsets cost at most
$2^{3k}$ choices together. The correspondence contributes at most
$s!$. No schedule of removals is sent.

For any set of already supplied edges, let $J_0$ transpose their
ends and fix all other slots. Take the first return of $FJ_0$ on
the remaining slots. It is known. With $J_1$ the remaining matching
and $V'$ the first return of $V$ there, this permutation is
$$
                                  V' J_1 .                       \tag{3}
$$
Indeed $FJ_0=VJ_1$ before taking first returns, with $J_1$
extended by fixed points. Vertices without remaining edges may
be discarded.

In the remaining graph a bridge has its ends in the same cycle
of (3). Starting with the step across the bridge, the cycle
has to return from the other component by that same bridge.
All bridge pairs are noncrossing in these orders. In the open
interval between the two passages the walk stays on one side of
the cut, and in the complementary open interval on the other.
No other edge has ends on both sides. Thus a bitmap of the
bridge slots and balanced parentheses on the marked positions
of each cycle specify all bridges at exponential cost.

An edge is a bridge exactly when its coordinate vanishes on
the current flow space, by the cut equation and the cycle
through each nonbridge. The decoder now has one edge of every
block meeting a bridge, hence the entire correspondence on all
such blocks. The graph remaining after these deletions is a
forest. Indeed a flow on it extends by zero to the stopping stage.
Every surviving block had restriction rank at most one and
**no zero coordinate functional** at that stage. Over the binary
field all the coordinate functionals in such a block coincide.
The extended flow is therefore constant on every original block,
including all deleted ones. By hypothesis it is zero.

Recompute (3) after these deletions. Every remaining edge is a
bridge so a second set of parentheses finishes the matching.
This proves (2). It also works when the initial or intermediate
graphs are disconnected, or when some blocks are singletons.

## The two copies of a coset

Use slots $-i$ and $+i$ for the two copies of each site.
For the known cycle $F$ use
$$
                         -i,\ +i,\ -Ti,\ +Ti,\ \ldots .
$$
Put $P$ on the negative slots and $Q$ on the positive slots.
The missing matching sends $-i$ to $+u^{-1}i$. It intertwines
the given permutations. If the positive slots are relabelled
$+j\mapsto +u j$, the cycle $F$ reads $-i,+u i$ in $T$ order
and the matching joins the two copies of each $i$. Thus $FJ$
acts by $w^{-1}$ on negative sites and by $u$ on positive ones.
The graph above is exactly the connected $u,w$ incidence graph.

A binary flow $y$ constant on $P$ cycles satisfies
$$
            y_{u i}+y_{u^2 i}=y_i=y_{P i}=y_{wP i}+y_{w^2P i}
$$
at every site. This uses the zero sum on each triple and
vanishing at each singleton, including $o$. Hence binary rank
of the pinned group gives the hypothesis of (2).
The two prefix choices cost at most $4^{2k}$, and the pin at
most $k$. The matching recovers $u$ and hence $w$. Summing
over the possible numbers of removed blocks proves (1).

[Checks of the two noncrossing recoveries and the flow test](verify_deleting_cubic_blocks.py)

## The unrestricted four lists

The same two-step recovery applies to the
[unrestricted four-list count](the-forced-parity-of-the-two-bank-conjugator.md).
Use the [two-bank notation](the-two-banks-with-an-involutory-final-return.md),
now reserving $F,E$ for the prescribed matchings on $2m$ sites and
writing $H$ for the known order on the doubled set. We seek $U$
with $UF=EU$. Recall $W=P^{-1}F$, $B=W^{-1}U$, with $P$ the
alternating full cycle. Take
$$
          H(-i)=+i,\quad H(+i)=-W^{-1}i,\qquad J(-i)=+U i .
$$
Then $HJ$ acts by $B$ on the negative slots and $U^{-1}$ on the
positive ones. A flow constant on pairs of $F$ is precisely a
binary character of the two word lists with $x_i=x_{Fi}$.
Thus binary rank implies the hypothesis of (2) with $k=2m$.

The two colours of $P$ are preserved by $U,B$ by the parity
argument. Each block has one edge of each colour, so its two
coordinates are independent precisely when neither is a bridge,
since the graphs of the two colours are disjoint. For colour $j$
let $v_j$ count the $W$ cycles of that colour and $o_j$ the
joint orbits of $U,B$ there. By the cycle equality on each
orbit the space of flows on colour $j$ has dimension
$$
       m-c(U_j)-c(B_j)+o_j=v_j-o_j .
$$
Every supplied block consumes one dimension from each colour.
Consequently at fixed prefixes the number of binary passes at
these orbit counts is at most
$$
                 K_2^m\min(v_0-o_0,v_1-o_1)! .                  \tag{4}
$$
For the first prefix $R$ of the four lists, $v_0=c(R)$ and
$v_1=c(RD^{-1})$, where $D$ is the numerical full cycle on $m$
letters. As the two numbers sum to $m+1$ and each $o_j\ge1$,
the total over all prefixes is at most
$K_3^m\lfloor(m-1)/2\rfloor!$. One may also exchange the two
prefixes as in the parity argument. More precisely (2) permits
using the **minimum** number of blocks needed to leave a bridge
in each surviving block, even if both flow dimensions are large.
