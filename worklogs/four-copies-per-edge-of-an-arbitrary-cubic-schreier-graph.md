# A cubic graph with four copies of every edge

Here is a reformulation of the sphere count in the [matching subgroup calculation](a-four-port-grammar-for-the-free-product-returns.md). It uses unrestricted connected cubic multigraphs, with loops contributing two half-edges. There is **no prescribed order on a spanning tree** and no global permutation equation. The four choices at each edge are independent before the group test.

At each vertex take a cyclic order of the three half-edges. On each half-edge put four slots numbered modulo four. Pair them locally by the following involution of the twelve slots at a vertex. For each half-edge $a$ and its successor $b$, make the two turns
$$
                     (a,2)\leftrightarrow(b,1),\qquad
                     (a,3)\leftrightarrow(b,0).
$$
On an edge with ends $a,a'$ choose $t_e\in\mathbb Z/4$ and connect
$$
                       (a,i)\leftrightarrow (a',t_e-i).
$$
Follow alternating circuits of turns and edge steps. Each reads a closed walk on the graph. Set a spanning tree to one and use one oriented letter per other edge, reversed on traversal in the other direction. Impose the circuit words, one per circuit. Equivalently quotient the free group of the graph by the normal closure of all these based walks. The choice of spanning tree is irrelevant. Call this group $R$.

Write $C_v$ for the number of unlabelled connected cubic graphs on $v$ vertices admitting **some** choices with $R=1$. Then
$$
            \limsup_v \frac{\log(1+C_v)}v=\infty
       \quad\Longleftrightarrow\quad
            \limsup_N \frac{\log S_N}N=\infty.                         \tag{1}
$$
Counting the choices too changes the answer by an exponential factor at most. In the forward construction the number of cosets of the $\mathbb Z*C_2$ action is at most $10v+2$.

The two turns from $a$ to any given neighbour half-edge occupy an adjacent pair of slots. A **straight** edge ($t_e$ odd) maps each such pair to a pair at its other end. A **crossed** edge ($t_e$ even) splits each pair. Necessary conditions for $R=1$ are that the crossed edges form a cut and the subgraph of straight edges has a planar rotation with the actual side identifications given by those edges. In particular at most
$$
                         K^v (2t-1)!!                                  \tag{2}
$$
choices pass with $t$ crossed edges, for an absolute $K$. This is exponential for $t=O(v/\log v)$. At $t=0$ the planar condition also suffices.

## Transferring any cubic graph

Pick a root vertex and a spanning tree. Open each non-tree edge into two leaves. This gives a tree with $v$ trivalent vertices and $v+2$ leaves. The two leaves per opened edge are the active pair in the [four-port grammar](a-four-port-grammar-for-the-free-product-returns.md). We spell out the port conventions to check exactly which identifications are possible.

An interval has external ports $0,1,2,3$ in order, with $0,3$ on the left. At a nonroot branch take one child interval followed by the other. The two internal connections are $1,2$ of the first child to $0,3$ of the second. Label the parent interface at that branch by the **negatives** of the indices on the external output. Between each pair of incident half-edges the two turns now join adjacent pairs in reverse order. At the root concatenate three intervals and close the outer ends. This joins $1,2$ on each interval to $0,3$ on the next, again in reverse order.

These templates realize the displayed local rule up to cyclic shifts on individual half-edges. Indeed on each half-edge align the two slots going to its designated successor with $2,3$ by the unique rotation. Each local connection then joins the indicated intervals in reverse order as required. This works for either cyclic order at the branch.

The parent-interface sign makes each tree-edge identification a reversal of the cyclic order. Wrapping the child interval in zero through three pairs of the noncrossing tree adjusts this reversal to any prescribed $t_e-i$. On an opened edge the matching rule is the reflection fixing the $A,B$ ports and exchanging $C,D'$. Rotate just one active leaf by wrapping to realize any reflection there too. All tree connections are unlabelled, and all four copies of a non-tree edge read its one oriented generator. This proves equality of the groups, including for loops and parallel edges. The total cost is at most $v+2+6(3v/2)=10v+2$ sites.

For counting it suffices to remember the ordered pairing of the active leaves and the rooted ordered tree shape. The latter costs $K^v$ possibilities by a depth-first traversal, and together they give the original graph. In particular with $r=v/2+1$ and $L_r$ as in the compression theorem, $C_v\le K^v L_r$. This proves the lower transfer to spheres in (1).

## Bringing every sphere count into the cubic family

Use the [full-product pure pairs](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) $a,b$ on $d=3m$ sites with $12N\le m\le19N-1$. As in the [cyclic word reduction](a-single-cyclic-word-for-the-involution-commutator.md), on $2d$ sites take $U=a\oplus b$ and $J$ exchanging the two copies. This preserves the full filled group and costs at most two readings from the choice of shore. Crucially $J$ has no fixed sites. Choose a spanning tree $T$ and write the four-port expression in $E=UT$ order. There are active leaves, rotations, binary concatenations and empty intervals. There are no inactive singletons. The parse has size $O(d)$ by removing one active site or one enclosing pair at each step.

Read the same templates backwards. Use a cubic vertex per binary concatenation. Absorb all rotations in the edge parameters. The active leaves pair into graph edges as before. Both the empty interval and the final closure use a pairing of the four boundary slots into adjacent pairs. Such a pairing is realized by one trivalent vertex with a loop. In the cyclic order $(L,e,R)$ put the loop on $L,R$ with parameter three. Its first two steps $L_0\to R_3$ and $L_1\to R_2$ each close immediately by a turn. Either word kills the loop letter. The remaining paths pair $e_0,e_3$ and $e_1,e_2$ with trivial labels. A shift on the incident edge gives the other pairing of adjacent pairs. This realizes both ends with no extra group factor. A direct connection between two such vertices, or a loop at the final vertex, is allowed. One may insert an extra empty interval by concatenation if needed to have a binary root.

The result is a connected cubic graph with $O(d)$ vertices. Mark the edges for the active pairs and the added loops, the root closure and the order of the children at each branch. This recovers the abstract ordered tree with its paired leaves. Remembering the rotation counts in unary recovers the whole expression at a total cost of $O(d)$ bits. Thus the original $E,T,F$ and $U,J$ are read with at most $K^d$ possibilities per graph. The pure-pair bound now gives $S_N\le K_1^N\sum_{v\le K_2 N} C_v$, proving the other implication of (1).

## The crossing parity is a vertex colouring

Read slot numbers modulo two. Each turn and each straight edge changes the bit. Each crossed edge preserves it. A closed circuit uses equally many turns and edges, hence an even number of crossed edges. Crossing parity defines a binary character of $R$. When this character is trivial, the crossed edges form a cut. Indeed define a vertex bit by summing crossing parity on any path from a root. Path independence follows because the circuit words generate the binary cycle space when $H_1(R;\mathbb F_2)=0$, or directly from triviality of the character on all based walks. A straight edge then preserves the vertex bit and a crossed edge changes it.

Thus one may start by colouring the vertices with $0$ or $1$ and keep only two choices at each edge. In a directed traversal the sum of the departing slot parity and the vertex bit is constant from edge to edge. Reversing a traversal changes that sum by one, so one value reads every unoriented circuit exactly once.

## The exact constraint on the straight subgraph

Collapse the two parallel turns between each pair of half-edges to a single turn. Each straight edge now has a bijection on its two sides. Delete the crossed edges, joining the two sides at each deleted half-edge. These walks are the face walks of a rotation with possible twists on the straight subgraph. Count one face at an isolated vertex.

Over $\mathbb F_2$, if $R$ has zero first homology the original circuit vectors span the cycle space of the cubic graph. Take **any** cycle vector of the straight subgraph and realize it as a sum of those vectors. Mark the slots used by the chosen circuits. On each double turn put the parity of its two marks. This parity agrees across the turn, and is transported along each straight edge by its side bijection. At a deleted edge the total parity on the original four slots at either end is zero because the cycle vector avoids that edge. The two side values there therefore agree. Hence the parities give a constant per face walk after deletion. On each retained edge the sum of its two side values is its coordinate in the original cycle vector. Thus the face vectors span the whole binary cycle space of the straight subgraph.

On a connected component with $a$ vertices, $b$ edges and $f$ faces, the face vectors have rank $f-1$. They are the rows of the incidence matrix of the connected graph joining the two face sides of every edge. To see connectivity, a face class closed under crossing edges contains every corner at a vertex it meets by going around the vertex, then every corner of the connected component. Thus $f-1=b-a+1$. This is exactly the planar Euler equality, including for a signed rotation. One can also see it constructively. Contract a spanning tree, reversing local orientations as needed to straighten its edges. There are now $b-a+1$ loops at one cyclic order and $b-a+2$ face walks. Each insertion of a loop increases the number of walks by at most one. Every insertion in any order must split. A twisted first loop or two interleaved first loops violate this, so the remaining pairs are untwisted and noncrossing.

This proof gives (2) directly. Order and root the components, record a plane tree for each and the slots of the uncontracted extra edges around it, and pair their ends noncrossingly. Include the missing half-edges and the original local orientation bits. Isolated vertices, the component sizes and all local choices cost only exponentially many possibilities in $v$. The $2t$ missing half-edges can be paired in $(2t-1)!!$ ways, with at most two crossed parameters per pair.

When $t=0$ every turn and every edge reverses the order within a side pair. Along one face walk there are equally many turns and edges, so each face word occurs twice as an actual circuit word. Under the planar equality these words present the trivial group. In a spanning-tree basis the complementary edges form a tree on the faces. Indeed a nonempty face cut supported on the first tree would be a nonempty binary cycle there. The count of complementary edges is $f-1$. Eliminate from the leaves of this second tree, killing a generator at each step. This proves sufficiency without changing to an abelian test.

[Template and word checks](verify_cubic_four_copies.py)

## A further reduction at the cut

Assume there is a crossed edge. Call a face of a straight component active when the face walk after deletion turns at a missing half-edge. Each missing half-edge is visited by exactly one such face. Make a bipartite graph $B$ whose vertices are the active faces, with one edge per crossed edge joining its two corresponding faces. The colours come from crossing parity. Every original circuit using a crossed edge, projected by erasing the straight steps, is a closed walk in a single component of $B$. Indeed, after entering a straight component the walk follows the turns of exactly one face until reaching its next missing half-edge. The two copies of each turn follow the same face.

Make another bipartite graph $I$ on straight components and components of $B$, with one incidence per active face. **For a pass, $I$ is a tree.** More generally $R$ surjects onto the free product of the free group of $I$ and the graph groups of the components of $B$ filled at the projected circuit words. To see this, kill the loops in each straight component, using a spanning tree there. This gives the graph on straight components with edges the crossed edges and relations the projected walks. Equivalently keep $B$, adjoin each straight component as a new vertex, and connect it to its own active face vertices. Contracting these stars gives exactly the preceding graph. Instead use a spanning tree in each component of $B$, followed by a spanning tree of $I$. All relators are internal to the former components. This proves the free product assertion.

In particular, if the $B$ components have $t_1,\ldots,t_k$ edges, the bound in (2) improves to
$$
                             K_1^v \prod_i t_i! .
$$

For the code, keep the cyclic order of the missing half-edges on every active face also at its vertex of $B$. A connected bipartite rotation graph on $l$ edges has at most $l\cdot l!$ unrooted choices. Two permutations of the edges encode its rotations, and the simultaneous centralizer has size at most $l$ by transitivity. Keep the plane straight components as above. Root $I$ and order children at each node by their local positions in the recorded component, distinguishing the parent incidence at every nonroot node. Local root and parent marks have product at most exponential since the sum of all sizes is linear. The ordered tree now specifies the entire identification of active faces with vertices of $B$. Orientations and starting points on face walks cost at most another exponential factor. This proves the bound, including when there are repeated components.

The factorial term can be sharpened further by recording only **passing** rotation graphs of $B$ with their projected words. In particular, a superexponential count requires unbounded log count per edge within single connected projected graphs.
