# A chronological path through the paired numerical tips

On the six-write on-demand sphere a terminal modification produces the simple edge path

\[
d_0,P^B_0,d_1,P^B_1,d_2,P^B_2,d_3,P^B_3,d_4,P^B_4,d_5,P^B_5.
\]

Each \(P^B_i\) still appears twice in the original cyclic numerical register on the edge from the rear subdivision point to \(v\). The same sphere carries a second register on \(uk\) in which each \(h_i\) appears twice. Every chronological edge has a unique true edge with its given ends. The constructor uses two source permutations and a short target. Transfer to independently shuffled four-block orders and to their cut ball requires further work. [On-demand stock](on-demand-ears-and-common-numerical-wedges.md) · [Standalone native checker](verify_on_demand_numerical_clock.py)

## Terminal modifications

At each of the two written slots denote the original interval by \(EF\), its private guards by \(l,r\) and the common switch midpoint by \(h\). Apply five \(2\to3\) moves on faces \(vlr,ulr,mul,muE,uEF\), with opposite vertices \((h,u),(h,m),(h,E),(h,F),(h,k)\), respectively. The last move inserts \(h\) in the original positional sector of \(uk\). The common material persists through the remaining terminal operations.

Split the direct front cap centre on the four-cycle consisting of its two true \(m\) directions, \(h_i\), and the preceding paired tip. In the first cap use a numerical rim vertex for the second breakpoint. Bisect the degree-four split edge to create \(d_i\). Split the paired tip into front and back materials \(P^F_i,P^B_i\) with the guard eight-cycle. At the two true \(m h_i P^F_i\) faces, flip to insert the crossed guard edges. Each links a guard of one written slot to a guard of the other. Those crossed edges and the two original within-slot guard diagonals bound the four-triangle disk coned from \(h_i\). [Centre split](verify_terminal_ear_centre_split.py) · [Paired tip split](verify_paired_tip_eight_cycle.py)

A \(0\to2\) lookup at a true edge \(ab\) on the faces \(abx,aby\) inserts an edge \(xy\) and triangles \(axy,bxy\). For the contact from \(d_{i+1}\), perform a lookup at \(mP^F_i\) between \(d_{i+1}\) and a guard \(g\). Use the resulting face \(gP^F_i d_{i+1}\) and the eight-split seam \(gP^F_i P^B_i\) for a second lookup, this time at \(gP^F_i\). This makes the edge \(d_{i+1}P^B_i\). For the contact from \(d_i\) use three lookups. First print \(d_i g\) at \(mh_i\), then \(d_iP^F_i\) at \(mg\), then \(d_iP^B_i\) at \(gP^F_i\). For every lookup the checker selects the actual incident rays and verifies that the four-triangle disk remains embedded. It verifies all disks again on the final sphere.

For \(r\) writes with compatible true flags the exterior prints cost \(10r\) tetrahedra, the two kinds of splits cost \(8r\) each, and the crossed guard edges cost \(2r\). The time path costs \(6r+4(r-1)\). The checked table grows from 644 to 868 tetrahedra, an increase of \(38r-4\) for \(r=6\), including 56 tetrahedra for the eleven temporal edges. The size of the underlying uncompressed history still depends on its arm lengths.

## Cost of keeping the time path after cutting

The checker computes the first Betti number over \(\mathbf F_2\) of the actual induced red complex. All three choices below include \(m\) and both daughters of every front centre. The figures include the ten exterior print moves per write.

| Other red materials | Before printing the clock | After printing the clock |
|---|---:|---:|
| None | 12 | 12 |
| All \(d_i\) | 6 | 6 |
| All \(h_i\) | 18 | 24 |

With only the centre daughters and \(m\) red, the full path is blue and the red rank is two per write. With the \(d_i\) red, the rank drops to one per write, but the path must pass the red midpoint at every step. In its link the two cap daughters and the two \(m\) directions form a four-edge circle. The old tip and the current switch midpoint start on opposite sides. The two contact constructions extend these directions along blue link edges. A local push-off joining the resulting germs must cross the circle. With \(h_i\) red, the first lookup at the red edge \(mh_i\) adds one to the red rank per write. The two extra private \(mh_i\) edges per write from the exterior prints also contribute to the displayed figures. [Four-block sphere and its complete disk system](disks-for-the-exterior-of-the-printed-rear-rose.md)

For the separate four-block stock with \(r=2p\) writes the four orders give \((p!)^4\) labelled histories. Recovering all four orders in a linear-size cut ball up to \((2r-1)!!\) cap pairings and exponentially many local marks would leave \(r\log r+O(r)\) logarithmic multiplicity. A budget of \((4r-1)!!\) pairings for \(2r\) unindexed cuts spends the entire leading term. A counting transfer therefore needs a time register compatible with the one-cut-per-write construction, or a way to recognize enough of the extra scar pairs. The six-write calculation verifies the path, disk incidences, tetrahedron cost and the three red ranks.

Run from the repository root with Regina available.

```sh
python worklogs/verify_on_demand_numerical_clock.py
```
