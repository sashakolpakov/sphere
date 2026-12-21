# Recovering packet angles from a split vertex graph

In the [three-layer flag action](pure-triple-origamis-encode-sphere-triangulations.md)
one can erase any number of adjacencies in the long cycles on the first
layer. The rank charge for reading what remains has a graph formula on
the original edge ends. This permits a reconstruction test in which the
six edges in a packet can initially be disconnected.

## The graph and the bound

Use the four-colour flag action with $N$ tetrahedron packets and $v$
vertex residues. Write $r_j$ for the rank-changing involutions. The
numbers of original faces and edges are $2N$ and $E=N+v$. As in
[the flag return matrix](tree-hits-and-ternary-return-rank.md),
assume the sphere case, for which the filled flag stabilizer is trivial.
The argument only requires the flag incidence counts, the plane graphs
at the vertices, and full binary return rank.

An **angle** of a triangular face is its corner joining two of its
edges. Use the individual occurrences, including both ends of a loop.
The two sides of a face have the same three angles. Choose angles to
retain on each side independently, at most two out of the three on
each side. Retaining none is allowed.

* At each original vertex $x$ make a graph $G_x$ on its incident
  edge ends. Include the link for an angle at $x$ if either side
  retains it. Include isolated ends.
* Make $R$ with one vertex per connected component of all the
  $G_x$. For each original edge put one edge in $R$ joining the
  components of its ends. Write $\beta(R)$ for its cycle rank,
  including loops and multiple edges.

On the black flags write
$$
                     P_j=r_0r_{j+1},\qquad 0\le j\le2 ,
$$
with rightmost composition. Within each face occurrence the three
black flags correspond to its three sides. A step of $P_0$ joins the
two sides at one angle. Explicitly $(a,b,c,d)$ goes to $(c,a,b,d)$,
joining $ab$ to $ca$ at $a$. Let the **partial record** consist of
$P_1,P_2$ and only the directed $P_0$ steps for the retained angles,
up to common renaming.

**Bound.** For records arising this way with $\beta(R)\le s$, the
number of partial records is at most
$$
                           \exp(O(N))\,s! .                         \tag{1}
$$
In particular this bounds the number of inputs, up to another
exponential factor, whenever all the missing angles can be restored
by the following two rules.

1. Copy a known angle across the face, reversing direction.
2. In a tetrahedron join its six local edge occurrences by the known
   angles on its four face occurrences. Restore any angle whose two
   occurrences belong to one connected component of that local
   graph. Repeat using the newly known angles.

For instance the links $AC$ to $AD$, $AD$ to $BD$, and $BD$ to $BC$
permit restoring the angle $AC$ to $BC$. This step can enlarge $G_C$
since the path used the other three corners. In the rules, all the
letters in this example denote local positions within a packet.

One may start the reconstruction test even with all three angles
retained on some sides. Drop one of the three in each such case.
This splits vertices of $R$ or leaves them unchanged and hence never
increases cycle rank. The two remaining steps of the triple suffice
to restore the third by rule 2. Marking which steps were dropped
costs only a bounded number of bits per flag.

Consequently an $O(N/\log(2N))$ upper bound on the minimum cycle rank
over choices completing these rules would give an exponential count.
The existence of such choices for arbitrary inputs is a separate question.

## Reading a partial record

Use $p(i,j)=(P_j i,j)$ and $q(i,j)=(i,j+1\bmod 3)$. The cycle counts
are $c(p)=16N$ and $c(q)=12N$, on $n=36N$ sites. The $P_0$ cycles
are triples and $P_1,P_2$ are fixed-point-free involutions. The graph
of owners has the cycles of $p,q$ as vertices and the sites as edges.
It is connected of rank $\beta=8N+1$.

Use [opposite-arrow cuts](cutting-opposite-arrows-of-a-free-mother-return.md#keeping-the-rank-after-cuts)
on the $p$ side at every unretained adjacency on layer zero. Denote
the number of cuts by $k$. Put
$$
 K=q^{-1}p^{-1}qp,\quad
 h_i(w)=w_{[i]}-w_{[q^{-1}i]},\qquad
 (Mw)_i=h_{p^{-1}i}(w)-h_i(w)
$$
where brackets refer to $K$ cycles. Let $H$ consist of the $k$ cut
coordinates $h_i$. Work over the binary field. The first returns of
$p,q,K$ are exactly those of the three-layer transfer, so $M$ spans
the cycle space of the owner graph. Equivalently one can first
contract the $q$ triples. The $p$ returns are the alternating
two-colour returns involving colour zero and $K$ reads the other
three pairs, which proves this rank assertion directly.

Cuts can share an endpoint. At such a site both pairs of crossings
disappear, with the forward $q$ ports joined together and the reverse
$q$ ports joined together. This is just the combination of the two
individual local rules on disjoint ports. Keep the two other $q$ sites
in the same owner and omit the erased layer-zero incidence. On a
triple with $r=2,1,0$ retained adjacencies there are respectively
$0,1,3$ erased sites. Drop the $p$ owner only in the last case.
All erased coordinates of $M(\ker H)$ vanish, as both adjacent $h$
values are zero. At every join the coefficients agree on $\ker H$.
Thus the new alternating columns span at least the projection of
$M(\ker H)$ with its zero coordinates erased.

Use the same two-site split at every surviving degree-four registration,
grouping the two forward and two reverse $p$ ports separately. It adds
one registration and one independent difference column. Each surviving
layer-zero $p$ owner is now a doubled open path with its two ends
joined across the strands. The other $p$ owners were doubletons.
On $q$, suppressing any erased site passes each strand straight through
as above. The split groups the ports towards predecessor and successor
respectively. These are precisely the subcubic graphs without a $K_4$
minor in the linked proof. Each owner still has a bounded description,
including the order with the missing positions marked. In particular
a $q$ owner with its layer-zero site gone retains the two other
positions in their named layers.

Write $c$ for the number of components of the resulting owner graph,
before or after the splits. Before splitting its cycle rank is
$$
                      \beta'=\beta-(k-4N)+c-1.                    \tag{2}
$$
In fact the number of erased edges minus the number of erased vertices
is $2-r$ per triple, and the number of cuts is $3-r$ there.
The [seed forest](the-seed-forest-on-disconnected-return-graphs.md)
applies to these owners, with the same containment of every fixed
link inside an owner as in the opposite-arrow proof. It therefore
costs at most an exponential factor times the factorial of
$$
                   \beta'-\dim M(\ker H).
$$
The size remains linear. After reading the registrations one reads the
black names as the $q$ owners. Each $P_1,P_2$ step survives, and both
endpoints of each retained $P_0$ step survive. The decoder makes no
identification of the name at a missing position of a $p$ triple,
nor does it need the address of any completely erased triple.

## Exact computation of the charge

On layer $j$, $K$ acts as $P_{j+1}^{-1}P_j$, reading indices modulo
three. Its cycles are the flag labels for an incident vertex and
a tetrahedron, edge or face, respectively for $j=0,1,2$. Call
these labels $xT,xE,xF$ with the incidence occurrence understood.
There are $4N+2E+6N=12N+2v$ of them.

The kernel of $M$ is the space of differences on the bipartite graph
of these incidences, whose two parts are the vertices and the union
of the edges, faces and tetrahedra. Indeed these differences give
$h_i$ constant along each $p$ cycle, since the vertex term cancels
and the remaining two labels are preserved. Connectivity gives
dimension $v+E+2N+N-1=4N+2v-1$, the full nullity by the return rank.
On these potentials the cut rows are just differences between $T$
and $F$. At least one cut was made on every side of every face.
The $T,F$ incidence graph is connected, so
$$
                     \operatorname{rank}(H|_{\ker M})=3N-1 .
$$

For unrestricted $w$ the same cut at corner $x$ of $F$ in $T$ compares
$xT$ with $xF$. Let $J$ be the graph of these $k$ comparisons. Then
$\operatorname{rank}H=k-\beta(J)$. Combining this with (2) gives
$$
 \beta'-\dim M(\ker H)
   = \beta'-\beta + k-\beta(J)-(3N-1)=N+c-\beta(J).               \tag{3}
$$

At $x$ take the full link graph on the ends there, with one link per
angle. It is a connected plane graph with one face per local
tetrahedron corner. The full comparison graph at $x$ is its dual
with each edge subdivided at the corresponding $xF$. Restoring a
retained angle to $G_x$ removes one or both halves of that dual edge
from the comparison graph. Either removal has the same effect on the
cycle space, since both halves have the same coefficient in a cycle.
In a connected plane graph the binary dual cycle space consists of
the primal cuts. Indeed vertex cuts give the dual face boundaries and
the dimensions agree by the plane equality. Thus the cycles remaining
in the comparison graph correspond to differences of potentials constant
on each component of $G_x$. This proves
$$
                           \beta(J)=\sum_x(c(G_x)-1).
$$

Finally $c$ equals the component count of $R$. In the surviving
owner graph $P_1,P_2$ alone connect precisely the black occurrences
of each original edge. These permutations use rank changes 2 and 3,
each followed by 0. Any even-length word of rank changes $0,2,3$
can be written with those steps since $r_0$ commutes with both.
The retained angles then connect those edge classes exactly as
prescribed by $G_x$. Thus (3) equals
$$
                    N+c+v-\sum_x c(G_x)=\beta(R),
$$
as asserted. This computes the charge for the transported column
space. Additional columns after the joins could improve the rank.

## Recovery with no prescribed schedule

For rule 1 use $P_2P_0P_2=P_0^{-1}$, which follows from the commuting
relations for $r_3$ with $r_0,r_1$. If $i\to j$ is known, the opposite
directed step is $P_2j\to P_2i$. For rule 2, both flags of a local
edge in its tetrahedron are interchanged by $P_1$. A simple path
between distinct local edges uses at most five known angles. Each
can be traversed in either direction, with at most one $P_1$ step
before, between or after the traversals. This gives a word of length
at most eleven on $P_1,P_0,P_0^{-1}$ from the source flag to the
target. For a rule 1 step the word is $P_2,P_0^{-1},P_2$ in traversal
order.

Record one such bounded word at each missing source when its step
first becomes available. For a fixed partial record these marks cost
$O(N)$ bits. Repeatedly evaluate any of the words whose instructions
are all available in the current partial permutation and its inverse.
Every evaluation returns the intended target, since all known steps
are restrictions of the true permutations. The earliest outstanding
word in the original recovery order is evaluable, so the order itself
need never be transmitted. Finally the
[flag inverse](pure-triple-origamis-encode-sphere-triangulations.md)
recovers the original action from the three permutations. This proves
the reconstruction claim.

[Checks of overlapping cuts, incidence ranks, split graphs and recovery](verify_split_vertex_angles.py)
