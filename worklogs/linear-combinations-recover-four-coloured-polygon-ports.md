# Recovering four-coloured port pairs with merged return circulations

Let \(2n\) be the number of tetrahedra in the rooted four-coloured
model. Write \(g\) for the minimum incidence-graph cycle rank over
the colour pairs, and \(r=(g-b)_+\) for a first Betti budget \(b\)
over any field \(F\). At each given \(g\), the number of closed
orientable manifold tables satisfying that budget obeys
\[
 \log \#\ \leq\
 \left(g-\frac{r^2}{n}\right)\log(n+1)
       +O\!\left(n(\log\log(n+3))^2\right).
\]
For \(b=0\) the coefficient is at most \(2n/9\) at degree \(n\), or
\(1/9\) per coloured tetrahedron. The earlier bounds in this model
were \(5n/18\) over every field and \(8n/29\) in characteristic two.
The improvement is at the original **coloured** size.
[Four-coloured presentation and port records](../coloured-return-pairing-count.md)
· [Characteristic-two sweep](../coloured-jacket-sweep.md)

## Recovery in a square minor

Choose the minimizing pair \(01\), a spanning tree of its incidence
graph, and an invertible \(r\)-by-\(r\) minor of the signed return
matrix. The rows are cotree port pairs and the columns are oriented
\(23\)-circuits. Such a minor exists because the circulations have
codimension at most \(b\) in the cycle space. Each row has even full
perimeter \(d_i\geq2\), and the total perimeter over all port pairs
is \(2n\).

For an invertible square matrix \(A\), write \(t_i\) for the number
of nonzero entries of row \(i\) and put
\[
               \Phi(A)=\sum_i f(t_i),\qquad f(t)=\min(1,2/t).
\]
Each active column is a weighted sum over a set of original circuits.
Keep these sets disjoint throughout and measure their masses by the
sum of their full raw circuit lengths. Start with singleton sets.
The following eliminations designate at least \(\Phi(A)\) rows for
reverse recovery.

* At degree one delete the row and its only column, designating that
  column as the row's witness.
* At degree two replace the two incident columns by one nonzero linear
  combination cancelling this row, and delete the row. Designate the
  child of smaller mass as witness and merge the two column sets.
  Both new coefficients are nonzero. The two operations leave
  nonsingular smaller matrices by pivot elimination and never
  increase another row's degree. They cost at most one unit of
  potential, paid for by the designated row.
* If all degrees are at least three, match each column \(j\) to a
  distinct row \(i_j\) using nonzero entries of \(A^{-1}\), so that
  deleting row \(i_j\) and column \(j\) leaves an invertible minor.
  For at least one such pair the deletion has nonpositive potential
  drop. Indeed put \(\Delta_i=f(t_i-1)-f(t_i)=2/[t_i(t_i-1)]\).
  In the sum over these deletion options the positive charges are
  \(\sum_i f(t_i)\). Each row earns \(\Delta_i\) from at least
  \(t_i-1\) of the options, since its own matched deletion occurs
  only once. These credits cover the charges. Choose an option
  with nonpositive drop and supply this row's mate as a seed.

Every column left after a designated step vanishes on the row just
removed. All later columns continue to vanish there. In reverse order
the witness of a designated row \(i\) therefore has nonzero incidence
on \(i\) and zero incidence on every other still-unknown row. A
nonzero incidence is needed only in \(F\). No coefficient appears in
the code. The empty minor needs no steps.

## A literal walk despite cancellations

Fix a witness in this reverse order. Take the union of its original
oriented \(23\)-circuits with their field coefficients. Each circuit
alternately follows an ordinary colour-\(2\) or colour-\(3\) strand
within one named component and crosses to its mate port. At the
still-unknown rows erase the inter-port crossings and identify strand
ends **on each individual port** to a vertex. Keep the strand edges
and the installed crossings everywhere else. The boundary of the
resulting weighted chain vanishes except at the two target ports,
where its values are opposite and nonzero. Indeed the contribution
on each side of a row is, up to the side sign, its signed coordinate
in the witness. This calculation also applies in characteristic two.
The endpoints are in the same component of the undirected support,
since the sum of the boundary over any component is zero.

Take a simple path between these ports in that support. Undoing the
local identifications gives a program at the source port. It specifies
an initial strand end, one ordinary strand step or an installed
crossing at a time, and an end index at each switch inside the current
port. The last step identifies the destination port. A program of
raw witness mass \(m\) has \(O(m)\) steps since every native strand
and crossing in its support comes from those original circuits and the
support path is simple. If all unknown ports have at most \(D\) ends,
its cost is \(O(m\log(2+D))\) bits. Only switches at unknown ports
need an end index. Crossings at installed ports use their stored
offset and direction.

These instructions reference individual moves. A switch stays within
its specified port even if that pair was installed earlier than in
the proof order. Thus a program whose required crossings have been
installed always reaches the same destination. Store each program on
its source port. Execute any ready program and install its true
identified pair, repeating until all are installed. The reverse
elimination order proves completion. The decoder uses neither the
minor nor the column sets, coefficients, witnesses or elimination order.

## Controlling repeated use of a circuit

Supply every designated pair of perimeter larger than \(D\) as an
additional seed. There are at most \(2n/D\) such pairs. At a merge
where both children have mass greater than \(B\), also seed the row.
The disjoint merge forest has initial mass at most \(2n\). It has at
most \(2n/B\) nodes with both children heavier than \(B\): retain
the nodes heavier than \(B\) and suppress unary vertices. Each leaf
of this forest has disjoint mass greater than \(B\), and the number
of branching vertices is bounded by the leaf count.

A raw circuit occurrence belongs to at most \(1+\log_2 B\) chosen
smaller children of mass at most \(B\). Each time its current set
is chosen, the set at least doubles in mass in the resulting parent.
Each occurrence contributes also to at most one degree-one witness,
since at such a step that column is removed. All programs together
therefore use \(O(n(1+\log B)\log(2+D))\) bits.

Before the two extra seed rules, the number of designated rows is at
least \(\Phi(A)\). Since \(1\le t_i\le d_i\), and the even perimeters
satisfy \(d_i\ge2\), this gives
\[
       \Phi(A)\ \ge\ \sum_i\frac{2}{d_i}
             \ \ge\ \frac{2r^2}{\sum_i d_i}
             \ \ge\ \frac{r^2}{n}
\]
when \(r>0\). Following the original port encoding, record the rooted
plane components, spanning-tree identifications, polygon shifts and
the subset of port pairs to be decoded by programs. These records
cost \(O(n)\) bits. The other cotree mates can be supplied by a
permutation on at most \(g-\Phi(A)+2n/B+2n/D\) items. Take
\(B=D=\lceil\log(n+2)\rceil\). The loss from the extra seeds is
\(O(n)\) in the logarithm, and the program lengths give the stated
error. Finally \(g\le(n-1)/3\) and \(g-g^2/n\) increases on this
interval. Summing over \(g\) proves the coefficient \(2/9\).

## Three-ended ports in the cubic amalgam

The same proof applies to the torsion-free index-\(6a\) subgroups of
\(S_3*_{C_2}S_3\) with one peripheral product. In the
[three-ended port presentation](../cubic-spot-pairing-count.md) let
\(h\le a\) be the incidence-graph cycle rank and \(q_0\) the smaller
cut-side genus, with \(2q_0\le b\). The rooted component records cost
\(O(a)+2q_0\log(a+1)\). All port degrees are three and the total
circuit length is \(3a\). An invertible minor of size \((h-b)_+\)
has potential at least \(2(h-b)_+/3\). The strand-walk proof uses
the two separate spots of a pair as distinct vertices when their
crossings are removed. It therefore applies even when those spots
lie on the same component. With \(D=3\) and
\(B=\lceil\log(a+2)\rceil\) the logarithm of the subgroup count is
at most
\[
  \left(2q_0+h-\tfrac23(h-b)_+\right)\log(a+1)
                  +O(a\log\log(a+3)).
\]
In particular at \(b=0\) the coefficient over every field is \(a/3\),
improving the earlier \(4a/9\) and its characteristic-two refinement
\(3a/7\). Genus records and flag choices are exactly those of the
cubic port presentation.

The [verifier](verify_coloured_merged_port_walks.py) implements the
three matrix operations over \(\mathbb F_2,\mathbb F_3,\mathbb F_5\)
and reconstructs a literal strand path at every designated row from
its actual support. It includes a dense minor requiring a seeded
deletion and examples in which a path switches ends at an unavailable
port. The finite tests exercise the decoder independently of the
counting estimates.
