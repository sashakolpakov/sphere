# Positive products along a sequence of permutations

This lower-bound test for the flag mother $\Gamma=A_4*_{C_3}S_3$
has one relation per site. Products of permutations act rightmost first.
Write $|P|=n-c(P)$ for transposition length on $n$ sites, and fix a
full cycle $g$, a site $0$ and $k\ge 2$.

Take any sequence of permutations $P_0,\ldots,P_{k-1}$ with
$$
 \rho_0=1,\quad \rho_{i+1}=P_i\rho_i,\quad
 \rho_k=g,\quad P_0(0)=0 .
$$
Set $P_k=g P_0$ and impose **one length equality**
$$
                \sum_{i=0}^{k-1}|P_{i+1}P_i^{-1}|=n-1.          \tag{1}
$$
The other requirement is that this positive presentation be trivial,
with products read from left to right in increasing $i$,
$$
 \left\langle z_j \ \middle|\ z_0=1,\quad
              \prod_{i=0}^{k-1}z_{\rho_i j}=1\quad(j\ne0)
                                                       \right\rangle .
                                                                    \tag{2}
$$
If $H_{n,k}$ counts such sequences **in the given names** and
$q=kn+1$, then
$$
                     H_{n,k}\le 192(4q)^4 S_{16q}.             \tag{3}
$$
A single extra site effects the replacement of the product starting
at $0$ by the pin. Keeping all products without that replacement would
always give a quotient of order $k$.

## Proof

Use the [two matching criterion](two-matchings-with-one-conjugator-and-a-positive-cycle-test.md).
Start with $n$ lists of $k$ slots, one list per site, numbered $1$
through $k$. Let $T$ concatenate these lists in $g^{-1}$ order,
and let $\sigma$ rotate each list in its own order. Write $e_j$
for the last slot of list $j$. Define
$$
 A e_j=(1,P_0 j),\qquad A(i,j)=(i+1,P_i j)\quad(1\le i<k).
$$
The first return on last slots is $g$, so $A$ is full. The first
$k$ visited list indices starting at $e_j$ are exactly $\rho_i j$
for $0\le i<k$.

Write $U=A\sigma A^{-1}$ and $D_i=P_{i+1}P_i^{-1}$.
The $U$ cycles are the lists of $A$ images starting with the
image of $e_j$. From slot number $i+1$ to $i+2$ the index changes
by $D_i$ for $0\le i<k-1$. Thus $U^{-1}T$ preserves each slot
number, acting by $D_i^{-1}$ there and by $P_{k-1}P_0^{-1}g^{-1}
=D_{k-1}^{-1}$ on the last slots. Consequently (1) gives
$$
        c(U^{-1}T)=kn-n+1,\qquad c(U)=n,
$$
exactly $U\le T$ in transposition length. Also $\sigma\le T$.

Now insert a new singleton $s$ of $\sigma$ immediately before slot
$(1,0)$ in $T$, and insert it after $e_0$ in $A$. The successor
of $e_0$ used to be $(1,0)$. Thus the new conjugate $U$ replaces
$(1,0)$ by $s$ in its former cycle and fixes $(1,0)$. Its prefix
property is unchanged since this is just a renaming followed by
inserting a fixed point into the full order. The enlarged $\sigma$
still has consecutive blocks.

On the last slots, now including $s$, first return of $A$ inserts
$s$ after $e_0$ in $g$. This is exactly the inverse order of the
last slots in $T$. Thus with $\tau=\sigma^{-1}T$ all first returns
of $\tau A$ on these slots are fixed. Each cycle of $\tau A$
reads one path from a last slot up to but excluding the next one in
$A$. In particular $c(\tau A)=n+1$ and $c(A)=1$, giving the required
cycle equality, with both connectivity conditions immediate from
fullness of $A$.

The product on $A$ is redundant since it concatenates the products
on the paths. The path from $e_0$ now has the sole letter $z_0$.
The path from $s$ has its new letter followed by the remainder of
the old product from $e_0$. Eliminate this letter using that path.
All other products are unchanged, giving precisely (2). The sequence
is recovered from $A$ on removing $s$, proving (3).

## Just one permutation

Set $P_1=\cdots=P_{k-1}=P$. The whole input is then specified by
$P$, with
$$
 \pi=P_0=P^{1-k}g,\qquad U_0=P\pi^{-1}=P g^{-1}P^{k-1}.
$$
One needs $\pi(0)=0$, $U_0\le g$ and the relations
$$
          z_0=1,\qquad
          z_j z_{\pi j} z_{P\pi j}\cdots z_{P^{k-2}\pi j}=1
                      \quad(j\ne0).                            \tag{4}
$$
The length test is just the prefix test since only the first and
last transitions in (1) contribute. In particular if $P^{k-2}=1$
and $\pi$ is an involution then $U_0=g$. In this range the map
$\pi$ pairs up the slots of the $P$ cycles and $P\pi=g$ is full.

## Two rank bounds for the one-permutation case

Put $d=k-2$, $V=P^d\pi^2$ and
$$
    2h=n+2-c(P)-c(\pi)-c(U_0).
$$
The pair $P,\pi$ is transitive since $P^{k-1}\pi=g$. Thus
$h\ge0$ by the cycle inequality. Let $J=P^d$, let $o$ count the joint
orbits of $J,\pi^2$ and let $l$ count the odd cycles of $\pi$.
The incidence graph of $J$ cycles and $\pi^2$ cycles has cycle
rank $\beta=n-c(J)-c(\pi^2)+o$. At a pass,
$$
 \begin{aligned}
         2h+l-2 &\le c(V)-o\le\beta\le\min(|P^d|,|\pi^2|),\\
         2h &\le n-2c(\pi)+2.                                 \tag{5}
 \end{aligned}
$$
These use only binary rank. In particular for any $b\ge0$ the
number in (4) with $\beta\le b$ is at most
$\exp(O(n))n^{O(b)}$, with absolute constants.

Since $U_0^{-1}g=\pi P^d\pi$ is conjugate to $V$, the prefix
condition gives
$$
           2h=1+c(V)-c(P)-c(\pi).
$$
Take a binary label constant on the joint orbits of $J,\pi$ and
zero at $0$. The first two entries of each long row in (4) cancel.
The next $d$ entries sum to a constant per $P$ cycle since shifting
the window by one replaces a label by its equal under $P^d$.
There are at most $c(P)$ resulting constraints. Thus the number of
joint orbits of $J,\pi$ is at most $c(P)+1$. Replacing $\pi$ by
$\pi^2$ can increase this by at most $c(\pi)-l$, one for each even
cycle. This gives the first inequality of (5). The cycle
inequality on each orbit of $J,\pi^2$ gives $c(V)-o\le\beta$,
and both cycle counts in $\beta$ are at least $o$.

For the second bound take an arbitrary binary function $f$
constant on $V$ cycles. Define
$$
 z_i=f(P^{-1}i)-f(i),\qquad v_i=f(P^{-1}i)-f(\pi^{-1}i).
$$
The complete additive row starting at $i$ telescopes to
$$
 \begin{aligned}
 z_i+\sum_{\ell=0}^{d} z_{P^\ell\pi i}
    &= f(P^{-1}i)-f(i)+f(P^{-1}\pi i)-f(P^d\pi i)\\
    &=v_i+v_{\pi i}.
 \end{aligned}
$$
The last identity holds since $V\pi^{-1}i=P^d\pi i$.
Requiring $v$ constant on $\pi$ cycles costs at most $n-c(\pi)$
dimensions. Requiring $z_0=0$ costs at most one more. At a pass
all such $f$ give $z=0$, hence are $P$-constant. It follows that
$c(V)-n+c(\pi)-1\le c(P)$, proving the second bound.

For the count use the [rotation pair bound](two-involutions-in-the-four-permutation-test.md#two-counts-for-the-unrestricted-number-of-cycles)
at deficit $2h$. It uses only transitivity and the cycle count of
the pair, giving $\exp(O(n))n^{O(h)}$ simultaneous classes.
Since the pair recovers the prescribed full $g$, naming a class
costs at most $n$ choices.

[Checks](verify_positive_sequence.py) exercise the general and
single-permutation versions, including the word order at the new
singleton and the two character bounds.
