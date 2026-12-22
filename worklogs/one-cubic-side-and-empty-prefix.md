# A tree of plane pairs when one cube and the first prefix are trivial

Use the [arbitrary-order comparison](the-three-permutations-determining-the-cubic-conjugator.md)
on $k$ names. Thus $T=w^{-1}u$ is the numerical full cycle, and
$uo=o$. Assume
$$
                   P=1,\qquad w^3=1,\qquad R=w^2u^{-2}\le T.     \tag{1}
$$
The order of $u$ is unrestricted. As in the
[common cube calculation](counting-the-common-cycles-and-paths-of-two-cubes.md),
the binary test requires the only solution of
$$
    y_o=0,\qquad y_{u i}+y_{u^2 i}=y_{w i}+y_{w^2 i}\quad (i\ne o)
                                                                    \tag{2}
$$
to be zero. In particular any group pass satisfies this condition.

**The number of choices passing (1) and (2) is at most $C^k$.**
This applies when the other prefix $R$ has arbitrary length.
The decomposition uses the orbits of $\langle u^2,w\rangle$.

## Forcing all equalities

Let $e$ count the even cycles of $u$, let $t$ count its cycles
of length divisible by three, and put $a=c(u)$. A cycle may
contribute to both $e$ and $t$. Write $h$ for the number of
orbits of $\langle u^2,w\rangle$. Each even cycle of $u$ splits
into two cycles of $u^2$. Join the two containing orbits by an
edge for each such split, allowing loops. This graph is connected
since the additional identifications give the orbits of
$\langle u,w\rangle$, containing $T$. Hence
$$
                               h\le e+1.                           \tag{3}
$$

We have $R=w^{-1}u^{-2}$ and $T^{-1}R=u^{-3}$, so (1) gives
$$
             c(u^2 w)=c(R)=k+1-a-2t,\qquad c(u^2)=a+e .
$$
Apply the permutation Euler inequality to $u^2,w^{-1}$ on
each of their $h$ common orbits and sum. The result is
$$
                        c(w)+e-2t+1\le2h.                         \tag{4}
$$

Over the binary field consider the vectors for which
$$
                     y_i+y_{u i}+y_{u^2 i}=0
                         \qquad\text{at every site}.
$$
They have dimension $2t$. Indeed they are invariant under $u^3$
and give the repeating pattern $r,s,r+s$ on each cycle of
length divisible by three. All other cycles have zero entries.
In particular the pin already vanishes. On **each** cycle of
$u^2$ the sum is zero, since stepping by two also traverses all
three residues equally often on its supported cycles.

Requiring zero sum on each $w$ cycle makes every such vector
satisfy (2), including when $w$ has fixed points. Among these
$c(w)$ equations the total on each of the $h$ orbits already
vanishes by the $u^2$ sums. These $h$ dependencies have disjoint
nonempty supports. Hence (2) forces
$$
                              2t\le c(w)-h.                       \tag{5}
$$
Substitution into (4) gives $h\ge e+1$. Thus (3)–(5) are all
equalities. Each orbit of $u^2,w^{-1}$ is connected plane and
the orbit graph is a tree. In particular the two halves of
each even cycle lie in different orbits.

## Counting and recovering the roots

Record this tree rooted at any orbit. At each node record its
connected plane pair $u^2,w^{-1}$ up to simultaneous naming,
with a root site. This has at most exponential cost in the size
of the orbit by the
[plane case of the two-tree recording](two-factorial-tails-for-the-third-permutation.md#upper-bound).
Mark the $u^2$ cycles used for the parent and for the children,
leaving the others unmarked. There is one marked cycle at each
end of each tree edge and no cycle can be used twice. Use a
fixed traversal of each rooted pair to order its child marks.
Now the rooted ordered tree and this ordered record specify the
matching of the split cycles without a further bijection. The
tree, size composition, marks and rooted pairs together cost
only $O(k)$ bits.

On an unmarked cycle $u$ is the unique square root within that
cycle, since it has odd length and the root commutes with its
square. On a matched pair of cycles of length $l$ an image of
one chosen site on the first cycle in the second determines
$u$ on both by commutation and the square equation. There are
$l$ choices, whose product is at most $2^k$. This recovers
$u,w$ up to simultaneous naming. Naming their full cycle
$w^{-1}u$ and specifying the pin cost at most $k^2$ choices,
which proves the estimate.

## A quantitative version with arbitrary orders

Now allow arbitrary $u,w$ and $P,R\le T$ in the same comparison,
where $R=w^2Pu^{-2}$ and $uo=o$. Put $Q=T^{-1}R$, $p=|P|$,
$q=|Q|$ in transposition length, and $s_u=|u^3|,s_w=|w^3|$.
Use the original binary equations with $w P i,w^2 P i$ on
the right of (2). Define
$$
 2g=k+2h-c(u^2)-c(w)-c(u^2w),\qquad
                       b=e+1-h.
$$
The losses in the preceding argument are bounded by
$$
    2g+b\ \le\ s_u+s_w+1-c(u^2w)+\min(p,q)
              \ \le\ 3\min(p,q)+2s_w.                                 \tag{6}
$$
The same estimates hold with $u,w$ exchanged, using the orbit
graph of $w^2,u$ for the new left side.

Indeed write $K_v$ for the binary kernel of the three-term sum
at $v$. By the repeating-pattern description it has dimension twice the
number of $v$ cycles of length divisible by three. Each vector in
it sums to zero on every $v^2$ cycle. In particular $K_u,K_w$ both lie in the
subspace of dimension $k-h$ given by zero total on each orbit
of $u^2,w$. Their intersection, restricted by $y_i=y_{P i}$,
satisfies the binary equations, and the pin vanishes on $K_u$.
The restriction has rank at most $\min(p,q)$ on this intersection.
For the bound by $q$ use $w^3 P=u Q u^2$ and invariance under
both cubes. It follows that
$$
        (c(u^3)-c(u))+(c(w^3)-c(w))
                         \le k-h+\min(p,q).
$$
Substituting into
$2g+b=k+h+1-c(u)-c(w)-c(u^2w)$ gives the first inequality
of (6). For the second, $R$ is within distance $p+s_w$
of $w^{-1}u^{-2}$, so $c(u^2w)\ge q+1-p-s_w$ since
$c(R)=q+1$. Also $|Q|=|u^{-1}w^3Pu^{-2}|\ge s_u-s_w-p$.
Together these bound the middle expression by $2s_w+2p+\min(p,q)$.
For the version with $p,q$ interchanged take
$$
 u'=u^{-1},\qquad w'=w^{-1},\qquad T'=w u^{-1},\qquad
 P'=uQ u^{-1}.
$$
Then $R'=(w')^2 P'(u')^{-2}=w P u^{-1}$ and
$(T')^{-1}R'=u P u^{-1}$. These are prefixes in the required
orders since $T'=uT^{-1}u^{-1}=wT^{-1}w^{-1}$. This interchanges
$p,q$ while keeping $s_u,s_w$ and $c(u^2w)$ fixed. Hence (6)
follows. The same two distance comparisons
follow for the exchanged pair using $T^{-1},P^{-1},R^{-1}$
in place of $T,P,R$ and noting that the new $Q$ has length $q$.
The intersection argument still uses the given pin at $o$.

For fixed values of the parameters this yields a count at most
$$
                    C_1^k\big(3\min(p,q)+2\min(s_u,s_w)\big)!.
$$
In the tree description allow an orbit of genus $g_i$ to cost a
factor $(2g_i)!$ by the same two-tree estimate. Also mark the
two ends of each edge outside a spanning tree of the orbit
graph, recording an orientation by the two marks. The bijection
of these $b$ pairs of marks costs $b!$. Square-root offsets
are counted exactly as before, including on loop edges. The
product of all the factorials is at most $(2g+b)!$. Naming the
full cycle, the pin and the prefix $P$ costs at most $k^2 4^k$,
and $R$ is forced. Thus one small prefix and one small cube,
with $\min(p,q)+\min(s_u,s_w)=O(k/\log(2k))$, already give an
exponential bound.

[Checks of the forced plane orbits, square roots and quantitative
loss](verify_one_cubic_side_and_empty_prefix.py) include 2,313
pinned binary passes in the exact case through ten sites and
1,640 evaluations of (6) through five sites.
