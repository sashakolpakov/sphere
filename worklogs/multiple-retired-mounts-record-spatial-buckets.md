# Multiple retired mounts record the time interval of each spatial station

Eight writes to shuffled green stations admit four consecutive pairs of releases, each using its own mount pole. In the resulting three-sphere an **unordered set of marked edges** determines which pair of release times contains each marked spatial station. The construction uses the [refunded split of the active support edge](verify_sparse_bucket_mount_split.py) between pairs. A fresh mount serves future releases while the old green circuits retain their physical endpoints at the old mount.

## Reading the spatial word

In each tested cycle, splitting the two selectable green circuits at the rear pole \(w\) and at their mount gives the same spatial half in both choices. Mark the union of these spatial halves as one edge set. Mark the spatial stations on the simple rail that joins their consecutive rim slots. The successive mount poles themselves form a second simple edge path in the final triangulation. Its orientation specifies the order of the time intervals. An orientation for each rail and the mark at \(w\) complete the record.

Remove \(w\) and the mount poles from the union of marked halfpaths. The remaining components are paths, one per green station. Each spatially marked station is adjacent to vertices of exactly one component. That path has one end adjacent along a marked edge to \(w\) and its other end adjacent to its own mount. The index of the latter on the mount path is the time interval. This algorithm reads the entries in spatial order without pairing any arcs at shared poles. Marks of this form have at most \(\exp(O(N))\) possibilities in a triangulation with \(N\) tetrahedra. The [readout verifier](verify_bucket_phase_readout.py) deletes the poles in the actual edge set and checks every adjacency used by the decoder.

The initial rim length was 104. Chronological red starts were \(1+8i\), \(0\le i<8\). The successive pairs of green requests were \((81,73),(69,85),(89,77),(97,93)\). In ascending spatial order the recovered word is \((1,0,2,0,1,2,3,3)\). The final three-sphere has 6,382 tetrahedra. Independently, the eight red circuits and the sixteen full green alternatives have the signed entries \(\operatorname{lk}(R_i,G^s_j)=s\delta_{ij}\).

| Split after write | Degree of the active edge | Sectors in refunded runs | Runs | Net tetrahedra added |
|---:|---:|---:|---:|---:|
| 2 | 148 | 74 | 11 | 96 |
| 4 | 192 | 143 | 21 | 91 |
| 6 | 236 | 183 | 27 | 107 |

The [two-epoch integration test](verify_two_bucket_epochs.py) also checks four two-write schedules, each with one split immediately after its first write. Each costs 36 tetrahedra for the split. The two rim-36 schedules finish at 1,618 and the two rim-48 schedules finish at 1,690. With four one-write epochs and green order \((57,41,65,49)\) on rim 72, three splits cost 48, 54 and 60, and the final sphere has 3,326 tetrahedra.

A lower bound from this readout would follow from an unbounded stock of distinguishable spatial words whose log cardinality dominates total mesh size. The measured split costs and the distinct ordered register establish finite instances. They do not estimate that asymptotic ratio.
