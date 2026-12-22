# Three permutations determining the conjugator in the pinned comparison

Use the [pinned construction](two-prefixes-one-cubic-pin.md).
At [half length](one-full-cycle-in-place-of-the-cubic-group-test.md)
there are at most $k^2 4^{3k}$ passing choices, **including all
noncommuting choices**. The argument also removes the order
conditions on the two permutations. The result below quantifies
the loss away from half length.

## Arbitrary orders

On $k$ sites fix the numerical full cycle $T$. Pick a permutation
$u$ with a distinguished fixed point $o$, and put $w=uT^{-1}$.
Write $|X|=k-c(X)$. For a further permutation $P$ define
$$
 \begin{aligned}
 A&=T^{-1}P,    & L&=uAu^{-1},\\
 M&=T^{-1}L,    & R&=uMu^{-1},  &B&=u^{-1}Mu .
 \end{aligned}                                                    \tag{1}
$$
Use the following tests.
* $P,R\le T$ in transposition length.
* The presentation
  $$
   \langle z_i\mid z_o=1,\quad
       z_i^{-1}z_{A i}=z_{u i}z_{M u i}^{-1}\ (i\ne o)\rangle        \tag{2}
  $$
  is trivial.

If $C_k(p,r)$ counts such choices with $|P|=p,|R|=r$, then
$$
 \sum_{p,r} C_k(p,r)\le288 k S_{12k},\qquad
 C_k(p,r)\le K^k(r-p)! .                                         \tag{3}
$$
Here $r-p$ is necessarily nonnegative and even. In particular
$r-p=O(k/\log(2k))$ gives an exponential bound.

For the first estimate take $\lambda=A,H=M,\rho=R$ in the
pinned construction, retaining the same $6k$ sites and the same
cycles on them. The first returns in its two difference tables
are now $P^{-1},T M$ and $T^{-1}R,M^{-1}$ respectively.
Indeed $T M=u A u^{-1}$ and $u M u^{-1}=R$, so the two-cycle
counts per return are unchanged in form. For the second
three-step return, start at $c_{T^{-1}u i}^{-}$ in the notation
of the construction. The steps of $E_0 D^{-1}$ go to
$a_{u^{-1}T^{-1}u i}^+$, then $b_{M u^{-1}T^{-1}u i}^-$,
then $c_{T^{-1}u M u^{-1}T^{-1}u i}^-$. Thus on the actual
$c^-$ indices the return is $T^{-1}R$. Both difference counts
are $2k+1$ by the prefixes, and the arguments for transitivity
and the pin still apply.

After the letter eliminations there, before relabelling,
the comparisons are
$$
           x_{u^{-1}j}x_j=x_{u^{-1}T M j}x_{M j}\qquad(j\ne o),
            \qquad x_o=1 .
$$
Set $j=u i$ and use $u^{-1}T M u=A$. Rearranging gives (2)
with $z_i=x_i$. Recovery still reads $u,M$ and the pin, hence
$P$ by (1). This proves the first estimate with no assumptions
on the orders of $u,w$.

## Reconstruction

The action of $\langle A,M\rangle$ must be transitive. Indeed
assign a separate free letter to each orbit, except that the orbit
of $o$ gets the identity. These values satisfy (2). The same
necessity follows using just binary rank.

The three permutations to send are $P,R,L$. The decoder computes
$A,M$ by (1). It remains to find a simultaneous conjugator
$$
                         u:(A,M)\longrightarrow(L,R).
$$
There are at most $k$ choices since one site image determines all
others. The pin costs at most another factor $k$. The first two
permutations have at most $4^{2k}$ choices. For the third we have
$$
                    L M^{-1}=T,\qquad c(L)+c(M)=k+1-(r-p).
$$
This proves the restriction on $r-p$ by the triangle inequality
and parity. At $r=p$ it gives $L\le T$, hence the explicit bound
$k^2 4^{3k}$ even after summing over all equal lengths.

In general the pair $L,M$ is transitive. The
[two-tree count](two-factorial-tails-for-the-third-permutation.md#upper-bound)
bounds its simultaneous classes by $K_0^k(r-p)!$. In that count
the two rotations are $L,M^{-1}$ and the sole return is the full
cycle $T$. Naming this cycle costs at most $k$. This gives (3).

## Two restrictions on a cubic lower bound

When $u^3=w^3=1$ we have $R=TQ$ for $Q=u^{-1}Pu$, so the
prefix on $R$ is exactly $Q\le T^{-1}$ and
$$
                         r=k-1-p .
$$
The pinned presentation is the original one under $z_i=y_{u i}$.
The estimate for the cubic count at length $p$ can be sharpened to
$$
                 K_1^k\min\{p!,\ (k-1-2p)!\}.                     \tag{4}
$$

Indeed consider the binary cycle space of the incidence graph
of the $u,w$ cycles. This graph is connected since $w^{-1}u=T$.
Its dimension is $b=k+1-c(u)-c(w)$. A flow $y$ in this space
vanishes at $o$ and satisfies
$$
               y_{u i}+y_{u^2 i}=y_i,\qquad
               y_{w j}+y_{w^2 j}=y_j
$$
over the binary field, also at fixed points. Every such $y$
constant on $P$ cycles therefore solves the abelianized equations.
Constancy imposes at most $p$ scalar conditions, so $b\le p$ at
every pass. The same two-tree count for $u,w$ with numerical
difference $T$ gives at most $k K_0^k b!$ choices. Sum over $b$
and allow the pin and the first prefix. This proves (4).

Thus any cubic sequence with unbounded normalized logarithm needs,
on some subsequence, both $b$ and $k-1-2p$ to exceed every constant
multiple of $k/\log(2k)$. The seven-site repair with $p=2$ has
$b=k-1-2p=2$, so both losses already occur together on a pass.

[Checks of the arbitrary-order lift and simultaneous recovery](verify_three_permutation_recovery.py)
