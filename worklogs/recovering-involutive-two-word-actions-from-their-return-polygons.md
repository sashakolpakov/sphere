# Recovering involutive two-word actions from their return polygons

Consider the [two-word flag-mother action at 36n tetrahedra](two-permutation-words-from-a-periodic-sheet-action.md). Write p=P=σλ, q=Q=λσ²λ²σ², and suppose the sheet product qp is full and c(p)+c(q)=n+1. Among actions for which p is an involution, including arbitrary fixed points, the number of passing simultaneous-conjugacy classes of (λ,σ) is at most Cⁿ for an absolute C. This holds with no restriction on σ or on the orders of the products of the two matchings below. In fact vanishing mod-two first homology suffices for this upper bound.

## An extra quotient of the filled stabilizer

The ambient free group has basis p,σ. In the tree chart the native group is the based Schreier group after filling all first returns of the words p and q. Indeed the p- and q-cycle incidence tree has all its independent paths supplied by their own cycle loops. Put

    x = σ⁻¹pσ,      u = pσ,      r = xp.

In the free group x=u⁻¹pu. Since p acts as an involution, every lift of p² is killed, including on fixed sheets. Thus in the filled paths one can use p²=x²=1. The sheet permutations and the words modulo these filled paths satisfy

    q = x p x σ = r²u,      ux=pu,      qxq⁻¹=r³x.

The first identity follows by expanding the nine-phase word. The last follows by conjugating x first by u and then by r², using p=xr and xrx=r⁻¹.

Use oriented Schreier edges for the basis p,u, introducing x with the indicated conjugacy squares. The x-cycle returns are conjugates of p-cycle returns. After filling them, each p- or x-transposition is one undirected edge and its fixed loops are killed. Let D range over the orbits of ⟨p,x⟩. Their two-coloured graphs are paths or alternating cycles, allowing a singleton or a pair of parallel edges. Impose as additional relations all r-cycle returns. In a cyclic component a full r-return traverses the alternating polygon, and in a path there is already no circuit. All these components now have trivial group and may be contracted to separate vertices.

The square ux=pu identifies the u-edge at i with that at xi, preserving directions. The remaining directed graph has one edge per x-orbit O from D(O) to the dihedral component containing its p-orbit uO. The only remaining return family consists of the q-cycles. Each occurrence indexed by sheet i traverses the unique directed edge of its x-orbit, since the subsequent r² portion lies inside one contracted vertex. These polygons and edges therefore give an explicit quotient of the original filled stabilizer. Its mod-two first homology is a quotient of the original homology as well.

## Reading the vertex incidences

At a vertex D the incoming ends are indexed by the p-orbits on D, and the outgoing ends by its x-orbits. They are separate ends even for a loop edge. Each sheet j in D gives a polygon corner from the incoming end [j]ₚ to the outgoing end [r²j]ₓ. Indeed before the turn one has just followed a u-edge arriving at j; the next q-step begins at r²j. Every end in this link has degree one or two, the size of its orbit under its corresponding involution. Thus splitting D into one vertex for each connected component of this link gives vertices with path or cyclic links. Every directed edge has exactly one or two polygon occurrences. The resulting connected components are compact surfaces with boundary allowed, obtained by gluing the indicated polygon sides with their given directions. This description permits nonorientable components.

Take one node per such surface and one per original D. Join them once per split vertex, according to which surface contains it and which D it came from. This incidence graph is connected by transitivity of p,q. Recovering the quotient above amounts to identifying the split vertices according to its D-nodes. The group is the free product of the surface groups and a free group of rank equal to the cycle rank of this incidence graph. For example add a new point per D and an interval from each split vertex to that point. The new stars may be contracted individually. Instead contracting a spanning tree of the incidence graph gives the stated free product, since every attaching interval ends in a point.

On a pass the incidence graph is consequently a tree and each surface is a disk or a sphere. The same follows from vanishing mod-two first homology: a compact connected surface with trivial first homology over this field is a disk or sphere. This uses only a necessary quotient.

## The inverse from at most exponentially many records

Give the incidence tree a root and order its children. At a surface node record its plane cellulation, cap its boundary face if present and mark the cap. Distinguished roots, directed edges and the cyclic orientations of all return polygons cost exponentially many choices in their total size. A rooted sphere map, including loops and repeated sides, has exponential inventory by recording a spanning tree with its corner slots and the complementary noncrossing edge pairing. For an entering edge of the incidence tree root the map at a corner of its attached vertex. Associate the other vertices in a canonical rooted traversal order with its child D-nodes. At a D-node the children are the new surface nodes, each entered at its own distinguished vertex. Sizes, orders and types can all be supplied by ordered tree and composition records of total linear size. Indeed there are n polygon sides counted with multiplicity, every split vertex is incident to at least one corner, and every graph edge has one or two occurrences. This restores all split maps and the original D at every split vertex using C₀ⁿ possibilities.

Use the directed occurrences of all q-polygons as the n sheet names. Their cyclic lists directly give q. The two occurrences of the same directed edge are paired by x, and a single occurrence is x-fixed. This already determines the permutation

    r³ = (qxq⁻¹)x

on those names. A sheet's D is the one at the initial vertex of its directed occurrence. On any D, the permutation r=xp has at most two cycles: it walks two steps at a time around an alternating circuit, or traverses an alternating path reflecting at its fixed endpoints. The same conclusion follows since ⟨r⟩ has index at most two in ⟨p,x⟩. Hence r³ on D has at most six cycles. Recover r|D by choosing an element commuting with the known r³|D. The centralizer has at most 6! |D|⁶ possibilities by mapping whole cycles with offsets. Across all D this costs at most C₁ⁿ. Retaining only the actual cube roots gives the same upper bound.

Finally compute p=xr, u=r⁻²q, σ=pu and λ=σ⁻¹p. These recover the complete original simultaneous-conjugacy class. The argument counts outputs even when several return components or several orientations allow different encodings. The [verifier](verify_involutive_periodic_return_polygons.py) reconstructs the sheet permutations from their directed occurrences and checks the binary rank of the extra quotient against its split factors.
