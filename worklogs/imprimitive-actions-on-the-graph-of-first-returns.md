# Imprimitive actions on the graph of first returns

Use the [edge mother and its return graph](a-free-mother-on-the-edges-of-a-plane-graph.md).
The triangle is the six-return mother $F(t,p,q)$. A transitive
action on $nq$ names with a specified system of $n$ blocks of size
$q$ induces the action on $n$ names downstairs. Write $\Gamma$ for
the return graph downstairs and $\widehat\Gamma$ for that upstairs.
Write $X$ for the downstairs Schreier graph and $L$ for its free
based walk group.

Assume first that the action upstairs passes. The downstairs
first-return quotient is finite of order dividing $q$. Indeed
the upstairs stabilizer $K\le L$ has index $q$. Each upstairs
return is a conjugate in $L$ of a power of a downstairs return.
Thus $K$ lies in the kernel of the downstairs quotient. This
allows a nontrivial finite quotient downstairs.

In particular the downstairs return rows have full rank over the
rationals. All the [orbit equalities](a-free-mother-on-the-edges-of-a-plane-graph.md#equality-from-the-binary-test)
hold over this field as well. In the dependency at a vertex orbit
sum the mixed rows, subtract the outgoing pure rows and add the
incoming pure rows. At a dual orbit subtract the mixed rows.
Each return has opposite coefficients at the two ends of its
edge. Thus we again have the cut space and every equality in the
argument, including the arbitrary-group forest deletion.

## The local budget

For a return edge $a$ downstairs take the permutation $\sigma_a$
of $q$ sheets obtained on following its based word $w_a\in L$.
Write
$$
          d_a=q-c(\sigma_a),\qquad
          k_x=\#\{\text{vertices above }x\},\quad x\in\Gamma .
$$
There are $q-d_a$ return edges over $a$, with their lengths
relative to $w_a$ given precisely by the cycle lengths of
$\sigma_a$. For **every** vertex $x$ of either type,
$$
             \sum_{a\ni x}d_a=2(q-k_x),
             \qquad d_a\le q-k_x\quad(a\ni x).                   \tag{1}
$$

Indeed the orbit graph at $x$ is the incident part of $X$ or a
component of the dual graph $Y$. If it has $s$ vertices, $l$
arrows and $h$ incident returns, equality says $h=l-s+2$.
Its preimage has $qs$ vertices, $ql$ arrows and $k_x$ connected
components, so the number of incident returns is $q(l-s)+2k_x$.
Subtraction from $qh$ gives (1). Each component maps onto the
original orbit by lifting walks and therefore has at least one
cycle above each incident return. This proves the inequality.

In particular the positive weights are a union of closed walks
with no immediate retracing, counted with multiplicity. At a vertex
put $d_a$ ends of each type $a$ consecutively on a circle. Pair
opposite ends. By (1) they have different types. Connect the two
ends of each edge copy and follow the resulting walks. Thus no
forest can carry positive weight, and on a degree-two chain in
the support the weights are constant. Summation gives
$$
     \sum_a d_a=q|V(\Gamma)|-|V(\widehat\Gamma)|,\qquad
     \beta(\widehat\Gamma)-1=q(\beta(\Gamma)-1)
$$
with $\beta$ the circuit rank.

## An exact subgroup test on a smaller set of returns

Choose a subgraph $D$ of $\Gamma$ without isolated vertices.
It may be empty. Put
$$
        G_D=L/\langle\!\langle w_a: a\notin D\rangle\!\rangle_L .
$$
All transitive lifts with $d_a=0$ off $D$ are precisely transitive
permutation representations of $G_D$ of degree $q$, up to naming
over the fixed base. One can read the representation on the fibre
over a root of $X$. In reverse, trivialize the fibre transports
along a fixed tree in $X$ and assign the free generators of $L$
to the remaining arrows by the representation. This recovers all
generator permutations on the blocks. For actions without the
chosen block system one must also account for possible choices
of that system.

That ambiguity is at most $2^{nq} n$ since the block containing one
fixed point determines the others by translation and a transitive
quotient isomorphism is fixed by one image.

Let $U$ be the point stabilizer in $G_D$. For each $a\in D$ take the
based first returns of $w_a$ on the $q$ sheets, using one per cycle.
The original quotient upstairs is exactly
$$
        U/\langle\!\langle\text{these first returns}\rangle\!\rangle_U .
                                                                    \tag{2}
$$
In fact the normal subgroup of $L$ killed off $D$ is contained
in $K$. Its generators as a normal subgroup of $K$ are all the
transports of those omitted words by a set of coset representatives
for $K$ in $L$. These are exactly the lifted first returns off $D$,
since each of those words is the identity permutation. Factoring
them out leaves $U$ and the indicated words.

For a candidate lift first check the orbit equalities upstairs,
rejecting on failure. Let $\widehat D$ consist of all edges above
$D$ with their incident vertices, including length-one lifts.
In (2) one need only keep the complement of a spanning forest
of $\widehat D$. All omitted relations follow by leaf elimination,
since the off-$D$ words already hold. If $c,\widehat c$ count
the components of $D,\widehat D$, the number of required words is
$$
        \beta(\widehat D)=q\big(\beta(D)-c\big)+\widehat c .       \tag{3}
$$
Sum (1) on the vertices of $D$ and subtract vertex counts from
edge counts. This also works if $D$ strictly contains the support.

Downstairs $G_D$ has abelian rank $\beta(D)$, since the full
dependency space is the cut space and its restriction to $D$
has dimension $|V(D)|-c$. When the downstairs quotient is trivial,
the $\beta(D)$ words off a spanning forest of $D$ normally generate
$G_D$. This follows by the same leaf argument. Ordinary generation
by those words would be a stronger condition.

## Many disjoint circuits with free generators

Suppose $D$ consists of $b>0$ vertex-disjoint circuits. Along a
circuit its return words are conjugate up to inversion in $G_D$.
At a vertex on it just two words remain. To see the conjugacy,
use the two-tree proof of the orbit equality with a tree on the
words. After the original graph tree is set to units, strip leaves
off the path between the two surviving words. Each internal path
word identifies consecutive edge labels up to inversion. The
endpoint words now have a single such label each. Cyclic shifts,
tree normalization and changes of base path allow conjugation.
This uses the same argument on a dual orbit with labels pulled back
from $X$.

Choose one based word $w_j$ per circuit. If $G_D$ is free of rank
$b$, the index-$q$ group $U$ is free of rank $1+q(b-1)$, by the
tree count in its Schreier graph. All lifted words from a single
circuit are conjugate up to inversion to first returns of $w_j$.
Consequently every passing action satisfies
$$
                         \sum_{j=1}^b |\sigma_j|\le q-1,           \tag{4}
$$
where $\sigma_j$ is the permutation of $w_j$. This uses rank and
does not require generation by the chosen words.

**If the $w_j$ are a free basis, the exact test for transitive
representations is equality in (4).** Moreover there are at most
$2^{O(bq)}$ passing representations up to simultaneous conjugacy.
Indeed replace each monochromatic directed cycle by a star on its
names with the cyclic order retained. The bipartite graph has
$q+\sum c(\sigma_j)$ vertices and $bq$ edges and is connected by
transitivity. Thus (4) forces equality and makes the graph a tree.
Conversely each monochromatic cycle word identifies its arrow
labels with differences of potentials at its names. The tree
allows these potentials to be made consistent on all names by
left multiplication on each star. This proves triviality of (2)
over every group without first assuming any orbit equality upstairs.
For the count root the tree at a name, with a first edge, and
use the fixed order of the $b$ colours there and at every other
name. At the other vertices keep the given cyclic orders. One
can prescribe the root edge of colour one and the colour of
the parent edge at each name is then known inductively. Rooted
plane trees with $bq$ edges cost $O(bq)$ bits by the contour
traversal.

In particular for one circuit the downstairs group has abelian rank
one and is normally generated by one return if the base passes.
If $G_D$ is infinite cyclic the transitive fibre action is unique
up to naming. If the base also passes then that return generates
$G_D$. The case of
a noncyclic group normally generated by a single return is left in
the exact form (2).

[Checks of the defect identities and first returns](verify_graph_mother.py)
