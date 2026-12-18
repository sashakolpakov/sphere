# Tracing boundaries of marked Schreier return equations

Use [the marked wheel](packet-start-markers-in-a-wheel-schreier-action.md) with $\eta=C$. Set $K=J^c$, $D=P^{-1}K$ and assume the simple pin $tu\in K$, $t^2u,P^{-1}tu\in J$. Draw the two dependency arrows out of each $i\in K$ towards $ti$ and $P^{-1}i$ when their targets also lie in $K$. Remove the pinned site $tu$, whose generator is already trivial. For each strongly connected component $V$ of the remaining digraph let $f_V$ be its minimum directed feedback vertex set size. Thus deleting $f_V$ sites destroys all directed cycles within $V$.

There is an absolute $A$ such that the finite-abelianization registrations have a code with an exponential part of size at most $A^n$ and, for each component, a permutation on $f_V$ labels. More precisely the number satisfying $\prod_V f_V!\le B$ is at most $A^nB$. In particular the automatically trivial components with one excess arrow in the marked-wheel criterion have an exponential inventory even when there are linearly many cyclic components.

## Two circles and the hexagon for one row

Write $F(i)$ for the position of numerical label $i$ in the unknown full order $W$. Mark $J,D$ on the numerical $t$-circle and $F(J),F(tK)$ on the position circle with successor $w$. Record both cuts. Since $\eta=C\le t_J$ and $C$ is full, $F|_J$ is determined by the two marked start sets and their alignment. The white noncrossing matching gives one fixed order-preserving bijection
$$
       m:D\longrightarrow F(tK),\qquad m(v)=F(tPv)
$$
from the chosen numerical cut to the linear position order. This uses $O(n)$ bits. For $i=tu$ the simple pin makes both $F(ti)$ and $F(P^{-1}i)$ starts, so $v=m^{-1}F(ti)$ identifies the known predecessor and $F(i)=w F(v)$ is known.

The row at $i\in K$ with $v=P^{-1}i$ traces a hexagon on the two circles:
$$
 i\xrightarrow{t}ti\xrightarrow{F}m(v)\xrightarrow{m^{-1}}v
 \xrightarrow{F}w^{-1}F(i)\xrightarrow{w}F(i)\xrightarrow{F^{-1}}i.
$$
Process components in dependency order, sinks first, so any matching edges needed outside the current component are known. In all the hexagons for $V$ keep the deterministic boundary edges $t,m,w$ and the known external $F$ edges. Their union is connected. Indeed assign integer potentials constant on each connected part of this union. On any unknown $F$ edge put its potential difference, oriented source to target. The hexagon then gives exactly the additive row $x_i=x_{ti}+x_v$ with external letters zero. The local coefficient matrix is nonsingular over the rationals: after the common start value and $x_{tu}$ were eliminated using the pin, the square matrix is block triangular on the strongly connected components, and finite global abelianization makes its determinant nonzero. Thus all the potential differences vanish. In the union of the hexagons every missing edge therefore joins vertices already in the same known connected part. The full union of hexagons is connected since two rows share their matching edge at each internal dependency, and $V$ is connected.

The connectivity argument applies to any relative presentation traced by alternating unknown matching edges and known paths. Finite abelianization after setting external letters to one makes all unknown matching-edge endpoints lie within individual known-path components. It uses integer potentials and is independent of the hexagonal shape.

## Decoding the feedback edges

Mark the numerical source labels of all chosen feedback sets and one numerical representative in each component. For each representative record a depth-first tour of a spanning tree of its known boundary graph. Edge operations are chosen from the constant alphabet $t^{\pm1},w^{\pm1},m^{\pm1},F^{\pm1}$. All $F$ steps used by this tour belong to previously solved components or to the initial data. The connected graph of a component has at most six incidences per row, so all tours together have length $O(n)$. In tour order mark both the numerical feedback sources of this component and the position endpoints of their matching edges. They can be put in bijection with one permutation of size $f_V$.

The components themselves need not be listed in dependency order. Store the records by numerical representative. Repeatedly read any pending tour for which every operation is defined on the current partial matching. It traverses its prescribed actual vertices. Thus its endpoint permutation inserts genuine edges, regardless of which feasible tour was replayed first. Also close the partial matching under the rule
$$
   F(ti)\text{ known},\quad F(m^{-1}F(ti))\text{ known}
      \quad\Longrightarrow\quad F(i)=wF(m^{-1}F(ti)).
$$
After every lower dependency has been solved, the correct tour is feasible. With its feedback edges installed the other dependencies in its component are acyclic, so this closure solves them all. This proves recovery of the entire named action. Delimiters, marks and tours have $O(n)$ bits. For fixed such data the endpoint-permutation slots have precisely $\prod_V f_V!$ possibilities. A component with one excess outgoing arrow has just one vertex of internal outdegree two, all others of internal outdegree one. Any cycle avoiding the branching vertex could never reach that vertex, contradicting strong connectivity. Its feedback size is therefore one.
