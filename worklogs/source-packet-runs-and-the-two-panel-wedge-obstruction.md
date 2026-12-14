# Source guard runs and a linked loop in the two-panel sweep

There are two different numerical charts here. In the printed rear chart the monotone source intervals have only linearly many common runs at the ordinary source guards. In the on-demand wedge chart a specific pair of flips exposes two different true axes. The loop they give has nonzero linking with the paired-tip reader in the fixtures below.

## Common runs at ordinary guards in the printed rear chart

Use the four-block numerical induction, its protected virgin guard diagonals and its direct rear caps. Let $m$ be the number of writes, assume $O(m)$ source slots, and take the source arm to be the interval in the source bank from the new site to the preceding site. For slot $s$, put cuts at its two ordinary source guards $L_s,R_s$. The gap from $R_s$ to $L_{s+1}$ is a separate one-edge interval. Until the write at $s$, the inside of the slot is represented by the virgin diagonal $L_sR_s$. After the write and its next-row discharge the path is $L_s,Q_s,P_s,R_s$ or $L_s,P_s,Q_s,R_s$, according to the side printed. The end cuts in both phases are the same ordinary guards. [Printed chart, routes and local edge links](disks-for-the-exterior-of-the-printed-rear-rose.md#the-four-block-numerical-induction)

At a guard $q$, compare the two stacks on the numerical sides incident to $q$. A stack is the sequence of direct cap tetrahedra around a numerical base edge, read from its selected numerical wedge. Each traversal contributes the two tetrahedra on the two sides of the slit. Match them across their actual $tZ_jq$ faces, where $Z_j$ is the centre of write $j$. A run at $q$ is a maximal interval of such matches consecutive in the two stacks, allowing one opposite reading orientation.

**Lemma.** Summed over the ordinary source guards, the number of runs and the number of unmatched flags are $O(m)$. The sum of the lengths of the runs can be quadratic.

For a complete traversal through a guard, the two base flags at $q$ are consecutive in the simple cap circuit. The cone gluings along that circuit identify their lateral $tZ_jq$ triangles on each slit side. Thus there is an actual match on both sides. On a spent edge the next visit inserts the new pair at the same $k$-side numerical wedge of that edge. On a virgin diagonal the new visit is made against the surviving ear tetrahedron, whose two $t$-spokes are the ones the numerical route uses. In both cases the nested insertions give chronological order from the selected end, with the same two banks paired across $q$. A reversal in the direction in which the arm crosses $q$ reverses it on both sides. It preserves this pairing.

A row traverses every slot strictly inside its source interval in full. Only its two endpoint slots can be partial. Charge their incidences and the change of phase at birth or discharge to this row. This costs a constant number of flags, since each slot has at most three base edges in either phase. The seed contributes at most $O(m)$ flags even if wholly excluded. At a fixed guard cut the ordered lists at changes of phase of either neighbouring piece. There are a bounded number of phases per guard. Within each phase the two lists agree except for the charged incidences. Deleting or inserting one exception splits at most two pre-existing consecutive matches. Summing over guards proves the bound.

The internal edge $P_sQ_s$ needs an occurrence label when assembling a whole slot. Its two numerical positions use the same true base edge. Before discharge its $tP_sQ_s$ face sees the source and target $k$ sectors on opposite sides. Discharge by $N=Z_{j(s)+1}$ replaces the central portion of this edge link by $k_s,t_s,N,t_t,k_t$. Later traversals grow the two lists from their respective numerical wedges. Even a row visiting both positions contributes two actual incidences. Thus an attempted concatenation through the slot has two ordered lists there, with one bounded changeover at discharge. The lemma compares stacks at ordinary guards. It gives no general relative replacement across a paired tip or a printed material. [True discharge edge-link chart](disks-for-the-exterior-of-the-printed-rear-rose.md#a-uniform-collar-for-the-numerical-rear-route)

## The two-panel calculation in the on-demand wedge chart

Write the terminal marked path as $m-a-b-v$ and let $J_i$ be the two true $bP_i$ edges of write $i$. The two occurrences of the welded material $P_i$ on the numerical rail distinguish the two edges. The pole $u$ in the original stock is separate from $a,b$. Fix one occurrence with current private guards $l,r$ and seam midpoint $h_i$. On each side, perform the literal 2–3 move on $h_i lP_i$ or $h_iP_i r$ with opposite corners $v,m$. Denote the two new physical $vm$ edges by $e_l,e_r$. [On-demand wedge construction](on-demand-ears-and-common-numerical-wedges.md)

The following true-incidence calculation applies whenever these panel faces have common $vh_i$, different $mh_i$ and different $h_iP_i$ edges as in the checked slots. Write $d_l,d_r$ for the two $mh_i$ edges. The new $vmh_i$ triangle on each panel gives, over $\mathbb F_2$,

\[
 \partial([vmh_i]_l+[vmh_i]_r)= e_l+e_r+d_l+d_r.
\]

Both triangles miss every $J_j$. Hence the linking vectors of $e_l+e_r$ and $d_l+d_r$ agree. If a subsequent run exchange creates a loop $\ell$ at the two $v$ ends with its usual terminal triangle $m\ell$, that triangle has boundary $\ell+e_l+e_r$ and also misses every reader. The loop therefore inherits precisely the same vector. A regular neighbourhood disjoint from all readers cannot absorb a loop with any nonzero entry into a ball.

There is a direct local test for transverse intersection in the slots where the panels use a common $mP_i$ as well as a common $vP_i$. The two new $vmP_i$ faces then make an embedded disk with boundary $e_l+e_r$. At its interior point $P_i$ the trace on the link sphere consists of two edges between the $vP_i$ and $mP_i$ directions. Cutting that sphere along those edges and counting the $bP_i$ directions measures the intersection. One direction in each complementary disk gives exactly one transverse intersection after a small perturbation. Every other $J_j$ misses the disk. Later writes can leave distinct $mP_i$ in the two panels, in which case these two faces do not form this disk.

The native check performs both flips on a fresh copy for each slot and compares the $h_iP_i$, $mh_i$, $vh_i$, $mP_i$ and $vP_i$ edges by their actual tetrahedron flags. For every $J_j$ it solves for the unique nonzero mod-two cocycle of the complementary edge-and-triangle complex and evaluates it on $e_l+e_r$. The subcomplex on $\{b,P_j\}$ consists of the two reader edges. Its complement retracts onto the simplicial complex on the remaining colours by normalizing the remaining barycentric coordinates. This justifies reading the answer as linking in the sphere. For slots with common $mP_i$ it also checks the two spherical-link sectors directly. Run from the repository root with Regina available. [Native two-panel checker](verify_two_panel_register.py)

    python worklogs/verify_two_panel_register.py

The complete linking vectors, with columns in chronological order, are the same at both slots of each write.

| Fixture | Vectors in row order | Slots admitting the two-triangle disk |
|---|---|---:|
| Hamiltonian $(0,2,4,1,3)$ | `1000`, `0100`, `0011`, `0001` | 6 of 8 |
| Short targets $(2,0,1),(1,2,0)$ | `111111`, `011111`, `001111`, `000111`, `000011`, `000001` | 2 of 12 |

In every checked slot the loop links its own register once modulo two. In every slot admitting the two-triangle disk exactly one register is transverse to that disk after perturbation. The remaining slots can acquire linking with later registers. The boundary relation is general under the stated incidences, and the full matrices above are certified for the two fixtures. This obstruction concerns the cap choice, the specified pair of flips, the run triangle, and the paired-tip readers. A different reader or a replacement using different terminal faces requires its own incidence check.
