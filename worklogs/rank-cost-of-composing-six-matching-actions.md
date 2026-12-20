# Rank cost of composing six matching actions

Use the [six-involution mother](four-column-arrays-in-the-six-involution-mother.md)
with the twelve first returns of $s_{ij}s_{ik}$. A table $P$ is
a sextuple of bijections $P_{ij}$ from one shore of $m$ sites to
another. Composition $QP$ is composition at each index, using
the same names on the intermediate shores.

Write $c(P)$ for the number of connected components and $w(P)$
for the sum of the four numbers of orbits of the stars
$\{s_{ij}:j\ne i\}$. Over any field write $b(P)$ for the
dimension of the additive characters of the return quotient,
summed over components.

## A subadditive rank

For a star component require vanishing on **all** its based loops
instead of just its alternating circuits. Write $\bar b(P)$ for
the resulting character dimension. It is at most $b(P)$, with
equality whenever the stars are plane, by circuit elimination.
Define
$$
             d(P)=3m-w(P)+c(P)-\bar b(P).
$$
Then $d$ is nonnegative, additive under disjoint union and satisfies
$$
                  d(P^{-1})=d(P),\qquad d(QP)\le d(Q)+d(P).         \tag{1}
$$
In particular a final connected pass $P_\ell\cdots P_1$ with
$w_*$ star components needs
$$
                       \sum_{j=1}^\ell d(P_j)\ge 3m-w_*+1.         \tag{2}
$$
The number of factors and the intermediate identifications may
vary with $m$.

On the $6m$ edge slots of one shore use the subspace $U$ of all
arrays of differences
$$
              z_{ij}(a)=f_i(a)-f_j(a)\qquad(i<j).
$$
Independently at each site this is the gradient space of the
four-vertex complete graph, so $\dim U=3m$. Transport slots by
$(ij,a)\mapsto(ij,P_{ij}a)$. We claim
$$
             \dim(U\cap PU)=w(P)-c(P)+\bar b(P).                   \tag{3}
$$

Indeed choose potentials $f_i$ at both shores. On an $ij$ edge
$a\to a'$ the slot equality says
$f_i(a)-f_i(a')=f_j(a)-f_j(a')$. Either side gives the same
edge label. All assignments with the stronger loop condition arise
by these potentials, with one arbitrary constant per star component.
There are $2m-c(P)$ dimensions of vertex gradients, so the space
of potentials has dimension $2m-c(P)+\bar b(P)+w(P)$. Passing to
slots on both shores loses the $2m$ arbitrary common values at
individual sites. This proves (3).

Consequently $d(P)$ is the codimension of the common subspace in
$U$. Apply the dimension formula inside $QU$ to
$U\cap QU$ and $QU\cap QPU$. Their intersection is contained in
$U\cap QPU$, giving (1). Equality holds precisely when the two
subspaces span $QU$ and $U\cap QPU\subseteq QU$.

## Replacing packets

A replacement acting only on $k$ sites of one shore contributes
at most $3(k-1)$ for $k\ge1$. The inactive sites contribute
zero and the active part has the three common dimensions
of a constant gradient. A transposition of two targets in just one
colour contributes at most one, since $P-I$ has rank one in the
slot representation.

A replacement on $p^2$ sites specified by two four-column arrays
of order $p$ satisfying the line condition contributes exactly
$3p^2-4p+1-\bar b(P)$. On the selected subset of the target shore,
send each old row to the new row with the same projected pair,
separately at each colour. The old matching followed by this
permutation is exactly the new matching. Thus (1) applies even
when the sets used by successive replacements overlap.

Start with $N$ independent order-$p$ pairs, each satisfying the line
condition, and take $T$ replacements as above. Suppose the result
is connected with $4p\sqrt N$ star components. For any field,
put $B$ equal to the sum of the $\bar b$ values for the initial
packets and the replacements. From (1),
$$
 b_{\rm final}\ \ge\
      3p^2N-4p\sqrt N+1-(N+T)(3p^2-4p+1)+B .
$$
If each replacement joins the maximum possible number of components
in every line, $T=(N-\sqrt N)/(p-1)$. Indeed each replacement touches
$4p$ lines and joins $p$ components into one in each. Thus
$$
                b_{\rm final}\ge B+pN-(p+1)\sqrt N+1.             \tag{4}
$$
This applies to the [Gaussian packets](gaussian-packets-in-the-four-column-arrays.md)
with $N=|W|^2$ and $n=p\sqrt N$. Even starting with individually
trivial groups would leave $\Omega(n^2/p)$ independent characters
as $N$ grows. In the other direction the generator estimate there
is $O(n^2/\sqrt p)$.

If a repair keeps the final star count, the additional factors
must supply at least the right side of (4) in total $d$. If it
increases the number of star components by $j$, subtract $j$.
One transposition in a single colour can increase the number by at
most two. It affects only two stars and the orbits in each can split
at most once. Hence at least one third of the right side of (4)
in such transpositions is needed even with arbitrary intermediate
tables and no prescribed final star count. The scale $O(n^2/p)$ of
changes is compatible with linear total size. The rank estimate
does not give a suitable set of changes or a test of full normal
generation.

The [checker](verify_six_matching_rank_cost.py) compares the
subspace and orbit formulas with direct binary cycle calculations,
including disconnected pieces and products.
