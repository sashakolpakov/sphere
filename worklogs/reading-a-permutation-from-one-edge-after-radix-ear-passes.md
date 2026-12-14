# Reading an arbitrary permutation from one edge after radix passes

For every permutation $\pi$ of $p\ge1$ positions there is a triangulation of $S^3$ with a single oriented, based edge whose circular link records $\pi$. The construction uses

$$
N_p=(9+6s)(11p+6)+(35+41s)p,\qquad s=\lceil\log_2 p\rceil .
$$

All permutations of width $p$ have this same size. If $S_N$ counts combinatorial isomorphism classes of unmarked sphere triangulations with $N$ tetrahedra, then $S_{N_p}\ge p!/(24N_p)$. In particular this is an $O(p\log p)$ ambient realization of the entire matching. The count gives an exponential lower bound in $N_p$.

The construction uses the [original-site ear switch](renewing-the-entire-axis-while-switching-original-sites.md). Two changes account for the smaller size. A group of increasing matches uses the same two surgery poles. Only the source occurrence of each joined tip is removed from the next working circle. Its surviving occurrence can be matched to a fresh station in the next pass. [Native construction](verify_radix_ear_matching.py)

## A batch of increasing transfers

Suppose the true working edge $OX$ has a simple material rim. There are separate source and target intervals, each containing $g$ selected stations in increasing numerical order. A station consists of a tip flanked by two private guards. Match the $i$th selected source to the $i$th selected target. Reserve a third interval of $g$ distinct pivot guards. The pivot $c_i$ for match $i$ is the $i$th guard in **reverse** order on that interval. The statement applies whichever of the source and target intervals occurs first around the circle.

Subdivide the working axis into the four consecutive edges of $O,U,m,r,X$. Three stellar subdivisions cost $3D$, where $D$ is the initial working degree. Prepare the private degree-three $mr$ edges for all $2g$ selected stations before switching any of them. At each station flip $mrP$ with its two guards opposite, then flip the ear base with $m,r$ opposite. The second face is specified by its true tetrahedron shores. A newly inserted target may already have another triangle with the same three materials.

The private axes at these stations are jointly parallel between the punctured endpoint balls. The bigon from each private axis to the surviving main $mr$ uses its own guard and lies in its station wedge. These bigons have disjoint interiors and meet along the main axis. Consequently switching the paired slit faces produces a compact exterior $\Sigma_g\times I$. To see the genus and the markings, take the sphere with $2g$ cuff holes transverse to the parallel strands. Each paired slit identifies the corresponding boundary half-arcs. Its two new seam edges form a circle, with the two sides of that seam coming from the original two holes. Thickening the seam gives the annulus attaching this handle. The result is the closed orientable genus-$g$ surface. The same construction at every level gives the stated product. [Marked product of parallel ear slits](cyclic-triples-of-ears-and-mixed-genus-two-fillings.md#the-marked-product)

At the front use the two-edge seam at each pair. At the rear write $h_i$ for the midpoint of its switched edge, and $a_i,b_i$ for the left source and target guards. Use the six-edge curve

$$
h_i,\ a_i,\ X,\ c_i,\ m,\ b_i,\ h_i .
$$

In the punctured rear link the directions $X$ and the main $m$ lie in the two opposite disk fans on the original rim. The segment joining $a_i$ to $c_i$ turns at $X$. The one joining $c_i$ to $b_i$ turns at $m$. In each hub disk the pairs have reverse orders on two disjoint intervals, so their chords can be drawn disjointly. Different paths use distinct pivot and guard sectors. At its own $h_i$, the path joins the two original station shores. It therefore crosses its own seam once, and crosses no other seam. The two systems give $g$ geometric handle cancellations, hence the filled manifold is $S^3$. This proof also applies after any subset of the matches.

The native construction realises these disjoint fillings one at a time. Switching private faces at the next sites leaves the earlier seam patches alone. When a previous rear cap uses a hub, its true direction separates into the two sectors on the sides of that chord. The next chord's ends are in one of these sectors by noncrossing. The two required turns therefore still use actual hub directions with their original guard or pivot spokes. This is why a six-edge word suffices even after earlier turns at both hubs. The fillings can use the main $mr$ direction: the next working axis is $OU$, disjoint from both surgery poles.

On the untouched reserve edge $OU$ the two positions of each match now have equal material. Only at the **source** position flip the face $OUP$ with its original source guards opposite. This deletes that occurrence from the reserve circle. All destination occurrences remain, the resulting circular rim has distinct materials, and the reserve edge can serve as the next axis. The numerical seed edge, disjoint from all these moves, retains its entire original circle throughout.

## Reusing stations and reading the final labels

Start with four successive banks of $p$ three-position stations, and two additional padding stations. The banks are the first working bank $A$, the second working bank $B$, the permanent target bank $D$, and the pivot bank $C$. Omit the tips of $B$ from the initial circle. All other starting materials are distinct. Join this circle of length $D_0=11p+6$ to the six-cycle $m,v,u,k,t,H$ as in the original-site construction. The permanent numerical edge is $uk$. Initially $A$ carries the $p$ input labels.

A vacant station has adjacent guards $a,b$ on the simple rim of the current working edge $OX$. Stellar subdivision of its actual tetrahedron $OXab$ introduces a fresh tip between $a,b$ on that rim. It leaves the original $uk$ circle untouched. Within a digit pass, prepare such tips at the previously vacant destinations of each group, switch the group, then remove just its old source occurrences from the reserve. The size of the reserve returns to $D_0$ after each group. Sites for the second group are disjoint from those of the first: pending sources still have their input tips, and pending destinations remain vacant.

Process the binary digits of $\pi(i)$ from least to most significant. For each digit, list the current input positions with digit zero in their present order, followed by those with digit one in their present order. Within each list the transfer to the other bank is increasing, so two batches suffice. After each pass the roles of $A$ and $B$ interchange. Induction on the digits is the stable radix-sort invariant. At termination the input label $i$ is at position $\pi(i)$ in the occupied working bank. One final increasing batch matches its live positions to the still original tips in $D$. It uses no newly inserted target tips.

On the circle of $uk$, the original $A$ tip at position $i$ and the original $D$ tip at position $\pi(i)$ now have equal material. All $p$ input labels are distinct. An ordered tetrahedron chooses the true numerical edge, its starting circular corner and the next corner. There are at most $24N_p$ such choices. For a fixed width and chosen flag the positional equality test has only one answer, proving the bound on unmarked spheres.

## Exact size and larger digits

The seed has $6D_0$ tetrahedra. Excluding the three full-axis subdivisions, a match uses four preparation flips, a degree-six edge bisection, the twelve tetrahedra of the front bigon cap, the twelve tetrahedra of the six-edge direct rear cap, and one flip removing the source from the reserve. This is $35$ tetrahedra. Making a fresh target by a $1\to4$ adds three more. Thus a group has increment $3D+38g$ with fresh tips, and $3D+35g$ for the final transfer. In a digit pass the two starting degrees after insertion are $D_0+g_0,D_0+g_1$, with $g_0+g_1=p$. Each digit used for $p\ge2$ occurs with both values. A pass adds $6D_0+41p$, and the final batch adds $3D_0+35p$.

A $k$-ary stable digit divides a pass into up to $k$ increasing batches. Paying one full renewal for each nonempty class gives $O(kp)$ per pass. There is a limitation to sharing the same two planar hub disks. With $O(p)$ prescribed boundary stations and pivots and a bounded number of local ends at each, the two noncrossing chord diagrams and the local joins have at most $\exp(O(p))$ possibilities. This follows from the Catalan bound for a noncrossing matching and the bounded choices of local ends. When $k$ divides $p$, the number of balanced stable $k$-class words is $p!/((p/k)!)^k$, which exceeds this bound for unbounded $k$. Thus the two-disk diagram used here cannot realize all such words in one linear-size overlay. An improvement using larger digits would require a different filling or additional information outside that diagram.

The [Regina replay](verify_radix_ear_matching.py) checks the true faces at each fresh ear, every rear six-edge circle, the simple reserve circle after each group, the permanent numerical word, the decoded permutation, the exact size and final sphere recognition. Run it from the repository root with an explicit zero-based permutation or a seeded width.

```sh
python worklogs/verify_radix_ear_matching.py --permutation 3 0 2 1 --all-spheres
python worklogs/verify_radix_ear_matching.py --permutation 4 0 3 1 2
```
