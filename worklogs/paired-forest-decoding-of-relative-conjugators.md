# Recovering relative conjugators from pairs of forest edges

Use the [two shortest products](registering-two-minimal-products-in-the-mother.md)
in the imprimitive action of $F(t,p,q)$. All permutations act on
the right. It suffices throughout to impose the binary rank test
in place of the group test. The numerical full cycle $H$ stays fixed.

**Bound.** With $t$ factors on $d$ names the count is at most
$$
               C^{td}\left\lfloor (d-1)/2\right\rfloor ! .       \tag{1}
$$
If some conjugators are given and have $v$ joint orbits, then for
fixed products the remaining count is at most
$C^{td}\lfloor(v-1)/2\rfloor!$. A sharper parameter is the maximum
number of pairs in the forest below. For two factors on the shifted
alternating path the exponent drops further from $1/2$ to $2/5$ in
units of $d\log d$.

## The ordered graph

Make one edge from black $u$ to white $u f_i$ for each $u$ and
each $1\le i\le t$. Include the identity matching in colour zero.
Use the colour order at all black vertices and its reverse at all
white vertices. The circuits between consecutive colours have
counts $c(f_{i-1}^{-1}f_i)$ including the wraparound. By the test
on the lengths their sum is $(t-1)d+2$. Thus on $2d$ vertices with
$(t+1)d$ edges we have the connected plane equality. Connectivity
follows from full binary rank. Contract the identity edges, keeping
the ordered slots on each of the $d$ remaining vertices. This
rotation is prescribed before any unknown conjugators are chosen.

Call the arrows of $f_i$ with sources in one $r_i$ cycle a bundle.
Giving the image of **one** of its sources determines the entire
bundle, by $r_i f_i=f_i p_i$. In binary notation the equations
say that $h_u+h_{u f_i}$ is constant on each bundle. Full rank
means that only the constant functions on vertices solve them.

## Decoder

Begin with a spanning forest of the given arrows, empty if none
are given. Whenever possible take **two** arrows from one unused
bundle that together extend the forest. Use that bundle just once.
Stop when this is impossible, say after $j$ pairs. Then $2j\le v-1$.

Mark the selected source cycles, two slots per cycle, and the sets
of target cycles by colour. Supply bijections of those sets and
cyclic offsets within matched cycles. This costs at most
$C^{td}j!$ choices, since the product of cycle lengths is at most
exponential and the product of the bijection factorials is at most
$j!$. We now know the forest and every selected bundle.

Contract the forest. Record all arrows internal to its components.
This costs at most $C^{td}$ choices in total. Indeed at each
contracted vertex mark the slots used by the internal arrows left
after contraction, and give a noncrossing matching of these slots
in the known rotation. The restriction of a plane rotation to
loops at one vertex is noncrossing. This recovers every bundle
having an internal arrow.

The known arrows now form a connected graph. To prove it, every
still unknown bundle consists of links between the same two
distinct contracted vertices. Otherwise two of its arrows would
have extended the forest. Any binary function constant on each
known component solves all equations. On the known bundles each
sum is zero, and on each unknown bundle all sums coincide. Full
rank proves the claim.

Finally contract any spanning tree of the known graph, using a
fixed rule. A single noncrossing matching in the resulting rotation
recovers all remaining arrows. The code does not need the order in
which the pairs were chosen. This proves the conditional assertion.
The shortest products themselves cost at most $4^{2td}$ choices
since every partial product is a noncrossing prefix of $H$. This
gives (1).

## Two independent conjugators on one shifted path

Take $d=2m+1$. Let $r,R$ be the two involutions of an alternating
path, $H=rR$. Take $p=R$ and $P=R^{-1}rR$. Allow **all**
$\pi,\sigma$ with $r\pi=\pi p,\ R\sigma=\sigma P$. Write
$a=c(\pi)-1,\ b=c(\sigma)-1$. For these parameters the count is at
most
$$
       C^d d^{\min\{a+b,\ m-a/2,\ m-b/2\}}\le C^d d^{4m/5}.       \tag{2}
$$

First $\gamma=\sigma\pi^{-1}$ has transposition length $a+b$ by
the plane equality. There are at most $2^d d^{a+b}$ permutations
of this length. This follows by insertion of names in increasing
order, recording only the nonsingleton insertions and their
predecessors. Given $\gamma$, the permutation $\pi$ takes
$(r,\gamma^{-1}R\gamma)$ by conjugation to $(p,P)$, so there are
at most $d$ choices since $(p,P)$ is transitive.

Next count possible $\pi$ with $r,R$ fixed. There are at most
$2^d d^{d-a-1}$ choices of this cycle count before imposing
$r\pi=\pi R$. Allow $r$ to vary with at most $2^d d^m$ choices
by the same estimate. Recover $R$ from this pair. A labelled
path of the required type has at most $d$ automorphisms, so each
orbit has size at least $d!/d$, and each orbit admits at most $d$
readings on the prescribed path. This bounds the possible $\pi$
by $C^d d^{m-a}$. The conditional decoder charges at most
$C^d d^{a/2}$ for $\sigma$. The same argument starts from
$\sigma$ since $(R,P)$ is also an alternating path. This proves
the minimum. If $a+b>4m/5$ then one of $a,b$ exceeds $2m/5$,
giving the final inequality.

[Checks of the equations and decoder](verify_minimal_product_registrations.py)
