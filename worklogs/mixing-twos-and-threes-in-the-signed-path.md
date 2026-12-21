# Mixing twos and threes in the signed path

Take the [signed permutation of the flag mother](one-signed-permutation-of-the-pairs-of-a-path.md)
on $m=2n+1$ sites. Here lengths refer to cycles on **individual
sites**, including the two slots in each pair separately. Let $w$
be the number of sites on cycles of length at least four. Then
$$
        \#\{p\text{ passing the numerical equality with }w
                 \text{ such sites}\}
                  \ \le\ \exp(O(m))\,m^{O(w)}.                    \tag{1}
$$
The numerical equality used is just
$$
           2c(p^{-1}f)+c(fD^{-1}fD)=m+2,\qquad D=p^{-3}L.         \tag{2}
$$
In particular arbitrary mixtures of fixed sites, transpositions
and triples have an exponential count. Both the square and cube on
the unordered pairs can move linearly many pairs in such mixtures.
The same bound holds at $w=O(m/\log(2m))$. The proof does not
need the word test or the choice of $Q$.

## The involution and its fixed sites

Replace each exceptional cycle by singletons to get $p_0$.
It still commutes with $L$ since $L$ sends cycles to cycles of
the same length. Write
$$
       q=p_0^3,\quad U=\operatorname{Fix}(q),\quad
       D_0=qL,\quad S_0=q f,\quad W_0=fD_0=S_0^{-1} L.
$$
Both $q$ and $D_0$ are involutions. The unique $L$-fixed site
belongs to $U$. Off $U$, $p_0=q$. On $U$, the restriction
$\tau=p_0|_U$ has cycles of lengths one and three.

Let $F$ be first return of $S_0$ to $U$, and $L'=L|_U$.
The alternating components of $f,q$ are paths and circuits,
taking a shared edge as a circuit of length two. A path with
two $q$-fixed ends gives a transposition of $F$. The unique
$f$-fixed end belongs to a path whose other end is $q$-fixed,
giving a fixed site of $F$, including the possibility of a single
site. Consequently $F,L'$ are both near-perfect matchings.
Put
$$
       b=c(S_0),\qquad d_0=c(p_0^{-1}f),\qquad
       2e=m+2-b-c(L)-c(W_0).
$$
The pair $S_0,L$ is transitive, since $S_0^{-1} L S_0 L=(fL)^2$
is full. Hence $e$ is a nonnegative integer.

## Two nonnegative deficits

The first return of $p_0^{-1}f$ to $U$ is $\tau^{-1} F$, and
cycles missing $U$ have not changed. Thus
$$
                  b-d_0=c(F)-c(\tau^{-1}F)\ge0.                  \tag{3}
$$
To see the sign, on one joint orbit of $F,\tau$ write $t$ for
the number of $\tau$ cycles, $\epsilon$ for the number of
$F$-fixed sites and $g$ for the rotation defect of this pair.
The local difference in (3) is
$$
                         t+\epsilon-2+2g.
$$
Indeed twice the $F$ cycle count equals the orbit size plus
$\epsilon$. If $t=1$ the orbit has odd size, so $\epsilon=1$.
Thus the difference is nonnegative on every orbit.

Write $j$ for the number of odd cycles of $W_0$. Since
$fD_0^{-1}fD_0=W_0^2$,
$$
        m+2-2d_0-c(W_0^2)=4e+2(b-d_0)+j-1\le4w.                 \tag{4}
$$
The equality uses $c(W_0^2)=2c(W_0)-j$. For the inequality,
changing $p$ to $p_0$ changes $p^{-1}f$ and $D$ at at most
$w$ sites each. A permutation differing at $w$ sites is at
transposition distance at most $w$, so (2) gives the bound.
All terms on the right of the equality are nonnegative since
$m$ is odd.

## Why the second path is connected at zero defect

Let $a$ count the pairs of $L$-edges exchanged by $q$.
Let $b_1,b_2$ count the alternating circuit components for
$f,q$ and $f,D_0$ respectively. Then
$$
                     e=a-b_1-b_2.
$$
Indeed $|q|+|D_0|=n+2a$, since a single $L$ pair preserved by
$q$ contributes one and an exchanged pair of pairs contributes
four. A union of the two matchings $f,q$ gives one cycle of their
product per path and two per circuit. Therefore
$b=n+1-|q|+2b_1$, and similarly $c(W_0)=n+1-|D_0|+2b_2$.

The important bound on the remaining registration is
$$
                         o(F,L')\le 1+e.                          \tag{5}
$$
Work over the binary field. Take a function $x$ constant on
$f,q$ components, zero at the $f$-fixed site and invariant
under $L'$ on $U$. Its dimension is $b_1+o(F,L')-1$ by the
path description of first returns. Independently take $y$
supported on the circuit components of $f,D_0$, constant on
each, giving $b_2$ more parameters.

Require $x+y$ to be $L$-invariant. On $U$ this holds since
$D_0=L$ there. Where $q$ flips an $L$ pair, $x$ is already
invariant and $y$ vanishes at the $D_0$-fixed sites. On a pair
of exchanged $L$ pairs the two equations are identical. In fact
$q$ matches the pairs by one of the possible correspondences
and $D_0$ by the other. Thus the two ends of either $L$ edge
have the same sum of $x$ values as the two ends of the other,
and likewise for $y$.

This costs at most $a$ equations. But now $x+y$ is invariant
under $f,L$ and zero at the $f$-fixed site, so $x=y$.
Their common value is fixed by $q,D_0$ and hence also by
$L=qD_0$. It too vanishes. This proves (5). In particular at
$w=0$ the second pair $F,L'$ is one alternating path, even
if there are many circuit components before first return.

## Counting the two stages

The [rotation count by defect](two-involutions-in-the-four-permutation-test.md)
gives at most $\exp(O(m))m^{O(e)}$ anonymous pairs $S_0,L$.
These determine $f$ by the square of the full cycle $fL$,
and hence $q=fS_0^{-1}$. The original $f,L$ path fixes the
names. Thus we can regard $U,F,L'$ as given.

Count triples $F,\tau,L'$ first up to arbitrary simultaneous
renaming of $U$. Use one vertex per joint orbit of $F,\tau$.
If its $t$ from (3) is at most two it has at most six sites.
All larger vertices together have at most $9(b-d_0)$ sites
since $3t\le9(t-2)$ for $t\ge3$. We may give the local
permutations on the larger vertices explicitly. This costs
$O(m)+O((b-d_0)\log(2m))$ bits including the small ones.

The involution $L'$ commutes with $\tau$ and therefore matches
its cycles. Apart from its one fixed site the matches are
between distinct cycles, since a commuting involution acts
trivially on any preserved odd cycle. The offsets on a matched
pair cost at most a choice among three. Regard the matches as
edges between the vertices just described, allowing loops.
These vertices have degrees at most $t$, so the total excess
of degrees over two, summing only positive excess, is at most
$b-d_0$. The number of connected components is at most $1+e$
by (5). Thus there are at most $1+e+(b-d_0)/2$ edges outside
a spanning forest. Give the vertices in forest traversal order,
marking the parent, child and remaining sockets among the
$\tau$ cycles. Use their local order to traverse children.
A rooted ordered forest and these markings cost linear bits.
The remaining sockets can be paired explicitly within
$O(m)+O((e+b-d_0)\log(2m))$ bits.

Finally register the anonymous $F,L'$ with the given ones by
one image per component. Propagation gives the rest. This costs
at most $m^{1+e}$ possibilities. The exceptional cycles originally
erased can be restored by choosing their $w$ sites and images
in $m^{O(w)}$ ways. Equations (3)–(5) now prove (1).

[Checks](verify_signed_mixture.py) test the first returns, local
deficits and orbit bound on signed actions, including exceptional
cycles.
