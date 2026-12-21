# Cross-label components and the omitted incidences

The [two trees in the cubic mother](universality-of-the-pure-twisted-square-in-the-flag-mother.md#the-two-trees-on-a-coloured-flag-action)
have a connectivity test on the **omitted** incidences. It uses
the full multigraph, including parallel edges that disappear in the
binary comparison matrix. Write $c$ for the number of components,
including isolated vertices, and $\beta=|E|-|V|+c$ for cycle rank.

## Data and statement

Use a transitive action on $M$ chambers of four fixed-point-free
involutions $a,b,c,d$. Its coloured Schreier multigraph $\mathcal D$ has
one undirected edge per transposition of each involution. Edges
of different colours remain distinct. A label $AC$ is an orbit
under the colours **absent** from its name, here $b,d$. Likewise
$A$ is an orbit under $b,c,d$. Write $n_j$ for the total number
of distinct labels with $j$ letters, counting types separately.

Assume $n_2=M+n_1$. This follows, for instance, when in each
one-letter orbit on $s$ chambers the three types of two-letter
labels there total $s/2+2$. Sum over the one-letter orbits and
count each two-letter label twice. Let $h$ be the codimension in
the binary cycle space of $\mathcal D$ of the span of all alternating
two-colour circuits. An orbit of two colours is one such circuit,
including a digon when the two involutions coincide there.
The condition $h=0$ is the full binary first-return test in this
model. Indeed for the free product of the four groups of order two
the point stabilizer consists of based walks modulo cancellation of
immediate backtracks. A spanning tree gives a free generator per
remaining edge. In binary abelianization these coordinates identify
the stabilizer with the cycle space. Each first return of a product
of two different colours traverses its alternating circuit once.
Changing its base path adds no binary contribution.

Take the graph on $A,C$ labels with one edge per $AC$ label and
the analogous graph on $B,D$ labels with edges $BD$. Each endpoint
is well defined by containment of orbits. Both graphs are connected
since consecutive chambers share at least one endpoint and all
labels occur. Choose a spanning tree in each. Call an edge omitted
if outside its tree. Write $m_1,m_2$ for the two numbers omitted.

* The bipartite graph $J$ has the omitted labels as vertices, and
  **one edge per chamber** in which both labels are omitted.
* The graph $P_{\rm all}$ has the cross labels $AB,AD,BC,CD$ as
  vertices. Use the edges of $\mathcal D$ with new ends as below. In $P$
  keep all vertices and just the edges whose controlling label
  belongs to its tree.

| Colour | Ends in $P_{\rm all}$ | Controlling label |
|---|---|---|
| $d$ | $AB,BC$ | $AC$ |
| $b$ | $AD,CD$ | $AC$ |
| $c$ | $AB,AD$ | $BD$ |
| $a$ | $BC,CD$ | $BD$ |

Each label on a line omits that colour and so is common to both
chambers of the edge. Using both chambers to add a link twice
would give the same components. The proof uses each edge once.

**Theorem.** There is an integer $0\le e\le h$ such that
$$
                     c(P)=1+\beta(J)+e.                         \tag{1}
$$
In particular at full binary rank $P$ is connected exactly when
$J$ is a forest. The two omitted counts need not be assumed equal.

## Proof

The four links at any chamber form a square in $P_{\rm all}$,
and adjacent chambers share one of these links. Hence
$P_{\rm all}$ is connected. In the common edge space over
$\mathbb F_2$ put
$$
 U=\operatorname{Cut}(P_{\rm all}),\qquad
 L=\operatorname{Cycle}(\mathcal D),\qquad
 L_0=\operatorname{Cycle}(\mathcal D_0),
$$
where $\mathcal D_0$ uses precisely the edges deleted from $P_{\rm all}$,
with their **original** ends in $\mathcal D$. A star of a cross vertex is
the alternating circuit on the two omitted colours of that vertex.
For example the star at $AB$ consists of all $c,d$ edges of that
orbit. Thus $U\subseteq L$. A cut in $U$ lies in $L_0$ exactly
when its vertex potential is constant on each component of $P$.
The kernel of taking cuts consists of the global constants, so
$$
                      \dim(U\cap L_0)=c(P)-1.                    \tag{2}
$$

All alternating circuits belong to $U+L_0$. Cross circuits are in
$U$, and each omitted $AC$ or $BD$ circuit is in $L_0$ by the
table. In an $A$ orbit, the sum of all $AB,AD,AC$ circuits there
is zero since each edge of the three colours occurs twice.
The analogous identity holds at each singleton label. Thus at a
leaf of the $A,C$ tree the one remaining tree circuit is a sum
of already included circuits. Strip that tree and then the $B,D$
tree. This proves the assertion and bounds
$e=\operatorname{codim}_L(U+L_0)$ by $h$.

The nonisolated part of $\mathcal D_0$ is made from $m_1+m_2$ disjoint
circuits by identifying two vertices for each edge of $J$.
Indeed a chamber is on at most one omitted circuit of each kind,
and their edge colours are disjoint. Each identification is at
a fresh pair of chamber copies. The resulting component count
on that part is $c(J)$, including each omitted circuit meeting
no other one. Hence
$$
           \dim L_0=|E(J)|+c(J)=m_1+m_2+\beta(J).
$$
This includes $m_1+m_2=0$. The total number of $AC,BD$ labels
is $n_1-2+m_1+m_2$, so the number of cross vertices is
$M+2-m_1-m_2$. Therefore $\dim U=M+1-m_1-m_2$, while
$\dim L=2M-M+1=M+1$. Substitution in (2) proves (1).

## One vertex, all three rank splittings

Use the usual ordered flags of $N$ packets of four symbols, with
moves of ranks $0,1,2$ swapping successive positions and rank
$3$ crossing a matched face. Suppose there is one rank-0 label,
$N+1$ rank-1 labels, $2N$ rank-2 labels and $N$ rank-3 labels,
with the two ends of each rank-1 label distinct as incidences.
These are the one-vertex flag counts. There are $24N$ chambers.
Keep local occurrences distinct even if their global labels
coincide. The numbers of incidences of types
$01,02,03,12,13,23$ are respectively
$2(N+1),6N,4N,6N,6N,4N$. In particular the required identity
for $n_2$ holds.

The table gives the common omitted count $m$ by subtracting the
two tree sizes. Here $b$ counts chambers with **both** incidences
on their trees.

| Rank pairs | $m$ | $\#E(J)$ |
|---|---:|---:|
| $23,01$ | $N+1$ | $3m$ |
| $03,12$ | $3N$ | $2m+b$ |
| $02,13$ | $4N$ | $2m+b$ |

In the first line the $01$ tree takes one of the two incidences
at each edge label. An omitted $23$ is a particular face in a
packet. Its six orders include three edge occurrences with both
ends each. Exactly three chambers therefore contribute, including
when two of the occurrences have the same edge label. In the other
lines the orbit sizes on the two sides are $6,4$ and $4,4$,
respectively. Indeed a packet corner has six orders, a specified
face side or a vertex in a face has four counting both incident
packets, and a packet edge has four. Inclusion-exclusion gives
$|E(J)|=(6+4)m-24N+b$ or $(4+4)m-24N+b$.

Thus $J$ has at least as many edges as vertices in every splitting.
No choice of trees makes $P$ connected. In the first line (1)
already gives $c(P)\ge N+3$. At full binary rank equality holds
there. In fact the $23$ tree selects both incidences of $N-1$
faces, giving a tree on the packets after suppressing these faces.
Each remaining face has one omitted incidence. The omitted $01$
incidences correspond one-to-one to edge labels. Thus $J$ is the
incidence graph of the remaining faces and all edges, counting
each face side once. It is connected. To check this, begin at
one packet and adjoin fresh packets along the packet tree.
The unused face occurrences and their sides start connected.
Each attachment replaces one unused face with three, connected
through three new sides and retaining the three old sides.
After all attachments, identifying the unused face occurrences
and their sides in matching pairs gives precisely $J$, preserving
connectivity. Hence $\beta(J)=3m-2m+1=N+2$.

This concerns the cross-label graph itself. Any extra
identifications in a particular permutation
substitution must be checked separately before applying it to a
[registration graph](two-permutation-pairs-and-the-six-crossing-equations.md#two-adjacent-cancellations-with-no-length-restriction).

[Permutation and binary-space checks](verify_cross_label_components.py)
