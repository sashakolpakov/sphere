# One full cycle in place of the cubic group test

Use the [pinned comparison in the free mother](two-prefixes-one-cubic-pin.md).
Take $k=2m+1$ and a fixed numerical full cycle $T$.
Choose two permutations $u,w$ and a distinguished fixed site $o$ of $u$,
with
$$
                        u^3=w^3=1,\qquad w^{-1}u=T .
$$
Fixed points are allowed. For transposition length $|a|=k-c(a)$
write $a\le b$ if $|a|+|a^{-1}b|=|b|$. Choose
$$
              P\le T,\qquad u^{-1}Pu\le T^{-1}.
$$
Every such $P$ has $|P|\le m$. At $|P|=m$ the exact group
test of the comparison is just
$$
                      \boxed{c(P^{-1}wPu^{-1})=1.}               \tag{1}
$$
The quotient is always free at this length. Its rank is given
by the orbit count below. The cycle test compares the
two conjugates $w$ and $P^{-1}wP$ against the same $u$.

Thus if $B_k$ counts the named choices with $|P|=m$ satisfying
(1), then $B_k\le 288 k S_{12k}$. Even the subfamily with
$u(0)=0$ may be used. Unbounded $(\log(1+B_k))/k$ would suffice.
One can also replace the two prefix tests at this length by the
two cycle counts
$$
                 c(u^{-1}wP)=c(u w^{-1}P)=m+1 .
$$
The tests use only products and orbits of permutations.

## The two incidence graphs

Put
$$
       A=u^{-1}wP,\qquad B=u w^{-1}P,\qquad
       v=P^{-1}wP,\qquad h=v u^{-1}.
$$
The prefixes are equivalently $P\le T$ and $P\le u T^{-1}u^{-1}$,
so $|A|=|B|=2m-|P|$. Directly,
$$
       A B^{-1}=u^{-1}w^{-1}u^{-1}=u^{-1}T u,\qquad
       u B u^{-1}=A h.
$$
Hence the graph on cycles of $A,B$ with a site edge between
its two cycles is connected. This requires $|A|+|B|\ge 2m$
and proves $|P|\le m$. At equality the graph has $k$ edges and
$k+1$ vertices, so is a tree.

Consider also the graph on cycles of $A,u B u^{-1}$ with the
same rule. At equality it too has $k$ edges and $k+1$ vertices.
Write $l$ for its component count. The permutation Euler inequality
gives $k+1+c(h)\le k+2l$. The component count is
$$
                   l=o(A,u B u^{-1})=o(A,h).
$$
For $l=1$ the inequality forces $c(h)=1$, and conversely
$c(h)=1$ implies $l=1$.

## Eliminating the words

Rename the letters of the pinned comparison by $z_i=y_{u i}$.
For $i\ne o$ the relations become
$$
               z_i^{-1}z_{A i}=z_{u i}z_{u B i}^{-1}.
$$
The product of the left sides around each $A$ cycle telescopes
to one in cyclic order. The right sides do the same around each
$B$ cycle. Delete edge $o$ of the first tree and root the two
remaining trees at its endpoints. Process the other vertices
from the leaves. At each vertex all factors except the one on
the parent edge have already been shown trivial. That factor is
therefore trivial too. Its equation gives triviality of the
factor at the other endpoint. At the two roots this also proves
triviality on the omitted edge, separately for its two factors.

Consequently the normal closure of the unpinned equations is
precisely the one imposing equality of the letters along every
$A$ and every $u B u^{-1}$ cycle. These identifications conversely
imply the original equations. There is one free letter per component
of the second graph. Pinning $z_o=y_o$ kills exactly one letter.
This proves (1) and gives the exact free rank $l-1$.

## Two automatic choices of the last condition

If $P$ commutes with $w$ or with $u$, then (1) holds. In the
first case $h=w u^{-1}$ and in the second case $h$ is conjugate
to $w u^{-1}$. This permutation is conjugate to $T^{-1}$.
In either case the two prefix tests reduce to $P\le T$ and
$P^2=1$. For commutation with $u$ the second prefix concerns $P$
itself. For commutation with $w$ it concerns $T^{-1}PT$.
A permutation below both $T$ and $T^{-1}$ has only singletons
and pairs, since a longer cycle cannot follow both orders.
At length $m$ this gives a noncrossing matching missing one site.

For example take $k=7$, indices modulo seven, $T i=i+1$,
$u i=2i$, $w i=2i-2$, $o=0$. The incidence graph of the $u,w$
cycles has cycle rank two. The choices $P i=-i$ and $P i=4-i$
commute respectively with $u$ and $w$ and give a trivial group.
The choice $P=(1\ 2\ 3)(4\ 6)$ has the same length and
satisfies the prefixes, but $h$ has more than one cycle.

[Permutation, group and recovery checks](verify_cubic_half_prefix.py)

### A count when one permutation commutes

The two automatic cases together have at most $K^k$ choices.
Suppose $u$ commutes with $P$. Record the pair $w,uP$. Its
difference $(w^{-1}uP)=TP$ has $m+1$ cycles by the prefix
condition and $P^2=1$. The pair generates transitively since
$(uP)^3=P$ and hence it recovers $u,w$. Since $u$ commutes with $P$, it fixes the unique unmatched site. Therefore
$$
          c(uP)\ge 1+\lceil m/3\rceil,\qquad
          c(w)\ge\lceil(2m+1)/3\rceil.
$$
The first bound counts orbits of the action of $u$ on the $m$
pairs, and the singleton. These lower bounds sum to at least
$m+2$. Transitivity forces equality, giving the permutation
Euler equality for the recorded pair. The
[two-tree count](two-factorial-tails-for-the-third-permutation.md#upper-bound)
therefore gives at most exponential choices up to simultaneous
conjugacy. Naming the full cycle $T$ and picking $o$ cost at
most $k^2$. For commutation with $w$ use the pair $u,wP$ and
the difference $T^{-1}P$ instead. Thus any superexponential
contribution at half length must come from noncommutation on
both sides.
