# A conjugator between two factors of the station cycle

Use the [two positive lists in the free mother](two-positive-cycle-lists-on-one-conjugator-in-the-mother.md)
with first returns $p,q,K,pq^{-1},q^{-1}K,pq^{-1}Kp^{-1}K^{-1}$.
We can retain an arbitrary permutation and vary how many of its
letters survive a first elimination.

## Test on a centralizer coset

Let $S$ be the successor on $m$ stations and $|a|=m-c(a)$. Choose
a shortest factorization
$$
       S=\ell\theta\rho\gamma^{-1},\qquad
       |\ell|+|\theta|+|\rho|+|\gamma|=m-1,                       \tag{1}
$$
requiring $\rho,\gamma$ to have the same cycle type. Use rightmost
permutations first. Choose
$$
                 g\rho g^{-1}=\gamma,\qquad
                 k=g^{-1}\theta^{-1}\rho^{-1}.                   \tag{2}
$$
At station $j$ choose lists $X_j,Y_j$ of lengths $x_j,y_j\ge0$.
An $X_j$ position makes a request at station $k j$ and a $Y_j$
position at $g j$. Read the following four lists per station in
$S$ order, with the requests in reverse source order within each list.
$$
             X_j,\quad Y_j,\quad
             \overline{X_{k^{-1}j}},\quad \overline{Y_{g^{-1}j}} . \tag{3}
$$
Take any noncrossing perfect matching in this order of ordinary
positions to requests, allowing either type. Write $L(t)$ for the
ordinary position matched to the request made by $t$.

Use just **one letter per cycle of $\rho$**, so $u_i=u_{\rho i}$.
Assign the weights
$$
           X_j:u_{k j}^{-1},\qquad Y_j:u_j .                      \tag{4}
$$
Impose the cyclic products of weights in forward $L$ order. A pass
means this presentation gives the trivial group. At fixed
$n=6m+\sum_j(x_j+y_j)$, the number of passing inputs, including all
the data above, is at most
$$
                       8^n\cdot1152 n S_{48n}.                   \tag{5}
$$

For fixed factors and lengths the palette $8^n$ can be dropped.
Before the word test there are exactly $\prod_d d^{m_d}m_d!$
choices of $g$ if $m_d$ is the multiplicity of length $d$.
Every such choice admits at least one matching, by successively
removing adjacent unlike kinds (ordinary and request).

* Taking $\rho=\gamma=1$ leaves $m!$ choices, including when
  $\theta=1$ and $k=g^{-1}$.
* At the other extreme take $m=2a+1$, $\ell=\theta=1$.
  Let $\rho,\gamma$ be the odd and even edge matchings of a
  path of length $2a$. The product is full since each edge joins
  distinct components. Relabel once in its order. There are
  $2^a a!$ choices and just $a+1$ letters.
* More generally when $\ell=\theta=1$, the cycles of $\rho$ and
  $\gamma$ are the two shores of a tree with one edge per station,
  because their joint action is transitive and their cycle counts
  sum to $m+1$. The conjugator matches the two shores preserving
  degree, with a phase per matched pair. The number of letters is
  the least possible in (1), since $2|\rho|\le m-1$.

## The action

At each station let the long cycle $H$ of the two-list calculation
read the following names, suppressing the station subscript
$$
          X_j,\ C_3,\ B_2,\ Y_j,\ B_3,\ C_1,\ B_1,\ C_2 .         \tag{6}
$$
Use three consecutive cycles of $p$ per station,
$$
            (X_j,C_3),\quad(B_2,Y_j,B_3,C_1),\quad(B_1,C_2).
$$
Thus $p$ is a prefix of $H$ and $q=H^{-1}p$ fixes all names except
the $C$'s, which it rotates backwards in (6). Set $h=\rho g^{-1}$.
Use the following moves of $K$, where an entry $B_1,g$ means
move to $B_1$ at station $g j$.

| Start | $C_1$ | $B_2$ | $B_3$ | $C_2$ | $B_1$ | $C_3$ | Ordinary |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Target | $B_1,g$ | $C_2,g$ | $C_1,g$ | $B_2,h$ | $C_3,h$ | $B_3,k$ | $L$ |

This is a permutation. Without the ordinary positions the
$r=KpK^{-1}$ cycles at each station are
$$
             (C_3,B_2),\quad(B_3),\quad(C_1,B_1,C_2).
$$
Insert the images of $X_{k^{-1}j}$ in increasing source order just
before $B_3$, and those of $Y_{g^{-1}j}$ just before $C_1$.
These are the actual conjugated cycles, by applying $K$ to each
displayed $p$ cycle.

To see that $r$ is a prefix of $H$, insert both request lists
just before the respective consecutive groups of active names in
(6). After erasing the active names this is exactly (3). Group
each request list into one point. Its partners occur in reverse
request order when read starting at that point, and the partner
sets with their points are noncrossing, by the matching. Replacing
each point by the corresponding consecutive active group gives
exactly the stated forward cycles. Empty lists leave their active
groups untouched.

## The centre equations

The returns for $K$ and $q^{-1}K$ on the active names alternate
between $C$ and $B$. Their first returns to the $C$ names are
$D$ and $q^{-1}D$, respectively, where $\eta=gk$ and
$$
 C_{1,j}\mapsto C_{3,\rho j},\qquad
 C_{2,j}\mapsto C_{2,\gamma j},\qquad
 C_{3,j}\mapsto C_{1,\eta j}
$$
give $D$. Here $hg=\rho$ and $gh=\gamma$.
On these $3m$ names
$$
 \begin{aligned}
 c(D)&=c(\gamma)+c(\eta\rho)=c(\gamma)+c(\theta),\\
 c(q^{-1}D)&=c(\rho)+c(S\gamma\eta)=c(\rho)+c(\ell).
 \end{aligned}
$$
Indeed $q^{-1}D$ preserves the first type and alternates the
other two. Their return on type 3 is $S\gamma\eta$. Since $q$
is full on the centres, the cycle incidence graph of these
returns is connected. By (1) it has $3m+1$ vertices and $3m$
edges. Conversely if $g,h,k$ are arbitrary in the same table,
a pass forces (1) with $\rho=hg$, $\gamma=gh$,
$\theta=(gk\rho)^{-1}$ and $\ell=S\gamma gk$. Apply the plane
equality for $K,q$ in the two-list calculation on the active
orbit, with $6m$ names and $c(q)=3m+1$.

Give the $p$ cycle ending in $C_{t,j}$ the letter $v_{t,j}$.
Grouping successive pairs of letters from each $C$ gives, on
both lists, the words on the centre letters
$$
 z_{1,j}=v_{1,j}v_{2,g j},\qquad
 z_{2,j}=v_{2,j}v_{1,h j},\qquad
 z_{3,j}=v_{3,j}v_{1,k j}.
$$
Leaf elimination in the incidence tree gives exactly $z=1$.
Substitution of the second into the first gives
$v_{1,j}=v_{1,hg j}$. Thus $u_j=v_{1,j}$ is constant on $\rho$
cycles and these are the only identifications. The remaining
$K,q^{-1}K$ cycles agree and their common list is $L$ with (4).

Finally mark the eight types in (6). Each station ends with
$C_2$. The $K$ table recovers $g,h,k,L$, hence all the factors
and request pairs. The two-list count proves (5).

[Checks of the four factors, cycle counts and elimination](verify_station_conjugator.py)
