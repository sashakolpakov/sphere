# Two marked fillings of the private packet torus

Changing the first \(A\) bank in the [four-page private source](the-ten-face-return-for-a-private-four-page-source.md) gives two fillings with a verifiable permutation read. Each \(B\) mark appears between the designated consecutive sectors on the unchanged donor numerical edge. The private vertex of that mark is joined by a single true edge to the \(C\) corner of its own \(A\) window on the same numerical register. The [verifier](verify_private_torus_fillings.py) checks both ends after simultaneous substitutions.

On the six-source stock, use the incoming \(A\) bank and outgoing \(C\) bank. Keep the nine cap flags otherwise unchanged. The new vertex \(P\) has torus link. The two populated old donor edges occur in this link as edges with a common formal \(D\) endpoint and different formal \(Q\) endpoints. An embedded four-face disk with vertex ends \(Q,P\) identifies the two \(QP\) directions. In the table with the first source active, its faces are 696, 10, 698 and 701. The original tetrahedron flags in the verifier select this disk directly.

* In filling \(\lambda\), cap the resulting torus along the two-edge loop on the populated \(QD\) directions, then fold the two new faces of the corresponding disk. This restores the working donor edge. The table has 384 tetrahedra, one genus-15 boundary component and fundamental group \(F_{16}\).
* In filling \(\beta\), use the three-edge slope on torus faces 698, 722 and 723 of the intermediate table. The result has 378 tetrahedra, one genus-15 boundary component and fundamental group \(F_{15}\). The two populated donor directions stay separate.

The extra generator in the first case is visible directly in the three-edge read. The embedded six-face sphere with faces 383, 688, 689, 694, 721 and 724 in the 384 table intersects this read once modulo two. Its three edges go from the marked private vertex \(R\) to the donor \(C\) corner, from that corner to the far numerical pole \(U\), and back from \(U\) to \(R\) on the \(B\) mark. Their true edge indices are 225, 165 and 396. The two-sheet cover obtained by exchanging sheets across precisely those six triangles takes the lifted loop from one \(R\) lift to the other. Consequently surgery by cutting this sphere must change at least one of these three marked incidences.

## Simultaneous fillings

The input has \(56k\) cells. Substitution on one source adds 48 cells for \(\lambda\) and 42 for \(\beta\). Both substitutions change the same old faces. All changed donor tetrahedra near the \(A\) window are in rows zero and one of the donor circle join. The two near its \(B\) window are in row three. Each private source contributes only faces of its own 28 old tetrahedra. The verifier replaces the actual face pairings, checks disjointness of the old altered face flags, and then checks the two true numerical reads for every source.

For the permutation \(\pi(i)=i+4\pmod8\), make \(q\) consecutive sources of type \(\beta\) and the rest of type \(\lambda\). Regina gives the following full tables.

| \(q\) | Tetrahedra | Genera of ideal-vertex links | Generators, relators in simplified presentation | First integral homology |
|---:|---:|---|---|---|
| 0 | 832 | none | 8, 0 | \(\mathbb Z^8\) |
| 1 | 826 | none | 7, 0 | \(\mathbb Z^7\) |
| 2 | 820 | 1, 1 | 8, 1 | \(\mathbb Z^8\) |
| 4 | 808 | 2, 2 | 8, 1 | \(\mathbb Z^8\) |

The two ideal vertices in the last two rows are the endpoints of the shared donor edge. Thus retaining the permutation while filling individual torus cusps is compatible with a genus cost at the two shared poles. The table gives concrete paired surfaces on which to test a joint filling construction. It does not assign a sphere to the crossing rows.
