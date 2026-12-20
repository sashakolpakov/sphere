# Two rotations on the free fibre of the modular mother

Use the index-twelve stabilizer $F(x_0,x_1,x_2)$ in
$M=C_2*C_3$ from the [free fibre calculation](a-free-fibre-on-the-twelve-modular-blocks.md).
Take a transitive triple $X_0,X_1,X_2$ on $n$ names. All indices
below are cyclic modulo three. Use rightmost composition. Set
$$
 \begin{aligned}
 T_i&=X_iX_{i-1},\\
 R_i&=T_i X_{i+1}T_i^{-1},&
 S_{i-1}&=T_i^{-1}X_{i+1}T_i ,\\
 L_i&=R_i R_{i+1}R_{i-1},&
 V_i&=S_i S_{i+1}S_{i-1}.
 \end{aligned}
$$
Use the same expressions as words in the free generators. The
group $W$ is the point stabilizer after imposing every first
return of $x_0,x_1,x_2,L_0$ with access paths. Call
$\delta=\dim_{\mathbb F_2}\operatorname{Hom}(W,\mathbb F_2)$.
Write $o_R,o_S$ for the orbit counts of the two triples and $c$
for permutation cycle count.

There are two independent rotation tests. More precisely, put
$$
 f=\sum_i c(X_i)+c(L_0),\qquad
 2g_R=2n+2o_R-f,\quad 2g_S=2n+2o_S-f .
$$
Then
$$
             \delta\ge g_R+g_S,\qquad g_R,g_S\ge0 .               \tag{1}
$$
Thus binary rank alone forces plane equality in **both** triples,
even on disconnected inputs to the rotation tests, and
$o_R=o_S=o$. This strengthens the single-triple inequality
$2g_R\le o_R-1$.

## The long returns already connect the two orbit partitions

Write $P_i=T_i X_{i+1}$. Direct cancellation gives
$$
 P_{i+1}=X_{i+1}T_i=T_i S_{i-1}=R_{i+1}T_{i+1},\qquad
             L_{i+1} T_i=T_i V_{i-1}.                              \tag{2}
$$
In particular the $V$ returns are the same long returns up to
access. Both triples have the same $f$ since the individual
generators are conjugates of the $X_i$. Both $g$ values are
nonnegative integers by the permutation Euler inequality on
each orbit, using the three generators followed by the inverse
product.

Form a bipartite graph with the $R$ orbits and the $S$ orbits
as vertices. Each cycle of $V_2$ gives one edge from its $S$
orbit to the $R$ orbit of its image under $T_0$. This pairs the
long returns by (2). The graph is connected for **every**
transitive input, without a rank condition.

Indeed suppose functions $a,b$ constant on $R,S$ orbits
respectively agree along these edges. Then $aT_0=b$. By (2)
and invariance we also have $aT_i=b$ for every $i$. But
$$
                 bX_{i+1}=aT_iX_{i+1}=aR_iT_i=b.
$$
Transitivity forces one common constant. This proves connectedness,
and gives $c(L_0)\ge o_R+o_S-1$.

## Two sets of dependencies

Take $f$ columns of binary circuit incidences on the free Schreier
graph, after choosing a tree. There are $2n+1$ rows. For each $R$
orbit sum the columns from the three $R_i$ cycle systems in that
orbit and from $L_0$ there. This vanishes because both parts use
each $R_i$ arrow once. This is a dependence on the original
columns. Passing to a conjugate generator bijects the cycles and
only changes access paths, which cancel in binary incidence.
There are $o_R$ independent such sums, by disjoint support.
The $S$ triple gives another $o_S$ by the same argument.

On the long columns the two spaces restrict injectively, with
intersection exactly the constants by the connected graph above.
On all columns the all-ones vector belongs to both. Hence the rank
is at most $f-o_R-o_S+1$. Subtracting from $2n+1$ gives (1).

There is a nonabelian consequence when $\delta=0$. One can
discard the returns of **any spanning tree of the long-return
graph**, keeping all pure returns. The remaining returns imply
the discarded ones over every group. At a leaf orbit, all but
one of its face equations hold after the individual cycles
have been imposed. As the rotation is plane, one missing face
follows by tree elimination. In detail, replace each generator
cycle by a star using its return relation. Normalize an ordinary
tree to one, and peel the complementary tree on faces towards
the missing face. Now remove that leaf orbit and continue. This
leaves
$$
                h=c(L_0)-2o+1=2n+1-\sum_i c(X_i)
$$
long relators, the precise rank after imposing the pure returns.

## One bijection between two unlabelled triples

Give the $R$ and $S$ actions on independently named sets $A,B$.
The missing datum is a bijection $D_0:B\to A$ conjugating $V_2$
to $L_1$. Starting there, use
$$
 D_{i+1}=R_{i+1}^{-1}D_i S_{i-1},\qquad
 B_{i+1}=D_i S_{i-1}D_i^{-1},\qquad
 H_i=D_i^{-1}B_iB_{i-1}.                                          \tag{3}
$$
The $B_i$ here are permutations on $A$. The conjugacy is exactly
the condition that the recursion closes at $D_3=D_0$. The
remaining conditions are
$$
               H_0=H_1=H_2,\qquad
                  \langle B_0,B_1,B_2\rangle\text{ transitive}.    \tag{4}
$$
They are necessary and sufficient. For an original triple let
$H:A\to B$ be the common renaming and take $D_i=T_iH^{-1}$.
Then (2) gives (3) and $B_i=X_i$ in the first labelling.
Conversely put $H=H_i$. Then $D_i H=B_i B_{i-1}$ and
$$
                 R_{i+1}D_{i+1} H=B_{i+1}D_i H .
$$
These recover the three prescribed $R$ conjugates, while the
second definition in (3) gives the prescribed $S$ conjugates
in the other labelling. Thus a registration recovers the triple,
including the correspondence between its two sets of names.

If both rotation equalities hold, put one variable on each of the
$h$ long cycles outside a spanning tree of the bipartite graph.
Give every $D_0$ arrow on such a cycle that variable and use the
identity on the tree cycles. Keep $R,S$ bare, evaluate (3) on
labelled permutations and impose equality of the three $H_i$ labels
at every input. **This presents $W$.**

Indeed start with labels on the $X_i$ satisfying all returns,
up to changes of gauge fixing one name. Allow an independent
second copy of the names linked by the bijection $H$. Adding
a new vertex and one arrow to it for each name changes no
based loop group. One may set these $H$ labels to one to
recover the original description. Alternatively, by the plane
equalities and the return relations, gauge the $R$ arrows on the
first copy and the $S$ arrows on the second to one separately
on each orbit. Each leaves one choice of constant gauge. With
these arrows bare, (2) makes the labels on $D_0$ constant along
each $V_2$ cycle. Use the residual gauges to set all tree
labels to one. Fixing one original name removes the final common
gauge. Conversely the reversible identities (3) and (4) work for
labelled bijections. They recover the $B_i,H$ with precisely the
prescribed bare rotations, which imply the returns. All changes
use only products and inverses, so the presentations are equivalent.

## Counting by the lengths left after choosing a tree

For a spanning tree let $h_j$ be the number of unused long cycles
of length $j$. Among inputs admitting this profile and passing
binary rank the number up to simultaneous conjugation is at most
$$
                             C^n\prod_{j\ge1} h_j! .               \tag{5}
$$
To prove it, encode the rooted plane components of the two triples.
Each has a linear-bit code, using the incidence rotation of sites
against generator cycles, a rooted ordered tree and noncrossing
remaining pairs. The three incidence types have constant cost.
Mark long cycles as parent, child or outside the tree. Root the
first component at any site. Encode the others in depth-first
order by the first appearances of the outgoing child cycles in
the rooted code. Root each next component at the partner of the
first available name on the corresponding parent cycle. This
specifies the tree pairs and phases without naming components.
The other cycles are paired by length, at the displayed factorial
cost. Choosing the phase of each such pairing costs at most
$\prod_j j^{h_j}\le 2^n$. Equations (3) recover the input.

One can choose a tree separately for each triple and sum over
profiles at exponential cost by $\sum j h_j\le n$. Thus any
divergent rate in this family requires even the **minimum**
over trees of $\sum_j h_j\log(1+h_j)/n$ to be unbounded along
a subsequence. In particular an arbitrarily large number of
long returns spent connecting the orbits is free in (5).

[Checks of the free words, both rotations, defects and inverse](verify_two_free_fibre_rotations.py)

## Exactly $h$ words of length at most ten

There is an independent choice of a second tree. This extends
the [tree deletion for two generators](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md#delete-any-tree-of-relations)
to the three-generator system with any orbit counts.

For each $a\in A$ draw an edge $(i,a)$ from $a$ to the cycle of
$B_{i-1}$ containing $a$, distinguishing the three types. This
graph is connected by (4). Put on the edge the equation that
the $H_i$ and $H_{i+1}$ arrows from $a$ have the same label.
Keep just the equations **outside any spanning tree**.
There are
$$
                 3n-(n+\textstyle\sum_i c(X_i)-1)=h
$$
of them. Each $D_i$ step has one label by the first recursion in
(3). Each $B_i$ uses two such steps and each $H_i$ uses five,
so every retained word has length at most ten.

For the proof, put $C_{i-1}=D_{i+1}^{-1}R_{i+1}D_{i+1}$ in the
labelled permutations. We have
$$
                        H_{i+1} B_{i-1}= C_{i-1} H_i .
$$
Indeed $B_{i+1} D_i=R_{i+1}D_{i+1}$ by (3), and
$D_i H_i=B_i B_{i-1}$. Both $B_{i-1}$ and $C_{i-1}$ have
identity product along each cycle, by conjugacy to bare arrows.
If $u_a,v_a$ are the $H_i,H_{i+1}$ labels at $a$, the identity
reads $b_a v_{B_{i-1}a}=u_a c_a$, with $b_a,c_a$ the two cycle
step labels. Thus equality at all but one site of the cycle
forces it at the last by going once around the cycle. At a site
vertex any two equalities imply the third. Peeling the tree
proves the assertion with no commutativity assumption.

There is an integral check on both trees. Before either deletion
form the matrix with rows $(i,a)$ and columns all the long
cycles, taking the exponent vector of $v_a u_a^{-1}$.
Column vectors are circulations on the second graph, by the two
identities just proved. The matrix annihilates every vector of
potential differences on the long-return graph, since changes
of constant gauge on its vertices have the same effect on all
three $H_i$ arrows at a site. Thus all minors of order $h$
vanish unless the two complements are spanning trees. Indeed
a disconnected complement leaves a nonzero cut supported in
the selected rows or columns. When both complements are trees,
the absolute determinant is the order of $W_{\rm ab}$, interpreted
as zero for infinite order, by the balanced presentation above.
