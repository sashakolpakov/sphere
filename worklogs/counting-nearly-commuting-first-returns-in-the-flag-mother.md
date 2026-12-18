# Counting nearly commuting first returns in the flag mother

Consider the [Nielsen permutation test](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md)
for $\Gamma=A_4*_{C_3}S_3$. Take $\rho$ on $u_i,w_i$ with $m$
indices, all cycles mixed, connected under $\rho$ and the edges
$u_i,w_i$. Denote the first returns by $t,v$ and set
$$
   A(u_i)=w_i,\qquad A(w_i)=u_{vt i},\qquad
   d=m-c(t^{-1}vtv^{-1}).
$$
Require
$$
    c(\rho)+c(A\rho^{-1})=m+2,\qquad
    \langle u_i,w_i\mid \rho(u_i)=u_i w_i,\ \rho(w_i)=w_i\rangle
       \text{ has zero rational abelianization}.
$$

**Theorem.** Up to simultaneous conjugacy the number of these
permutations with $d\le D$ is at most
$$
                     C^m m^{4D}
$$
for an absolute constant. This gives a uniform exponential bound
for commuting first returns of arbitrary orders and block sizes,
and still does so for $D=O(m/\log(2m))$. No restriction is placed
on the number of switches within a mixed cycle. In particular the
[free matching](a-free-matching-and-simultaneous-word-insertions-in-the-flag-mother.md)
cannot be repaired in factorial numbers at linear size while
retaining commuting first returns in these coordinates.

Here and below the defect is measured for the **final** pair.
The full transfer to the sphere question allows arbitrary defect.

## A spanning graph from the linear equations

Write $q=c(t)=c(v)=c(\rho)$ and $\rho_0=t_U v_W$, the separate
permutations of the two rows. Mark each name in $\rho$ that
immediately follows a name from the other row. There are $r$ marks
of each kind. In
$$
                       \rho=\alpha\rho_0
$$
the nontrivial cycles of $\alpha^{-1}$ alternate the marks, one cycle
in the order of each mixed cycle. Indeed $\rho_0$ takes the last
entry of each run to the next start of its kind and $\rho$ takes
it to the intervening start of the other kind. In particular the
two lists of marks on the corresponding $t$ and $v$ cycles have the
same length. Write $\sigma$ for this pairing of the cycles.

Make the bipartite incidence graph of the $t$ and $v$ cycles with
one edge per index. Keep edge $i$ in $T$ precisely when $u_{ti}$ is
marked. Keep every vertex. Let $o$ count blocks, the orbits of
$\langle t,v\rangle$. Put $b=c_{\rm comp}(T)-o$.

We claim $b\le d$. For a rational function
$x$ constant on $v$-cycles, if the sum of $x$ on each run of $u$
indices is zero, then $x=0$. Indeed use $w_i=x(i)$ in the additive
equations. On each mixed cycle give all its marked $u$ starts the
common value on its $w$ indices. Propagate along each $u$ run by
adding the successive $x(i)$. The zero sum gives exactly the
required value upon reaching the next $w$ name. All equations
now hold, proving the assertion.

Now put a rational potential $f$ on the components of $T$, writing
$f(i)$ for its value at the $v$ vertex of $i$. The function
$x(i)=f(i)-f(t^{-1}i)$ sums to zero on each $u$ run because the
indices immediately preceding its two bounding marks have edges
in $T$ at the same $t$ vertex. Impose $f(t^{-1}vj)=f(t^{-1}j)$
at all indices. These are the equalities
$f(t^{-1}vj)=f(vt^{-1}j)$, of rank at most $d$ since the relative
permutation has $m-d$ cycles. Now $x$ is constant on $v$-cycles and hence vanishes.
Thus $f$ is constant on each block, since every $t$ vertex has
a mark. This proves the dimension bound on $b$.

## A connected rotation system

Set $P(u_i)=w_{t^{-1}i}$ with $P$ an involution. On the $u$ names
$A\rho_0^{-1}$ agrees with $P$. On the $w$ names its images have
indices $vtv^{-1}i$, whereas those of $P$ have indices $ti$.
Consequently
$$
                   c(P\alpha^{-1})\ge m+2-q-d.                  \tag{1}
$$
View the cycles of $\alpha^{-1}$ as rotations and the pairs of $P$
as edges. There are $q$ marked vertices and $2m-2r$ pendant vertices.
Let $l$ be the number of components, $g$ the sum of their genera
in the rotation system. The Euler identity and (1) give
$$
                         g\le l-m+r-1+d/2.                     \tag{2}
$$
In these counts a pair of pendant vertices joined only to each
other is one component of genus zero.

Attach each unmarked $w$ end to the marked vertex of its $v$
cycle, suppressing its old pendant vertex. The rotation on marks
is forward, so the new ends can be interleaved in forward $v$
order among the $w$ marks. Each identification either merges two
components with no genus increase or adds at most one to genus,
by cutting and joining the two rotations at the designated gaps.

The edges now between marked vertices are exactly the edges of
$T$ with each $\sigma$ pair of vertices identified. Indeed the end
$w_i$ is opposite $u_{ti}$. Choose $b$ further incidence edges that
complete $T$ to a connected graph on each block. For each such
$i$ attach the remaining pendant $u_{ti}$ end to its marked vertex,
preserving the forward order of the $u$ subsequence on that
vertex. This is possible since its place relative to $w$ ends
is free. The result is connected, since the original blocks
together with $\sigma$ form a connected graph.

Exactly $l-1$ of the $m-r+b$ attachments merged components.
By (2) the final connected rotation system has genus at most
$$
                  g+(m-r+b)-(l-1)\le b+d/2\le 3d/2.            \tag{3}
$$
In particular when $t,v$ commute each attachment merges components,
and the original and final rotations are planar.

## Decoding the subgroup data

The final rooted map costs $C^m m^{3d}$ choices. Here is a
count using only the rotations. Cut out a plane spanning tree.
Its ordered shape and the numbers of remaining ends placed at its
corners have exponential cost. Contracting the tree gives one
cyclic list with a pairing of its $2k$ remaining ends of genus
$h\le3d/2$. To bound the number of such pairings, take the dual
rotations, interchanging vertices with faces while keeping the
edge involution. This gives a one-face map on $k+1-2h$ vertices,
so a spanning tree leaves just $2h$ further edges.
The ordered tree, placement of $4h$ ends, and their pairing cost at most
$C^m m^{2h}$, since the pairing takes $2h$ choices of a partner
for the next free end. The rooted dual recovers the pairing by face
order. Single vertices and the empty list use the same estimate.

Mark every end by its kind and whether it was an original mark.
At each marked vertex we now know $\sigma$, the full alternating
$\alpha^{-1}$ cycle and the two forward orders on the displayed
ends of each kind. Record the omitted $u$ counts in these orders
by weak composition. Every nonpendant edge then specifies an
exact pair of cyclic slots, one in each bank. For edge $i$ these
are the slot of $ti$ in the $t$ cycle and of $i$ in the $v$ cycle.
Thus it identifies slots of the *same* index by taking one step
back on the $t$ side. Split each marked vertex into its two
banks and use only these nonpendant edges. The resulting components
are exactly the original blocks, by the choice of the $b$ edges.

For each such block supply the unlabelled transitive pair $t,v$
on that block. The total price for all these pairs is also at
most $C^m m^{d}$. Indeed on a block of size $k$ and defect
$e$, fix a cycle type for $t$ and one representative. A specified
commutator determines $vtv^{-1}$, leaving at most $|C(t)|$
choices of $v$ in the symmetric group. There are at most $2^k k^e$
commutators of length $e$. Insert the symbols successively into
cycles in increasing order. Precisely $e$ symbols are inserted
after an earlier symbol, with the others starting new cycles.
The simultaneous stabilizer of a transitive pair has size at most $k$ by propagation of a point.
Thus quotienting by $C(t)$ leaves at most $2^k k^{e+1}$ choices
per type. Cycle types and distributing the defects have at most
exponential cost including over all blocks, and $\sum e=d$.

Finally fix one slot of one bank in each connected block and
give the index there in the supplied representative. This costs
at most the product of block sizes. The known cyclic orders now
propagate that identification to the entire bank cycle, then
across every incidence of the spanning graph and so throughout
the block. All previously omitted $u$ slots acquire indices too.
Thus $\alpha$ and $\rho_0$ are both recovered, giving $\rho$ up
to simultaneous renaming. All products of block sizes are at
most $2^m$. This proves the theorem.

[Checks of the rank, rotation and propagation steps](verify_nearly_commuting_first_returns.py)
