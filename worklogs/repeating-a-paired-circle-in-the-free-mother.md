# Repeating a paired circle in the free mother

Take one block of the [paired chord test](arbitrary-paired-noncrossing-chords-in-the-mother.md)
with $k\ge1$ red chords and $k$ blue chords. Keep the orientations,
a bijection of the two colours, and a cut before the first mark $t_0$.
In $n$ consecutive copies of this block allow arbitrary permutations
$\pi_i$ of the copies. The red chord of type $i$ in copy $s$ is
paired to the blue chord of type $i$ in copy $\pi_i s$. Chord
endpoints themselves stay together in their original block.

We reduce **all** successful choices in this family to ordinary
actions of a free mother with a specified full return. In particular
some copies can stay separate in the permutation action even though
the order of the $4kn$ marks is a single cycle.

## The test and count

Use the base permutations
$$
 H=\text{full block order},\qquad
 P=\prod_i(p_i\ w_i\ u_i\ q_i),\qquad D=P H .
$$
Permutations compose rightmost first. Write $R,B$ for the red and
blue chord flips respectively, each fixing the other colour.
Make a word $W_v$ for each cycle $v$ of $D$. Read the marks in
forward $D$ order, using the following letters of $F(a_1,\ldots,a_k)$.
$$
       p_i,u_i\longmapsto a_i^{-1},\qquad
       w_i,q_i\longmapsto a_i .
$$
Words act by traversing the displayed letters from left to right.
For the cycle $*$ through $P t_0$, **start with** $P t_0$. Thus the
first letter is the one read immediately after the cut.

Write $T_j$ for the number of rooted transitive degree-$j$ actions
of this free group, up to renaming, with $W_*$ full and with
trivial [ordinary group](sheet-tree-normalization-in-the-free-mother.md).
This is the point stabilizer modulo all based first returns of the
$W_v$. There are no extra single-letter returns.

If the block fails either paired chord test, no repetition succeeds.
For a successful block the exact number of successful tuples on the
$n$ fixed copies is
$$
             \sum_{\mathcal P\in\mathrm{NC}(n)}
                    \prod_{J\in\mathcal P}T_{|J|}.                 \tag{1}
$$
Here the partition is noncrossing in the order $L=(1\ \cdots\ n)$.
More precisely its parts are the orbits of $\langle\pi_i\rangle$,
and on each part $J$ the return $W_*$ is the **inverse** of the order
induced by $L$. With the least element of $J$ as root this specifies
the names of every sheet in a rooted action uniquely. Different
tuples give different pairings of the marked input.

Thus the normalized logarithm is unbounded in this family exactly
when $\log T_j/(kj)$ is unbounded among the corresponding blocks
and positive counts. For the forward implication use
$|\mathrm{NC}(n)|\le4^n$ and $\sum_J |J|=n$. In the other direction
use the one-part partition. The paired chord transfer spends
$16kn+4$ tetrahedra. The formula alone gives no unbounded rate.

## Keep the copies separate first

Use tildes for the lifted pairings
$$
 \widetilde P=\prod_{i,s}
   (p_{i,s}\ w_{i,\pi_i s}\ u_{i,s}\ q_{i,\pi_i s}),\qquad
 \widetilde M=\prod(p\ w)(q\ u),\qquad
 \widetilde N=\prod(p\ q)(u\ w),
$$
where the last two products use these same quadruples. Let $H_0$
be $n$ separate copies of $H$ and $H_1$ the joined order. Write
$D_j=\widetilde P H_j$ for $j=0,1$. The red group test is identical
for $H_0,H_1$. The red running product resets to the identity at
each cut, and the two ends $w,q$ of a blue chord are always in the
same copy. Relative values between these ends use just this copy.
Assigning the same value to each copy of a red letter gives a
surjection of the repeated group onto the base group.

We need a component fact for the separate orders. Suppose the
repeated red group is trivial. Then the components of
$\langle\widetilde M,D_0\rangle$ and
$\langle\widetilde N,D_0\rangle$ coincide, and are exactly the
unions of whole copies on each orbit of $\langle\pi_i\rangle$.

Indeed let $h$ be rational values constant on $D_0$-cycles satisfying
$$
                      h_p-h_w=h_q-h_u
$$
for each quadruple. This includes every function constant on either
one of the two component partitions. With $h_t$ the value after $t$,
the previous value is $h_{\widetilde P t}$. Thus the increments at
$p,u$ are $z,-z$ with $z=h_p-h_w$, and those at $q,w$ are $b,-b$
with $b=h_q-h_p$. Add the increments in each copy separately,
starting with an arbitrary constant. Summing from $w$ through
the marks strictly before $q$, excluding $w$ itself, gives
$h_p-h_w=z$. Intervening blue pairs cancel. Similarly the sum on
the open interval $(p,u)$ is $h_q-h_p=b$ and intervening red pairs
cancel. Hence $z=Cz$ and $b=C^\top b$, where $C$ is the matrix
of signed red crossings on the open blue intervals. The transpose
identity holds on the joined order by the four-mark cyclic order
identity, and separating the copies does not change either matrix.

The red test makes $I-C$ invertible over the rationals, so both
sets of increments vanish. In particular $h$ is constant on each
whole copy. All such functions on either component partition
are therefore constant across $H_0$ and $\widetilde P=D_0H_0^{-1}$.
These steps generate the stated partition, and neither matching
nor $D_0$ leaves its parts. This proves the component fact, also
for the base with $n=1$.

## Counting the cycles at the cut

Write $c$ for cycle count and $|A|=n-c(A)$ for transposition
length on the copies. For a successful repetition the base red
group is trivial. Thus $N,D$ are transitive together on the base,
where $N=\prod(p\ q)(u\ w)$. Since $ND=RH$ has $k+1$ cycles by
noncrossing, the permutation Euler inequality gives $c(D)\le k+1$.
Every $D$-cycle gives at most $n$ cycles in $D_1$, so
$c(D_1)=kn+1$ forces $c(D)=k+1$. This proves necessity of the
entire base test.

Let $\Gamma_v$ be the action of $W_v$ when $a_i$ acts by $\pi_i$.
At each step of $D_0$ the new mark is the target of
$\widetilde P$ and its type gives exactly the letter traversed.
For $D_1$ the only change is to apply $L$ before the first step on
$*$. Thus its new return is $\Gamma_* L$. Put
$$
  \delta=\sum_{v\ne *}|\Gamma_v|,\qquad r=|\Gamma_*|,\qquad
  o=\#\text{orbits of }\langle\pi_i\rangle .
$$
Then
$$
 c(D_0)=(k+1)n-\delta-r,\qquad
 c(D_1)=(k+1)n-\delta-|\Gamma_* L|.                            \tag{2}
$$
In particular a successful repetition gives
$\delta+|\Gamma_* L|=n-1$, so $\delta\le r$ by the triangle
inequality. Also $r\le n-o$ since $\Gamma_*$ preserves each orbit.

By the component fact and $\widetilde N D_0=\widetilde R H_0$,
where $\widetilde R$ is the red flip in each copy, Euler gives
$$
               c(D_0)+2kn+(k+1)n\le4kn+2o .
$$
Consequently
$$
                 2(n-o)\le\delta+r\le2r\le2(n-o).             \tag{3}
$$
All inequalities are equalities. Each $\widetilde N,D_0$ component
is plane and $\Gamma_*$ is full on each orbit. Furthermore
$|\Gamma_*^{-1}|+|\Gamma_* L|=n-1$, so $\Gamma_*^{-1}$ is a
noncrossing prefix of $L$. To see the order convention, factor
$L$ minimally into transpositions with $\Gamma_*^{-1}$ as a prefix.
Reading backwards from $L$, each removed transposition splits one
cycle into two consecutive arcs in its current order. This gives
the induced forward order on each part and a noncrossing partition.
Conversely such a partition is obtained by splitting off interval
parts in succession. This also proves the converse length equality.

## The group on a single orbit

Take a transitive tuple on $j$ copies of a successful block with
$\Gamma_*$ full. The lifted pair $\widetilde N,D_0$ is connected.
Indeed it projects to the connected base pair and one lifted
$D$-cycle already contains every sheet above any of its marks.
Euler gives
$$
                      c(D_0)\le(k-1)j+2                        \tag{4}
$$
with even slack. If the ordinary group is trivial, the reverse
bound $c(D_0)\ge(k-1)j+1$ follows by abelianization. The Schreier
graph has $kj$ arrows and $j$ vertices, and there is one cyclic
relator per lifted $D$-cycle. Hence (4) is an equality and the
pair is plane. In the other direction, (3) already gives this
planarity for every orbit of a successful repetition.

We now prove equivalence of the two group tests whenever this pair
is connected and plane. Give the arrow $s\to\pi_i s$ the group
label $d_{i,s}$, multiplying in traversal order. At the four
lifted marks assign
$$
               d_w=d_q=d_{i,s},\qquad d_p=d_u=d_{i,s}^{-1}.
$$
The ordinary first returns ask exactly for ordered product one of
$d_t$ on each $D_0$-cycle. Labels are inverse on
$\widetilde N$-mates.

For such inverse labels the return equations are equivalent to
the existence of potentials $g$ on the cycles of $\widetilde N D_0$
with
$$
                     d_t=g_{\widetilde N t}^{-1}g_t.            \tag{5}
$$
Here a subscript denotes the potential of the cycle through that
mark. For clarity, use a graph with one vertex for each cycle of
$\widetilde N D_0$ and a directed traversal of an edge for each
$t$, from the vertex of $\widetilde N t$ to that of $t$. The mate
is the reverse traversal. The $D_0$ cycles are closed walks in
this graph since $\widetilde N D_0 t$ and $t$ have the same vertex.
The graph is connected and each edge occurs twice with opposite
directions. Choose a tree and make its labels one by changes at
vertices. The remaining edges, viewed as links between the
$D_0$-cycles using them, form a tree on these walks. In fact a
nonempty proper cut of the walks uses some edge by transitivity.
The crossing edges have even degree at every vertex of the first
graph by summing the selected walks modulo two, so they cannot
all lie in its tree. This proves connectivity of the remaining
links. Their number is exactly $c(D_0)-1$ by Euler equality.
Peeling leaves makes every remaining label one. Undo the changes
to get (5), and conversely (5) telescopes. This argument permits
loops and repeated incidences in the original graphs.

The cycles of $\widetilde N D_0=\widetilde R H_0$ are the sectors
of the red tree in each copy. Write $m_t=g_t^{-1}$. At a red mark
$p$ the value before it is $m_u$ and after it is $m_p$, with the
opposite jump at $u$. At a blue mark $m$ is unchanged. The remaining
constraint $d_p=d_u$ is
$$
             g_q^{-1}g_p=g_w^{-1}g_u
      \quad\Longleftrightarrow\quad
             m_u^{-1}m_p=m_w^{-1}m_q.                           \tag{6}
$$
Thus $z_{i,s}=m_u^{-1}m_p$ solves exactly the repeated red equations.
Conversely any solution gives these potentials by its red running
products, with an independent left factor in each copy. Noncrossing
makes the running product constant on each red sector. Equation (6)
then defines the ordinary labels by (5).

All $z$ are one exactly when $m$ is constant on each copy. This
is precisely the condition that the ordinary arrow labels can be
made one by sheet changes. Indeed if $m$ has these constant values
$c_s$, then $d_{i,s}=c_s c_{\pi_i s}^{-1}$. Conversely these labels
are realized by these constant potentials, and solutions $g$ of
(5) are unique up to one common left factor by connectivity.
Testing the two conditions in arbitrary groups, in particular the
groups defined by the presentations themselves, proves equivalence.

Finally, given the choices in (1), take their disjoint union.
The separate red equations involve no other parts, so the full
red group is trivial. Equality in (4) on every part gives
$c(D_0)=(k-1)n+2o$. The prefix equality gives
$r=n-o$ and $|\Gamma_* L|=o-1$. Equation (2) now yields
$c(D_1)=kn+1$, completing the inverse.

[Checks of the cut, orientations, components and group substitutions](verify_repeating_paired_circle.py)
