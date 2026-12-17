# Three simultaneous sheet insertions on the cube

A sphere action in the six-word model can extend to another sphere by three sheet insertions for which **every** nonempty proper subbatch already has positive binary first Betti number. In each of the three permutations every new sheet merely subdivides an old arrow. All rows and their intermediate restrictions can therefore be specified without choosing a triangulation drawing. [Sphere dictionary](a-single-imprimitive-target-for-sphere-triangulations.md)

On the eight numbers from 0 to 7, let \(A,B,C\) add the binary masks 1, 2 and 4, respectively, by exclusive or. Introduce the three letters \(u,v,w\).

| Row | Old arrow source | Fresh names encountered before its old target |
| --- | --- | --- |
| \(A\) | 6 | \(u,v,w\) |
| \(B\) | 3 | \(v,w,u\) |
| \(C\) | 6 | \(u\) |
| \(C\) | 5 | \(v\) |
| \(C\) | 0 | \(w\) |

Both the cube action and the resulting eleven-sheet action give spheres. The exact binary first Betti numbers for the restrictions are as follows.

| Retained fresh names | None | \(u\) | \(v\) | \(w\) | \(u,v\) | \(u,w\) | \(v,w\) | All |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Binary first Betti number | 0 | 1 | 1 | 2 | 1 | 1 | 1 | 0 |

The attached checker forms the entire complex using two tetrahedra per sheet. It glues equally named faces between opposite shores by the four permutations \(1,A,B,C\) and checks both sphere recognitions with Regina. Independently, it evaluates the six first-return families as binary cellular boundaries for every restriction. The three-sheet example escapes any enumeration rule that demands spherical intermediates at each one-sheet insertion. [Reproducible checker](verify_simultaneous_cube_insertions.py)

## A simultaneous necessary condition

Fix an arbitrary old transitive triple. Suppose each fresh name \(t\) occurs in all three rows by subdivision of old arrows. Multiple names may occupy one arrow. For each pair \(U,V\), make a graph \(G_{UV}\). Its vertices are the occupied old \(UV^{-1}\) face circuits. Edge \(t\) joins the circuits of its old \(U\)- and \(V\)-arrows, with a loop when they agree. Identifying a black sheet with the start of its old forward arrow makes the circuits on sheets the cycles of \(V^{-1}\circ U\). A reversed \(V\)-step running toward its black endpoint belongs to that endpoint's circuit.

Let \(D_{UV}\subseteq\mathbb F_2^k\) be the cut space of this graph, with one coordinate per fresh name. The extended six-word quotient has binary first Betti number at least
\[
  \dim\ker\bigl(D_{AB}\oplus D_{BC}\oplus D_{CA}
            \longrightarrow\mathbb F_2^k\bigr),
  \qquad (d,e,f)\longmapsto d+e+f .
\]
In particular a nonempty common cut of the \(CA\) and \(BC\) graphs prevents a sphere for every choice of order on the subdivided arrows. A sphere requires the sum of the three graph ranks to be at most \(k\).

To see this, split the three occurrences of every fresh name into separate subdivision points on the old arrows. Join the three points by two auxiliary edges forming a tree. Contracting all these trees returns the new graph. Equivalently a change between two row ports at the same fresh letter uses the path in that tree. Set the value of every subdivided old arrow segment to zero. Prescribe the values of the three port changes at \(t\) by \(d_t,e_t,f_t\). The equation \(d_t+e_t+f_t=0\) is exactly the compatibility condition for these three values on a tree. An extended single-row circuit always stays on its row. A mixed first return projects to a closed walk of the old face graph, switching old circuits only across the edges \(t\). Its value on a cut is zero. Finally, the union of the fully subdivided old arrows is connected and all its segment values are zero. Any nonzero auxiliary edge value can be detected by closing it through that connected graph. This injects the kernel into binary cohomology.

For the cube example \(G_{AB}\) has three parallel edges between distinct vertices. Graph \(G_{BC}\) has parallel edges \(u,w\) and a loop \(v\). Graph \(G_{CA}\) has parallel edges \(v,w\) and a loop \(u\). The columns of the three binary cut spaces are therefore 111, 101 and 011. They are independent over \(\mathbb F_2\), although every nonempty proper restriction has a dependence. The sphere check above verifies the full nonabelian conclusion separately. The numerical source for \(C(w)\) cannot be moved to a new component independently under this incidence rule. Its two old facial circuits must still agree with the indicated circuits of \(u\) and \(v\), respectively.

## Transplanting the packet to a larger sphere

For each row pair \(U,V\), suppose each touched old face cycle belongs to a different \(\langle U,V\rangle\)-orbit from the other touched face cycles of the same pair. Start with any old sphere. In the old six-return presentation, omit every touched mixed relator and keep every old pure relator and every untouched mixed relator. The partial presentation still gives the trivial group. Indeed, the \(1,U,V\) residue in each old orbit is spherical. Its graph with its pure and mixed faces attached remains simply connected after opening the interior of any single face. The omitted word can therefore be derived using just the pure and retained mixed relators of this residue. Do this for all touched residues independently.

It follows that the exact new group has a presentation consisting only of the auxiliary port-change letters from the proof above and the new mixed face walks. Before adjoining those mixed walks, the subdivided old graph with its retained faces has trivial fundamental group. Contract a tree connecting all its points. The old loop generators then all die using its own relators. The two auxiliary edges at every fully active new name remain free at this stage. The new mixed walks can now be read by recording only their port changes, with signs. The orientation and cyclic order of the marked old row-arrows on each touched face determine these walks, including the order of fresh names on repeated arrows.

Consequently a packet with the marked oriented face incidences of this cube example gives the trivial new group on **any** sphere host satisfying the separate-orbit hypothesis. The assumption holds on the cube because the two occupied old faces in each pair differ in the binary coordinate unchanged by that pair. The six-word sphere criterion then gives a sphere for the larger host too. This transfer requires the three simultaneous old face incidences and the cyclic orders at the chosen ports. Counting choices of single old arrows disregards these constraints.

## Permuting contacts across copies

Take \(s\) copies with persistent copy labels. The old host may connect the copies through other arrows provided that all six occupied old face circuits per copy stay distinct with the same named ports. For example, the old \(C\)-arrows at 7 can be reconnected cyclically without changing any of these circuits, since 7 lies in none of the four occupied \(AC\) or \(BC\) cycles. The computation below only needs their incidence lists and connectedness of the old host.

Insert one triple per copy, freely changing the copy assignment independently at **every** row and every role, once per copy in that role. Name \(t_i\) by its copy in row \(A\). Let \(\beta_t(i),\gamma_t(i)\) be the copies occupied by its \(B,C\) ports. Each of these six maps is a permutation. Spherehood forces all six to be the identity, even if the local orders of the inserted sites can also vary.

Indeed every one of the three old face graphs has \(2s\) vertices. In each graph one role supplies a perfect matching of the two parts, one old face of each type per copy. Its graph rank is therefore at least \(s\). There are only \(3s\) inserted sites. The cut-space bound forces all three ranks to equal \(s\), so every connected component of every face graph consists of exactly one vertex of each type. In \(AB\), the three roles all cross and pair the same vertices, forcing \(\beta_u=\beta_v=\beta_w=\beta\). In \(AC\) the role \(u\) has both ends in the first part, forcing \(\gamma_u=1\); the crossing roles have \(\gamma_v=\gamma_w\). In \(BC\), the role \(v\) has both ends in the first part, giving \(\gamma_v=\beta\); the crossing roles have \(\gamma_u=\gamma_w\). These equations imply the assertion. A numerical clock intended to enable arbitrary inter-copy registration in this packet must alter its occupied face circuits or the local incidence rule.
