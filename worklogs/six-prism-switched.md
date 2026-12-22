# Switched returns in the six-level permutation list

Use the [six-level list](six-prism-q.md) without splitting. Recall that
$s$ swaps $P_i,R_i$ and $r$ swaps $P_i,R_{f i}$ for $1\le i\le t$.
Both fix $P_0$. Also $m=qs$, $d=sr$, with $q=(P_0\,\cdots\,P_t)$.
Write $\tau=(1\,\cdots\,t)$. Products act rightmost first.

## Three lists of extra words

Choose a permutation $\pi\le m$ fixing $P_0$, where $\le$ is the prefix
order for transposition length. For $i=0,2,4$ set $l_i$ to
$1,m^{-1},d$ respectively. For every forward cycle of $\pi l_i$
append one word of the letters $b_{i,X_j}$ in that order. Insert
the new occurrence of each such letter in the gap between slots
2 and 0, immediately after slot 2 in the forward letter rotation.

Let $L_j$ be the $ab$ component at $X_j$, $K_j$ the $bc$ component
at that name. The new turn following $b_{i,X_j}$ goes from
$K_{l_i j}$ to $L_{\pi l_i j}$. For each $k$ there are three
such edges from $K_k$ to $L_{\pi k}$. All three use the
even parity face at either end. To check their cyclic orders
follow the rotations on the old components. On the $ab$ side
an even $a_i$ exits slot 0 after entering slot 2. Its next
$b_i$ exits slot 2 after entering slot 0 by the inverse target
rotation, reaching $a_{i-2}$. Thus $b$ levels around this face
read $0,4,2$. On the $bc$ side the even $b_i$ exits slot 0 and
$c_i$ exits slot 2, reaching $b_{i+2}$. Here the $b$ levels
read $0,2,4$. The copies are on the same $K_k$ since the prefix
around all levels is the identity. The two orders are opposite.
Thus one bridge and two parallel edges join each pair with no
loss of plane equality. To finish, join all components by singleton
rows on letters of a spanning tree of the component graph after
these mergers, using the original positive presentation to choose
the letters. These final bridges only choose coordinates on the
then remaining components.

Here is the exact test before the final bridges. On the $2t$ sites
other than $P_0$ use group letters $x_j$ with
$$
 x_{rj}=x_j^{-1},\qquad
 \prod_{j\in I}x_j=1\quad (I\text{ a cycle of }d\text{ or }\pi d).
                                                               \tag{1}
$$
The group condition is that all these letters are trivial.

Indeed, before adding words, put independent old vertex coordinates
on the normalized six-level table. For the first two lists the words
are cyclic products of
$z_j=g_{K_j}g_{L_{\pi j}}^{-1}$ along cycles of $\pi$ and
$m^{-1}\pi$. This follows by recording the turns instead of the
letters, so that the indices of $z$ use $l_i\pi$ in place of
$\pi l_i$. These two permutations generate transitively, and their
cycle counts sum to $2t+2$ by the prefix assumption. Thus their
incidence graph with one edge per name is a tree. Its leaf
equations force every $z_j$ to be one.

The remaining words are the products of the bare values
$x_j=U_j^{-1}U_{d j}$ of $b_{4,X_j}$ over cycles of $\pi d$.
Here $x_{P_0}=1$ and
$$
           x_{P_i}=u_i u_{f i}^{-1},\qquad
           x_{R_{f i}}=u_{f i}u_i^{-1}.
$$
Conversely the $d$ words on the $P$ bank in (1) allow exactly
this parametrization by integrating around $f$ cycles and fixing
one $u_i$ per cycle. The $R$ words follow by inversion. This gives
(1) for arbitrary groups. If all $x$ are one there remains just
the freedom of one coordinate per merged component. A nonconstant
solution can likewise be put into the spanning-tree normalization
without making every original letter one.

The number of added sites is linear in $t$. A bounded mark per site
recovers the old list and hence $f$, as in the six-level construction.

## Two forced plane pairs

Pass to the $2t$ sites in (1) and restrict $\pi$ to these. Put
$W=\pi s$, $Q=Wr=\pi d$. The pair $s,W$ is plane on every
joint component in the product convention. Indeed $s$ and $\pi$
are both prefixes of the full cycle
$(P_1\,R_1\,\cdots\,P_t\,R_t)$. Their cycle diagrams may be
drawn on opposite sides with opposite rotations, giving plane
equality for $s,\pi^{-1}$, equivalently for $s,W$ since
$sW$ is conjugate to $\pi$ and $s$ is an involution.

For a pass even over the binary field, $r$ preserves the
components of $s,W$. Indeed take $x_j=h_j-h_{rj}$ for $h$
constant on these components. Both lists telescope and hence
$x=0$. Work on one component with $2k$ sites, so
$$
                        c(W)+c(\pi)=k+2.
$$
On this component $r,s$ are perfect matchings. Write
$e=c(d)/2$, $a=o(d,\pi)$ and $b=o(r,W)$. The two matchings form
alternating polygons, each giving two inverse $d$ words after
$x_{rj}=x_j^{-1}$. Thus the first list of (1) gives $e$
independent binary equations on $k$ unknowns.

On the remaining kernel the sums of the $Q$ words vanish over
each $d,\pi$ component by the $d$ equations, and over each
$r,W$ component by the inverse pairs. This gives $a+b-1$
independent dependencies on the $Q$ rows. The incidence graph on
these two partitions with one edge per $Q$ cycle is connected
because the joint group contains $s,W$. Consequently
$$
 k-e\le c(Q)-a-b+1.
$$
The two cycle inequalities are
$$
          c(Q)\le 2k+2a-2e-c(\pi),\qquad
          c(Q)\le k+2b-c(W).
$$
Their average is precisely the lower bound $k-e+a+b-1$.
Thus both $d,\pi$ and $r,W$ are plane separately on every
joint component.

## Switching the two banks

Take permutations $\delta,\eta$ of $1,\ldots,t$ and put
$$
   \pi(P_i)=R_{\eta i},\qquad \pi(R_i)=P_{\delta^{-1}i},
   \qquad \pi(P_0)=P_0,\qquad p=f^{-1}\eta f .
$$
Then
$$
               \pi\le m\quad\Longleftrightarrow\quad
               \eta\le\delta,\quad \delta^{-1}\le\tau .             \tag{2}
$$
Indeed remove the fixed point $P_0$, reducing $m$ to the full
alternating cycle on $2t$ sites. This removes one $\pi$ cycle
and simply shortens a cycle of $\pi^{-1}m$. On the remaining
sites the two cycle counts involved are
$$
          c(\delta^{-1}\eta),\qquad c(\eta)+c(\delta\tau).
$$
Their sum is at most $2t+1$ by
$c(\eta)-c(\delta)\le|\delta^{-1}\eta|$ and
$c(\delta)+c(\delta\tau)\le t+1$. The two equalities give (2).

Under (2), the following is an exact criterion.

* $f$ preserves each cycle of $\delta$ as a set and $p\le\delta$.
* Use one generator per cycle of $p$. The positive products in
  forward order around all cycles of $f$, writing the generator of
  the current site, give the trivial group.

To prove necessity of the first condition, observe that
$W=(\delta^{-1},\eta)$ on the two banks. The components of $s,W$
are the two copies together of each $\delta$ cycle, since
$\eta\le\delta$. Thus $r$ preserving each says that $f$ preserves
each $\delta$ cycle. Over one cycle of size $k$, the pair $r,W$
is transitive by the full action of $\delta^{-1}$ on one bank and
the matching to the other. Its plane equality gives
$$
             k+1+c(p)+c(\delta^{-1}p)=2k+2
$$
with counts restricted to these $k$ indices, since the two-step
return of $Q$ to the first bank is $\delta^{-1}p$. Thus $p\le\delta$.
This proof only used the binary consequence of the group test.

Under the first condition, retain just $x_{P_i}=z_i$ in (1).
The $d$ words give precisely the positive products on $f$ cycles.
The two successive steps
$$
             P_i\longmapsto R_{f p i}\longmapsto P_{\delta^{-1}p i}
$$
show that the $Q$ words read $z_i z_{p i}^{-1}$ along cycles
of $T=\delta^{-1}p$. These differences telescope on every $p$
cycle. The $p,T$ incidence graph on a $\delta$ cycle of size $k$
is connected since $pT^{-1}=\delta$, and it has $k+1$ vertices
and $k$ edges. Eliminating leaves gives $z_i=z_{p i}$ everywhere.
This proves the second condition in both directions, with the
noncommutative word orders retained.

In particular the choice $\eta=f\delta f^{-1}$ intended to
impose just the two-letter comparisons has no nonidentity
solutions $f$ of the test. Indeed $\eta\le\delta$ with equal
length forces $\eta=\delta$. Thus $f$ commutes with $\delta$,
and on each preserved cycle of $\delta$ it is a shift. All
its returns there have the same length $l$, so the single
generator there has exactly the relation $z^l=1$. Triviality
requires $l=1$ on every cycle.

## The unrestricted positive mother reappears

Allowing $\eta$ to vary independently in (2) recovers the
[positive free mother](free-mother-actions-with-one-list-of-positive-returns.md).
In fact any passing pair $U,V$ there gives
$$
               p=U,\qquad f=V,\qquad \eta=VUV^{-1}.
$$
The pair $p,\eta$ is transitive and plane with opposite rotations
by conjugating the original pair $U,V^{-1}UV$ and interchanging
entries. Take a
[common full upper cycle](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
and rename it to $\delta=\tau^{-1}$. The two conditions above
hold, including exactly the original positive group. The old
list in the completed construction recovers the numerical $f$.
The additional $p$ costs at most $4^t$ choices as a prefix of
$\tau^{-1}$, which recovers the simultaneous class of $U,V$.

Conversely every switched pass has $p,\eta$ both prefixes of
$\tau^{-1}$ by (2) and transitivity of prefix order. So they
are plane on each joint orbit by the two opposite cycle diagrams.
Moreover $f$ preserves each joint orbit. To see this take any
additive function $h$ constant on these orbits and put
$z_i=h_i-h_{f i}$. This is $p$-invariant because $fp=\eta f$,
and the $f$ sums vanish. Thus the test gives $z=0$ for every $h$.
The local pairs $p,f$ on the joint orbits are therefore passes
of the positive mother, since the words separate by orbit.

For counting, record the numerical $p,\eta,\delta$ at exponential
cost. On an orbit of size $k$ any given simultaneous class of
$p,f$ admits at most $k$ readings with these fixed $p,\eta$.
The conjugator between two readings commutes with both $p$ and
$\eta$, which generate transitively there. Thus an exponential
bound for the positive mother implies an exponential bound on all
switched passes as well.

[Checks](verify_six_prism_switched.py) verify the slot extensions,
the two rank equalities, the prefix equivalence and the reduced words.
