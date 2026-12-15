# Recording the visitation order as well as the exterior permutation

In the [single-label transfer](a-common-lookup-edge-through-all-null-meridian-fillings.md), arbitrary visitation orders are permitted, but the two compact reading wheels give the host and donor orders. A pair of pendant paths can write the visitation order into a *third* register. One completed five-label table carries the exterior permutation and the chronological path through five private material vertices. Each private vertex still lies on its own two-triangle sphere. The number of visitation orders admitting such a complete sweep at growing width is undetermined.

## Two visits to the previous cap tip

Let $Q$ be the working pole and $X$ the current material hub. A virgin label has two bank arcs between the same $h,d$ in the link of $Q$. Select a direction $x$ from $Q$ to $X$ reaching $h,d$. After the first job also require a triangle $QXW$ at this very direction, where $W$ is the previous private meridian-cap tip. In the link of $Q$, take the bank theta graph on $h,x,d$ and the leaf from $x$ toward $W$. The extra leaf thickens to a disk on the once-punctured torus, so the neighbourhood still has one boundary component. Cone the opened banks to $Y$ as in the single transfer. There is one true $QY$, and the leaf provides $YQW$.

In the torus link of $Y$, the two data banks give the meridian between the actual directions to $H,D$. Choose an end of this meridian with a true link edge to the direction of $QY$. From there use the link edge to $W$ provided by $YQW$. Cap the meridian with this attached path to produce the fresh private vertex $W'$. In the first job the attached path stops at $Q$. At subsequent jobs its final panel produces a true $WW'$ edge. It also produces a triangle $QYW'$. The joining-edge collapse must preserve the marked path and a true $QXW'$ face for the next visit. The second visit to $Q$ can divide the common lookup edge, so the next job must be tested at one actual direction. Different directions with the same two material endpoints cannot be substituted for one another.

The resulting two data faces $W'HD$ have the same rim $e_i$. When they also have the same two other true edges, they form an embedded two-triangle sphere. The edge to the preceding tip and one flagged data face at each tip then read the chronological list of data edges. The original exterior reference edge reads both of the other lists. These reads only require finite flag markings on the final table.

## Counting the third order

Suppose $A_n$ distinct pairs of an exterior permutation and a visitation order have closed tables of size $O(n)$ with these three reads. Suppose also that the $n$ two-face spheres give a complete nonseparating sphere system, with the disjoint end resolutions at $H,D$ of the [paired-fill construction](two-and-four-face-spheres-in-paired-permutation-fills.md). Cutting and capping then gives triangulations of $S^3$ of size at most $Cn$. The capping scars have bounded size. Inverting the cut takes at most $(2n-1)!!$ pairings, constantly many gluing flags per pair, and a finite palette on the resulting linear-size subdivisions. Therefore
\[
                 \sum_{N\le Cn} S_N \ \ge\
                  \frac{A_n}{\exp(O(n))(2n-1)!!}.
\]
Since $(2n-1)!!/n!=2^{-n}\binom{2n}{n}\le2^n$, a superexponential *average number of recoverable orders per input permutation*, counting failed inputs as zero, suffices. It would even suffice to record the first $k\gg n/\log n$ visits if almost all ordered prefixes and exterior permutations coexist up to an $\exp(O(n))$ loss and each extends to a certified closure. The exterior count pays the pairing loss just once. This argument permits the chronological path itself to be cut by the spheres because the inverse first reconstructs their registered closed table.

## A completed native transfer

The [face-table replay](verify_chronological_meridian_transfers.py) starts at the exterior permutation $(0,2,3,4,1)$ and records the visitation order $(1,3,2,0,4)$. After each job it checks the original reads and the entire chronological path, and finds both material data faces on each tip. At each such tip it cuts its spherical link along the two data-face germs. Each complementary component has a spoke to the common finite hub. Joining the two spokes gives a loop intersecting the displayed sphere once and missing all other displayed spheres. The sphere footprints at $H,D$ are disjoint bigons because the jobs use different data edges and different tips. They admit the simultaneous linear-size end resolution. Regina independently decomposes the completed 180-tetrahedron table into five orientable $S^1\times S^2$ factors. By prime decomposition its complement after these five independent sphere cuts and caps is a three-sphere.

The outstanding counting step is to control how many next labels share an actual lookup direction with the preceding tip through sufficiently long sweeps. The same issue applies to completion after recording only a prefix.
