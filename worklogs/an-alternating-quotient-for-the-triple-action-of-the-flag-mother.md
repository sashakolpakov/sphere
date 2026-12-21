# A forced alternating-group quotient of the raw arrow-cut action

Apply the [three-partition conversion](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites) to the raw flag permutations. The assertion below concerns the **new** words in the [one-mask triple test](pairing-the-closed-cycles-in-the-one-mask-mother.md). The original three-partition presentation uses one generator per cycle and has different relations.

Use the [cut invariance lemma](changing-the-arrow-cuts-in-a-triple-action.md). For every
nonempty oriented flag table with consistent indexed edge directions,
the group with the indicated arrows cut surjects onto $A_5$. The quotient is
independent of the choices of joins, tree and cut sites.

Number each packet's four local vertices so its black flags are
even permutations $r=(i,j,k,h)$, written as image lists on
$0,1,2,3$. Extend the permutations by fixing symbol 4. The three
raw actions are
$$
 Ar=(k,i,j,h),\qquad Br=(j,i,h,k),\qquad
 Cr=g r (0\,1)
$$
where $g$ is the odd permutation registering the side opposite $h$
with its partner in a second or the same packet. The inverse
registration is $g^{-1}$. Choose a direction on every global edge,
so that the bit $e_r$ saying that $i\to j$ is reversed satisfies
$e_{Br}=e_{Cr}=1-e_r$. Equivalently alternate the bits on the even
cycles of the two perfect matchings $B,C$. This uses no orientability
of a global edge labeling beyond the two involutions being free.

Use ordinary cycle notation and compose rightmost first. Put
$$
 P_0=1,\quad P_1=(0\,1\,2\,4\,3),\quad
 P_2=(0\,2\,3\,4\,1),\quad P_3=(0\,3\,1\,4\,2),
 \qquad K=(0\,1)(2\,3).
$$
At the side opposite $h$ define $R_h=(i\,j\,k)(h\,4)$.
Cyclic rotation of the other three indices does not change this.
For every even flag one has
$$
             (k\,h)P_i P_j^{-1}= R_h^{-1}.                  \tag{1}
$$
For instance $P_0P_1^{-1}=(0\,3\,4\,2\,1)$, giving (1)
at $(0,1,2,3)$. The three cases $i=0$ follow by conjugating by
$(1\,2\,3)$, as do the remaining cases from the representatives
$(1,0,3,2)$, $(1,2,0,3)$, $(1,3,2,0)$ by direct multiplication.

Give each local side one value $H_h$ in $A_5$ so that at the paired
side $h'=g h$ one has
$$
                       H'_{h'}=g R_h^{-1} H_h.              \tag{2}
$$
The multiplier is even, and $R'_{gh}=g R_h^{-1}g^{-1}$ by oddness
of $g$, so the reverse rule is inverse. One may give the first
member of each pair value 1. The flag construction pairs distinct
side occurrences, including for a same-packet registration.

Assign the uncut letters at flag $r$ the following values.
$$
 a_r=P_j^{-1}H_h,\qquad
 b_r=K^{e_r}r^{-1}P_i,\qquad
 c_r=H_h^{-1}rK^{e_r}.
$$
They are all even. Since $Br=rK$, the first two words
$a_{Ar} c_r b_r$ and $b_{Br} a_r c_r$ cancel immediately.
The third equals
$$
 c_{Cr} b_r a_r =
 (H'_{gh})^{-1}g r(0\,1)K r^{-1}P_iP_j^{-1}H_h
 = (H'_{gh})^{-1} g(k\,h) P_i P_j^{-1}H_h =1
$$
by (1) and (2).

Normalize to any cut tree by the vertex gauge. In every packet
$a_r a_{Ar}^{-1}=P_j^{-1}P_i$ for all its flags. These elements
are conjugated simultaneously under the normalization since $(A,B)$
is transitive on the packet and $r,Ar$ are on the same $A$ cycle.
They generate $A_5$. Indeed they include all three $P_i$ for
$i\ne0$, and $P_1^{-1}P_2$ is a five-cycle in a different subgroup
of order five from $P_1$. Equivalently one can multiply out the
closure of the twelve differences, as in the verifier. Hence even
the normalized letters generate the full group, and the conclusion
after arbitrary joins follows by the isomorphisms.

[Direct multiplication check](verify_tri_uniform_a5.py).

## An intrinsic test for the packet quotient

The packet formula applies on any three banks with the following
algebraic hypotheses, strictly before taking any joins.

* $A$ consists of triples, $B,C$ are perfect matchings.
* $CAC=A^{-1}$, so the $A$ cycles occur in pairs registered
  oppositely by $C$.
* Each $(A,B)$ component is plane in product order, and every
  $AB$ cycle has length divisible by three.

Use the two permutations of the twelve even flags
$A_*(i,j,k,h)=(k,i,j,h)$, $B_*(i,j,k,h)=(j,i,h,k)$.
They satisfy $A_*^3=B_*^2=(A_* B_*)^3=1$ and generate a
transitive regular action. Each $(A,B)$ orbit has an equivariant
map onto this action. Here are details. On the bipartite graph of
$A,B$ cycles use incident sites as edges and give their two ends
the cyclic orders $A,B$. Transport a chosen even flag to the next
edge in each order by $A_*,B_*$ respectively. These transports
are consistent around each vertex and each alternating circuit,
by the cycle lengths. To verify that they are consistent globally,
make a graph whose vertices are the original sites, with directed
edges $i\to Ai$ and $i\to Bi$. Use circuits given by all $A$
and $B$ cycles and by alternating steps $A,B$ on the $BA$ cycles.
Each edge occurs once in each of the two circuit families. The graph
on circuits, joining circuits sharing an edge, is connected by
transitivity. After contracting a spanning tree of the site graph
the unused edges form a tree on circuits. Indeed a cut on circuits
supported on the contracted tree would give a nonempty even subgraph
of a tree by summing the circuits on one side modulo two. And the
edge count is right since $c(A)+c(B)+c(BA)=n+2$ on the orbit.
The leaf circuits now force every remaining transport to become
trivial in the tree frame, which proves consistency.

Use this map in place of each packet's local numbering in the
uniform $A_5$ construction. All $A$ cycles now read one ordered
triangle of local numbers. The two $A$ cycles in each $(A,C)$
component admit a unique odd registration $g$ given by
$r_{Ci}=g r_i (0\,1)$. It is the same at all three sites by
$CA=A^{-1}C$, as the transposition reverses the 3-cycle.
The alternating choice of edge directions is possible on every
$B,C$ orbit. Thus the formulas apply verbatim, including the
surjectivity witness at each $A,B$ component. The other two pair
planes used by the cut lemma follow immediately from the cycle
types of the order-six and two-matching actions.
