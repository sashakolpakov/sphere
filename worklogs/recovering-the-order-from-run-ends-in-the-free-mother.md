# One unknown cycle and a tree of orbits in the free mother

Use the [permutation version](forests-of-intervals-in-the-monotone-matching-mother.md)
of the monotone test for the free mother on $t,p,q'$ with first
returns of $t,p,q',pt,q't,q'p^{-1}$. Write $P$ for the full
order on $m$ sites and $R$ for the arbitrary permutation of the
sites. Composition is rightmost first. For monotone lifts $s_i$
of degree one with $s_i\le i$, the group is
$$
       Q_i y_i=Q_{Ri},\qquad Q_i=y_{s_i}\cdots y_{i-1}.             \tag{1}
$$
The cycle test uses the **inverse** marker permutation $B$. In
each $P R^{-1}$ cycle, replace each gap by the sites starting
there, in **increasing** lifted order. All cycles must be used,
$\langle B,R\rangle$ must be transitive and
$$
                   c(R)+c(B)+c(R^{-1}B)=m+2.                      \tag{2}
$$

## Fixing the two permutations

On an abstract named set fix $B,R$ as above and two nonempty
subsets $S,T$ of equal size $b$. The intended meanings are the
last site of each constant-start run and the set of start gaps,
respectively. Gaps are named by their following sites. When just
one start occurs modulo $m$ there is still one jump of size $m$.

Use $\downarrow$ for first return to a subset. Extend subset
permutations by the identity when acting on the whole set.
Each $B$ cycle must meet $S$, since $B i=P i$ away from $S$
and $P$ is full. Put
$$
        B_0=B\downarrow S,\qquad E=B B_0^{-1}.
$$
The cycles of $E$ are the ordered runs $I_j=(E j,E^2j,\ldots,j)$
for $j\in S$, ending at $j$. This follows by cutting $B$ after
every member of $S$. The unknown order is exactly
$$
                          P=E F,                                  \tag{3}
$$
where $F=P\downarrow S$ is a single cycle on $S$.

Choose one cyclic order preserving bijection
$\chi:(S,F)\to(T,P\downarrow T)$, sending each run end to
the shared start gap of its run. There are $b$ choices for given
$F$. Such a map lifts uniquely up to a common multiple of $m$
by using increasing consecutive lifts of $T$ along the runs.
For fixed $d=\min(i-s_i)\ge0$ keep the lift with that minimum
if one exists. The entire marker test left to impose is
$$
       (P R^{-1})\downarrow T=\chi B_0\chi^{-1},
         \qquad \text{every }P R^{-1}\text{ cycle meets }T.         \tag{4}
$$
Indeed the left side lists runs by their start gaps. Expanding
them in their internal orders restores $B$.

## Group on the run ends

Cut the arrows from $R S$ in $E R^{-1}$. This leaves paths from
$E i$ to $R\delta i$, where
$$
                      \delta=(R^{-1} E)\downarrow S.
$$
A path can be a singleton. Write $L(x)=j$ on the path ending
at $R j$. Give every remaining closed cycle its own new label
and use this for $L$ there. Write $a(x)$ for the end of the
run containing $x$. Then (1) is isomorphic to the group on one
letter $u$ per path or closed cycle with just the $b$ equations
$$
       u_{L(\chi j)}
         =\prod_{\ell\in S\cap[s_j,j)}^{\longrightarrow}
                  u_\ell u_{\delta F\ell}^{-1}
                      \qquad(j\in S).                             \tag{5}
$$
Use the lifted order, counting all turns with multiplicities.

To see this, adjoin $Q_i$ and eliminate $y_i=Q_i^{-1}Q_{Ri}$.
The definitions of $Q$ give $Q_{P i}=Q_{R i}$ for $i\notin S$
because starts agree there. Thus $Q_x=u_{L(x)}$. In a product
from $s_j$ to $j$ the initial factor is $Q_{\chi j}^{-1}$ and
the terminal factor is $Q_j$. Each intervening junction contributes
$Q_{R\ell}Q_{P\ell}^{-1}$, equal to one except at run ends,
where it is $u_\ell u_{\delta F\ell}^{-1}$. This gives (5)
even for an empty interval. The omitted definitions follow by
going backwards within each run using $Q_{P i}=Q_{R i}$.
All eliminations are reversible.

A closed cycle would give more generators than relators. Hence
triviality forces every $R^{-1} E$ cycle to meet $S$. From now on
assume this condition. In $P R^{-1}$ the path ending at $R j$
continues along the path starting at $E F j$. Its next end is
$R\delta F j$. In particular
$$
                  c(\delta F)=c(B_0)
$$
under (4). The $L(\chi j)$ for a $B_0$ cycle belong to the
corresponding $\delta F$ cycle, even when several are equal.

## A tree and a quotient before solving for the order

Take the $r$ orbits of $\langle R,E\rangle$ on all sites and
the $t$ orbits of $\langle\delta,B_0\rangle$ on $S$ as two
vertex sets. Each cycle of $\delta$ lies in one orbit of each
kind. **The incidence graph with one edge per such cycle is
a tree.**

Indeed $\langle R,E,B_0\rangle$ is transitive and every
$\langle R,E\rangle$ orbit meets $S$. Hence the graph is
connected. Write $w=c(\delta)$ on $S$. The permutation cycle
inequality in each orbit gives
$$
     c(R)+b+w\le m+2r,\qquad
     w+c(B_0)+c(\delta B_0)\le b+2t .
$$
Here $c(R^{-1}E)=w$, $c(R^{-1}B)=c(\delta B_0)$ by first
return and $c(B)=c(B_0)$. Adding and using (2) gives
$w\le r+t-1$. Thus equality holds throughout.

There is a further test on the marked gaps. **In each
$\langle R,E\rangle$ orbit join the incident $\delta$ cycles
containing $a(x)$ and $L(x)$ for each $x\in T$ in that orbit.
These links must connect all its incident cycles.** This test
does not even need $F$ or $\chi$.

In fact give the letters $c_j$ constant values around $\delta$
cycles, and $v_j$ constant values around $B_0$ cycles. Use the
relations
$$
             c_{L(\chi j)} v_j=c_{a(\chi j)} c_j^{-1}.              \tag{6}
$$
Fix one $c$ to one. This group is a quotient of (5). To verify,
write $v'_i$ for the value $v$ transported to the corresponding
$\delta F$ cycle by (4). Put $u_i=c_i v'_i$. Each factor on the
right of (5) becomes $c_\ell c_{F\ell}^{-1}$, giving (6) by
telescoping. The factors recover all $c$ by following the full
$F$ from the pinned one, and then all $v$.

Now identify $c$ within each $\langle\delta,B_0\rangle$ orbit
and take $v_j=c_j^{-1}$. Only the identifications
$c_{L(x)}=c_{a(x)}$ remain. If the marked links fail to connect
the incident edges at one vertex of the first kind, deleting
that vertex in the tree separates their branches. No link at
another vertex can join those branches. The resulting quotient
is free of positive rank. This proves the test, also under the
weaker hypothesis of zero rational abelianization.

## What the reduction counts

Let $D(m,d)$ be the numbered count in the permutation test.
Let $J(m,d)$ be the maximum over fixed $B,R,S,T$ and fixed
choice of the image of one specified end under $\chi$ of the
number of full cycles $F$ passing (3) through (5) with the
given minimum. The image fixes the cyclic bijection once $F$
is specified. Then for an absolute $C$
$$
              J(m,d)/m\le D(m,d)\le C^m J(m,d).                   \tag{7}
$$
For the left inequality number by $P$ from any origin. Inputs
that coincide differ by an automorphism of $B,R$, determined by
one image by transitivity. For the right inequality (2) is
a connected plane rotation pair, so it has at most exponentially
many simultaneous conjugacy classes by the
[rooted rotation count](pinned-twisted-squares-with-equal-coefficients.md#counting-rooted-registrations).
The two subsets have at most $4^m$ choices. The specified image
and numbering origin cost at most $m^2$.

Thus unbounded $\log J(m,d)/(m+d)$ suffices for the lower
bound in the free mother. Conversely it is necessary even with
$d=1$, by the reverse inequality of the permutation test.
In particular, allowing more orbits of the two fixed permutations
separately does not introduce another factorial parameter.

[Checks of the path equations, the tree and the marked links](verify_order_on_run_ends.py)
