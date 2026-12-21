# Arbitrary paths in the quartic hub test

This gives a sufficient family for a lower bound by the
[two hub rotations](two-hub-rotations-in-the-four-return-mother.md).
Within this family the group test below is exact. The path lengths
are unrestricted, and paths and cycles can coexist. A
[marked quartic specialization](marked-positive-quartics-in-the-four-return-mother.md)
uses isolated sites to shorten selected rows.

Compose rightmost first. Write $c$ for cycle count and $\le$ for
the prefix order in transposition length. For a full order $s$ on
$m\ge1$ sites, $w\le s$ means $c(w)+c(s^{-1}w)=m+1$, or equivalently
the cycles of $w$ follow $s$ and are noncrossing in it.

Take a subset $I$ of the sites, an injection $P$ from $I$ into
the sites and a partial injection $t$ on the sites with **range** $I$.
Write $H=P(I)$. Closing each directed path of $t$ by the missing arrow
gives a permutation $t^*$, where an isolated site becomes fixed.
Require $t^*\le s$.

Use $a_j$ at each site and $b_i$ for $i\in I$, giving $n=m+|I|$
names. Define three matchings, fixing every unmentioned name, by
$$
     p=\prod_{i\in I}(b_i\,a_i),\qquad
     q=\prod_{i\in I}(b_i\,a_{t^{-1}i}),\qquad
     G=\prod_{i\in I}(b_i\,a_{Pi}) .
$$
Take $F=G s$ with $s$ acting only on the $a$ names. Thus $F$ is full
and reads $a_j$ in $s$ order with a $b$ immediately before exactly
the $a_j$ with $j\in H$. Require one noncrossing matching
$$
                    Q=qG pG pGq\quad\text{in } F\text{ order}.    \tag{1}
$$
When the group below is trivial, the number of such simultaneous classes
for given $m,|I|$ is at most $C^n S_{24n}$ for an absolute $C$.
Neither the domains nor the ranges of the partial injections need
agree beyond what is stated.

## Verify both plane tests and the length equality

In the hub result use $\gamma=G p,\tau=q F^{-1}$.
Then $\tau\gamma=q s^{-1}p$, which by cycling has count
$c(s^{-1}p q)$. The first return of $p q$ to $a$ sites is $t^*$.
Inside a path it advances through $t$, and at the end follows $b$ sites
in reverse path order until it reaches the beginning. The cycles on
$b$ alone are exactly those on complete cycles of $t$ in reverse order.
There are $c(t^*)-m+|I|$ of these, since there are $m-|I|$ paths.
Thus, counting $s^{-1}t^*$ on the $m$ sites,
$$
           c(\tau\gamma)=c(s^{-1}t^*)+c(t^*)-m+|I|=|I|+1.
$$
Together with $c(p)=c(q)=m$ and $c(G^{-1}F)=1+|I|$ this gives
the four-factor equality $2n+2$ in cycle counts. The first plane
test holds by $F=Gs$ and $c(G)=m$. For the second,
$L=\gamma^{-1}\tau=pGq F^{-1}$, so $L^{-1}GL=FQF^{-1}$.
As $F$ is full the required plane equality is equivalent to (1).
For recovery colour the $a$ sites. From the hub data read $p,q,G$
and $s=G^{-1}F$. The $p$ pairs name the $b$ sites by $I$, and then
$G,q$ recover $P,t$ on the ordinary sites.

## Group on paths and cycles of P

Give each ordinary site j a value $d_j$. On a P cycle use one row
per site i of the cycle
$$
      d_{t^{-1}i}\,d_{P^3 i}\,d_{P^2 i}\,d_{P i}=1.              \tag{2}
$$
On a P path $i_1,\ldots,i_{k+1}$ with k arrows, including its two
ends, use the following rules.
* For $k=0$ use only $d_{i_1}=1$.
* For $k\ge1$ put $d_{i_2}=1$ and impose
  $d_{t^{-1}i_k}d_{i_{k+1}}=1$.
* For $k\ge2$ put $d_{i_1}d_{i_3}=1$. Also impose (2) at
  $i=i_1,\ldots,i_{k-2}$, an empty range at $k=2$.

In particular these rules give m rows on m variables before
eliminating any identities or inverse pairs.

To check them, use the hub variables $D=A B^{-1}$ and define
$Z_j=A_{G j} A_j^{-1}$ on all names. Put $z_i=Z_{a_{Pi}}$.
Then $Z_{b_i}=z_i^{-1}$ and all other Z equal one. The hub equations
give
$$
        D_j=Z_{pG j},\qquad B_{F j} B_j^{-1}= D_{q j}.
$$
Call $D_{a_j}$ the ordinary value $d_j$. The second of these equations
always integrates uniquely after one B pin, since $D_{q j}$
is inverse on the pairs in (1) and trivial on its fixed sites.
Indeed $Z$ has that property on $G$ and $D_{q j}=Z_{pG q j}$,
where $(pGq)^{-1}G(pGq)=Q$. Its product in
reverse F order therefore cancels. It remains exactly to require
$A_{b_i} A_{a_{Pi}}^{-1}=z_i$, or equivalently
$$
             d_{t^{-1} i}= d_{P i}^{-1} z_i^{-1} D_{b_i}.        \tag{3}
$$
Indeed $F b_i=a_{Pi}$, so $B_{a_{Pi}} B_{b_i}^{-1}=d_{t^{-1}i}$.
On a cycle $d_i=z_{P^{-2}i}$ and $D_{b_i}=z_{P i}^{-1}$, giving
(2). On a path of positive length use $z_l$ locally for $z_{i_l}$.
Here
$$
 d_{i_1}=z_1^{-1},\quad d_{i_2}=1,\quad d_{i_l}=z_{l-2}
      \ (3\le l\le k+1),\qquad
 D_{b_{i_l}}=\begin{cases}z_{l+1}^{-1}&l<k,\\ z_k&l=k.\end{cases}
$$
The last row of (3) thus gives the terminal rule. At length one
there is no other row. For $k\ge2$ the penultimate row solves
uniquely for $z_k$. This variable cancels from the last row
and is absent from all earlier rows except that penultimate one.
The preceding rows give exactly (2). Isolated sites have value one.

For the inverse, recover $z_1$ through $z_{k-1}$
from the displayed $d$ values for $k\ge2$, then take
$z_k=d_{t^{-1}i_{k-1}}^{-1}d_{i_k}^{-1}z_{k-1}^{-1}$.
For $k=1$ use $z_1=d_{i_1}^{-1}$. On a cycle use $z_i=d_{P^2 i}$.
This fixes every $Z$ and hence every $D$. Integrate $B$ with one
pin, and put $A_j=D_j B_j$. Equation (3) gives the required $Z$
at all pairs of $G$, completing the inverse.

## All paths of at most two arrows

If every P component is such a path, there are only exponentially
many inputs up to common renaming at binary full rank of the
$m$ reduced rows, a necessary condition for the group test. This applies
even if t has long cycles. The two-arrow proof needs the actual
positions of certain b names in F, which are not initially given.

Give s, t and a role colouring of the a sites indicating the
positions $A,B,C$ on two-arrow paths and $A,C$ on one-arrow
paths, and also the isolated sites. Here $A,B,C$ name the
ordinary sites in the order of the path. Give (1) in F order,
using only a placeholder before each member of H for the b
sites. This costs exponentially many choices since $t^*\le s$.
For two-arrow paths, (1) pairs the two a names at $t^{-1}A$ and
$t^{-1}B$, recovering every A to B link. In addition (1) pairs
the slots $q a_A$ and $q a_C$. For one-arrow paths (1) pairs
$q a_A$ with the a name at $t^{-1}A$. These rules follow by
conjugating by q and reading $GpGpG$ explicitly.

Index nontrivial paths by their A. Write K for the last site in I
on each such path, so K equals A on a one-arrow path and B on a
two-arrow path. Only K to C links are missing. Write $p_j$ for
the placeholder just before $a_j$ in F. The slot $q a_i$ is
$a_i$ if $t i$ is undefined, and otherwise is $p_{P t i}$.
Consequently an unknown K to C link is exactly an unknown slot
$q a_{t^{-1}K}$. The list of slots and all currently known
assignments to them are thus available without those links.

After the local identifications above there is one variable $x$ per
path, at its A and also inverted at its C for two-arrow paths.
The remaining equations at K read
$$
       d_{t^{-1}K}=x\quad\text{at two-arrow paths},\qquad
       d_{t^{-1}K}=1\quad\text{at one-arrow paths}.
$$
Make a graph with vertices these variables and a ground vertex for
1. Direct each edge from the left variable or ground to the right
variable or ground. At binary full rank the graph is a tree by its
edge count. Every two-arrow vertex has indegree one and outdegree at
most two. Each one-arrow vertex has indegree zero, hence outdegree
one since its variable occurs on the left at most once.

Delete the ground. Every component has just one ground contact.
Either it is rooted at the endpoint of an incoming ground edge and
has no one-arrow vertex, or it is rooted at a one-arrow vertex
and has one outgoing edge to ground. In the latter case distinguish
the directed path to ground. In either case the graph outside
distinguished paths is a union of trees directed toward descendants.

The following instructions require no ordering information.
1. At a two-arrow vertex whenever $q a_A$ is known and its partner
   is a known slot $q a_C$ with known C, install K to C. This
   fills the trees off all distinguished paths from leaves upwards.
   Indeed both slots are known as soon as all outgoing edges have
   their links installed, including when t is undefined.
2. At every one-arrow vertex (1) gives $q a_A$ directly using
   $t^{-1}A$. Given any slot $q a_i$ itself, its location supplies
   $P t i$ when $t i$ exists. Thus the first edge of each
   distinguished path now has its link installed.
3. At a two-arrow vertex whose K to C link has been installed,
   a known one of $q a_A,q a_C$ supplies the other using (1).
   This propagates along each distinguished path, since only
   the slot belonging to the next edge can still be missing.

Iterate the instructions in any order to exhaustion. Each deduction
uses actual known positions and is valid regardless of order.
The tree argument shows that an unfinished instance would admit
one of the deductions. This proves the count.

[First returns, nonabelian row substitutions, rank and short-path decoding](verify_partial_quartic.py)
