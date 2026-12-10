# Detecting short sphere fillings from fibre classes modulo two

There is a class of mirrored graph manifolds for which a homology test suffices to find a sphere filling. It allows an unbounded number of old exceptional fibres, including chains and branching trees of distinct Seifert pieces. The test applies before choosing the slopes. It also bounds their lengths on the original cusp grids, even when the internal tori of the decomposition are expensive to draw.

## Hypotheses and criterion

Build a compact connected oriented manifold \(V\) by gluing cuffs of oriented products \(P_v\times S^1\), where \(P_v\) is a connected compact orientable surface. The pieces carry orientation-reversing involutions, each cuff is individually preserved with fixed curves, and the gluings are equivariant. A piece may already have **one order-two exceptional fibre**. Describe this piece by drilling that fibre and marking a virtual cuff, which is one-sided for the involution. Refill it along its primitive invariant slope of fibre-distance two. This is part of the given piece. Call all its other cuffs actual. Require at least two actual cuffs per piece, at least three cuffs in the drilled product, and at least one unglued actual cuff at each vertex. Fibre directions at interfaces may agree or differ.

In the incidence graph, keep just those internal edges whose two regular fibre slopes give the **same nonzero class in \(H_1(T;\mathbb F_2)\)** on the interface torus \(T\). Denote this spanning subgraph by \(J\), including its isolated vertices.

**Theorem.** A Dehn filling of \(V\) is \(S^3\) if and only if

1. all the bases are planar and the full incidence graph is a tree, and
2. each component of \(J\) contains at most one vertex with an old exceptional fibre.

In particular, given condition 1, it suffices to test \(b_1(V;\mathbb F_2)=b_1(V;\mathbb Q)\). Under the hypotheses this rank test, condition 2, and existence of a sphere filling are equivalent. The constructive direction uses only transverse slopes \(s+(c+\delta)f\) at the unglued actual cuffs, with \(|\delta|\le3\) in the centred section coordinates defined below. It never requires a slope on a hidden internal torus to be installed physically.

When **every** piece has one old exceptional fibre, the requirement of an unglued cuff at each vertex can be dropped, provided \(V\) has boundary. In this case condition 2 simply says that the adjacent fibre slopes meet exactly once at every interface. That condition itself supplies an unglued one-sided cuff at every vertex.

## Why two exceptional fibres in one component obstruct a sphere

Killing all cuff groups, fibres and cone generators gives a quotient of every filled fundamental group onto the free product of the capped base surface groups and the fundamental group of the incidence graph. This gives condition 1. [Graph-of-groups quotient](sphere-fillings-for-trees-of-mirrored-planar-products.md#four-possible-meridians)

In an ordinary product piece every single actual torus maps injectively on rational first homology. This remains true in the exceptional case. In a drilled product let \(s_0\) be its virtual section and let the meridian there be \(2s_0+\beta f\), with \(\beta\) odd. Use \(\sum_i s_i=0\) in the drilled piece. With at least two actual cuffs the relations leave the fibre and the section of any individual actual cuff rationally independent. The integral first homology is free, since the exceptional relation is primitive after eliminating an actual section by the section relation. But in mod-two homology the regular fibre of the exceptional piece vanishes.

For a tree, the map
\[
       \bigoplus_{e} H_1(T_e;\mathbb Q)
           \longrightarrow \bigoplus_v H_1(V_v;\mathbb Q)
\]
is injective. At a leaf a kernel element must vanish on its incident interface, and successive leaf deletions prove the assertion. Suppose two exceptional vertices lie in one component of \(J\). On the path between them put the common nonzero mod-two fibre class on every interface and zero on all other edges. At an interior vertex the two copies of the local fibre sum to zero, and at the ends the fibre vanishes. This gives a nonzero kernel over \(\mathbb F_2\). The Mayer–Vietoris sequence for the tree now gives \(b_1(V;\mathbb F_2)>b_1(V;\mathbb Q)\), hence nonzero 2-primary torsion in \(H_1(V;\mathbb Z)\). A compact orientable manifold that fills to \(S^3\) is a link exterior there and has free first homology by Alexander duality. This proves necessity and exhibits the obstructing mod-two chain.

There is an exact rank formula when every piece has a free exterior cuff. If \(k_C\) is the number of exceptional vertices in \(C\), then
\[
 b_1(V;\mathbb F_2)-b_1(V;\mathbb Q)
                 =\sum_{C\in\pi_0J}\max(0,k_C-1).
\]
At an ordinary piece the section coefficients of any mod-two kernel vector at its incident cuffs must all be equal, by the single section relation. The unused external cuff forces that common value to be zero. At an exceptional piece all actual sections are independent modulo two, since the virtual section can be eliminated and the other relation just kills the fibre. Thus a kernel vector is a mod-two sum of fibre classes supported on \(J\). Its incident coefficients sum to zero at every ordinary vertex. On each tree component these are exactly the edge chains with boundary supported at exceptional vertices. Their boundary map is injective with image the even subsets of those vertices. This proves the dimension formula.

## Transport across an interface

Choose a section on each drilled product, with oriented boundary sections \(s_i\), and orient the fibre \(f\). As in the [product calculation](sphere-fillings-for-trees-of-mirrored-planar-products.md#slopes-on-the-pieces), the involution acts on the slopes \(s_i+xf\) by reflection about \(c_i\), where \(2c_i\) is integral and \(\sum_i c_i=0\) on the piece, including its virtual cuff if present. Write \(D_i=1\) for an integral centre and \(D_i=2\) for a half-integral centre. The two primitive axes are \(f\) and \(h_i=D_i(s_i+c_i f)\), at distance \(D_i\). The quotient is annular if \(D_i=1\) and Möbius if \(D_i=2\). At an old cone the given meridian is \(h_i\).

Use unoriented slopes. For a finite ratio it is convenient to record its displacement \(y=x-c_i\), even for a primitive slope \(p s_i+q f\) with \(x=q/p\). A fibre-preserving interface identifies centred displacements up to a sign. If the fibre axes interchange, the displacement on the opposite bank is \(\pm1/(D_i^2 y)\). Indeed in the primitive axis basis the slope is represented projectively by \(h_i/D_i+y f\), and the identification interchanges the two primitive basis directions up to signs. On every interface the two common neighbours \(y=\pm1/D_i\) therefore map to the common neighbours. These slopes are transverse once to both fibres.

For the induction a subtree can carry one old exceptional fibre still affecting its parent meridian. The extra meridians needed are as follows.

| Output meridian in the child | At a fibre-preserving interface | At a one-sided interface interchanging axes | At an annular interface interchanging axes |
|---|---|---|---|
| \(f\) | \(f\) | \(h\), of fibre-distance two | \(h\), transverse with \(y=0\) |
| \(h\) on a one-sided cuff | \(h\) | \(f\) | inapplicable |
| \(2s+(2c\pm1)f\) on an annular cuff | the same pair up to order | inapplicable | transverse with \(y=\pm2\) |

The first two columns cover the edges in \(J\). Across an edge outside \(J\) the exceptional subtree supplies a transverse input with either a fixed zero displacement or a freely chosen sign. This follows because distinct fibre directions must be the two mirror axes, with intersection one on an annular cuff and two on a one-sided cuff.

## Producing the meridians

Root the full tree at any vertex. At each vertex reserve one of its unglued actual cuffs for the last choice. A child subtree has at most one exceptional vertex connected to its output vertex through edges of \(J\). Within such a component orient the construction towards the parent. If the component portion below the vertex contains that exceptional vertex, its contribution comes from the local virtual cuff or from one child inside \(J\). No other child in \(J\) carries an exceptional contribution there. Any exceptional contributions below the other interfaces have already become transverse by the table.

The following induction constructs solid tori with the requested outgoing meridians. Every indicated sign pair is independently available from its own subtree.

* **All inputs transverse.** At a nonroot output prescribe either common neighbour \(y_p=\pm1/D_p\). Once the other cuffs have been filled transversely, the remainder is a circle bundle over a disk, hence a solid torus, with meridian \(s_p-(\sum_{i\ne p}x_i)f\). Thus require \(\sum_{i\ne p}(x_i-c_i)=-y_p\). At the root use total \(+1\) or \(-1\), giving the Hopf circle bundle over the sphere.
* **One input of fibre-distance two.** Its primitive meridian is \(2s_j+q_j f\) for an odd \(q_j\). Its ratio \(x_j=q_j/2\) has displacement zero at a virtual or an incoming one-sided \(h_j\), or \(\pm1/2\) at an annular cuff in the third row of the table. Fill the other inputs transversely. At a nonroot output, before installing the exceptional cap the two remaining cuffs cobound \(T^2\times I\). Transport its meridian across that collar using \(\sum_i s_i=0\). The actual meridian is
  \[
             2s_p-2\Big(\sum_{i\ne p}x_i\Big)f .
  \]
  Prescribe \(y_p=0\) at a one-sided output, obtaining \(h_p\), or either \(y_p=\pm1/2\) at an annular output, obtaining the third row of the table. The primitive coefficient is odd in both cases. At the root, capping along the single exceptional meridian gives a lens space of order \(|2\sum_i x_i|\), by gluing two solid tori. Require total displacement \(+1/2\) or \(-1/2\) to obtain order one. [Single exceptional fibre calculation](one-order-two-fibre-in-mirrored-sphere-fillings.md#exact-simultaneous-filling-formula)
* **One fibre input.** All remaining inputs are transverse and there is no old local cone. Away from the root the transverse caps leave \(T^2\times I\) between the fibre input and output. Attaching the solid torus gives output meridian \(f\). At the root the transverse caps leave a circle bundle over a disk. The last fibre cap meets its meridian once, giving \(S^3\).

In the first two cases choose the nonreserved external one-sided displacements from \(\{\pm1/2\}\) and the annular ones to be zero. Every other transverse input has displacement zero or independent signs of magnitude at most two, by the table. Begin with the displacement of the exceptional input, if present, of magnitude at most \(1/2\). For each free sign use the sign that keeps the running sum smaller in absolute value. The absolute sum stays at most two. The reserved cuff can now supply exactly the required remaining difference, of absolute value at most three. Its section coefficient is an integer. For a nonroot with only transverse inputs this follows because every other coefficient, including the prescribed output, is integral. With an exceptional input the one half-integral coefficient is paired with the half-integral output ratio. At the root the requested total has the corresponding integral or half-integral parity. The identity \(\sum_i c_i=0\) converts each displacement equation into the stated coefficient equation. The fibre-input case allows any short transverse choices. This completes the induction.

## The fraction when every piece has one old fibre

Every permitted internal torus here is annular with its axes interchanged. At each vertex the total number of Möbius cuffs in the drilled product is even, and the virtual cuff is Möbius. Hence there are \(2u_v+1\) external Möbius cuffs. Let \(b_v\) be the number of child pieces for a chosen root. Fix one distinguished external Möbius cuff per vertex. On it take the two displacements \(\pm 1/2\) for even \(b_v\) and \(\pm 3/2\) for odd \(b_v\). On the other external Möbius cuffs use \(\pm1/2\) and on external annular cuffs use zero.

Among these independent binary choices, a fraction **at least**
\[
   \prod_v
      \frac{\binom{b_v}{\lfloor b_v/2\rfloor}}{2^{b_v}}\,
      \frac{\binom{2u_v}{u_v}}{2^{2u_v}}                         \tag{1}
\]
gives a sphere. To count a specified output sign, prescribe local total input displacement \(t=+1/2\) or \(-1/2\). Balance the \(2u_v\) ordinary signs in pairs of counts \(u_v,u_v\). The child inputs have magnitude two. For even \(b_v\) balance their signs and put \(t\) at the distinguished cuff. For odd \(b_v\) make their sum \(2\,\mathrm{sgn}(t)\) and put \(-3\,\mathrm{sgn}(t)/2\) at that cuff. The numbers of assignments at the vertex are the two binomial factors in the numerator, regardless of the requested sign. There are two choices at the root. The external slopes determine all the internal meridians upwards whenever these rules hold, so distinct certificates yield distinct slope assignments on the specified external cusps. Division by \(2^{\sum_v(2u_v+1)}\), using \(\sum_v b_v=|V_{\rm tree}|-1\), gives (1). Other choices may also succeed. In particular a star with one external Möbius cuff per vertex loses only a central-binomial fraction of order \(1/\sqrt{b_R+1}\), irrespective of the number of exceptional fibres on its leaves.

## Counting consequences and scope

At an original mirror cusp of grid size \(O(h+1)\), each transverse slope with \(|x-c|\le3\) is a bounded combination in the elementary cusp coordinates. On an annular cuff it is the section eigen-axis plus at most three fibres. On a Möbius cuff it differs from a common neighbour by at most three fibres. In either case the fibre itself is a short eigen-slope meeting the filling curve once. This gives the same linear-size meridian and marked-core meshing on the original cusps as in the [CFMP construction](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#tetrahedra-inverse-and-a-half-handlebody-test). If short invariant fillings of an \(n\)-block table produce the stated \(V\), the final marked sphere costs \(O(n)\) and drilling recovers the original table. If adaptive boundary seams of total length \(s\) and comparably priced intermediate fillings in a degree-\(d\) handlebody cover produce \(V\), the covering type is recovered with bounded multiplicity at \(O(d+s)\) tetrahedra. [Subgroup transfer](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#a-transfer-directly-from-subgroup-conjugacy-classes)

For a concrete selection rule, start with a planar product tree, with a reserved external cusp at every vertex that will remain unfilled during selection. Let \(m_v\) count its other eligible external Möbius cuffs whose conversion to an old exceptional fibre leaves at least two actual cuffs. Filling one such cuff along \(h\) adds an old cone without changing the interfaces. For each component \(C\) of \(J\) choose no cone, or one of its \(\sum_{v\in C}m_v\) eligible cuffs. All these choices admit short completions. Their generating polynomial by the number of old fibres is
\[
                   \prod_{C\in\pi_0 J}\Big(1+z\sum_{v\in C}m_v\Big).
\]
The chosen exceptional slopes have fibre-distance two and all subsequent external slopes have distance one, so the selected set can be read from the full slope assignment in the given local frames. This counts choices on specified cusps. Obtaining superexponentially many nonisomorphic sphere triangulations still requires enough distinct input tables or covers within the mesh budget.

A vertex without an external cuff can impose extra conditions in a mixed tree. For example, glue the three cuffs of a central pair-of-pants product to three exceptional leaves by annular axis swaps in charts centred at zero there. Give each leaf one external Möbius cuff and one virtual Möbius cuff, with opposite half-integral centres. Its fibre is twice a primitive homology class \(h_i\). The three central sections are identified with \(\pm 2h_i\). Their sum relation gives \(2(\pm h_1\pm h_2\pm h_3)=0\). The other interface relations identify the three leaf interface sections with the central fibre up to signs. This leaves \(\mathbb Z^3\oplus\mathbb Z/2\) in the full first homology, even though each adjacent pair of pieces has torsion-free homology. The external-cuff assumption in the mixed sufficiency statement has geometric content.

The mixed-tree verifier checks the rank difference, boundary kernels and bounded-slope solid-torus propagation in 316 fixtures. It checks the closed integral presentation in each of the 199 successful cases. The order-two verifier separately checks the two-piece torsion and uses Regina to recognize closed local Seifert examples. The all-size sphere conclusion uses the induction. [Mixed-tree verifier](verify_mixed_mirror_tree_criterion.py) · [Order-two tree verifier](verify_order_two_product_tree_fillings.py)
