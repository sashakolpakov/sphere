# Inserting four names in two orders of the mother

Use the free mother $F(t,p,q)$. Fix a cyclic order $S$ on $m$
names and vary another cyclic order $\pi$. Give the names letters
$y_i$ and pin one to the identity. A test uses two independent
orders of activating all the names, called left and right. For
any nonempty active prefix $A$ take the first returns $S_A,\pi_A$.
Select any cycles of $Q_A=S_A\pi_A$, retaining for each the word
$$
                     \prod_{i\text{ in cycle order}}
                               y_i^{-1}y_{\pi_A i}.             \tag{1}
$$
The cost of this selection is the cycle length. Also take every
cycle at the full set once, for registration. Use $l$ for the
sum of the selected lengths excluding registration. Write
$B_{m,l}$ for the number of $\pi$ admitting a trivial group at
this cost. An absolute constant $K$ gives
$$
                       B_{m,l}\le K^{m+l} S_{4(m+l)}.          \tag{2}
$$

Use [two noncrossing systems of turns](two-noncrossing-turn-systems-on-the-chord-ends.md)
with a separate circle at each of the two vertices of a
bipartite graph. Each name is an edge between them. At one
vertex the turns follow $\pi_A$ and at the other they follow
$S_A$. Orient each edge from the $\pi$ vertex to the $S$
vertex, giving (1) exactly. The two registrations of the turns
are the cycles $\pi,S$, each connected. At each edge end use
the rotation of the cited construction, with registration and
two sides. The same order-of-gaps proof gives the plane test
at each vertex. The orders are opposite across each edge since
incoming and outgoing slots trade roles. Reverse all rotations
at one vertex, preserving the local test and giving identical
orders on each edge. The
[bipartite transfer](a-single-walk-group-in-the-three-layer-action.md#the-two-matchings)
uses $2(m+l)$ occurrences with returns $t,p,q,pt,qt,qp^{-1}$.
It recovers the walks up to 48 readings. Marking registration
and its directions reads both cycles on the same names. Choosing
an origin for $S$ costs at most $m$ more readings, proving (2).

## An insertion at a gap of either order

Choose an old left prefix $A$ and a name $b\in A$. Choose also
a gap of the **full** $\pi$, after a name $t$ which may still be
inactive. At any later prefix $E\supseteq A$ let $t_E$ be the last
active name at or before that gap in $\pi$ order. Require
$$
            v=S_A b,\qquad Q_A^k v=t_A
$$
for some $k\ge0$, and take the least such $k$. Insert four fresh
names as follows.

* In $S$ insert $q,u,d,p$ consecutively after $b$.
* In $\pi$ insert $p,d$ immediately before $b$ and $u,q$
  immediately after $t$. If these are the same gap use
  $t,u,q,p,d,b$.

On the right activate all old names in their old order, then
$d,p,u,q$. Retain the old choices. Take the singleton $d$
just after inserting $d$, the singleton $p$ just after inserting
$p$, and the singleton $u$ when all four are present. These
give exactly
$$
                         y_d=y_p=y_b,\qquad y_u=y_q.           \tag{3}
$$
Indeed $d$ then goes to $b$ under the first return of $\pi$ and
$b$ to $d$ under that of $S$. The other two singleton checks
use $p\mapsto d$ and $u\mapsto q$ under the current $\pi$.

On the left do the old activations through $A$ with their old
selections. Activate $u$ alone. The orbit segment
$$
                       v,Q_Av,\ldots,Q_A^k v=t_A
$$
is now a cycle. The last $\pi$ step is to $u$ and $S$ returns
to $v$. The only old $\pi$ step affected is at $t_A$, and the
only old $S$ step affected is at $b$, whose former output $v$
is not reached earlier along this segment. The product of this
cycle expresses $y_u$ uniquely in the old letters.

Activate $p,d,q$ next. Resume the old left order. At any
subsequent old prefix $E$ the new product permutation fixes
$p,u$ and inserts $d,q$ after $t_E$ in $Q_E$. To see this,
the old $\pi_E$ step into $b$ now ends at $p$ when following
the old route past the new names. The new $S$ sends $p$ to
the former successor of $b$. At $t_E$ the route instead goes
via $u$ to $d$, then via $b$ to $q$, then resumes the old
route. This also covers $\pi_E t_E=b$. Select each previously
chosen cycle extended by this rule. Make the same replacement
in the registration, including its two new fixed points.


Using (3), the replacement in (1) at $t_E$ reads
$$
          y_{t_E}^{-1}y_u\ y_d^{-1} y_b\ y_q^{-1}y_{\pi_E t_E}
                =y_{t_E}^{-1}y_{\pi_E t_E}
$$
where an old destination $b$ can be replaced by $p$.
All other old factors are unchanged modulo (3). This proves
that the group is unchanged by reversible eliminations.
In particular no triviality assumption is needed for the
substitution.

The precise new cost is
$$
                    l'=l+4+k+2h,                              \tag{4}
$$
where $h$ counts selected old left cycles at stages strictly
after the chosen prefix whose $\pi_E$ step crosses the chosen
gap, equivalently cycles containing $t_E$. The term $4+k$
is for the three right singletons and one left cycle. The
registration grows separately from $m$ to $m+4$.

The choice of gap need not pay for the number of inactive
positions to its nearest active name. For example, take
$\pi=S^{-1}$, one initial active name $b$, and all old relations
supplied by the registration, whose singletons identify the
neighbouring $y$'s. Every one of the $m$ gaps has $k=h=0$ and
gives the trivial group at $l'=4$. With the old names fixed,
the successor of $t$ in the new $\pi$ identifies the gap by
the predecessor of $u$. For repeated insertions the price (4)
includes all previously installed left rows that now use a gap.
Also the inventory in (2) counts resulting orders, so different
insertion histories with the same result count only once.

[First-return, projection and free-word checks](verify_inserting_four_names.py)
