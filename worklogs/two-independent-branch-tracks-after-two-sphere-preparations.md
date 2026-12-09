# Two independent noncommuting tracks in the cyclic sphere seed

After two batches of sphere-preserving switches, the twenty-tetrahedron seed supports two independent permutations Q,R. For a fixed full d-cycle P, the result is a manifold if and only if Q and R are noncrossing relative to P. Every such table is S³. Both assignments survive in the rooted table and need not commute. Thus this exact sector has Cat(d)² states at 20d tetrahedra. It is a coupled two-track construction, but supplies no factorial freedom beyond those choices.

## The actual table

Use types 0,...,9 and sheet labels s. Permutations act on the left, rightmost first. Colour0 is identity; colour2 is the [seed row](twenty-tetrahedron-unknot-seed-for-primitive-cyclic-spheres.md), with integer voltage +1 interpreted as P and −1 as P⁻¹. The other rows are:

| Black slot | Colour1 target | Colour3 target |
| --- | --- | --- |
| 0_s | 6_(P⁻¹s) | 9_(P⁻¹s) |
| 1_s | 8_s | 3_(P⁻¹s) |
| 2_s | 4_s | 8_(Ps) |
| 3_s | 5_(Ps) | 5_(Ps) |
| 4_s | 2_s | 7_(Ps) |
| 5_s | 7_s | 1_s |
| 6_s | 0_s | 6_(Q⁻¹s) |
| 7_s | 3_(P⁻¹s) | 4_(P⁻¹s) |
| 8_s | 1_s | 2_(R⁻¹s) |
| 9_s | 9_s | 0_(Ps) |

The fixed012 anchor is connected: its01 circuit on types0,6 reaches every sheet because P is full; at base-type level the fixed rows connect every type, for example along0–3–9–8–1–5–7–6 and0–2–4. Its bicolour circuit total is10d+2, so it is a sphere. This establishes the connected anchor required by the inverse below.

## Two legal preparation batches

Start with the cyclic seed Q=R=P. First switch colour1 targets at (5_s,9_(P⁻¹s)) for all s. Each pair shares01 and13 but not12. Its private01 pair and13 circuit are untouched by the other pairs; each move merges a new private12 circuit into the remaining long circuit. Thus all are rho-two switches in any order.

Then switch colour1 targets at (3_s,5_(Ps)) for all s. After the first batch the long12 circuit has successive blocks

    1_s, 9_(P⁻¹s), 3_s, 5_s, 1_(P⁻¹s).

The second pair cuts off the arc from5_(Ps) through1_s,9_(P⁻¹s) to3_s. These arcs have disjoint interiors. Its private13 circuit is (3_s,4_s,8_(Ps),5_(Ps)); its01 circuits are distinct, namely the one through3_s,7_(Ps) and the singleton5_(Ps). Earlier second-batch moves leave both sites of every unused pair on the remaining long12 circuit and do not change its private circuits. Thus all second switches are also rho-two. Their final row is exactly the displayed row1. No tetrahedra are added.

## Actual private components

Put A=PQ⁻¹ and B=PR⁻¹. In the123 residue set

    L_s={0_s,1_s,2_(P⁻¹s),3_s,6_s,7_s,9_(P⁻¹s)}.

Each L_s is connected without its variable colour3 edge at6_s; that edge joins L_s to L_(As). Types4,5,8 form a central component, connected by the untouched12 circuit on all5_s. Consequently the other123 components are exactly the A-cycle unions of L_s, independently of R. The fixed12 circuits inside L_s are (0_s,7_s), (1_s,3_s,9_(P⁻¹s)), (2_(P⁻¹s),6_s); unchanged colour3 arrows connect these three pieces.

In the013 residue set

    M_s={1_s,2_(P⁻¹s),3_(P⁻¹s),4_(P⁻¹s),5_s,7_s,8_s}.

Each M_s is connected without its colour3 edge at8_s; that edge joins M_s to M_(Bs). Types0,6,9 form one central component, connected by the untouched long01 circuit. The other013 components are the B-cycle unions of M_s, independently of Q. These are physical component statements, not only Euler counts.

## Independent sphere moves

Starting with Q=P, follow a noncrossing geodesic of cycle splits to any Q≤P. At a sheet transposition(s,t), the Q-cycle splits and A-cycles merge. The colour3 edges at6_s,6_t share03 alone and lie in different123 components by the L-chart. The exact [inverse-rho-two test](one-colour-sphere-switch-action.md) therefore preserves S³. R may already be installed: it affects only the central123 component.

Likewise a geodesic split of R acts at8_s,8_t. They share23 alone and lie in different013 components by the M-chart. This independently preserves S³. Thus every ordered pair Q,R≤P gives an actual sphere, retaining full mixed-return normal generation at each step. In degree three, the permitted independent choices Q=(0 1),R=(1 2) already do not commute.

## Exact arbitrary-parameter Euler data

Write q=c(Q),r=c(R),a=c(PQ⁻¹),b=c(PR⁻¹). For arbitrary Q,R the six counts are

    c01=4d+1,       c02=2d,         c12=4d+1,
    c03=3d+q+b,     c23=3d+r+a,     c13=2d+a+b.

Residue012 is a connected sphere. Residue013 has exactly1+b components and total Euler characteristic q+a+2b+1−d, hence total genus (d+1−q−a)/2. Residue123 has exactly1+a components and total Euler characteristic r+b+2a+1−d, hence total genus (d+1−r−b)/2.

Residue023 is connected for every Q,R. Delete both variable row3 edge types6,8. The remaining base graph is connected, and the closed walk

    black0 --3--> white9 --2--> black3 --0--> white3 --2--> black0

has total voltage +1, hence monodromy P. It therefore connects all sheets even before restoring the two variable edge types. Its total Euler characteristic is q+a+r+b−2d. Writing g(Q)=(d+1−q−a)/2 and g(R)=(d+1−r−b)/2, its genus is exactly g(Q)+g(R).

Transposition distance to P gives q+a≤d+1 and r+b≤d+1. Therefore the023 characteristic is at most two. A manifold has sphere links, so its nonempty023 residue has characteristic at least two. Both inequalities must be equalities, exactly Q,R≤P. The sphere moves prove sufficiency. Thus this is an exact characterization, not just a necessary homology filter.

## Literal inverse and counting scope

Fix the root, colours and shores. A root-preserving colour automorphism of the connected012 anchor fixes every chamber by propagation. Identify it with the displayed reference anchor; reading colour3 at6_s and8_s recovers Q⁻¹(s),R⁻¹(s). There is no unrecorded sheet gauge. Distinct assignments give distinct rooted tables, and forgetting colours, shores and root loses at most24·2·10d=480d readings. The family supplies Cat(d)²/(480d) uncoloured spheres at20d tetrahedra.

The native Hamilton-pair family has a better size constant. The new fact here is the independent two-track mechanism, and the exact planar-link condition limiting its entropy. A further gain must change the parameter-bearing023 residue as well as the private component banks.

## A single extra material sheet order is forced to agree

One proposed extension keeps the anchor and both Q,R tracks but replaces the colour3 arrow0_s→9_(P⁻¹s) by0_s→9_(T⁻¹s), with T an independently chosen full cycle. Set f=c(PT⁻¹). Only one previously trivial03 base circuit changes its monodromy from identity to PT⁻¹. The023 Euler characteristic becomes

    f+q+a+r+b−3d <= f−d+2 <= 2.

A manifold again requires total characteristic at least two. Therefore f=d, so T=P, and both Q,R remain noncrossing. Thus this particular single-edge transfer cannot retain a free relative order. Relabelling P everywhere by a simultaneous sheet conjugacy likewise supplies no intrinsic parameter. A positive extension needs a genuinely coupled alteration of the023 bank, not only a second notation for its sheet cycle.

## Independent full-group calculation for arbitrary Q,R

The connected012 sphere anchor supplies the positive presentation with one row3 generator x_(i,s) per black slot. The flat return circuits eliminate all types except6 and8. Write z_s=x_(0,s). The singleton13 circuits first give x_(3,s)=1. Subsequent flat circuits give

    x_(1,s)=z_s⁻¹,          x_(5,s)=z_s,
    x_(4,s)=z_s⁻¹,          x_(7,s)=z_(P⁻¹s),
    x_(2,s)=z_s⁻¹ z_(Ps),   x_(9,s)=z_(Ps)⁻¹ z_s.

For the last two formulas use the13 triangle (1_s,7_s,2_(P⁻¹s)) and the23 pair (2_s,9_s), respectively. The03 pair (0_s,9_(P⁻¹s)) then has word z_s z_s⁻¹ z_(P⁻¹s), so every z_s is trivial. All these are legitimate single-occurrence Tietze eliminations, with no commutativity assumption.

The surviving type6 variables have precisely the cyclic relators of Q⁻¹ and PQ⁻¹, with duplicate copies of the latter harmless. The type8 variables independently have the relators of R⁻¹ and PR⁻¹. Each is a standard closed orientable surface presentation: regard the two permutation-cycle lists as the two vertex rotations of a bipartite ribbon map, reversing one shore orientation. Its face permutation is conjugate to P, hence has one face. The dual cellulation has one vertex, d edges, and q+a (respectively r+b) faces, giving genus g(Q) (respectively g(R)). Therefore the full fundamental group of the vertex-truncated body is

    π1(Σ_g(Q)) * π1(Σ_g(R)).

This is an independent algebraic verification of the expected boundary-connected-sum product topology. The group calculation alone does not identify the three-manifold; an actual planar branch-tree construction supplies that stronger conclusion.

In the prepared degree-one native table, the two row3 facets at black6 and black8 have true-vertex sets {0,1,2} and {5,1,4}. The four P-curvature edges have endpoints {2,3},{1,2},{5,3},{5,1}. Thus the P-axis is the actual unknot2–3–5–1–2; the two selected triangular disks attach to edges1–2 and1–5, meet one another only at1, and have off-axis tips0,4. These physical incidences were reconstructed independently from the native face table. They justify using the two disks as disjoint detours on the unknot, rather than assuming an abstractly planar graph is spatially planar.
