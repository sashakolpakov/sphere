# The full group of a composite six-matching action

In the [six-involution mother](four-column-arrays-in-the-six-involution-mother.md),
let $P,Q$ be two six-matching tables on $m$ sites per shore,
from $A$ to $B$ and from $B$ to $C$ respectively.
Use ordinary composition $(QP)_e=Q_e P_e$ for each colour $e=ij$
with $0\le i<j\le3$. In each table impose all alternating circuits
for colours sharing an index. Denote the resulting based group on
a component $K$ by $G(K)$. We use all eight triples of pairwise
adjacent colours, the four stars and the four triangles.

For any subset $D$ of colours define $I_D$ as follows. Its two
vertex sets are the components of $P$ and $Q$ restricted to $D$.
Each $x\in B$ is an edge joining its two components. Put $I=I_{\rm all}$.
There is no transitivity requirement on the factors.

**Composition theorem.** Suppose $I_D$ is a forest for each of
the eight triples $D$ and that all their components in both factors
are plane. If $I$ is connected, so is $QP$ and
$$
            G(QP)\ \cong\ \left(*_{K\text{ in }P,Q}G(K)\right)
                           * F_{\,m-c(P)-c(Q)+1}.                 \tag{1}
$$
In the general case the same statement applies separately to
each component of $I$, using just its edges and vertices in the
rank formula. Thus for such a product to pass, the incidence of
the full components must itself be a forest and each factor must
pass on each component.

There is a one-sided version. If only the four stars have the
forest property, $G(QP)$ still surjects onto the right hand side
of (1), with no plane hypothesis. In
particular the same necessary conditions for a pass hold.

## Splicing two-colour circuits

For a tested pair $e,f$, the graph $I_{\{e,f\}}$ is a forest.
Its edges map bijectively to the edges of a containing star forest,
by sending each pair component to its star component. An
edge-simple circuit would give a nonempty closed trail in a forest.

In the graph on $A,B,C$ made of $P$ and $Q$, the two-colour circuits
of the factors therefore meet in trees of circuits at the common
sites. At a common site splice the two paths of colour $e$ together,
and likewise for $f$, suppressing that site. This gives exactly the
two-colour graph of $QP$. Each tree of circuits gives a single
circuit, since each splice joins two different current circuits.
This works for digons too.

Thus for every $x\in B$ the four neighbours of $x$ in colours
$e,f$, with repetitions allowed, belong to one alternating circuit
in $QP$. Any route in the union from an outside site to another
can be replaced by a route in the product. At a middle turn use
this circuit when the colours are adjacent, or use the actual
composite edge for a straight crossing in one colour. For two
opposite colours insert a backtrack to a neighbour in an intermediate
colour adjacent to both. This proves the component assertion.
The same argument works inside any of the eight triples.

## Labels in arbitrary groups

Work with path products and identity products around imposed
circuits, up to vertex changes of coordinates fixing one basepoint.
In the union impose the factor circuits only. Its based group is
the right side of (1). Indeed take a separate copy of each common
site in each factor, and give its two copies a connecting edge.
These edges can be contracted simultaneously since they are a
matching. Alternatively contract trees inside the components and
a spanning tree of $I$. All remaining connecting edges are free.

Labels in the union give labels on the product by multiplication
through each middle site. They satisfy the required circuits by
the splicing argument. This restriction gives a surjection from
the based group of the product to that of the union. For any
middle turn on two adjacent colours, the replacement path just
described has the same product as the turn, since every loop in
the corresponding tree of circuits is killed in the union.
The backtrack argument covers opposite colours too. This proves
surjectivity even using just the four star forests.

For the inverse, start from a product labelling. At each $x\in B$
write $a_e=P_e^{-1}x$ and $c_e=Q_e x$. For adjacent $e,f$ define
$u_{ef}$ as the product along the two-colour circuit from
$a_e$ to $a_f$. Either direction gives the same value.

We claim that $u_{ef}u_{fg}u_{ge}=1$ for every colour triple at
$x$. For this step it suffices that the corresponding triple
components in the **product** are plane. Under that condition
the three paths lie in a connected plane rotation with all facial
circuits imposed. Their concatenation has product one by tree
elimination. More generally the same conclusion follows if every
loop on each of these triple components already has product one.
We verify the required plane condition below.

The colour graph has three opposite pairs. Products one on its
eight triangles imply $u_{ef}=v_e^{-1}v_f$. Indeed choose a base
colour and use its four incident edges to define the four neighbour
values. The triangles through the base check the four edges around
these neighbours. Triangles through the opposite colour show that
all four choices of its value coincide. The only freedom is common
left multiplication, a change of coordinates at $x$.

Label $x\to a_e$ by $v_e$ and $x\to c_e$ by $v_e$ times the given
product label from $a_e$ to $c_e$. For a turn at $x$ in a factor
circuit the resulting product equals the product along its
replacement path in the product circuit. This follows from the
definition of $u_{ef}$ and the two composite edges. Consequently
every old two-colour circuit has product one. The reconstruction
uses path products only and inverts the restriction up to the
middle-site changes. This proves the based isomorphism.

The plane condition holds automatically for the product if the
factor triples are plane and the eight incidence graphs are
forests. In one tree of triple components, start with the sum of
their three circuit counts, namely $2l+2v$ for $l$ middle sites
and $v$ components in the tree. Each splice loses one circuit of
each of the three types. Since $v=l+1$, the product has $l+2$
circuits, as required.

## Exact group for the four-element packet family

In one [four-element packet](four-element-packets-for-all-eight-local-tests.md)
the two shores have sites $(t,s)$ over $\mathbb F_4$ and the
matching $s_{ij}$ adds $(ij,i+j)$ in both directions, also toggling
the shore. All adjacent comparisons have order two without fixed
points. Thus the return quotient is the stabilizer in the mother
with all relations $(s_{ij}s_{ik})^2=1$ added, since every lift
uses exactly these powers. The resulting mother is
$(C_2*C_2)^3$, one factor per pair of opposite colours.

The matching action is by translations on the binary vector space
of dimension five including the shore. It is transitive by the
line calculation, so the map from the six-dimensional binary
abelianization has a one-dimensional kernel. The sum of all six
translation vectors is zero. Thus every stabilizer element uses
all generators with the same parity. In particular its length in
each of the three factors is even. The stabilizer lies in the
product of the three infinite cyclic translation subgroups and
has finite index there. It is $\mathbb Z^3$.

Write $N=|W|^2$ and $T=(N-\sqrt N)/3$ for the number of starting
packets and trades. Take all the trades as one table $Q$, with one
identity component on each unused site. Its nontrivial components
are copies of the same packet up to reversal. Each of the eight
incidence graphs is a forest by the tree joins, with the unused
sites giving leaves. The action is transitive. Hence
$$
     G(QP)\cong\left(*^{\,N+T}\mathbb Z^3\right)*F_{15T-N+1}.
$$
Indeed $m=16N$ and $c(Q)=T+16N-16T$. In particular the character
dimension over every field is $8N-6\sqrt N+1$, attaining the
[rank estimate](rank-cost-of-composing-six-matching-actions.md).
The directions responsible for the large count do not change
this group.

For the [Gaussian packets](gaussian-packets-in-the-four-column-arrays.md)
the four star forests already supply a free quotient of rank
$(p^2-1)T-N+1=pN-(p+1)\sqrt N+1$. This quotient uses only the
component graph, independently of the internal groups. Thus
a repair of just the individual packets cannot suffice under
the same incidence conditions.
