# A rank gap between the three return graphs

Consider a transitive action of
$\Lambda=\langle b,v\mid b^2=1\rangle$ on $2q$ names with $b$
fixed-point-free. Assume the full list of returns of $v,bv,bv^{-1}bv$
spans the binary abelianization of a point stabilizer. This includes
normal generation with any omissions. No parity condition on circuit
lengths is needed.

In the [tree switch count](two-switch-choices-on-a-tree-of-the-one-involution-mother.md)
one can always achieve
$$
                       e\le \frac{55}{166}q .
$$
In particular there are at most
$C^q\lfloor 55q/166\rfloor!$ simultaneous conjugacy classes.
This saves a fixed fraction even when the three circuit counts agree.

We use the three connected graphs $G_V,G_W,G_D$ of circuits, with
their common set of $q$ edges indexed by the $b$ pairs. Write $X_F$
for the binary cut space of $G_F$ and $n_F=\dim X_F$. The
[three cut space identities](three-cut-spaces-for-the-one-involution-mother.md#from-local-turns-to-the-cut-spaces)
give
$$
 n_V+n_W+n_D=q+\delta,\qquad
 X_F\perp X_J,\qquad
 \dim(X_F\cap X_J)=\dim(X_F\cap X_F^\perp)=\delta\quad(F\ne J).
                                                               \tag{1}
$$
The proof uses only these properties of the action up to the final
application of the tree switch bound.

## Comparing two rank functions

For a binary row space $X$ on a set $E$ of columns put
$r_X(A)=\dim(X|_A)$ for $A\subseteq E$, and $r_X=r_X(E)$.
Given two spaces $X,Y$ on $E$ define
$$
 \alpha=\max_A(r_X(A)-r_Y(A)),\qquad
 \beta=\max_A(r_Y(A)-r_X(A)),\qquad d=\alpha+\beta .
$$
Common deletion cannot increase either maximum. For common
contraction of $P$, restrict each space to its vectors vanishing on
$P$ and then remove $P$. The new rank on $A$ is
$r_X(A\cup P)-r_X(P)$, and likewise for $Y$. Thus for
$x=r_X(P)-r_Y(P)$ the new maxima are at most $\alpha-x,\beta+x$,
respectively. In particular the range $d$ cannot increase under
any sequence of common deletions and contractions.

We prove the following inequality. Suppose $X$ is the cut space of
a connected multigraph $G$, $X\perp Y$ and
$\dim(X\cap Y)=\dim(X\cap X^\perp)=\delta$. Then
$$
                     r_X\le 6\delta+82\alpha+84\beta.             \tag{2}
$$
The first two steps work for arbitrary $Y$ without orthogonality.

## A partition into parallel classes

Suppose a matrix with row space $X$ consists of unit columns and
zero columns. Group equal nonzero columns into bundles and call the
zero columns loops. We claim
$$
                       r_Y-\dim(X\cap Y)\le \alpha+4\beta.        \tag{3}
$$

Take a full row rank matrix for $Y$ with columns $h_e$. Let $P$ be
the span of the loop columns and the differences $h_e+h_f$ for
edges in the same bundle. Then $\dim P=r_Y-\dim(X\cap Y)$.
Indeed annihilating $P$ makes the resulting row zero on loops
and constant on each bundle, precisely the conditions defining $X$.

Choose a basis of $P$ from these generators. From each represented
nonloop bundle $i$ keep just one basis vector $z_i=x_i+y_i$,
where $x_i,y_i$ are its two columns in the matrix for $Y$. Write
$I$ for the represented nonloop bundles. The chosen basis is supported
by columns of these bundles and the loops, of $X$ rank $|I|$.
Thus $\dim P\le |I|+\beta$. Extend the $z_i$ to a basis of the
column ambient space and work in these coordinates, so $z_i$ is
the unit at row $i$.

In the matrix with columns $x_i$, $i\in I$, choose a largest
nonsingular minor with column set $A$ and row set $B$ satisfying
$A\cap B=\varnothing$. The extra coordinate rows outside $I$
are allowed in $B$. Write $h=|A|=|B|$, allowing the empty minor.
Then $h\le\beta$. Indeed the columns in bundles $A$ span their
$|A|$ unit vectors $z_i$ and also the $x_i$ for $i\in A$, whose
projections to $B$ are independent.

For every $i\in I\setminus(A\cup B)$ add a combination of the
$x_j$, $j\in A$, to $x_i$ to make its entries on $B$ zero.
Outside the rows $A$ and row $i$, the result is zero. Otherwise
the nonzero entry supplies a row and column extending the minor
while retaining disjointness. Since $x_i+y_i$ is the unit at $i$,
we can choose $x_i$ or $y_i$ to cancel that coordinate as well.
Together with the columns $x_j$ for $j\in A$, this chooses one
actual column per bundle in $I\setminus B$, all in the span of
the $x_j$ for $j\in A$ and the coordinate units on **rows $A$**.
Their $Y$ rank is at most $2h$ and their $X$ rank is at least
$|I|-h$. Consequently $\alpha\ge |I|-3h$, proving (3).

## A graph with a spanning star

Suppose $G$ has a spanning star with edge set $T$ of size $m$.
Use the incidence matrix with the centre row removed. The star
columns are the units, and every column has support of size at
most two. We claim
$$
                       m\le \dim(X\cap Y)+16d.                    \tag{4}
$$

For $u\in\mathbb F_2^T$ let $f(u)\in X$ be the unique cut with
values $u$ on $T$. Choose a linear map $g:\mathbb F_2^T\to Y$
with $g(u)|_T=u$ whenever $u\in Y|_T$. Choose a linear section
on that image and extend it arbitrarily. The map $D=f+g$ has rank
$p\ge m-\dim(X\cap Y)$ by injectivity of $f$.

Choose any $R\subseteq T$. Contract $J=T\setminus R$ in both
spaces and delete the columns having two ends in $R$ in the
original incidence coordinates, that is, two nonzero entries on
these rows. Write $E'$ for the surviving columns and $X',Y'$
for the resulting spaces. In $X'$ the columns now form a partition
as in (3), with all units on $R$ present. Put
$$
                r=m-r_Y(T),\qquad x=|J|-r_Y(J).
$$
We have $0\le x\le r\le\alpha$ and
$|R|-r_{Y'}(R)=r-x$. The new maxima are at most $\alpha-x,\beta+x$.

Consider $D$ on inputs supported on $R$, projecting the outputs to
$E'\cup J$. Here we keep the contracted star columns for the
rank estimate on $D$, although they have been removed in $X',Y'$.
The inputs there with $f(u)|_{E'}\in Y'$ form a subspace of
dimension $\dim(X'\cap Y')$, since $f$ on those inputs identifies
$\mathbb F_2^R$ with $X'$ after projection. For each such input
some vector of $Y$ vanishing on $J$ has the prescribed values on
$E'$, hence has values $u$ on all of $T$. It follows that $g(u)$
has these same star values. Thus $D(u)|_{E'}$ belongs to $Y'$
and vanishes on $R$, and $D(u)$ also vanishes on $J$. The rank
on this subspace is at most
$r_{Y'}-r_{Y'}(R)$. Adding its codimension and applying (3),
the full restricted rank is at most
$$
\begin{aligned}
 |R|-\dim(X'\cap Y')+r_{Y'}-r_{Y'}(R)
 &\le r-x+(\alpha-x)+4(\beta+x)\\
 &\le 4d .
\end{aligned}
$$

In the matrix of $D$ with input rows on $T$, fix a nonsingular
minor of order $p$. Include each input row in $R$ independently
with probability $1/2$. The retained rows of the minor have
expected rank $p/2$ before removing output columns.
Only columns with two nonzero entries in $R$ are now removed from
the outputs of $D$. Each witness column has probability at most
$1/4$ of removal. Losing at most one rank per removed column, the
expected restricted rank is at least $p/4$. Thus $p\le16d$,
proving (4).

## A tree with the most leaves

Return to the hypotheses of (2) and put $n=r_X$. The assertion
is immediate for $n=0$. For $n=1$, either $\delta+d\ge1$ or
$X,Y$ have identical rank functions of rank one over the binary
field, in which case $X=Y$ and $\delta=1$ as well. Assume $n\ge2$.

Choose a spanning tree $T$ of $G$ with as many leaves $L$ as
possible. Contract the tree edges between its nonleaves, in both
spaces. The remaining tree is a spanning star with $L$ edges.
The cut-space intersection has dimension at most $\delta$, since
contracting in both spaces restricts to vectors zero on the same
set and then discards those zero coordinates. By (4),
$$
                             L\le\delta+16d.                     \tag{5}
$$

Call a nonloop edge a shortcut if its ends are not adjacent in
$T$. We claim that all shortcuts together have at most $5L$
distinct endpoints.

Call the vertices of tree degree at least three branches.
Let $s$ count the leaves adjacent to branches. Form $B_1$ from
all leaves, all branches and the degree-two neighbors of branches.
There are at most $L-2$ branches and the sum of their degrees is
at most $3L-6$, by summing tree degrees. At least $s$ incidences
are used by the indicated leaves, so $|B_1|\le5L-s$.

Suppose $xy$ is a shortcut with $x$ outside $B_1$. Starting from
$x$ on the tree path to $y$, the first neighbor $u$ has degree
two. If $y$ is a nonleaf, adding $xy$ and deleting $xu$ makes
$u$ a new leaf without losing any. Thus $y$ is a leaf. Its
neighbor on the path must be a branch, since otherwise one can
add $xy$ and delete the last path edge to make that neighbor a
new leaf while keeping $y$ a leaf. In particular the path has
at least three edges. The next vertex after $u$ on it must be
a branch too. Otherwise adding $xy$ and deleting the second path
edge creates two leaves at the cost of one.

Each such $y$ is adjacent by shortcuts to at most one distinct
vertex outside $B_1$. Indeed root the tree at $y$. If two such
vertices $x_1,x_2$ existed, their parents $u_1,u_2$ would be
degree-two neighbors of branches, in $B_1$. They are distinct
since each has just one child. Replace both parent edges by
$x_1y,x_2y$. This is still a tree, since following parents from
any vertex still reaches $y$. Both $u_1,u_2$ become leaves and
only $y$ loses leaf status. This proves the claim, as there are
at most $s$ possible $y$.

## Counting the remaining cut directions

Let $E_0$ be the shortcuts, so $r_X(E_0)\le5L$. Let $K$ be the
subspace of $X$ vanishing on $E_0$. Outside $E_0$, all nonloop
edges lie in the parallel bundles of the tree edges, and all
cuts vanish on loops. Thus $\dim K=n-r_X(E_0)$.

For $u\in K$ write $\pi(u)\in\mathbb F_2^T$ for the sums in
each bundle. If these sums vanish, $u$ is orthogonal to every
cut, since cuts are constant in each bundle. Consequently
$\dim\ker(\pi|_K)\le\delta$.

As before take columns $h_e$ of a matrix for $Y$. Let $P$ be the
span of the differences $h_e+h_j$ for edges $e$ in the bundle of
tree edge $j$. On restriction to these bundles, $X$ is exactly
the space of bundle constants, since the tree columns are a basis.
The proof of (3) gives $\dim P\le\alpha+4\beta$, as deletion
cannot increase either maximum. By $X\perp Y$,
$$
        \sum_{j\in T}\pi(u)_j h_j
        \ =\ \sum_{j\in T}\ \sum_{e\text{ in bundle }j}
                         u_e(h_j+h_e)\ \in P .
$$
The map with columns $h_j$, $j\in T$, has kernel of dimension
$n-r_Y(T)\le\alpha$. Hence
$\dim \pi(K)\le2\alpha+4\beta$. Combining with (5) proves
$$
 n\le5L+\delta+2\alpha+4\beta
       \le 6\delta+82\alpha+84\beta ,
$$
as claimed.

## Choosing the tree and the two families

Take $k$ to be the minimum of $r_{X_J}(S)-\delta$ over distinct
ordered families $F,J$ and spanning trees $S$ of $G_F$. This
is an upper bound on an achievable defect by the
[tree switch estimate](two-switch-choices-on-a-tree-of-the-one-involution-mother.md#joining-the-circuits),
using only the remaining third family's turns along $S$.
For $X=X_F,\ Y=X_J$,
$$
                   \alpha=n_F-\min_S r_{X_J}(S).
$$
Indeed a maximizing subset for the rank difference can be
replaced by an $X$ basis of that subset, then extended to an
$X$ basis of all columns. Neither operation decreases the rank
difference. Such bases are spanning trees. Thus
$\alpha\le n_F-k-\delta$ and $\beta\le n_J-k-\delta$.

Apply (2) to the three cyclically ordered pairs and sum. Using
(1) gives
$$
       q+\delta\le 18\delta+166(q+\delta)-498(k+\delta),
         \qquad 498k\le165q-315\delta .
$$
In particular $k\le55q/166$, proving the stated bound.

This compares with $1/3$ from the least circuit count in this
same family at half-index $q$. For the even contracted comparison
there are [stronger estimates using the four blocks](projecting-return-cycles-onto-pairs-of-earlier-blocks.md).
The estimate here allows odd returns and needs no prescribed block
system. It does not lower the coefficient measured in the original
number of tetrahedra.

[Checks of the binary comparisons, tree exchanges and ranks](verify_return_rank_gap.py)
