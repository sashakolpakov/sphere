# Reading all arrows between strong components in the paired-letter test

Use the [contact equation](the-contact-permutations-of-a-paired-letter-action.md)
and the [directed cut calculation](directed-cuts-of-a-paired-letter-action.md). Products are
rightmost first. Put one vertex at each cycle of $U$ and direct edge $i$
from the vertex of $A_i$ to that of $B_i$. A strong component is a
class for mutual reachability by directed paths. Its **internal action**
retains just its own cycles and the letters of edges with both ends
in that component, in the induced cyclic orders.

Let $E_m$ count [passing paired actions](fusing-the-orbits-of-paired-letters.md)
up to index renaming. Write $C_s$ for the same count restricted to strongly
connected directed graphs. For some absolute $c$ we have
$$
 C_m\le E_m\le c^m
       \max_{\substack{s_1,\ldots,s_t\ge1\\ \sum_j s_j\le m}}
                   \prod_{j=1}^t C_{s_j}.                         \tag{1}
$$
In particular bounded internal sizes, even with arbitrarily many
edges between the strong components, give only exponential growth.
The proof charges every original edge for only two bits in addition
to the first plane pair and the records of the internal actions.

## Information known at a fixed pair

Each cycle has both kinds of letters. Write $\alpha,\beta$ for the
first returns of $U$ to the two kinds on the common index set.
For each $j$ let $D_j$ be the ordered string of $B$ indices
immediately preceding $A_j$ in $U$, possibly empty, and define
$L_i=j$ if $i\in D_j$. Our given data are the strings and
$$
                      \omega=\alpha\beta\alpha^{-1}.
$$
These are known from the contact pair. Together with $\alpha$ they
recover $U$ by concatenating the lists $B_{D_j},A_j$ along $\alpha$.
In each connected action with full binary rank the undirected graph
of arrows $i\to L_i,\ i\to\omega i$ is connected. Indeed a colouring
constant along them is constant on the strings with their final
indices, hence invariant under $D=U\alpha_A^{-1}$ when extended
equally to both types. It is invariant under $[JD]_A$ and therefore
under $r=\omega[JD]_A^{-1}$. This gives a colouring invariant under
$D r_A,J$, which is constant by the contact theorem.

Deleting all edges incident to a sink strong component from outside
is a directed cut. Its two shores, component by component, have
full binary rank and satisfy the cycle equality by the directed cut
calculation. The sink action has trivial group as a quotient of the
whole group. For the other shore apply this same quotient argument
to $JU^{-1}J$, using the [group duality](group-labels-on-the-contact-equation-in-the-mother.md)
both before and after the cut. An isolated component merely splits
off as a free factor. Successive sink deletions therefore show that
each internal action passes. In particular each original cycle has
at least one internal $A$ and at least one internal $B$, and the
internal actions are connected. Deleting a sink does not change
the strong components on the remaining vertices because a directed
path leaving the sink is impossible.

## Recognizing a sink

Record the two subsets
$$
              K=\{i:\ i\text{ internal}\},\qquad H=\alpha(K).
$$
Write $[p]_S$ for first return to a subset, retaining its original
names. On $K$ let $\alpha_0=[\alpha]_K$, $\beta_0=[\beta]_K$.
These are the disjoint internal orders. For the argument only,
put $\theta=\alpha\alpha_0^{-1}:K\to H$. Thus $\theta i$ is the
first name after the previous internal name on the way to $i$
around $\alpha$. It equals $i$ exactly for $i\in K\cap H$.
The permutation
$$
                   [\omega]_H=\theta\omega_0\theta^{-1},
       \qquad \omega_0=\alpha_0\beta_0\alpha_0^{-1}               \tag{2}
$$
is known even though $\theta$ is not. For $i\in K$, the internal
target $L_i^0$ is the first internal name starting at $L_i$ and
following $\alpha$ zero or more steps. Thus for $j\in K\cap H$
$$
                       L_i^0=j \iff L_i=j.                     \tag{3}
$$
Indeed the immediate $\alpha$ predecessor of such a $j$ is internal.

Form the graph on $K\cup H$ with the arrows of $[\omega]_H$ and
$i\to L_i$ for all $i\in K$, including all targets as vertices.
Take any ordinary connected component $S$ lying wholly in $K\cap H$.
These components are exactly the sets of internal names of sinks.
For one direction, (2) and (3) imply that $S$ is a connected
component of the internal target and permutation graph, so it is
the entire internal name set of one strong component. Since all
its names have internal $\alpha$ predecessors, and each cycle has
an internal name, it has no outgoing edge. Conversely for a sink
all its $A$ indices are internal. Its internal name set is contained
in $K\cap H$, and (2), (3) and internal connectivity give just
one complete component of the displayed graph. A sink always exists
since contracting mutual reachability leaves an acyclic directed graph.

## Propagating the arrows and updating the record

Use the first available sink in the inherited naming order. Its
internal contact data are just $[\omega]_H$ on $S$ and the strings
$D_j$, $j\in S$, with noninternal $B$'s removed. After specifying
the internal action and aligning these data, we have $\alpha$ on
$S$. In particular we know all the sink cycles including incoming
$B$'s, by using the full $D_j$'s. Let $P$ be the indices of these
incoming $B$'s. On $S\cup P$ the permutation $\beta$ is now known.
Every cycle of this restriction meets $S$. Hence
$$
                         \alpha(\beta i)=\omega(\alpha i)
$$
propagates uniquely to all of $P$.

Discard the sink and its incident edges. On the remaining names
$N$ the new $\beta$ is the ordinary restriction because all erased
$B$'s lie in the sink. To update $\alpha$ by first return, let
$d$ send each $j\in\alpha(N)$ to the first name in $N$ starting
at $j$ and following $\alpha$ until reaching $N$. The domain
$\alpha(N)$ is the complement of the known $\alpha(S\cup P)$.
This bijection uses only the already recovered arrows out of $P$,
since no walk from $N$ on $\alpha$ enters $S$. The new order
on the remaining names is $d\alpha|_N$. Its conjugation of the
remaining $\beta$ is
$$
                    d(\omega|_{\alpha(N)})d^{-1}.
$$
This is known, as are the new bit sets $K\cap N$ and
$d(H\cap\alpha(N))$. The new strings are obtained by concatenating
the strings before the erased $A_p$'s, $p\in P$, with the one
at the next retained $A$ in their original order. Only arrows out
of $P$ are needed to compute these chains. Each terminates since
there is an internal name on every cycle. After the recursive
reading the old arrows out of $N$ are recovered by applying $d^{-1}$.

The initial pair has at most exponentially many anonymous possibilities
and may be named canonically. A strong component of internal size $s$
uses one of $C_s$ choices. The alignment with its known strings and
permutation is determined by one image, since a renaming preserving
these data preserves the transitive contact pair. It costs at most
$s$ choices, whose product is at most $2^m$. Ordered lists of internal
sizes of total at most $m$ likewise cost only exponentially many choices.
This proves (1). In particular, when each component is a single cycle
with one internal loop, the initial contact data and the two bit sets
alone determine the action.

[Checks of the sink decoder](verify_contact_sinks.py)
