# A persistent reference cycle from independent triangle sockets

This initializes a reference cycle on a sphere and transports one of its local openings. The marked version of the later pair merger remains to be supplied. Preserving the old printed station names is not an alternative to preserving this reference.

## One disk insertion

Let Γ=[s,t,K] be an embedded triangular face in an orientable triangulated three-manifold, with distinct true vertices. Cut its one facet pairing. Take two new tetrahedra with parameter corners [R,s,t,K], with R new, and pair their three R-containing facets by the identities on the named corners. This is the cone from R over the two-triangle sphere double(Γ), hence a three-ball with two boundary faces. Glue these faces to the two old banks of Γ, with the old corner maps. No other old pairing changes.

The insertion preserves the PL manifold and adds exactly two tetrahedra. It is insertion of a ball into the slit of an embedded disk; equivalently use a regular neighbourhood of Γ and a collar on its two banks. The new R has its own edges to s,t,K. Mark just the two-edge path s–R–t as the reference, distinguishing the third R-edge by a fixed role.

One may perform these operations on separate triangular face occurrences even if their closures share station vertices. They never identify different old vertices and never alter another selected face pairing. Each insertion therefore has the same disk hypothesis at its turn. There is no gluing between different new balls.

## Initializing the whole rim

Start with the sphere C_4*C, where the transverse four-cycle is A,U_+,B,U_- and C is the original fine station cycle of m edges. Each transverse cell Δ_e=e*C_4 is a four-tetrahedron parameter ball. Stellarly subdivide its interior face A*e at a private K_e. This changes its two incident tetrahedra to six, so Δ_e now has eight tetrahedra and contains the face Γ_e=e*K_e. The supports on different fine edges have disjoint tetrahedron interiors.

Insert the preceding two-tetrahedron ball at every Γ_e, with its own R_e. The result is still S³ and has 10m tetrahedra. The marked paths s–R_e–t concatenate to one actual reference cycle in the original station order. The intermediate vertices R_e are pairwise distinct. Adjacent inserted balls meet only through the old shared station vertices and their old ambient incidences; no independent collection of boundary spheres is connected by extra sockets. Thus no handle is introduced by joining reference pieces to a new external hub.

Fixed delimiter roles on this cycle can recover the original consecutive base groups. Marking which stations are candidates and which are guards costs only a finite palette. The reference itself supplies the cyclic order, without an externally supplied permutation of the stations. Later archive incidences can use that order only if the reference paths and their endpoint identities actually survive the later moves.

## Moving an opening to the other side

The [marked aperture lemma](moving-a-marked-rim-aperture.md) gives the relative-boundary PL equivalence between the eight-tetrahedron subdivisions at A*e and B*e. Its explicit square-annulus half-turn fixes e and exchanges the two conventional sheet-bank labels. The original slit material must use that bank correspondence.

Keep any material inserted in the disk slit and transport its two attaching maps by this bank correspondence. In particular the R_e ball and its marked path s–R_e–t survive. This is a zero-net-size replacement between two eight-cell core tables; it does not infer a common physical edge from its endpoint names. The inserted material is retained, with its actual bank maps. A prescribed oriented bank convention must be transported too, rather than fixed contrary to the half-turn.

## Native verification and its scope

The independent [face-table checker](verify_reference_cycle_sockets.py) builds the 8m-cell core, inserts the m actual two-cell socket balls, then moves every opening from A to B while keeping all exterior tetrahedra and copying their attaching maps. Its boundary matching explicitly exchanges the two slit banks. It checks closed orientable sphere topology, distinct true vertices, the three neighbours of each private R_e, and the connected degree-two marked cycle on 2m vertices. The m=4 and m=11 checks passed at exactly 40 and 110 tetrahedra, with no size increase during transport. The all-size statement follows from the local disk-insertion and marked-aperture proofs; these checks independently verify the occurrence tables and bank conventions.

## The unresolved merger interface

The five-face merger removes the old fine edges zx and yw. In its seven-sector parameter ball, the switch disk from the new axis to its two spatial poles separates z,w from x,y on the outer boundary. Hence a reference arc from z to x, or from y to w, cannot simply be parked disjoint from that disk while its boundary endpoints stay fixed. The unmarked merger proof does not prove that the two socket paths are carried correctly through the alternative fold.

A valid next step must give a relative replacement with these two marked paths, or a finite local record from which their original pairing is recoverable, and must leave usable successor fans. The initial cycle and the unary opening transport above are proved independently of that step. No sphere-counting lower bound follows yet.
