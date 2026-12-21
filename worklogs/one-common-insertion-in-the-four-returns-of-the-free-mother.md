# One common insertion in the four returns of the free mother

Let $p,y$ give a transitive action of the free mother $F_2$.
Products of permutations act rightmost first. Take the point
stabilizer modulo the normal closure **inside that stabilizer**
of the based first returns of
$$
                         p,\quad y,\quad R=p^{-1}y,\quad Q=py.
$$
Call the quotient $G(p,y)$. In the directed Schreier graph this
amounts to killing the words around the two generator cycle
systems and the cycles taking a $y$ step followed by a backwards
or forwards $p$ step. Work up to simultaneous conjugacy.

Here is a class in which one can test the binary obstruction by
a single square matrix. For odd $m\ge3$ mark a site $e$ on the
$m$ sites and impose these conditions.

1. Each of $p,y$ has just one odd cycle. Both odd cycles contain
   $e$, and $p^{-1}e=y^{-1}e=t\ne e$.
2. Delete $e$ from the two generator cycles by skipping it.
   The number of cycles of the product $py$ **increases by one**
   under this deletion.
3. With $c$ counting cycles on the original $m$ sites, require
   $$
                    c(p)+c(y)+c(R)+c(Q)=m+3.                    \tag{1}
   $$

Let $L_m$ count such marked actions with $G(p,y)=1$. Then
$$
 \boxed{\displaystyle
  S_N\le C^N\sum_{d=1}^{12N} L_{2d+1},\qquad
  L_{2d+1}\le 48d\, S_{2d}.}                                    \tag{2}
$$
In particular an unbounded rate $\log(L_m)/m$ is equivalent to
an unbounded rate for the unmarked sphere count.

Write $M_{ij}$ for the parity of the intersection size of the
$i$th $p$ cycle with the $j$th $y$ cycle. Under (1) and the odd
cycle condition,
$$
      H_1(G(p,y);\mathbb F_2)=0
          \quad\Longleftrightarrow\quad
                      M\text{ is square and invertible}.         \tag{3}
$$
In a passing action the cycle incidence graph therefore has an
odd number of perfect matchings, counting the actual site choices.
The nonabelian test is still required in (2).

## Recovering the two blocks

Use $p_0,y_0,R_0,Q_0$ for the permutations after deleting $e$,
recomputing the mixed products. The deletion preserves transitivity.
Both generators now have only even cycles. More precisely, use
the following factorization of the count. Let $B_d^{(4)}$ count
connected contracted four-colour tables with named shores and
colours on $2d$ sites passing the
[six-return test](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words).
Contracted means that each choice of three colours connects all
sites. We will show that $L_{2d+1}$ counts precisely these
tables with a distinguished site and **its shore taken as the
first shore**. Equivalently we can mark a site of the first shore
of a named table. In particular
$$
                    B_d^{(4)}\le L_{2d+1}\le d B_d^{(4)}.          \tag{4}
$$

### Effect of inserting a site

Pass to the bipartite graph with vertices the cycles of $p,y$
and one edge $i$ from its $p$ cycle to its $y$ cycle. Its free
path group is the result of imposing the two pure return systems.
Indeed on each generator cycle choose access paths from a common
centre. A step reduces to the reverse access followed by the next
access, and the one cycle relation gives exactly this substitution.
This is equivalent to subdividing every edge of the bipartite
graph at its site. Each mixed step from site $i$ gives the edge
pair $i,(yi)^{-1}$, using the second edge backwards. The next
pair starts at $Ri$ or $Qi$, which is incident to the same
$p$ vertex as $yi$.

The new edge $e$ is parallel to $t$. The singleton $R$ cycle
at $t$ reads $t e^{-1}$, identifying the two edges. On the
other $R$ cycles the effect is just to rename $t$ as $e$ in
$R_0$. For $Q$ put $u=y_0^{-1}t$, distinct from $t$ since
$y_0$ has even cycles. The three new arrows are
$$
                  u\mapsto e\mapsto Q_0 t,\qquad t\mapsto Q_0 u.
$$
All other old arrows are unchanged. Condition 2 says that
$t,u$ were on different $Q_0$ cycles and these two have merged.
Each unaffected mixed word is recovered after identifying $e$
with $t$. In particular $G(p_0,y_0)$ is a quotient of $G(p,y)$.
Indeed the merged walk is a product of the two old walks with
suitable starting points. In edge pairs the new step at $t$
reads $t e^{-1}$, the step at $u$ reads $u t^{-1}$ and that
at $e$ reads $e(y_0t)^{-1}$. After the identification the first
is trivial and the other two give the old steps at $u,t$.
More strongly, normal generation by the old walks **omitting
both** of these $Q_0$ cycles already suffices for $G(p,y)=1$.

### The four matchings and the two omissions

If $G(p,y)=1$, then $G(p_0,y_0)=1$. Sending both free generators
to the nonzero element of $C_2$ kills every return in the latter
test by evenness. Hence it kills the point stabilizer. Colour
a site by the parity of a path from $t$. This is well defined,
and both generators interchange the two colour classes. The
matching dictionary is as follows. From the first shore take
colours $0,1,2,3$ to act respectively by
$$
                    p_0,\quad p_0^{-1},\quad y_0,\quad y_0^{-1}.
$$
The arrows and their inverses give the whole Schreier graph.
The two pure systems give the colour pairs $01,23$. According
as the starting site is on the first or second shore, $R_0$
gives $02,13$ and $Q_0$ gives $12,03$. Thus the four first-return
systems are exactly the six alternating systems. This is the
[order-four dictionary](two-rotations-on-a-cubic-graph-of-squares.md)
with arbitrary even generator cycles.

In a passing table each connected three-colour component has
the plane equality. In particular the alternating words in that
component have one redundant word, with any chosen word eligible.
For the latter assertion, take the rotation given by the three
colours in cyclic order on one shore and the opposite order on
the other. The alternating words are its face circuits. Contract
a spanning tree. The remaining edges on the faces form a tree
by connectivity of the dual and the plane equality. Root it
at the omitted word and substitute from leaves toward the root.
This proves the redundancy in the free path group, including
when the component belongs to a larger graph.

The sum of the counts of all six alternating systems equals
$2d$ plus the total number of three-colour components. Indeed
the four three-colour graphs each have $2d$ vertices and $3d$
edges. Add their plane equalities, counting each alternating
circuit twice. Insertion adds one $R$ cycle and removes one
$Q$ cycle. Consequently (1) is exactly contraction on a pass.

Conversely, choose $t$ in the first shore of a contracted
passing table. The four matchings reconstruct $p_0,y_0$.
Insert $e$ immediately after $t$ in both. The $Q_0$ cycles
at $t,u$ have opposite starting shores, so they do merge.
Their types $12$ and $03$ are disjoint. Omit the first word
using the $012$ system and the second using $023$. Neither
redundancy argument uses the other omitted type. Thus all the
remaining old words still normally generate. The insertion
calculation proves the new pass. Deleting $e$ recovers $t$
and its first shore, so the constructions are inverse.

This proves (4). We have $B_d^{(4)}\le48 S_{2d}$ by the
six-return count. Every dipole-free passing table is contracted.
The [positive dipole multiplicity bound](../positive-dipole-descendants.md)
and $S_N\le B_{12N}$ for unrestricted passing tables consequently
give (2).

## The binary criterion

In the cycle incidence graph let $Z$ be the binary cycle space
and $\partial$ the vertex-edge incidence matrix. Give the
vertices their cyclic orders from $p,y$ for one rotation and
$p^{-1},y$ for the other. The two families of face walks are
$Q,R$, respectively. Their spans $D_Q,D_R$ are the radicals
of the two alternating forms on $Z$ given by
$$
 I(x,z)=\sum_i x_i z_i+
               \sum_v\sum_{i<_v j} x_i z_j ,
$$
where each local order starts at any chosen incidence.
The [corner calculation](the-binary-incidence-rank-of-the-four-square-returns.md#computing-both-face-spans-on-one-graph)
uses just the even sums of a cycle at each vertex, and so
holds also at the two odd vertices here. The forms sum to
the ordinary dot product on $Z$, since reversing the first
shore adds its diagonal contribution.

The two radical dimensions are $c(Q)-1,c(R)-1$ by connectedness.
By (1) their sum is exactly $\dim Z=m-c(p)-c(y)+1$.
The group has zero binary abelianization exactly when
$Z=D_Q+D_R$. This is equivalent to nonsingularity of the
restricted dot product. Indeed if the sum fills, a vector
in the dot radical pairs trivially under both forms by testing
against each summand, so lies in the zero intersection. Conversely
a common radical vector belongs to the dot radical, so if that
radical is zero the two dimensions force spanning.

The dot radical is the intersection of cycles and cuts, of
dimension $\dim\ker(\partial\partial^\top)-1$ by connectedness.
Write $u,v$ for the unit vectors of the two odd vertices. Then
$$
       \partial\partial^\top=
           \begin{pmatrix}uu^\top&M\\ M^\top&vv^\top\end{pmatrix},
       \qquad M\mathbf1=u,\quad M^\top\mathbf1=v .
$$
For a vector $(a,b)$ in the kernel we have
$M b=u(u^\top a)$ and $M^\top a=v(v^\top b)$. Summing gives
$u^\top a=v^\top b$. Subtract this common bit times the
all-ones vector. The remainder is arbitrary in
$\ker M^\top\oplus\ker M$, since these kernels vanish in their
respective odd coordinates. Hence the dot radical has dimension
$c(p)+c(y)-2\operatorname{rank}M$, proving (3).

## Choosing a common transversal

The perfect matching conclusion is literal on sites. In the
determinant expansion modulo two each entry counts the possible
sites for that edge. Thus an odd number of subsets of sites hit
every $p$ cycle and every $y$ cycle exactly once. They can be
marked at binary cost per site. On deleting the common site $e$,
the intersection matrix changes at a single entry. Its row and
column sums become zero and its rank drops by exactly one,
since the original matrix was nonsingular.

In fact one can require the transversal to **contain $e$**.
The transversal count avoiding $e$ is even by the zero
determinant after deletion. Mark a successful transversal
and contract its edges. Each resulting vertex is one $p$
cycle paired with one $y$ cycle. Starting just after the
marked site in each gives two linear lists there. Every
remaining site goes from its position in a first list to
its position in a second list. This is a directed multigraph
with ordered incoming and outgoing lists, with a marked vertex
for $e$. Its two degrees are odd at every other vertex and
even at the marked vertex. Restoring one common site at each
vertex in front of both lists and closing them recovers the
permutations. The directed adjacency matrix plus the identity
over $\mathbb F_2$ must be invertible by (3). The added choice
of transversal costs at most $2^m$ per marked class.

[Checks of the insertion, omissions, cycle counts and matrix](verify_common_insertion.py)
