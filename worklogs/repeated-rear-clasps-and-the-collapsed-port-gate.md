# Repeated rear clasps and the collapsed port gate

All six permutations of three green stations support three successive private-handle exchanges with independently selectable signed clasp readings. Scrambled schedules of four and eight stations support four and eight exchanges, respectively. The charts start with all the private handles already present. At every stage the same three physical edges support every dormant front, rear and mount row. The [schedule checker](verify_repeated_registered_rear_clasps.py) carries the old cycles through each subsequent exchange and computes their integral linking numbers in the final three-sphere.

Let \(R_i\) be the red circuit of donor \(i\), and \(G_i^0,G_i^1\) the two marked green circuits at its requested spatial station. In every final chart tested,

\[
\operatorname{lk}(R_i,G_j^s)=s\,\delta_{ij},\qquad s\in\{0,1\}.
\]

The red circuits are disjoint from one another and from every green circuit. The final turn in the link of the mount pole \(M\) leaves each green circuit simple. Two green choices belonging to different donors meet only at the rear pole \(w\). Removing that one vertex therefore separates selected paths of different donors. Each row below represents one face-pairing table with both marked choices available for each donor.

| Green schedule | Tetrahedra after successive restorations | Edges in the successive mount turns |
|---|---|---|
| 32, 38, 45 | 1,147 / 1,776 / 2,405 | 6 / 8 / 8 |
| 32, 45, 38 | 1,147 / 1,776 / 2,405 | 6 / 8 / 8 |
| 38, 32, 45 | 1,147 / 1,772 / 2,405 | 6 / 6 / 10 |
| 38, 45, 32 | 1,147 / 1,776 / 2,401 | 6 / 8 / 6 |
| 45, 32, 38 | 1,147 / 1,772 / 2,401 | 6 / 6 / 8 |
| 45, 38, 32 | 1,147 / 1,772 / 2,397 | 6 / 6 / 6 |
| 57, 41, 65, 49 | 1,337 / 1,962 / 2,595 / 3,224 | 6 / 6 / 10 / 8 |
| 81, 73, 69, 85, 89, 77, 97, 93 | 1,809 / 2,434 / 3,059 / 3,696 / 4,325 / 4,954 / 5,587 / 6,216 | 6 / 6 / 6 / 12 / 8 / 8 / 10 / 8 |

The three-station runs have original rim length 52 and chronological red interval starts 1, 10, 19. Regina finds all six fully restored outputs pairwise non-isomorphic after every marking is erased. Three of these distinct triangulations have 2,405 tetrahedra. The four-station run has rim length 72 and starts 1, 10, 19, 28. The eight-station run has rim length 104 and starts \(1+8i\) for \(0\le i<8\). A mount turn of length \(k\) adds exactly \(2k\) tetrahedra. A superexponential lower bound would require controlling the aggregate cost on an unbounded family while retaining recoverable station data.

## What the cheaper endpoint identification forgets

One can omit every final mount turn while retaining the three restored physical supports. All six three-station schedules then have the same successive sizes, 1,135, 1,748 and 2,361. The signed matrix still has the displayed form for the supplied full cycles. Green circuits from different donors now meet at **two** poles, \(w\) and \(M\). Regina's complete isomorphism test yields three unmarked isomorphism classes among the six final spheres. The first requested green station determines the class. Swapping the two later requests has an isomorphism preserving each chronological red station and each ordered green station. The first request uses a distinct initial chart. This calculation concerns these three-station schedules.

The [corridor face check](verify_collapsed_clasp_gate.py) identifies where the refinement loses its connection between the two marked halves. In the first write at green station 38, the 454 new tetrahedra separate across the subdivided port gate into 368 and 86 tetrahedra. After the three edge contractions the two groups contain 360 and 78 tetrahedra and remain individually face-connected. Their complete intersection consists of the single true edge \(wM\) and its two endpoints. They have no common triangle or other vertex. In the unsubdivided port-gate coordinates the contractions send all five gate vertices into \(\{w,M\}\). This gives a local explanation for the ambiguity at the two poles. A proof of commutation on arbitrary longer schedules would additionally need a relative description of the exterior triangulation.
