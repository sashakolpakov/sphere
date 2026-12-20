# The rank of a switched forest in the braid mother

Use the [switches in the braid mother](switching-square-roots-of-the-braid-word.md)
with permutations acting rightmost first. Set
$$
 K=VU,\quad W=UVU(VUV)^{-1},\quad E=VUV,\quad Y=W^{-1}U.
$$
Assume $K$ is full and
$$
          c(U)+c(V)+c(W)=n+2,\qquad
          x_i+x_{K i}=x_{U i}\ \Longrightarrow\ x=0
                        \quad\text{over }\mathbb F_2 .          \tag{1}
$$
Here $c$ counts cycles including fixed points. Take any nonempty
$S\subseteq\operatorname{Fix}E$. Write $r,s,w$ for the first
returns to $S$ of $U,V^{-1},W$ respectively, and put
$$
 k=|S|,\qquad t=o(r,s),\qquad \omega=c(w),\qquad u=o(r,s,w)
$$
where $o$ counts joint orbits. The incidence graph of $r,s$ is
a forest by the [fixed-site argument](switching-square-roots-of-the-braid-word.md#the-forest-on-fixed-sites),
so $c(r)+c(s)=k+t$.

For $\sigma$ supported on $S$ take $U'=\sigma U$ and
$V'=V\sigma^{-1}$. Keep only switches satisfying (1) with
primes. Let $G_\sigma$ have vertices the cycles of $r$ and
of $\sigma^{-1}s\sigma$, with one edge per site joining its
two cycles. Its cycle rank $b$ satisfies
$$
                             b\le\omega-u.                      \tag{2}
$$
In particular, **when $w$ is full there are at most $A^k$
kept switches**, for an absolute $A$, for any fixed input.
Neither $r$ nor $s$ has to be full. A more precise linear
test for all $w$ is given below.

## Three first returns

For any transitive triple $a,b_0,c_0$ with $a b_0 c_0=1$ and
cycle sum $n+2$, take its first returns $a_1,b_1,c_1$ to $k$
selected sites. Then
$$
  c(a_1)+c(b_1)+c(c_1)+c(a_1 b_1 c_1)
           =2k+2o(a_1,b_1,c_1).                              \tag{3}
$$
Indeed make a rotation graph with one black vertex per site,
one white vertex per cycle of each of the three colours, and
three edges from each site to its cycles. At a black vertex
rotate through the colours $3,2,1$ in that order, at a white
vertex in permutation order. A face starting in colour three
visits successive sites by $c_0,b_0,a$, so there are $n$
faces. The initial Euler sum is $n+(n+2)-3n+n=2$.
Delete the unselected black vertices and all their incident
edges, dropping isolated white vertices. Edge deletion
preserves plane equality in every component. Equivalently,
a nonbridge deletion merges its two faces and a bridge deletion
splits one face across the two components. The remaining white
orders are precisely the first returns and the faces count
$c(a_1 b_1 c_1)$. This proves (3).

By (1) both [braid tables](matching-cycles-of-the-braid-word-in-the-free-mother.md)
are transitive and plane. For the first table transitivity also
follows directly from the square rows. If $h$ is constant on
$U,W$ orbits then $x_i=h_{K i}-h_i$ solves (1), using
$K^2=Y K U$, so fullness of $K$ forces $h$ constant.
For the second table use the left kernel argument in the same
note. The conjugations identifying their third permutations
on $S$ are
$$
 E=K V=K^2 U^{-1},\qquad
 Y=E V E^{-1},\qquad V W=E U E^{-1}.
$$
For example $K^2U^{-1}=VUV$ and $E U E^{-1}=K^2 U K^{-2}=V W$.
Since $E$ fixes $S$ pointwise, $Y^{-1}$ has first return $s$
and $VW$ has first return $r$. Thus the plane triples
$(U,Y^{-1},W^{-1})$ and $(V^{-1},VW,W^{-1})$ restrict to
$(r,s,w^{-1})$ and $(s,r,w^{-1})$.

Write
$$
              z=r^{-1}w s^{-1},\qquad \bar z=s^{-1}w r^{-1}.
$$
The first product in (3) has the same cycle count as $z$
by cyclic permutation and inversion. Consequently
$$
                  c(z)=c(\bar z)=k+2u-t-\omega.               \tag{4}
$$

For the switch, $W'=\sigma W\sigma$ as in the linked switch
calculation. Hence $Y'^{-1}=Y^{-1}\sigma$ and
$V'W'=V W\sigma$. The first restricted triple becomes
$$
      (\alpha,\beta,(w')^{-1}),\qquad
      \alpha=\sigma r,\quad\beta=s\sigma,\quad w'=\sigma w\sigma .
$$
This uses the fact that multiplying on either side by a
permutation supported on $S$ commutes with taking the first
return on that side. In particular $\alpha^{-1}w'\beta^{-1}=z$
is unchanged. The second triple similarly gives
$\sigma s,r\sigma,\bar z$. By (3),
$$
    c(\alpha)+c(\beta)+c(z)+c(\alpha z\beta)
               =2k+2o(\alpha,z,\beta).                        \tag{5}
$$
The number of components on the right is $u$, because the
switch preserves the full cycle sum, and hence the cycle sum
on $S$. The same holds for the second triple with $\bar z$.

## The split rotations and the rank estimate

Split the first table into the permutations
$$
                 A=r^{-1}U,\qquad B=Y^{-1}s^{-1}
$$
where permutations of $S$ are extended by the identity.
On every cycle meeting $S$ the first operation cuts just
before each selected site and the second cuts just after.
Each resulting interval closes to its own cycle. Splitting
a vertex of a plane rotation graph into consecutive intervals
preserves plane equality on each component. One can first
separate the intervals into vertices joined by a tree inside
the cyclic order, then delete those tree edges.

The product $A B=r^{-1}W s^{-1}$ has first return $z$ on $S$.
Its cycles avoiding $S$ are unchanged. The number of vertices
in the two-colour graph has increased by $k-t$ and the number
of faces by $c(z)-\omega$. Thus the number of components is
$$
       p=o(A,B)=1+\tfrac12(k-t+c(z)-\omega)
                         =1+k-t-\omega+u=c(z)+1-u .           \tag{6}
$$
Each component meets $S$ since the original table was
transitive and all changed links meet $S$.

Let $h$ be constant on these $p$ components and set
$x_i=h_{K i}-h_i$. The defect of the switched row at $i$ is
$$
 x_i+x_{K i}-x_{U'i}
       =h_{K^2i}-h_i-h_{K U'i}+h_{U'i}.
$$
It is zero when $U i\notin S$. Indeed $K^2i=E U i$ then
also lies outside $S$ and $K U i=Y^{-1}K^2 i$.
For $i=U^{-1}j$, $j\in S$, use $K^2 i=j$ and
$K U'i=K\sigma j=Y^{-1}\sigma j$. Also
$h_{U^{-1}j}=h_{r^{-1}j}$ and
$h_{Y^{-1}\sigma j}=h_{s\sigma j}$ by the split rotations.
The defect is therefore
$$
            L(h)_j=h_j-h_{r^{-1}j}+h_{\sigma j}-h_{s\sigma j}.
                                                                  \tag{7}
$$
On the $p$-dimensional space of restrictions to $S$,
$L$ has kernel precisely the constants, by (1) for the
switch and fullness of $K$.

On **all** functions on $S$ the kernel has dimension $t+b$.
To see this, prescribe both lists of differences
$h_j-h_{r^{-1}j}$ and $h_{s j}-h_j$. These lists can be
chosen independently subject to zero sums on every respective
cycle. The joint map has kernel the $t$ component constants
and the target dimension is $2k-c(r)-c(s)=k-t$, proving
surjectivity. Now $L(h)=0$ equates the lists after permutation
by $\sigma$. Their common values are exactly a circulation on
$G_\sigma$, meaning zero sum at each vertex after orienting
all edges from the first side to the second. This proves the
dimension assertion. Comparing $p-1\le k-t-b$ with (6)
proves (2).

## An explicit injection on circulations

For a circulation $a$ on $G_\sigma$ the following vector,
indexed by the cycles $J$ of $w$, determines $a$ uniquely:
$$
                   \left(\sum_{j\in J}
                      (a_j+a_{\sigma^{-1}j})\right)_J.         \tag{8}
$$
To prove injectivity choose $h$ on $S$ with
$a_j=h_j-h_{r^{-1}j}=h_{s\sigma j}-h_{\sigma j}$.
Put $d_j=h_{s j}-h_{r^{-1} w j}$. This vector sums on each
$w$ cycle to the entry of (8). On all $h$ its range is the
space of zero sums on the cycles of $s^{-1}z s=(rs)^{-1}w$.
The intersection of that space with the zero sums on $w$
cycles has dimension
$$
                          k-c(z)-\omega+u=t-u
$$
by cycle incidence, since $rs$ runs once around every tree
of the original forest. The latter follows from the permutation
cycle inequality and $c(r)+c(s)=k+t$. Changing $h$ by any
of the $t$ original component constants preserves $a$ and
changes $d$ by a vector in this intersection. This accounts
for its whole dimension since the kernel consists of the $u$
joint component constants.

Thus when (8) is zero we may arrange $d=0$, or equivalently
$h$ constant on $z$ cycles. To extend it to the split rotations
we can still adjust by a constant per joint component. The
incidence graph of the $u$ joint components and the $p$ split
components, with one edge per $z$ cycle, is connected. Indeed
adding the $r,s$ links to the split components restores the
original connected table. By (6) this incidence graph is a
tree. Hence a value per edge can be written as a difference
of vertex values by recursion from a root. This supplies
exactly the desired adjustment and extension. By (7) the
adjusted $h$ is constant, forcing $a=0$.

## Decoding when $w$ is full

More generally suppose $\omega=u$. Then $G_\sigma$ is a forest.
There are at most exponentially many simultaneous isomorphism
classes of $(\alpha,z,\beta)$ by (5). Use the three-colour
rotation graph from (3), now with rotations $\alpha,z,\beta$
and face count $c(\alpha z\beta)$. The graph has $3k$ edges
and is plane. The [rooted spanning tree encoding](pinned-twisted-squares-with-equal-coefficients.md#counting-rooted-registrations)
on each component costs a linear number of bits including the
colours and component boundaries.

In a chosen representative we know
$$
              \alpha^{-1}\beta=r^{-1}(\sigma^{-1}s\sigma).
$$
On each component the two factors are rotations of a tree,
so their product has one cycle. The transposition lengths
add. Therefore $r^{-1}$ is a noncrossing prefix of this known
product, with at most $4^k$ choices in total. Recover
$\sigma=\alpha r^{-1}$, $s=\beta\sigma^{-1}$ and $w=r z s$.
This leaves at most exponentially many simultaneous classes
of the entire marked data.

For a prescribed triple $r,s,w$ the remaining cost is at most
$|\operatorname{Aut}(r,s,w)|$. When $w$ is full this is at
most $k$, since one image determines a renaming. For several
orbits the cost of permuting indistinguishable components
must still be included.

The rank loss in (2) can occur for genuine passes. On nine
sites take $K=(0\,1\,\cdots\,8)$, $T=U K$ with images
$(1,4,0,5,7,8,2,3,6)$, and $S=\{4,7,8\}$. Then
$r=w=(4\,7)$ and $s=(7\,8)$. For $\sigma=(4\,7\,8)$ the
cycle rank is $1=\omega-u$. The [verifier](verify_switched_forest_rank.py)
eliminates both square groups noncommutatively and checks
the rank and rotation calculations.
