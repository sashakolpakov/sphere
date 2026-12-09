# Fixed-partition white components and genuine noncactus sphere rewirings

Fix the colour partition cd|ef, and write its four matchings from black to white as C,D,E,F. Replacing E,F by E*pi,F*pi for a black permutation pi leaves the two white permutations

    u=D*C^(-1),       v=F*E^(-1)

unchanged. Their common orbits are therefore intrinsic throughout any sequence of these two-face switches. Each black chamber gives a directed edge from the white component containing its C,D neighbours to the component containing its E,F neighbours.

This component graph need not be a cactus even for a sphere. There is an all-size planar-map family of actual noncactus rewirings. It is, however, exactly a proper-2-dipole expansion of the known plane-map sphere library, so it does not supply a new superexponential source.

## Directed cactus assemblies have a material inverse

First consider sphere blocks whose white u,v graph is connected. Choose one black chamber in each of r separate blocks and cyclically rotate their E,F pairs. This rotation is a product of r-1 switches, each joining the current sphere to a new sphere.

The elementary join is geometric. Remove the selected black tetrahedron from each of two spheres. The two remaining balls have boundary spheres partitioned into the cd and ef two-triangle disks. A new crossed tetrahedron joins the first ball's cd disk to the second ball's ef disk; their union is a ball. The other crossed tetrahedron caps its boundary sphere, using the two remaining two-triangle disks. Hence the result is S3, with exactly the sum of the original tetrahedra. The selected black tetrahedron is embedded because its four vertex colours and all face colour sets are distinct.

More generally arrange the block components as vertices of a directed cactus, with each cycle consistently directed. Each nontrivial incident cycle uses one distinct black slot at a component; unused slots are loops. Reading the incidence tree of cactus cycles realizes the assembly by the preceding joins. Repeated use of a hub within the transposition factorization of one cycle is allowed. No additional cells are charged.

The inverse needs no old chamber names. The white components remain intrinsic. At a component, every incident directed cycle has one incoming black edge q and one outgoing black edge r. Rebuild the old local black chamber from the C,D half of r and the E,F half of q. A loop uses q=r. This recovers each rooted block and all of its ports. The black root selects the root component through its C,D half. Thus the final directed cactus, not a chosen binary switch history, is the record.

If A(x) counts a rooted stock of white-connected blocks and F its complete directed-cactus closure, the port-sequence argument gives

    F=A(x(1+F)).

One way to check the exponent is to use P for a block with one root black slot reserved for its parent cycle. Its other n-1 slots each carry an ordered sequence: P=sum a_n x^n(1-P)^(-(n-1)), while F=P/(1-P). Elimination gives the displayed equation. An exponentially bounded stock remains exponential: A(z)<=Cz/(1-Cz) is dominated by Fbar=Cx(1+Fbar)^2. This is a scoped counting statement for the proved assembly, not for all sphere rewirings.

## A noncactus family indexed by any connected plane bipartite map

Let alpha,beta be the rotations of a connected bipartite ribbon map with m edges, using the convention that its face permutation is alpha^(-1)beta. Take two white copies U_i,V_i of every edge. Define

    u(U_i)=U_alpha(i),     u(V_i)=V_i;
    v(V_i)=V_beta(i),      v(U_i)=U_i;
    tau(U_i)=V_i,          tau(V_i)=U_i.

Use the native table

    (I,u,tau,v*tau).                                      (1)

It has 2m black sheets and exactly 4m tetrahedra. Its white components are the alpha vertices on U and beta vertices on V, apart from the degree-one naming issue resolved below. The directed component graph is the original map with every edge replaced by two opposite arrows. It is generally far from a cactus.

There is an especially direct topological proof. Every black V_i is a 2+2 centre: its I,u edges go to white V_i, and its tau,v*tau edges go to white U_i. Cancel the proper two-dipole at that centre, merging white U_i and V_i. The complementary two-colour residue is the isolated double-edge pair, so the dipole is proper. The m white pairs are disjoint, and these cancellations may be performed in any order. The surviving m-sheet table is

    (I,alpha,I,beta).                                    (2)

This is the standard native plane-map sphere. Therefore (1) is S3 whenever the supplied ribbon map is planar.

Conversely the two nonautomatic three-colour links of (1) are connected and have Euler characteristic

    c(alpha)+c(beta)+c(alpha^(-1)beta)-m.

For example c(u)=m+c(alpha), c(v*tau)=c(beta), and c(u^(-1)*v*tau)=c(alpha^(-1)beta). The other nonautomatic link gives the same expression. The remaining link components are the elementary spheres around individual alpha and beta cycles. Thus a nonplanar connected input has two positive-genus vertex links and cannot give a native triangulation of S3. In this reciprocal family, spherehood is exactly the planarity of the input ribbon map.

Before the common tau rewiring, the table is (I,u,I,v), a disjoint union of the one-cycle sphere blocks on the alpha and beta components. Thus (1) is an actual all-size multi-switch construction from spherical inputs, including cases whose final component graph is noncactus.

The map is recoverable. The white permutations u,v and tau are read from the named colours. Their nontrivial supports distinguish U and V; tau gives each edge's other half. If a connected map has m>1, no edge has two degree-one endpoints, since that would form an isolated component. Hence each tau pair has at least one endpoint in a nontrivial support, determining the roles of both ends. No extra U/V labels are required. The case m=1 is unique. The alpha,beta cycles and their orders then recover the rooted map exactly.

## The smallest closed-loop example

On four sheets take an equivalent ordering of the colours with

    A=(1 2 3 4),     B=(1 3),     C=(1 4)(2 3).

The table (I,A,B,C) is spherical by the two-noncrossing-bank theorem. For the partition (I,B)|(A,C), the white generators are

    u=B=(1 3),      v=C*A^(-1)=(2 4).

There are two white components, {1,3} and {2,4}. The black component edges i->A(i) give two arrows in each direction between them. This is the reciprocal construction for the planar two-edge dipole and is not a directed cactus.

To see its literal reciprocal form, interchange the two names in the second pair: use tau=C=(1 4)(2 3) and v*tau=A. This changes neither the unordered colour partition nor its two white components.

## What this resolves and what remains

The fixed-partition component invariant is a genuine inverse aid, and noncactus sphere switches exist at linear native cost. The reciprocal noncactus family is exactly a fixed proper-2-dipole expansion of planar maps; its apparent free pairing is constrained by ordinary map planarity. It therefore does not evade the entropy cost already paid by the plane-map library.

For a general black permutation, normalize C=I and write the table as (I,u,tau,v*tau). The white u,v components still give no information about tau inside them. A positive advance must exhibit many nonreciprocal tau for which the four actual three-colour links and the sphere group are controlled, with a readout surviving any further simplification. Component labels alone neither certify these conditions nor remember the internal matching. No subentropy family of such registrations is proved here.
