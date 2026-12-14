# Two bank orders survive a 24-tetrahedron solid torus filling

Two packet banks can retain their independent firing orders after a common clock vertex splits. In the construction below, a single new blue vertex joins the two daughters of the clock. The replacement uses exactly 24 tetrahedra and recovers the original three-sphere Dehn filling slope. With the inherited boundary colours, each treated firing still contributes two independent red homology generators. The local replacement and this rank restriction address different costs.

## The firing annulus

Use the [synchronised packet banks](verify_synchronised_target_midpoints.py), with each bank permuted independently. Write the four spatial guards of a packet as $a,b,c,d$ in belt order. Write $P=T_{j-1}$ and $Q=T_j$ for the incoming and firing poles. Use the following changes on interior firings $2\le j<p-1$, leaving three end firings untreated.

For a three-edge spatial path $I=(a,b,c,d)$ and a temporal interval $K=(x,\ldots,y)$ of at least two edges, the product in this chart is the join $I*K$. On the virgin interval from $H$ to $P$, replace it by a red edge $J^-=[a,d]$ joined to $K$, together with the join of the four-edge circle $I\cup J^-$ and a new edge $xy$. On the spent interval from $Q$ to the last pole, use a separate edge $J^+=[a,d]$ joined to the interval. Complete this second ball with the two cones from its end poles on the spatial quadrilateral $abc\cup acd$. In both cases the boundary consists of the two end-guard cones on $K$ and the two end-time cones on $I$. The substitutions preserve this boundary. The intervening firing layer still contains the original write and shave.

Give the old source and target diagonals blue midpoints. The target midpoint in each bank still attaches to that packet's target receipt. Join the two banks along the spare belt edge as in the synchronised-bank construction. Puncture a second unused red belt edge by a blue bisection. At the shared true edge $PQ$, print the edge connecting the two target midpoints by a $0\to2$ move. This leaves two distinct true edges between $P$ and $Q$.

In each bank take the triangles $PJ^-,QJ^+$, and one triangle on each of $aPQ,dPQ$, using opposite copies of $PQ$. Take the eight faces of both banks together, with the edge occurrences matched cyclically. The boundary has two components, each the red two-edge circle $L_i=J_i^-\cup J_i^+$ of one bank. The four guard endpoints and the two poles give six vertices. The four rim edges, eight pole-to-guard edges and two pole-to-pole edges give fourteen edges. The eight faces therefore have Euler characteristic zero. In this use of the construction the eight faces form an embedded, two-sided annulus. The verifier selects the faces by true incidences and checks that cutting them produces a valid orientable torus boundary of sixteen triangles. This check matters at the source guard, where two faces can share the same material labels.

The result of slitting the ambient sphere along this annulus is the complement of the interior of its regular neighbourhood. Its boundary is the double of the annulus along the red rim circles. Write $P_+,Q_+$ and $P_-,Q_-$ for the copies of its two interior vertices. Each rim stays a genuine two-edge circle.

## Restoring the sphere and reading the orders

The arc $a_A,P,a_B$ crosses the annulus between its two boundary components. Its double on the boundary torus is the four-edge curve

$$
a_A, P_+, a_B, P_-, a_A.
$$

This curve bounds the product of the spanning arc with a normal interval in the original thickening. It is therefore the original meridian. Slit the sixteen-face boundary torus on this curve. The resulting annulus has two four-edge boundary circles. Cap each with a cone of four triangles, cone the resulting 24-face sphere to a fresh interior vertex $C$, and identify the two cap disks by the original four-edge correspondence. The resulting solid torus has exactly 24 tetrahedra. Its meridian is the displayed curve, so gluing restores the original ambient three-manifold. This argument applies separately to each firing, including consecutive firings for which a time vertex already has several distinct daughters.

Give $C$ and the identified cap centre blue. The cone has actual edges to the two $Q$ daughters. The exterior daughter belongs to the persistent chronological path. The interior daughter reaches the target receipt in each bank. From the distinguished exterior clock position, four marked edges recover a target slot in either bank,

$$
Q_{\rm exterior}\longrightarrow C\longrightarrow Q_{\rm interior}
\longrightarrow W_{\rm target}\longrightarrow \text{numerical tip}.
$$

The two bank rails are oriented at the seam. The construction needs six edge classes for these four-edge reads, independent of the width. The replay decodes the marked paths and compares the positions with the two input orders. It also checks successive exterior clock edges and reads both numerical rails from the single joined numerical edge. If these local incidences hold for every pair of orders at width $p$, fixing the three end positions in each input leaves $((p-3)!)^2$ choices distinguishable by these marks.

## The red boundary forces two generators

On the boundary torus the entire induced red complex is the disjoint union $L_A\sqcup L_B$. Each red circle intersects the restored meridian once, hence each represents a generator of the filled solid torus. In the all-blue filling there are no new red edges or faces. After the belt puncture and old-diagonal notches, the native replay verifies that the red rank is two per treated packet pair and that all the true rim cycles are independent in red homology. In the spatial picture each spent chord has its quadrilateral, while its parallel virgin chord supplies the extra cycle. Across the two banks the spent belt is punctured once.

There is a local obstruction to lowering this rank by changing colours strictly inside the filling. Work over $\mathbb F_2$. Suppose the red exterior $X$ is connected and $L_A,L_B$ represent independent classes there. Let $V$ be the red subcomplex inside any solid torus with the same boundary red complex, on the inverse filling slope. Both circles are nonzero in $H_1(V)$, since their images in the underlying solid torus are nonzero. In the Mayer–Vietoris sequence for $X\cup V$, the map from $H_1(L_A\sqcup L_B)$ has rank two by independence in $X$.

If the two circles belong to distinct components of $V$, then $\dim H_1(V)\ge2$. If they lie in one component, then $\dim H_1(V)\ge1$, and the map on $H_0$ of the intersection has a one-dimensional kernel. In either case,

$$
\dim H_1(X\cup V)\ \ge\ \dim H_1(X).
$$

Thus the all-blue filling attains the minimum red rank for this boundary trace. The estimate also applies successively to disjoint filling interiors whose rim classes are independent in the common red exterior. It does not decide the price of a different boundary trace or of reconstructing a cut disk system from grouped marks.

## Native verification

Run the following command in the repository's Regina Python environment.

```sh
python3 worklogs/verify_two_bank_longitude_filling.py --width 5 --seeds 3 11 --recognise
```

The retained firing positions are 2 and 3 at width five. With seeds 3 and 11 the replay recovered both of these positions in both banks, checked four independent red rim classes, and recognised the final 2,211-tetrahedron table as a sphere after simplification. The local cost of 24 tetrahedra applies to each solid torus. The unreduced ambient replay also contains the stationary strips of the input banks. The marked inventory and local filling cost do not establish a superexponential count of unmarked spheres of linear size.
