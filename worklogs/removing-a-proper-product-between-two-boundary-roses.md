# Filling the cuffs of a proper product between two boundary roses

An entire family of matched boundary loops can be removed in one operation if their comparison strips thicken to a proper product. The cost is linear in the mesh of the product interface. The operation works for a ribbon surface of arbitrary genus and allows one surviving free generator.

Let $M$ be a connected compact oriented three-manifold. Suppose it contains a codimension-zero submanifold $P=F\times I$, where $F$ is a connected compact orientable surface with $b>0$ boundary circles. Require
$$
 P\cap\partial M=F\times\{0,1\},\qquad
 P\cap\overline{M\setminus P}=\partial F\times I .
$$
These equations use the usual corners where horizontal faces meet vertical annuli. The outside is assumed nonempty. Cut out the product. Attach a separate $D^2\times I$ to the outside along *each* exposed annulus $\partial D^2\times I$. Let $Y_1,\ldots,Y_c$ be the resulting compact components.

* If $\pi_1(M)/\langle\!\langle\pi_1(P)\rangle\!\rangle=1$, every $Y_j$ extends to $S^3$ by filling its spherical boundary.
* The same extension conclusion holds if the quotient is infinite cyclic, $\pi_1(M)$ is free, $H_2(M;\mathbb Q)=0$, and each cuff represents a nonidentity element of $\pi_1(M)$. In this case at most one component needs a solid-torus completion.

Suppose the interfaces and the retained marks form subcomplexes after a refinement with at most $N$ tetrahedra, including any mesh needed to move marks to the outside. The components can be included in one marked triangulation of $S^3$ with $O(N)$ tetrahedra. The counted data must be recoverable from the outside pieces, their own caps and the allowed marks. Identifications between different cuffs of the removed product require a separate inverse argument.

## The quotient and the boundary of each component

Write $X_j$ for the component before attaching its $D^2\times I$ pieces. The graph of the decomposition of $M$ consists of the central vertex $P$, the $c$ outside components and $b$ annular edges. It is connected. Van Kampen, using a spanning tree of this graph, gives
$$
 \pi_1(M)/\langle\!\langle\pi_1(P)\rangle\!\rangle
   \ \cong\ \Bigl(*_{j=1}^{c}\pi_1(Y_j)\Bigr)*F_{b-c}.
$$
Indeed, killing the central group turns every annulus relation into the relation killing its core on the outside. The stable letters of edges outside the spanning tree then occur in no relation. This quotient calculation also applies to compressible cuffs.

For a trivial quotient $c=b$ and every outside group becomes trivial. For a cyclic quotient the alternatives are $c=b-1$ with all groups trivial, or $c=b$ with exactly one infinite cyclic group. Each $Y_j$ has boundary, since the new caps supply boundary disks. When $\pi_1(Y_j)=1$, boundary homology gives total boundary genus zero. Cone the resulting sphere components. The closed simply connected manifold is $S^3$. When $\pi_1(Y_j)=\mathbb Z$, total boundary genus is at most one by the same boundary homology theorem. [Boundary homology theorem, Theorem 0.4](https://www3.nd.edu/~andyp/notes/HalfLivesHalfDies.pdf)

Under the extra hypotheses for the cyclic case, the component with cyclic group has a boundary torus. To see this, $c=b$ gives exactly one cuff on every outside component. The cuff inclusions are injective on fundamental groups, since their images are nontrivial in the torsion-free group $\pi_1(M)$. The normal form theorem for a graph of groups now embeds $\pi_1(X_j)$ in $\pi_1(M)$, so it is a free group. Mayer–Vietoris embeds the direct sum of the $H_2(X_j;\mathbb Q)$ in $H_2(M;\mathbb Q)$ because the annuli have no second homology. Thus each $X_j$ has zero second Betti number.

If the cyclic component had only $p$ boundary spheres, with $p\ge1$, its Euler characteristic would equal $p$. Write $k$ for the rank of the free group of its $X_j$. Attaching one two-handle gives
$$
                    p=\chi(Y_j)=\chi(X_j)+1=2-k.
$$
Its cyclic quotient forces $k\ge1$, and therefore $k=1$. Killing a nontrivial cuff in an infinite cyclic group leaves a finite quotient, a contradiction. Cap all boundary spheres of the cyclic component. The remaining compact manifold has one torus boundary and fundamental group $\mathbb Z$, hence is a solid torus. The linear extension of a triangulated solid torus supplies the claimed sphere. [Solid-torus recognition argument](one-ball-filling-from-a-tree-in-the-matching-link.md#one-generator-may-survive) · [Linear extension](a-linear-sphere-extension-for-every-triangulated-solid-torus.md)

## When the free quotient has the rank predicted by the boundary

Suppose $\partial M$ is connected of genus $g$, $F$ has fundamental group of rank $r$, and the quotient in the displayed free product is a free group of rank $k=g-r$. Each outside group is a free factor and is free. If $D$ is the sum of their ranks, the free product gives $D=k-b+c$. Let $p$ be the total number of boundary components of the $Y_j$ and $G$ their total genus. Euler characteristic is additive across the vertical annuli. Removing the product subtracts $\chi(F)=1-r$ and attaching the $b$ two-handles adds $b$. Hence
$$
        p-G=\sum_j\chi(Y_j)=(1-g)-(1-r)+b=b-k .
$$
Boundary homology gives $G\le D$, whereas $p\ge c$ because every outside component receives a cap. The two identities imply $G-D=p-c$. Consequently $p=c$ and $G=D$. Each $Y_j$ has exactly one boundary component, whose genus equals the rank of its free fundamental group.

One can read these genera on the original surface. Remove the interiors of the two horizontal copies of $F$ from $\partial M$ and cap every resulting boundary circle by a disk. This gives exactly the boundary surfaces of the $Y_j$. If all these regions have genus zero or one, every $Y_j$ therefore extends to $S^3$ at linear cost by the sphere and solid-torus arguments above. This test allows $k$ to grow and requires neither a homology hypothesis on $M$ nor injective cuff maps.

## Mesh and information retained

For each exposed annulus, put a fan disk on each rim. Coning their union with the annulus gives a ball of size linear in the annular triangulation, with the prescribed annulus as its lateral boundary. The disjoint annuli have total size $O(N)$. Spherical boundary coning has the same estimate. To combine several completed spheres, use fresh summing balls in their added caps, along a path through the components. A bounded subdivision of a cap tetrahedron provides two disjoint small sites if needed. Distinguish the interfaces and the original exterior with a fixed palette. Cutting the displayed sphere returns the exterior components and their intrinsic marked data. No user-supplied names for the components are necessary for recovering this unordered collection.

For free generators $x_1,\ldots,x_r$, a proper product whose loops impose the relations $x_i=x_j$ along a spanning tree leaves one cyclic generator. A further relation killing one $x_i$ gives a trivial quotient. If the product carries a free basis of a subgroup of rank equal to $\operatorname{rank}\pi_1(F)$, the map from $\pi_1(F)$ onto that subgroup is an isomorphism, by Hopficity of finitely generated free groups. For a surface of positive rank this verifies the nontrivial-cuff condition under that assumption. [Difference generators and the two boundary intersection forms](paired-boundary-roses-and-their-intersection-forms.md)

For a factorial ordered stock at linear mesh cost, even an inverse ambiguity of $(r-1)!!\exp(O(r))$ at even width $r$ would leave $\tfrac12 r\log r-O(r)$ in the log count. The mathematical issue in applying the theorem is embedding all the comparison strips as this *single proper product* with its full horizontal ends in the outer boundary, and proving that the exposed sectors retain this much of the input. Abstract equality of boundary words, or individual filling disks for the words, does not establish those geometric hypotheses.

## A certificate using rectangular sheets

It suffices to exhibit an embedded PL copy of $G\times I$ for a connected finite graph $G$. Its intersection with the compact boundary must be precisely $G\times\{0,1\}$, with the usual product collar there. For each vertex of $G$ the vertical fibre is a properly embedded arc. The distinct fibres must be disjoint, including their endpoints. Each edge of $G$ gives a rectangular sheet between its incident fibres. Check the whole attaching maps and all coincidences, including the sectors around the vertex fibres. This condition allows a path of several mesh edges to represent one fibre.

Indeed each vertex fibre has a disk neighbourhood transverse to it. Along its interval the cyclic order of the incident sheet germs stays constant. Thicken it to the product of an oriented vertex disk with the interval, taking the attaching slots for the different sheets in that order. A rectangle has a trivial normal line bundle, so its thickening joins the corresponding slots by a band times the interval. These pieces give $F\times I$. The ribbon surface $F$ is orientable because the oriented ambient three-manifold and the direction of the interval orient its transverse disks. The collar condition puts the entire two horizontal faces in the compact boundary. A relative derived regular neighbourhood of this subcomplex realizes these same local pieces. If the sheet complex and protected data are simultaneously subcomplexes of an $O(N)$-tetrahedron table, a bounded number of derived subdivisions has $O(N)$ tetrahedra. Where a marked path meets the sheet complex, the chosen push into the outside must be included in this estimate.

In particular, vertical paths with a common material endpoint in the *interior* do not yet supply this certificate. A proposed separation of those paths must put their endpoints at distinct boundary sites, extend the incident rectangles to those sites without new intersections, and preserve the selected exterior data.
