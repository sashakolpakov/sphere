# Two permutation pairs and the six crossing equations

Use rightmost-first composition on $n$ names. Fix a transitive
coefficient pair $Y,Z$ satisfying
$$
           c(Y)+c(Z)+c(Y^{-1} Z)=n+2.
$$
Here $c$ includes singleton cycles. Consider the
[twisted square in the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
and its [return group](a-twisted-square-in-the-three-block-mother-action.md),
$$
   K^2=YKZ,\qquad G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle .
$$
We allow arbitrary orders for $Y,Z$. Put $W=Y^{-1}Z$, $h=c(W)$.
Suppose $G_K$ has zero abelianization over a field $k$.
Then the number of **named** roots for the fixed pair is at most
$$
              \exp(O(n))\,\left\lfloor\frac{4h+1}{5}\right\rfloor ! .
                                                               \tag{1}
$$
In the natural symmetric action of the cubic mother
$\Lambda=S_3*_{C_2}S_3$ these are the possible transports of the
missing involution from block 3 to block 0, with the return test
weakened to rank. For the universal symmetric family with $p$
triples of $Z$ and all but a bounded number of the other points
in transpositions we have $h\le p/2+O(1)$ by the coefficient
equality. Thus (1) gives
$$
          \log\#\{K\}\le \tfrac25 p\log(1+p)+O(n).
$$
This improves the [cube placement estimate](the-cube-determines-the-symmetric-cubic-extension.md)
in this parameter. The index change in the universal reduction
still makes the [original flag estimate](forward-queues-in-the-flag-mother.md)
stronger as an unrestricted bound in the original size $N$.

## The second transitive pair

Write
$$
               C=Y^{-1}K=K Z K^{-1},\qquad A=K^{-1}Z .
$$
Then $CA=W$, $c(C)=c(Z)$ and $c(A)=c(Y)$ since
$K^2 A K^{-2}=K Z K^{-2}=Y^{-1}$. We show that
$\langle C,A\rangle$ is transitive. More generally its number
of orbits is at most $1+\dim_k((G_K)_{\rm ab}\otimes k)$.

Use arrays $w$, writing $wT$ for $i\mapsto w(Ti)$. The native
return operator is $Mx=x+xK-xZ$. Take $w$ constant on the orbits
of $\langle C,A\rangle$. The two invariances give
$$
          wK^{-1}=wZ^{-1},\qquad wK Z=wK .
$$
Thus $M^{\mathsf T}w=w$ and $M^{\mathsf T}(wK)=w$.
The map $w\mapsto w-wK$ goes into the left kernel and has
kernel just the constants. Indeed $w=wK$ gives $w=wZ$ and then
$w=wY$, so transitivity of the coefficient pair applies.
This proves the assertion.

In particular the second pair satisfies
$c(C)+c(A)+c(CA)=n+2$ on one orbit. There are only $\exp(O(n))$
possibilities up to renaming, by the [connected two-permutation count](the-cube-determines-the-symmetric-cubic-extension.md#proof-of-the-component-estimate)
with $e_1=0$. Take an anonymous copy $C_0,A_0$, with
$W_0=C_0 A_0$. The remaining data are a bijection $\sigma$ from
its names to the original names with
$$
  \sigma W_0=W\sigma,\qquad
  C=\sigma C_0\sigma^{-1},\qquad K=Y C.
$$
We can record the phase at each source cycle relative to fixed
origins at cost $O(n)$ bits, by the product of the lengths.
The remaining choices match cycles of equal lengths. This alone
gives $\exp(O(n))\prod_j m_j!$, where $m_j$ is the number of
length-$j$ cycles of $W$. We next save a fraction of these choices.


## A full-rank system on cycle names

Use $[i]$ for the $W$-cycle of $i$. Put a scalar $u_F$ on
each cycle $F$ and define
$$
              (D u)_i=u_{[C i]}-u_{[i]} .
$$
The kernel consists of the constants by transitivity of
$\langle W,C\rangle=\langle C,A\rangle$. Thus $M D$ has rank
$h-1$ over $k$. Its rows have six occurrences with signs,
$$
  u_{[Ci]}-u_{[i]}+u_{[CKi]}-u_{[Ki]}
                  -u_{[CZi]}+u_{[Zi]}.                          \tag{2}
$$
They have a literal reading on the two sets of names. Traverse
the left side of $K^2=YKZ$ starting at $i$, then the right side
backwards. Each forward $K$ is the sequence
$\sigma^{-1},C_0,\sigma,Y$ in traversal order. A backward $K$
reverses it. The six crossings between the sets are exactly
(2), with positive sign for $\sigma$ and negative for
$\sigma^{-1}$. In particular we know the steps between
crossings even before knowing $\sigma$.

There is a nonabelian version when $G_K=1$. Give a variable
$u_F$ in any group to each cycle. Lift $\sigma$ with right
increments $u_{[\sigma i]}$ on its source names, using trivial
increments on the given permutations. The increment for $K$
is $x_i=u_{[i]}^{-1}u_{[Ci]}$. Asking that the six-step comparison
close on the group coordinate gives precisely
$x_i x_{Ki}=x_{Zi}$. Consequently the presentation on the $u_F$
with these relations, after setting one $u_F=1$, is trivial.
Indeed in that very group all $x_i=1$, so transitivity forces
the $u_F$ equal.

## Recovering cycle matches

Start by giving one cycle match. At an intermediate stage call
the installed cycles known. Whenever some cycles are unknown,
a row of (2) has a nonzero coefficient at both a known and an
unknown cycle. Otherwise the indicator of the known set would
lie in the kernel, since row sums vanish. Choose a target unknown
cycle with nonzero coefficient there. Give as seeds the matches
at all other unknown cycles of this row, including those whose
coefficient vanishes. At most four seeds are needed. Then recover
the target as follows.

Look cyclically at the crossings of this target along the
comparison word. Two consecutive ones must have the same
direction, since alternation would give coefficient zero.
For just one occurrence take it as its own successor. The
segment **between** those two crossings goes from one copy of
the target cycle to the other and uses only known crossings.
Read it in the direction starting in the anonymous copy.
This determines its mate. Record the starting position within
that source cycle and the bounded word of steps in the two
known permutations on each side and in $\sigma^{\pm1}$.
The sum of the costs of the starting positions is $O(n)$ since
a cycle is targeted only once.

There is no ordering cost. Mark seeds and targets on the
anonymous side. Give all seed cycle matches, including the
first one, at cost at most $s!$ choices after marking their
images, where $s$ is the number of seeds. Then scan the target
instructions until all have succeeded, waiting whenever a
required crossing has not been installed. Each successful read
uses only true values, and the construction order proves
termination. If $r$ cycles were recovered we have
$s+r=h$ and $s\le 1+4r$, proving (1). One may also charge
$\prod_j s_j!$ with $s_j$ the numbers of seed cycles of
each length.


## Two adjacent cancellations, with no length restriction

In the **cyclic traversal order**
$$
                 i,\ Ci,\ Ki,\ CKi,\ CZi,\ Zi                     \tag{3}
$$
read the six $W$-cycle names. If two disjoint pairs of adjacent
entries have equal names within each pair, join the two remaining
names. Denote the resulting graph on the $h$ cycles by $J$.
If $J$ has at most $q$ components, including singletons, then
$$
                  \#\{K\}\le \exp(O(n))\,q!.                    \tag{4}
$$
In particular $q=O(n/\log(2+n))$ suffices for an exponential
bound. No hypothesis on the lengths of the $W$ cycles is needed.

### Partial maps inside a single cycle

Let $S T=W$ be a transitive pair with
$c(S)+c(T)+c(W)=n+2$. On any cycle $F$ of $W$, the arrows
of either factor with **both ends in** $F$ can be described
in $O(|F|)$ bits relative to its cyclic order. The same holds
for their inverses.

To see this for either factor $R$, note that
$c(R)+c(W R^{-1})+c(W)=n+2$ and $\langle W,R\rangle$ is
transitive. If $W$ has several cycles there are two names in
different cycles in a common cycle of $W R^{-1}$, by transitivity.
Multiply $W$ on the left by their transposition. This joins
two cycles, preserving their internal cyclic orders, and splits
one cycle of $W R^{-1}$. Transitivity persists because the
orbit partition of the new single permutation coarsens that of
the old one. Repeat to get a full cycle $H$ satisfying
$c(R)+c(H R^{-1})=n+1$.

Thus $R$ is a prefix of $H$ in transposition length. Equivalently
one gets $R$ by splitting cycles successively from $H$, since
the minimum transposition length is $n-c$ and every step down a
shortest path from $H$ to $R$ must split. A split divides a cyclic
list into two intervals with inherited orders. The cycles
therefore form a noncrossing partition in the $H$ order.
Restricting this partition to $F$ gives a noncrossing partition
in its original order, with each part in that order. It costs
$O(|F|)$ bits, for instance by marking openings and closings of
arcs between consecutive elements of each part after a linear
cut. An extra bit per position says whether the actual arrow
stays inside $F$ or skips outside. When it stays, the next name
in the restricted part is its endpoint.

Apply this to $Y^{-1},Z$ and to $C_0,A_0$. At every cycle on
each side record also the other side's internal arrows transported
by the true $\sigma$ or its inverse. Since the matching preserves
cyclic order, the preceding cost holds in the local names even
before the other cycle has been identified. These records cost
$O(n)$ altogether.

### Shortening the comparison

Cancel the consecutive $Y,Y^{-1}$ steps at the junction of
$K^2$ and the reversed right side. Between each two consecutive
crossings in (3) there is now just one
factor step or its inverse, in the appropriate copy. For an equal
adjacent pair the two crossings with their intervening step
therefore have a known replacement on the opposite side, by
the transported internal arrow. The two replacements are disjoint.
Only two crossings remain, one in each direction. If the match
at one is already installed the path between the ends of the other
uses only known instructions. As before, record the source position
and the bounded word there. One seed per component and a spanning
forest of these instructions suffice, proving (4).

## Bypassing repeated names in characteristic two

Assume now the rank test over $\mathbb F_2$. On the $h$ cycle
names join two by an edge if some row of (2) has exactly those
two odd multiplicities. Let $t$ count components, including
singletons. For $D\ge1$ let $l_D$ be the number of $W$ cycles
of length greater than $D$. Then
$$
        \log\#\{K\}
        \le O(n+h\log(1+D))+\log((t+l_D)!).                      \tag{5}
$$
Use upper bounds on the parameters for a family. In particular
$t=O(n/\log(2+n))$ implies a log bound $O(n\log\log(3+n))$.
For bounded lengths or $l_D=O(n/\log(2+n))$ at some fixed $D$,
the same condition on $t$ gives an exponential bound.

Supply the long cycles and a seed per component. Grow along
spanning trees from these seeds. In the comparison word for a
new target, its parent is already installed. Keep each installed
crossing of the word. At each other cycle its occurrences can
be paired, leaving exactly one occurrence of the target unpaired.
On **each** side separately connect the endpoints of paired
occurrences by rotations in their own $W$ or $W_0$ cycle.
These rotations use at most $\lceil\log_2(1+D)\rceil$ bits
apiece. Before identifying repeated positions the resulting
abstract graph has two terminals and all remaining positions of
degree two. The terminals are therefore joined. Its path uses
only boundedly many inter-crossing segments, installed crossings
and rotations. Record it at the source cycle as before and replay
without ordering. This proves (5), since there are at most
$h$ targets. Taking $D=\lceil\log(2+n)\rceil$ gives the stated
intermediate estimate via $l_D\le n/D$.

The transpose calculation also appears over the binary field
in the [two-tree substitution](universality-of-the-pure-twisted-square-in-the-flag-mother.md#realizing-both-trees-in-the-permutation-table).
The new use here is to match the two transitive pairs along
their common product and apply the return test again to the
matching itself.

[Transpose, rank, repeated crossings and unordered replay checks](verify_six_crossing_equations.py)
