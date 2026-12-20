# Two pairs of incidence trees in the six-letter mother

Use the rank-five mother
$$
    \Gamma=\langle a,b,c,d,e,f\mid a=e c^{-1} f b^{-1} d\rangle
$$
with first returns of
$$
                    a,\ c,\ ba,\ bc,\ d,\ f,\ fe,\ ed .
$$
Permutations act rightmost first and arrow labels multiply in
traversal order. Let $H$ be a point stabilizer in a transitive
action on $n\ge1$ names. Let $G$ be $H$ modulo the normal
closure in $H$ of all based first returns of the eight words.
That is, use each cycle of each word, taken once and brought
to the chosen base point along a path.

For permutations $u,v$ their incidence graph has one vertex
per $u$ cycle on one side and per $v$ cycle on the other, and
one edge per name between its two cycles. Its components are the
joint orbits, whose count is denoted by $o(u,v)$. Write $c(u)$
for cycle count.

Assume
$$
   s=c b a=1,\qquad t=f e d=1
   \quad\text{as permutations},\qquad
   (a,c),\ (f,d)\text{ have incidence trees}.                    \tag{1}
$$
Put $W=f a$ and $V=c d$. These commute. Suppose they are jointly
transitive. Then the following alternatives are exhaustive.

* If $o(a,f)+o(c,d)>2$, the rational character dimension of $G$
  is at least $o(a,f)+o(c,d)-2$, so $G$ is infinite.
* Otherwise $(a,f)$ and $(c,d)$ also have incidence trees,
  $W,V$ are both full cycles and **$G\cong C_n$**.

In particular this sector has no trivial return quotient at $n>1$.

## From the eight returns to the commuting labels

Use the Schreier presentation by arrows, pinning the labels
of a spanning tree to one and imposing the mother relation at
every start. A return imposes the product round its cycle equal
to one. Changes of coordinates at the names conjugate the closed
products. Equivalently one can normalize along any spanning
tree by such a change with the base value fixed.

The $a,c$ arrows can all be made bare, meaning label one.
Indeed deleting one arrow per cycle of these two permutations
gives a connected graph with $n-1$ edges, since
$c(a)+c(c)=n+1$. Pin this tree. The two sets of cycle products
kill the deleted labels as well. More generally, in any coordinates
the labels of a pair with this property are exactly
$z_i^{-1}z_{u i},z_i^{-1}z_{v i}$ for arbitrary values $z$
with one pinned to one. They are recovered by multiplying
along the tree paths.

In these coordinates the $b$ labels are also one. Numerically
$b=c^{-1} a^{-1}$, so $ba=c^{-1}$ and
$bc=c^{-1} a^{-1} c$. Their return equations use the $b$
labels on the sets of names of the $a c a^{-1}$ and $a$ cycles
respectively. In the first case the $b$ starts are the $a$
images of a $c$ cycle. In the second they are the $c$ images
of a $c^{-1}a^{-1}c$ cycle. The two systems still have an
incidence tree by conjugation. A leaf kills its unique label.
Deleting such labels in turn kills all of them.

For $d,f$ use their potential $z$ just described, pinned at
the same base point. Temporarily normalize by these values so
the two permutations have bare arrows. Now $fe=d^{-1}$ and
$ed=f^{-1}$ numerically, and their returns read the normalized
$e$ labels on the $d$ and $d f d^{-1}$ cycles. The same tree
argument kills all of those labels. Undo the temporary change.
Thus $s,t$ are identities even on labels. In the group of
labelled permutations one may substitute $b=c^{-1}a^{-1}$ and
$e=f^{-1}d^{-1}$ in the defining relation. This gives exactly
$W=V^{-1} W V$.

The outgoing labels on $W,V$ are now
$z_{a i}^{-1}z_{W i}$ and $z_i^{-1}z_{d i}$ respectively.
Put
$$
  C=d^{-1}c d,\qquad X_i=z_{a i}z_i^{-1},\qquad
  Y_i=z_{V i}z_{d i}^{-1}.
$$
Thus $W=f a,\ V=d C$. The commuting equation becomes
$$
                         X_{V i}Y_i=Y_{W i} X_i.                 \tag{2}
$$
Indeed the path first by $V$ then $W$ reads
$z_i^{-1}Y_i^{-1}X_{V i}^{-1} z_{W V i}$, and the other path
reads $z_i^{-1} X_i^{-1}Y_{W i}^{-1} z_{V W i}$.

We can take $X,Y$ as independent arrays subject to (2) and
the reverse cycle products
$$
 X_{a^{l-1}i}\cdots X_{a i} X_i=1,\qquad
 Y_{C^{m-1}j}\cdots Y_{C j} Y_j=1,                             \tag{3}
$$
one per cycle of lengths $l,m$ respectively, with a single
factor for length one. The products telescope since
$Y_i=z_{d C i}z_{d i}^{-1}$. Conversely on the original names
the forward increments of the values $z$, multiplying on the
left, are $X_i$ along $a$ and $Y_{d^{-1}i}$ along $c$. The
$(a,c)$ tree gives a unique $z$ with the pin and (3) ensures
consistency of the omitted arrows. This proves the presentation
over arbitrary groups.

## Forcing the other two trees

For any rational array $h$ put
$$
           X_i=h_{W i}-h_i,\qquad Y_i=h_{V i}-h_i
$$
in additive notation. This solves (2) since $W,V$ commute.
Only constants give zero arrays by their joint transitivity.
The $c(a)+c(C)=n+1$ conditions (3) have one dependency on
each joint orbit of $a,f$ and one on each joint orbit of $c,d$.
For the first sum the $a$ rows on the orbit, which is preserved
by $W$. For the second sum the $C$ rows on the orbit preserved
by $V$. These dependencies have disjoint row supports. Subtracting
the constants yields the first alternative.

If both new graphs are connected, each has at most $n+1$
vertices since each has $n$ edges. Their combined vertex count
is $2n+2$ by (1), so both are trees. The product of the two
permutations of an incidence tree is a full cycle, for instance
by the permutation pair inequality. This proves the assertion
about $W,V$.

## Identifying the entire group

Under the second alternative write
$$
       X_i=h_{W i}h_i^{-1},\quad h_{f i}=h_i,\qquad
       Y_i=k_{V i}k_i^{-1},\quad k_{d i}=k_i ,
$$
pinning $h_*=k_*=1$ at the base name $*$. These parametrize
exactly (3) bijectively. For $X$ use the $(a,f)$ tree with
increments $X_i$ on $a$ and identity on $f$. Indeed
$h_{W i}=h_{a i}$. For $Y$ use the $(C,d)$ tree obtained by
conjugating $(c,d)$, noting that $k_{V i}=k_{C i}$.

Set $g_i=h_i^{-1}k_i$. These are independent values with
$g_*=1$. In fact they are the edge values on the original
$(f,d)$ tree. Starting at the two pinned ends of the base
edge, recover $k_i=h_i g_i$ or $h_i=k_i g_i^{-1}$ along
successive edges.

Equation (2) now reads
$$
                   g_{V i}g_i^{-1}=g_{W V i}g_{W i}^{-1}.
$$
The right side is the left side at $W i$. Since $W$ is full,
the common value is a single letter $u$. Since $V$ is full,
$g_{V^j *}=u^j$ and $u^n=1$. Conversely these formulas satisfy
all rows. Every change of variables was reversible, so the
presentation reduces to $\langle u\mid u^n=1\rangle$.

[Checks of the first returns, reverse products and cyclic presentation](verify_six_letter_trees.py)
