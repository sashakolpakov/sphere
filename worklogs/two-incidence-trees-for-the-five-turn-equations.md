# Two incidence trees for both five-turn orders

Use the notation of the [five-turn test](five-turn-equations-in-the-free-mother.md).
Keep arbitrary coefficients, without requiring involutions.
Put $L=\langle U,Z,R\rangle$ and define
$$
                 M_0=U^{-1}T U^{-1}T^{-1}U T^{-1}Z^{-1}T .
$$
The two orders use the following permutations.
$$
\begin{array}{c|ccc}
 R&G&S&M\\\hline
 U^{-1}VZ^{-1}W^{-1}&ZUR&T&R^{-1}M_0\\
 ZV^{-1}UW&R^{-1}ZU&R^{-1}T&M_0
\end{array}                                                       \tag{1}
$$
Then $V$ is conjugate to $GW$ and the five-turn equation is
$$
                         W S W^{-1}=M                            \tag{2}
$$
including its labels. Indeed the two choices give
$V=URWZ$ and $V=UWR^{-1}Z$, respectively. Write $o$ for joint
orbit count, $c$ for cycle count and $|F|=m-c(F)$.

## The coefficient tree

Join the $L$ orbits to the $(G,W)$ orbits by the $G$ cycles.
This graph is connected by transitivity of the coefficients.
The inequalities
$$
\begin{aligned}
 |U|+|Z|+|R|+|G|&\ge2m-2o(L),\\
 |G|+|W|+|V|&\ge2m-2o(G,W)
\end{aligned}
$$
follow by writing the products with their inverse last factors as
transposition words. A word for the identity needs as many splits
as joins, and on every component it needs at least one fewer joins
than sites to connect the sites. The sum of the left sides is
$4m-2-2c(G)$ by the plane test. Thus $o(L)+o(G,W)\ge c(G)+1$.
Connectivity forces equality, the graph is a tree, and both
inequalities are equalities. In particular $G,W$ are plane on
every orbit.

## Two positive lists

Use one letter per $S$ cycle, denoted by $a_i$ at site $i$. Impose
the positive products of these letters along every $W^{-1}$ cycle
and every $(GW)^{-1}$ cycle. On a pass this presentation is
canonically free of rank $o(L,T)-1$. Fix an origin $j$, take one
letter $h_i$ per $(L,T)$ orbit with $h_j=1$, and use
$$
                          a_i=h_{Wi}h_i^{-1}.                     \tag{3}
$$
Indeed (2) implies that these words are constant along $S$, since
$M,S\in\langle L,T\rangle$. The two lists telescope since $G\in L$.

To reverse the map first solve
$$
                   f_{Wi}=a_i f_i,\qquad f_{Gi}=f_i.
$$
On each $(G,W)$ component use the graph of $G$ cycles, with an
arrow $i$ from the cycle of $i$ to that of $Wi$. In the rotation at
each vertex the incoming end at site $i$ precedes the outgoing end
there, followed by the incoming end at $G^{-1}i$. Turn across an
edge then take the next end. On outgoing ends the circuit permutation
is $W$. On incoming ends it is $G^{-1}W^{-1}$, and the indices of
the arrows traversed backwards there are $W^{-1}i$, following
$(GW)^{-1}$. Both kinds of circuits therefore give trivial products
of the multipliers in traversal order with left multiplication.
The graph is plane by $c(G)+c(W)+c(GW)$ on that component.

For completeness, set the potential along a spanning tree, with
one arbitrary initial value. Change each edge multiplier $a_i$ to
$f_{Wi}^{-1}a_i f_i$. Tree labels are now trivial and circuit
products still hold. The other edges form a tree between circuits.
Indeed the full graph on circuits is connected by the turn and
rotation permutations. A nonempty cut there supported on primal
tree edges would be an even subgraph of that tree, as a binary
sum of circuits. Counting edges by the plane equality now gives
the claimed tree. Its leaf circuits force the remaining edge
labels to one successively. Thus all the desired $f$ equations
hold and the only choice per component is a common right factor.

Choose these right factors so the resulting $g$ is constant on
every $L$ orbit and $g_j=1$. Each $G$ cycle has one $f$ value.
It prescribes the equation between the desired $L$ value and
the unknown right factor on its $(G,W)$ component. The coefficient
tree solves these equations uniquely.

Give $T$ the label $g_i^{-1}g_{Ti}$ at $i$. Every word in $L$
and $T$ now has the gradient label, in particular $S$ and $M$.
The comparison (2) holds since
$$
              g_{Wi}^{-1}g_{WSi}=g_i^{-1}a_i^{-1}a_{Si}g_{Si}
                                =g_i^{-1}g_{Si}.
$$
Thus on a pass $g$ is also constant along $T$. Sending $h_i$
to $g_i$ gives the inverse in (3) by uniqueness. The same proof
works in additive notation over any field when only additive
triviality is assumed.

## The registration tree

Let $\Delta=\langle G,S,M\rangle$. It is contained in both
$\langle L,T\rangle$ and $\langle G,S,W\rangle$. The incidence graph
of these two orbit systems with one edge per $\Delta$ orbit is
connected. On every pass it is a tree. In fact the linearized
label system over any field has nullity at least
$$
                 o(\Delta)-o(G,S,W)-o(L,T)+1 .                    \tag{4}
$$
Take $f$ constant on $\Delta$ orbits and set $a_i=f_{Wi}-f_i$.
By (2) this vector is $S$-constant, and it satisfies both positive
lists. The space of these vectors has dimension
$o(\Delta)-o(G,S,W)$. As above it maps into the label solution
space by integrating to $g$ and taking its $T$ differences.
The kernel has dimension at most $o(L,T)-1$, proving (4).

Consequently the same linear registration cost applies to both
orders. Give the $(U,Z,R,T)$ and $(G,S,W)$ orbit records in
tree order. The former compute $G,S,M$ by (1), and the latter
compute $M$ by (2). Mark the parent port in each record and
one image per matched pair of $\Delta$ ports. The generators of
$\Delta$ propagate that image, at total registration cost $O(m)$
bits including the ordered tree. If $W$ is involutive and preserves
the $\Delta$ orbit partition, each right record contains at most
two ports. Recovering $W$ from one image per port additionally
requires that its effect on generators be known, as in the
commutator case with $G=1$.

[Exact checks](verify_quintic_general.py)
