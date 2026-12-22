# Counting the common cycles and paths of two cubes

Use the [arbitrary-order pinned comparison](the-three-permutations-determining-the-cubic-conjugator.md)
on $k$ names. Thus $T=w^{-1}u$ is the numerical full cycle,
$uo=o$, and $P,R\le T$ with $R=w^2P u^{-2}$.
Set
$$
     Q=T^{-1} R,\qquad p=|P|,\quad q=|Q|,\quad
     e=k-1-p-q,\qquad d=\#\{i:u^3i\ne w^3i\}.
$$
Then $Q\le T^{-1}$ and $e=|R|-|P|$. We have
$$
   w^3P=u Q u^2,\qquad y_o=1,\qquad
   y_{u i}y_{u^2 i}=y_{w P i}y_{w^2 P i}\quad(i\ne o).             \tag{1}
$$
The first identity follows by multiplying $R=TQ$ on the left by
$w$ and on the right by $u^2$. The letter change for the others
is $z_i=y_{u i}$ in the comparison. It works in every group.

There are at most
$$
              K^k\min\left\{e!,\ (d+\min(p,q))!\right\}           \tag{2}
$$
passing choices at fixed parameters. Both estimates use only the
binary rank test. Also $d\le 2(p+q)$, since
$w^3=u Q u^{-1} u^3 P^{-1}$ and a permutation of length $j$ moves
at most $2j$ sites. Hence there is an exponential bound whenever
either $e$ or $p+q$ is $O(k/\log(2k))$, with no restriction on
the orders of $u,w$. It suffices for $d+\min(p,q)$
to meet the cutoff in place of $p+q$.

## A graph for two permutation roots

Write $Z=u^3$ and $W=w^3$. Keep the arrows on which $Z$ and
$W$ agree. Their components are whole common cycles and exactly
$d$ directed paths, including isolated sites as paths. Each path
has one terminal with different successors. The missing arrows
of each permutation connect path terminals to path starts.

Since $u$ commutes with $Z$ it induces a permutation $\bar u$
of order dividing three on the cycles of $Z$. Similarly $\bar w$
acts on the cycles of $W$. Make a bipartite multigraph $G$ with
one left vertex per cycle of $\bar u$ and one right vertex per
cycle of $\bar w$. Each common cycle or common path gives one
edge between the two vertices containing it.

A vertex on the left contains either one or three $Z$ cycles,
and similarly on the right. Components of $G$ give invariant
sets of sites for $u,w$, so $G$ is connected by transitivity of
$T$. Let $G_0$ be the result of dropping all path edges.

## A rank bound before recovering the roots

Let $b_0$ be the binary cycle rank of $G_0$. For a binary flow
on $G_0$ set $y_i$ equal to the corresponding edge value on
every common cycle and zero on the paths. This is injective.
It gives
$$
 y_{Z i}=y_i=y_{W i},\qquad
 y_i+y_{u i}+y_{u^2 i}=0,\qquad
 y_i+y_{w i}+y_{w^2 i}=0 .
$$
For the first equalities, every cycle other than a common cycle
is made entirely of path sites. If $\bar u$ moves a triple of
cycles, the three terms sum the incident flow at one left vertex.
For a fixed cycle the terms are equal, and its possible single
incident flow in $G_0$ is zero. The same proof works on the right.
The pin $y_o=0$ follows from $uo=o$.

On this space the equations in (1) over the binary field reduce
to $y_i=y_{P i}$. These differences have rank at most $p$. They
also have rank at most $q$, since
$$
       y_{P i}=y_{w^3 P i}=y_{u Q u^2 i},\qquad y_i=y_{u u^2 i}.
$$
Thus a pass requires $b_0\le\min(p,q)$. Restoring the $d$ path
edges increases the graph cycle rank by at most $d$, proving
$$
                    b(G)\le d+\min(p,q).                         \tag{3}
$$

## Recovering both roots up to simultaneous naming

At each left vertex take the cyclic order of its one or three
$Z$ cycles under $\bar u$. Within each, list its common paths in
their $Z$ order, or its single common cycle. On the right use
$\bar w,W$. Starting each list at any one incidence and marking
its end gives rotations of all incident edges together with
$O(k)$ bits for the divisions. Record on each edge whether it
is a path or a cycle, and its positive length in sites. Lengths
sum to $k$. These data recover $Z,W$ by naming sites along the
edges and connecting the indicated paths.

A connected graph with these rotations and rank $b$ has at most
$K_0^k b!$ descriptions up to isomorphism. Record a rooted ordered
spanning tree with the two sides, mark unused incidences in
the gaps by their counts in unary and match the $b$ unused
incidences on each side bijectively. This also names the edges
for the preceding records.

The images of all $Z$ cycles under $u$ are now specified. On a
cycle of length $l$ one image determines the entire map to its
target cycle by commutation with $Z$. There are at most $l$
choices, with product over cycles at most $2^k$. The same holds
for $w$. Naming $T$ and choosing $o$ costs at most $k^2$ choices.
Finally $P$ is a prefix in the fixed full order and $R$ is forced.
Together with (3) this proves the second factorial in (2).
The first is the simultaneous conjugator estimate of the linked
comparison.

[Checks of the path records, both root permutations and binary flows](verify_common_cube_paths.py)
