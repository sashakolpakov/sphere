# Generation and folding in the commutator mother

Use right actions, as in the [repeated comparison](repeating-a-comparison-at-an-arbitrary-permutation-in-the-commutator-mother.md)
in $F(T,B)$ with returns $B,T^e B^{-1},[T,B]$. Fix a transitive
pair $p,v$ on $m$ letters. Write
$$
 L=v^{-1}p,\quad q=Dp,\quad w=Dv,\quad \ell=c(L),\quad
 2h=m+2-c(p)-c(v)-\ell
$$
where $c$ counts cycles. The comparison group $G$ has generators
$x_i,y_i$. Its relators are the cycle products of $x$ on $p,v$,
of $y$ on $q,w$ and of $y_i x_{iD}^{-1}$ on $D$. We assume
$$
       \langle y_i\rangle=G,\qquad
       \langle\!\langle x_i\rangle\!\rangle=G.                 \tag{1}
$$

**Results.** The two pure groups on $x$ and on $y$ map isomorphically
onto $G$. In particular the comparison is a bijection of the
admissible lists over **every** coefficient group. This strengthens
uniqueness in just one direction and a test at the identity in
the other. If $L$ is a single cycle then, for an absolute $C$,
$$
          \#\{D\text{ satisfying (1) at }p,v\}\le C^m .        \tag{2}
$$
In fact in this case (1) is equivalent to the existence of a shortest
factorization of $D$ by successive mixed steps, with every merge
joining different components of the original cycles and preceding
transpositions on its bank. Neither the cycle
lengths of $D$ nor the defect $2h$ are bounded.

The qualification on $L$ in (2) matters. When $h=0$, $\ell$ can
grow linearly and the unrestricted [strict matching test](a-single-strict-matching-in-the-free-mother.md)
is still included in (1).

## Three graphs of the same rank

Put $k=m-c(D)$, $a=o(p,D)$ and $b=o(v,D)$, where $o$ denotes
the number of joint orbits. On the $k$-dimensional space of lists
with zero sum on every $D$ cycle, the $p,v$ cycle sums have zero
joint kernel over every field. Indeed take $y=0$ in (1). The
$q,w$ assertion follows by taking $x=0$. The ranks on the first
side are at most $c(p)-a$ and $c(v)-b$, since the sums on each
orbit vanish. The second side has the same orbit counts. Hence
$$
 c(p)+c(v),\ c(q)+c(w)\ \ge k+a+b.
$$
But $c(p)+c(q)\le k+2a$ and $c(v)+c(w)\le k+2b$ by the
cycle inequalities. Thus all four inequalities are equalities.
Also $q,w$ act transitively together. If $f$ is constant on
their orbits then $f_{ip}=f_{iv}=f_{iD^{-1}}$. The differences
$f_i-f_{ip}$ sum to zero on $p,v,D$, forcing $f$ constant.

Construct connected bipartite graphs as follows.

* $X$ has vertices the cycles of $p,v$ and an edge $i$ for each site.
* $Y$ does the same for $q,w$.
* $\Gamma$ has vertices the $(p,D)$ and $(v,D)$ orbits with an
  edge $[i]$ for each $D$ cycle. Both other graphs map to it
  by $i\mapsto[i]$.

Orient edges from the first to the second bank. Write $F_J$ for
the free group of reduced based walks on a graph $J$. All three
ranks are
$$
              r=m+1-c(p)-c(v)=c(D)+1-a-b=2h+\ell-1 .
$$
Both graph maps induce integral isomorphisms on abelianizations.
A circulation mapping to zero is an edge list with zero cycle
sums on the two vertex banks and on $D$. This vanishes over every
field, as just proved. Thus both square determinants are units.

On $X$ read a step from $j$ to $jL$ as edge $jv^{-1}$ backwards
then edge $jL$ forwards. On $Y$ use $jw^{-1}$ backwards then
$jL$ forwards. These walks agree edge for edge in $\Gamma$, since
$w^{-1}=v^{-1}D^{-1}$. For $J=X,Y,\Gamma$ write $H_J$ for $F_J$
modulo the $\ell$ walk words, one per $L$ cycle, transported to the
base by arbitrary paths. The two graph maps carry these relators
to the same relators up to conjugacy.

## Recovering the comparison group

Pin a tree of $\Gamma$ and let $c_i$ be its directed edge letters
(constant on $D$ cycles, one on tree edges). Pick one site on
each $L$ cycle, including a base site $j_*$ on one of them.
Choose $b_j$ freely on these sites except $b_{j_*}=1$, then put
$$
 b_{ip}^{-1}=b_{iv}^{-1}c_i^{-1}c_{ip},\qquad a_i=c_i b_i .
                                                               \tag{3}
$$
Consistency is precisely the walk words in $\Gamma$. Set
$$
 x_i=b_i^{-1}b_{iv}=a_i^{-1}a_{ip},\qquad
 y_i=b_i^{-1}b_{iw}=a_i^{-1}a_{iq}.
$$
These identities follow from (3) at $i$ and $iD$. The comparison
label $z_i=y_i x_{iD}^{-1}$ is both $b_i^{-1}b_{iD}$ and
$a_i^{-1}a_{iD}$.

Conversely, the cycle equalities on $(D,p)$ give potentials
$a$ for $z,x$ by [minimal product elimination](two-minimal-permutation-products-in-the-quaternion-action.md#eliminating-each-tour)
applied to $D,p,q^{-1}$ on each orbit. Likewise obtain $b$ for
$z,x$ on $D,v,w^{-1}$. Then $a_i b_i^{-1}$ is constant on $D$
cycles. The independent left multipliers per orbit are fixed
uniquely by the tree pins and $b_{j_*}=1$. This proves the
presentation
$$
                     G\simeq H_\Gamma * F_{\ell-1}.             \tag{4}
$$
The same computation with identity comparison gives the pure
groups as $H_X* F_{\ell-1}$ and $H_Y* F_{\ell-1}$.

Here are details of the induced maps in (4), since a free factor
cannot just be discarded in a generation argument. For $Y$ choose
a path $P_j$ from the base vertex (the $w$ cycle of $j_*$) to
the $w$ cycle of each chosen site, trivial at $j_*$. Extend these
paths by the walk steps along $L$. Write $b_i^{-1}=t_Z P_i$
for $i$ in cycle $Z$, evaluating paths in $\Gamma$ by the pinned
letters. This changes the free generators to $t_Z$ with the base
one trivial. Then
$$
               y_i=t_{Z(i)} (P_i P_{iw}^{-1}) t_{Z(iw)}^{-1}.
$$
The middle word is the image of a based loop in $Y$. The identical
formula in $Y$ itself presents the pure $y$ group, by using its
own tree pins in (3). Thus the map of the pure group is exactly
the free product of $H_Y\to H_\Gamma$ with the identity on the
$t_Z$. The same argument works for $X$ with its own choice of
the free generators. In particular $H_Y\to H_\Gamma$ is onto.

## The two maps after imposing the walks

We show that
$$
                     H_X\longrightarrow H_\Gamma
                     \longleftarrow H_Y                       \tag{5}
$$
are both isomorphisms. First, either arrow induces isomorphisms on
all quotients by terms of the lower central series. Indeed the
free-group maps are invertible on abelianizations. Lift the inverse
integral matrix to a map back on generators. Each composite induces
the identity on every successive lower central quotient, by
multilinearity of commutators there. Induct on the nilpotency class
by central extensions. In these free nilpotent groups the normal
closures of the walk lists correspond exactly, so the assertion
descends to (5).

For $J=X,Y$ we have
$$
 H_J \cong \Pi_h =
 \langle a_1,b_1,\ldots,a_h,b_h\mid R=\prod_{j=1}^h[a_j,b_j]=1\rangle ,
 \qquad [a,b]=aba^{-1}b^{-1}.                                  \tag{6}
$$
Here is the word reduction for multiple walks. Every edge occurs
once each way. On the signed symbols write $C$ for the successor
within a walk and $\iota$ for reversal. The cycles of $C\iota$
are the vertices, with orders $p,v^{-1}$ or $q,w^{-1}$ up to
the designation of the two signs. Delete the letters of a spanning
tree. Each deletion joins two vertex cycles, leaving one in total.
The graph on walk words joined by remaining opposite pairs is
connected. Before deletion this follows since $C,\iota$ are
jointly transitive. Any cut supported only on deleted edges would
give a nonzero circulation on the tree by summing the walks on one
side of the cut. Now take a tree on the words. Each of its edges
eliminates a generator occurring once in each of two different
words, splicing those words into one. This just bypasses the two
removed symbols in the vertex order $C\iota$. The final word
uses $r-(\ell-1)=2h$ letters once each way with a single vertex
order if nonempty. Apply the [free basis reduction](unique-continuation-for-equal-defect-jumps-in-the-mother.md#reducing-the-boundary-by-free-word-operations)
to get (6).

The groups (6) are residually nilpotent, by the [word proof via a
cyclic subgroup and free-group substitutions](unique-continuation-for-equal-defect-jumps-in-the-mother.md#why-existence-follows).
Thus both maps in (5) are injective. The map from $Y$ was already
onto, so it remains to show that an endomorphism of $\Pi_h$
invertible on abelianization is onto. The cases $h=0,1$ are immediate.

Lift the images of the generators to words in the free group on the
displayed basis. Then the image of $R$ is a product of conjugates of
$R^{\pm1}$. The sum $d$ of their signs is $\pm1$. Indeed modulo
third commutators the element $R$ corresponds to
$\sum_j a_j\wedge b_j$ in the exterior square of the abelianization.
This vector is primitive and so is its image under the exterior square
of an integral automorphism. The latter is $d$ times that same vector.

Let $U$ be the image of the endomorphism. Read the product in the
Schreier graph of $U\backslash\Pi_h$ from the coset $U$. The left
side is a product of commutators of loops there and has zero signed
edge counts. On the right let $s(z)$ count with signs the conjugate
relators read at each coset $z$. The sum of their edge counts
vanishes, $s$ has finite support and $\sum_z s(z)=d$.
Write $P$ for the prefix of $R$ before a pair $[a,b]$. Equating
the counts at each positive $a$ edge and each positive $b$ edge
shows $s$ is invariant under right multiplication by
$$
             Paba^{-1}P^{-1},\qquad P[a,b]a^{-1}P^{-1}.
$$
Indeed the two starts of an oriented $a$ edge in $R$ are at
prefixes $P$ and $Paba^{-1}$, and those for $b$ at $Pa$ and
$P[a,b]$. These elements generate the whole group. Without the
outer conjugation they are $u=aba^{-1}$ and $v=u b^{-1}a^{-1}$,
so $v^{-1}u=ab$ and $u^{-1}ab=a$. Induct over the pairs to
remove the prefixes. Therefore $s$ is constant and its total
$\pm1$ forces a single coset. This proves (5) and, by (4),
the asserted bijection.

## One cycle

For $\ell=1$ the argument is the [single-word lifting theorem](unique-continuation-for-equal-defect-jumps-in-the-mother.md#two-group-theorems-and-a-coset-calculation)
in the present coordinates. Indeed $F_X,F_\Gamma$ have rank $2h$
and the one relator of $F_\Gamma$ is the exact image of the one
relator of $F_X$. By (5) the induced map of quotients is an
isomorphism. The cited argument using Nielsen equivalence and
Magnus's theorem gives a free basis of $F_\Gamma$ in which that
image is a standard product of commutators. Since it is a
commutator product in the image subgroup, its two traversals
of each generator in the subgroup's coset action coincide up
to direction. This forces every generator to fix the base coset,
so $F_X\to F_\Gamma$ is onto.

The [folding argument](coding-shortest-paths-of-constant-defect-in-the-mother.md#an-elementary-sufficient-condition-for-factorization)
now applies directly. In rightmost-first function notation there
take $A=p$, $B=q$, $H=L^{-1}$. The second bank is $v,w$,
and $T=B^{-1}A$ there has the cycles of $D^{-1}$. Thus we get
a shortest sequence of mixed transpositions. Conversely, a
shortest mixed sequence gives the two cycle equalities for the
comparison whenever the coarse merges join distinct components.
Indeed in each bank the final count is the initial count plus
$k$ minus twice the number of coarse joins. Under these equalities,
[minimum-path interpolation](double-cosets-along-permutation-paths-in-the-mother.md)
identifies the comparison with the sequence of steps, each bijective
on lists. For a passing comparison the coarse condition follows
from the same count since every coarse join is a merge. The [chain count](tight-chains-of-prefixes-in-the-free-mother.md#the-two-merge-forests-and-the-layers)
applies since the merges in that sequence join distinct coarse
components. This proves (2).

## Several cycles and an affine action

Here is a counting consequence for **all** $\ell$. First assume
$D$ is an involution, allowing fixed points. On the $\ell$ cycles
of $L$ join the cycle of $i$ to that of $iv$ for every fixed
point $i$ of $D$. Let $s$ be the number of components, including
isolated vertices. For fixed $p,v$ the count with $s\le t$ is
at most
$$
                         C_1^m(t-1)! .                          \tag{7}
$$
Thus $s=O(m/\log(2m))$ gives an exponential bound even if $L$
has linearly many cycles.

Let $W$ be the matrix of exponent sums of the walk words in
the edges of $\Gamma$, **including** the tree edges. The column
of a $D$ cycle $Z$ is
$$
                  \sum_{i\in Z}(\mathbf e_{[i]_L}
                                      -\mathbf e_{[iv]_L}).
$$
The rank is $\ell-1$ by the integral cycle isomorphism above
and the independent walk words after dropping one. Equivalently
in $X$ the columns before projection are the incidence vectors
of the connected graph on walks. The fixed columns have rank
$\ell-s$. Choose a column basis by taking fixed columns first.
Exactly $s-1$ moving columns are selected. Call this set $F$.

Give each directed $\Gamma$ edge $e$ a nonzero complex weight
$z_e$. Require product one on the walks, inverting on a reverse
traversal. Arbitrary nonzero weights on columns outside the basis
extend to such weights. Choose logarithms there, solve the linear
equations $W\log z=0$ on the basis columns and exponentiate.

Draw a graph with the $q$ cycles as vertices and the moving pairs
of $D$ as edges, and similarly on $w$. Orient each pair by the
same site order on the two banks. Let $A,B$ be the corresponding
incidence matrices with one vertex row dropped per component.
For any compatible weights
$$
                   M(z)=\begin{bmatrix} A\\
                         B\,\mathrm{diag}(z_e)
                         \end{bmatrix}
$$
is invertible, using just the moving edges in the diagonal.
It is square by the cycle equalities. A left null vector gives
potentials $a$ on $q$ vertices and $-b$ on $w$ vertices with
the deleted entries zero. Thus
$$
                    a_i-z_{[i]}b_i=d_{[i]}
$$
is constant on each $D$ cycle. Assign the affine permutation
$t\mapsto z_e t+d_e$ to the **backwards** traversal of edge $e$
in $\Gamma$. The potentials propagate on $Y$. Every prescribed
walk is the identity affine map, since its slope is one and it
fixes its initial potential. By generation in (5) every based
loop of $\Gamma$ fixes the base potential. Propagating from
there gives well-defined potentials on $\Gamma$. They pull back
to the original ones on $Y$ and are zero by the deleted rows.

Now every nonempty set $E$ of moving pairs disjoint from $F$
has a bridge in at least one of its two graphs on $q,w$. Otherwise
choose complex circulations $x,y$ on these graphs, nonzero at
every edge of $E$ and zero elsewhere. Such circulations exist
since finitely many proper coordinate hyperplanes cannot cover
the cycle space. Set $z_e=y_e/x_e$ on $E$ and extend the weights.
Then $M(z)x=0$, a contradiction.

Read the pairs in $F$ first. While pairs remain choose a bridge
as above among those remaining. This step splits on at least one
bank. Indeed in reverse order from $q,w$, all other remaining
pairs on that bank precede this bridge. Its ends are still in
different components, hence it merges in reverse. Thus all steps
merging twice belong to $F$. This is the [bridge test](hitting-simultaneously-bridgeless-sets-in-a-strict-matching.md)
with a common hitting set furnished by the affine action.

By the cycle equalities, on either bank in any order the merges
are exactly the joins of different coarse components. Every
coarse join must merge, and the final count forces equality of
their numbers. Apply the [sorting argument](sorting-double-merges-in-the-free-mother.md)
to put double merges first, mixed steps next and double splits
last. In this instance pairs commute, so the initial block
remains a subset of $F$. Supply its sites and their pairing.
For $j$ such pairs there are at most $2^m 2^j j!$ choices.
The middle product has exponential inventory by the chain bound,
and the final splits give a noncrossing choice in the current
first permutation. This proves (7).

## Extending the factorial bound to arbitrary comparisons

For arbitrary $D$ use the same $s$ and put
$$
             b_D=\sum_{Z\text{ cycle of }D}\max(0,|Z|-2).
$$
At fixed $p,v$ there are at most $C_2^m t!$ choices satisfying
(1) and $s-1+b_D\le t$.

Expand each cycle $(i_1,\ldots,i_d)$ of length at least two to
the path of pairs joining consecutive sites, with two consecutive
copies of each internal site in both $p$ and $v$. Use the copy
for the next neighbour first and that for the preceding neighbour
second. Keep the fixed sites. Write hats for the resulting data.
There are $m+b_D$ sites, and $\widehat D$ is an involution.
The first returns of $\widehat q,\widehat w$ to first copies are
$q,w$. Indeed from $i_j$ with $j<d$ the crossing goes to the
last copy at $i_{j+1}$, while from $i_d$ the successive crossings
descend the entire path. No cycle avoids first copies. The new
$\widehat L$ acts as $L$ on first copies and fixes all the others.
Thus the parameter in (7) is $s+b_D$.

To justify using (7), the equalities and the generation on walks
suffice. Both vertex counts and the joint orbit partitions on
the two banks are preserved on collapsing copies, and
$|\widehat D|=|D|$ in transposition length. In $\widehat\Gamma$
each old moving edge becomes a parallel set of $d-1$ edges.
The walk at a new singleton of $\widehat L$ reads one such edge
backwards and the next forwards. These relations identify all
parallel copies. The old walks project exactly to the old words,
so $H_{\widehat\Gamma}\cong H_\Gamma$. Moreover the first copies
in $\widehat Y$ already give the old graph $Y$, by the first
return calculation. Hence its image generates, as required.
The pivot rank also follows directly from the $b_D$ independent
differences and the old walk rank. Specifying the sites to
duplicate costs at most $2^m$. Recover $D$ by the first return
and the known $p$. This proves the stated bound.

[Checks](verify_generation_folds.py) compare both ordered projections,
the expanded returns, the ranks, and recovery in both directions
from column bases. On small inputs they also compare the numbers
of assignments in the symmetric group on three letters before and
after imposing the comparison.
