# How many cycle products can repair a cubic root?

Take the [ternary construction of the cubic mother](adding-all-cycle-products-to-a-cubic-lift-by-ternary-insertions.md).
Use permutations on $m$ names, composed rightmost first. Require
$K^2=YKZ$ and $\langle K,Z\rangle$ transitive. On **each** of the
$d$ orbits of $\langle Y,Z\rangle$ take $J$ preserving that orbit
such that $L=JZ^{-1}Y^{-1}$ is a full cycle there and
$Y^{-1},JY^{-1}$ are shortest transposition prefixes of $L$ there.
For $d=1$ this is precisely the original setting. For $d>1$ use
[the simultaneous orbit joins](joining-coefficient-orbits-by-splitting-cubic-returns.md).

Use the pure relations $u_i u_{Ki}=u_{Zi}$. If $d>1$ also set $u_i=1$
on any spanning tree of the graph of the $K$ arrows on the $d$
coefficient orbits. Write $G$ for this group before adjoining the
extra words. Put
$$
 C=Y^{-1}K,\quad N=Z^{-1}K,\quad M=J^{-1}K,\quad W=Y^{-1}Z.
$$
Write $w_e$ for the cyclic product of the $u_i$ around a cycle $e$
of $M$, in forward order. A pass means $G/\langle\!\langle w_e\rangle\!\rangle=1$.
Let
$$
 g=o(C,N),\qquad a=o(C,M),\qquad b=o(N,M),
$$
where $o$ counts joint orbits. Make a bipartite graph $D$ on the
$a+b$ orbits of the last two pairs, with one edge per cycle of
$M$, joining its containing orbits.

**Exact bound.** Over any field $F$, with $t_F$ the dimension
spanned by the $w_e$ in $H_1(G;F)$,
$$
 t_F\le \beta(D)=c(M)-a-b+g\le g-d\le\dim H_1(G;F).             \tag{1}
$$
Consequently every pass has equality throughout. It requires both
pairs $C,M$ and $N,M$ to be plane on each joint orbit in difference
convention. For every spanning forest of $D$, the $g-d$ extra words
**off** the forest then suffice over arbitrary groups.
They form an integral basis of $G_{\rm ab}$ on a pass. In particular
a connected coefficient action with $g=1$ gets no new relations,
even before testing triviality.

## The two old word lists and the new one

We have $C=KZK^{-1}$ and $N$ is conjugate to $Y$, since
$KZ^{-1}=K^{-1}YK$. All cycle products along $C$ and along $N$ are
already trivial by the two telescoping formulas
$$
                  u_{Ki}=u_i^{-1}u_{Zi},\qquad
                  u_i=u_{Zi}u_{ZNi}^{-1}.
$$
Write $|A|=m-c(A)$. On each coefficient orbit the two prefixes
give a transitive plane pair after taking one complement.
Use the two prefixes $Y^{-1}$ and $YZ^{-1}Y^{-1}$
of $L$, the latter obtained by taking the complement of $JY^{-1}$.
Their relative product is conjugate to $YZ^{-1}$. They generate
the same group as $Y,Z$, and the triangle inequality through $L$
attains the transitive lower bound on the sum of the three lengths.
Hence
$$
                         c(Y)+c(Z)+c(W)=m+2d.
$$
Put $R=Y^{-1}J$. The prefix tests give $|R|=c(Z)-d$ and
$|R^{-1}W|=c(Y)-d$. Therefore
$$
       |R|+|R^{-1}W|=|W|,\qquad
       M=R^{-1}C,\qquad N=W^{-1}C.                            \tag{2}
$$
In particular $R$ preserves every $W$ cycle since shortest
transposition paths from the identity only join cycles. Thus
$C,N,M$ have the same joint orbits as $C,N$, and $D$ has $g$
components.

## Proof of the inequalities

At every vertex of $D$ the sum of the incident $w_e$ vanishes
on abelianization, by summing the $C$ or $N$ words there. These
incidence dependencies have rank $a+b-g$ over every field,
negating one shore. This proves the first inequality. Apply the
orbit bounds
$$
 \begin{split}
      c(C)+c(M)&\le |R|+2a,\\
      c(N)+c(M)&\le |R^{-1}W|+2b.
 \end{split}
$$
Adding, using (2) and $c(C)+c(N)=|W|+2d$, gives the middle
inequality. Equality forces both plane tests.

For the last inequality take the square matrix with rows
$r_i=u_i+u_{Ki}-u_{Zi}$. Each orbit $O$ of $C,N$ gives a left
dependency
$$
                  \sum_{Ki\in O}(r_{Ki}-r_i)=0.
$$
Indeed the terms $-u_i+u_{Zi}$ cancel since $C=KZK^{-1}$,
and $u_{K^2i}-u_{ZKi}$ cancel since $K=ZN$. In a combination
of these dependencies, coefficient zero at every row means
a function constant on $C,N$ orbits is invariant under $K$.
It is then constant everywhere, since $C,K$ generate $Z,K$.
Thus the square matrix has nullity at least $g-1$. Only $d-1$
pins follow, proving (1).

For a pass, the complementary edges of a spanning forest give
a generating set over the integers by the same incidence
relations. There are exactly $g-d$ of them, the rational rank.
Hence they freely generate the abelianization.

## Nonabelian recovery of deleted words

Suppose both orbit bounds are equalities. At any vertex of $D$
the words for the corresponding pair, say $C,M$, have the
property that any one follows from the others. Here is a direct
proof. Take the connected rotation on the $C$ and reversed $M$
cycles of that orbit with one edge per name. The words are the
vertex products, using inverse letters on the reversed side.
Use a spanning tree on these vertices. Starting from leaves
other than the vertex of the missing word, substitute one
tree letter using its vertex relator. This splices that cyclic
word into the adjacent word, since the two occurrences have
opposite signs. At the last vertex the remaining pairs of
inverse occurrences are noncrossing. Indeed the tree contractions
preserve the face count and the plane equality gives the maximum
number of face cycles for this single rotation. Two crossing pairs
would already lose two cycles by taking their switches first.
The remaining word therefore cancels freely. This proves the
assertion, also for $N,M$.

Keep only the words off a spanning forest of $D$. At each leaf
of the remaining forest the old list is already trivial and just
one $M$ word remains to be proved. Recover it as above and delete
the leaf edge. This proves the stated equivalence of normal
closures. If $g=d$, (1) forces both plane tests and a forest
even without a pass.

## What can survive in small excess

The same vertex argument gives a restriction on the actual
conjugacy classes in $G$. At a degree-one vertex the incident
word is trivial. At a degree-two vertex the two words are
conjugate inverses. More generally the product of suitably
ordered conjugates of all incident words is one. To see this
without any deletions, splice the **formal words** along the
same tree. Each splice forms a product of conjugates, ending
in the same freely cancelling word. The old factors vanish in
$G$.

Remove leaf edges and suppress degree-two chains. In a component
of cycle rank one at most one cyclic word survives up to inversion
and conjugacy. In a component of rank $k\ge2$, at most $3k-3$
remain, by the minimum degree three bound after suppression.
This also bounds the distinct first-return systems on any
permutation action of $G$, since conjugating or inverting a word
preserves its based first-return normal closure. In rank two the
possibilities after suppression are one vertex with two loops,
two vertices with three parallel edges or two looped vertices
joined by an edge. In the last case the joining word is a
commutator up to inversion and conjugation, by the product
relation at a looped vertex.

## An exact constraint on the sheet permutations

Take a passing base with $d=1$. Choose a transitive right permutation
action of $G$ on $n$ sheets. Lift $Y,Z,J$ without sheet changes.
Set
$$
               \widehat K(i,s)=(Ki,s\cdot u_i).
$$
The relations in $G$ give the lifted numerical square. The $K$
arrows and the coefficient orbits connect all $n$ sheets, since
the $u_i$ generate $G$. Write $\widehat g,\widehat a,\widehat b$
for the lifted orbit counts. Suppose the lifted test passes with
the $n-1$ tree pins. If $H$ is a point stabilizer of this action,
then
$$
 \begin{split}
   H_{\rm ab}&\simeq\mathbb Z^{\widehat g-n},\\
   \sum_{e\in E(D)} |w_e|_{\rm perm}
        &=2(na-\widehat a)=2(nb-\widehat b).                   \tag{3}
 \end{split}
$$
Here $|w_e|_{\rm perm}$ counts transposition length on the sheets.
Indeed the lifted group before the extra words is exactly $H$.
Its presentation has one arrow for each generator at each sheet
and one lift of each pure relation at each sheet, with a tree on
the sheets contracted. These are precisely the lifted square rows
and the pins. Apply (1) at $d=n$. For the second line, every $C$
and $N$ cycle lifts without loss by telescoping, while an $M$
cycle loses exactly $|w_e|_{\rm perm}$ cycles. The relative
permutations of $C,M$ and $N,M$ lift without sheet changes.
Subtract the two separate plane equalities upstairs from $n$
times those downstairs. The calculation holds separately above
each vertex of $D$, with $2(n-\text{number of lifted vertices})$
on that vertex's right side.

In particular if $G$ is free, it has rank $g-1$ by (1). The
Schreier rank of $H$ is $1+n(g-2)$, by removing a spanning tree
from the lifted basis graph. Consequently
$$
                         ng-\widehat g=n-1.                     \tag{4}
$$
In permutation language the sum of orbit losses for $C,N$ is
exactly one full cycle's transposition length, even when their
individual sheet actions have many orbits. The equalities in (3)
and (4) can be checked before any stabilizer word reduction.

[Checks of ranks, plane conditions, forest deletion and noncommuting words](verify_cubic_repair_budget.py)
