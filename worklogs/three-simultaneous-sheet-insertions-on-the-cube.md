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
