# Exact C5 guard action: one full write and a failed cross-interval reset

The first guarded write **does exist** with the two specified +4 dummy refinements. Its cap sphere and reflection pass an occurrence-level face-pairing check. The unused guard disks survive, but they separate into different master banks. The prescribed second write with endpoints in different first-write intervals does **not** have the claimed cap using this guard network. There is both a changed local pole chart and a specific missing identification between two distinct `ur` edges.

This is a single symbolic move audit with a 24-station trace, not a census, an upper bound, or a proof of arbitrary iteration. The negative conclusion concerns this reset and its existing guard disks, not all possible enrichments or alternative seams.

## Reproduction and model

Run:

```sh
python3 worklogs/verify_c5_guard_action.py
```

The script uses only the Python standard library. It reads no external data and writes no files. Its assertions are the verification; run without `-O`. The face tables are implemented from `two-fan-interval-reversal.md` and `station-gap-guard-disks.md`, using the occurrence convention of `verify_r12_registration.py`.

A tetrahedron has a unique identifier and four local vertex labels. Every face occurrence has an explicit paired occurrence and vertex bijection. An edge is an equivalence class of **tetrahedron-local edge occurrences generated exclusively by these face maps**. Equal endpoint labels never identify edges. Edge classes are rebuilt after replacement and regluing. In particular, an ordinary 2→3 replacement introduces a fresh diagonal even when other edges have the same endpoints.

The program starts with the simplicial join `C5(u,v,r,h,p)*C24`. Real stations are `s0,s3,s6,s9,s12,s15,s18,s21`; the other sixteen stations are unused spacers. Each real station has two spacers before the next real station. The eight outgoing real-station gaps are preloaded. The initial 120 tetrahedra become 184 after eight +8 preparations. The first pair is source `m=s0`, target `t=s12`, with `c=s1`, `b=s23`, `a=s13`, `d=s11`.

Lune insertion cuts two actual faces around one actual edge and uses a component of that edge star to choose the sector. The degree-two edge subdivision preserves each old exterior face pairing, separately for each occurrence. The 2→3 and stellar replacements preserve the boundary face table of the replaced ball. The dummy refinements are executed as a stellar subdivision followed by the stated 2→3, not as a guessed identification of parallel edges.

After reflection, local labels on the moved side are recharted to agree with the true vertex names on the fixed side. This is a bijective relabeling of occurrences and face maps, not an edge quotient. Thus a transported private `up` edge can legitimately have true ends `u,r` in the output.

## First complete seam

The two ordinary preparations add two tetrahedra, the record lune adds two, and the two dummies add eight. Total: **196 tetrahedra**.

For each dummy the program asserts the five-tetrahedron table

```
e0*xz, e0*wz, e1*zx, e1*xw, e1*wz
```

with two distinct actual `sp` diagonal classes, and net +4. The choices are exactly `spxw=v p s1 s0`, guard `ZP`, and `spxw=u r s13 s12`, guard `ZR`. The transfers are represented by selecting the final seam `e1*x ∪ e0*z ∪ e1*z`; transfer changes side membership, not the ambient face pairing.

The material path is

```
u,s13,s14,s15,s16,s17,s18,s19,s20,s21,s22,s23,
h,s11,s10,s9,s8,s7,s6,s5,s4,s3,s2,s1,v.
```

The sphere uses the two rail cap triangles, the two distinct target rail faces, the 48 cone faces over this path (using the refined fresh-end triangles), and eight bigon faces. At `u p s13` it selects the **master** occurrence, not the private target occurrence; at `v r s1` it likewise selects the master occurrence. These face names each have more than one physical realization before this choice.

Checks on this seam:

- 60 distinct material faces, 90 actual edges, 32 actual vertices; Euler characteristic 2.
- Every surface edge has exactly two incident faces; every surface vertex link is one simple cycle.
- Cutting its face pairings gives exactly two tetrahedron components, of sizes 97 and 99.
- The component of size 99 contains both record-lune tetrahedra; the reflection is applied to the other component.
- The vertex prescription `p↔r`, `P0↔ZR`, `R12↔ZP`, fixing `u,v,t` and every vertex of the path, extends to an involution on all 60 faces and all 90 surface edge classes. The two `uv*t` occurrences exchange. The program propagates the map across actual surface-edge adjacency, so duplicate face names cannot silently choose the wrong rail.

All cut-face attachments on the moved side are reconnected by that involution. Since the initial space is a sphere, the preceding local moves preserve it, and the verified embedded PL 2-sphere bounds balls, this boundary reflection extends over the chosen ball. This topological justification uses the explicit seam check; it is not inferred merely from global Euler characteristic.

After regluing, all 243 actual edge links are single cycles, all 47 vertex links have Euler characteristic 2, and `(V,E,F,T)=(47,243,392,196)`. Vertex equivalence is generated through face adjacencies, so the vertex links are connected. These checks supplement the move argument; they are not a general sphere-recognition algorithm.

## Actual master and private edges after reflection

The script prints all 26 pole-to-pole edge classes, including their complete link cycles. The following names refer to those computed classes. Cycles are understood up to rotation and reversal.

| Master bank | Actual ends | Link cycle |
|---|---|---|
| E2 | up | s13,s14,s15,P15,s16,s17,s18,P18,s19,s20,s21,P21,s22,s23,s0,P0,s12 |
| E12 | ur | s1,s2,s3,P3,s4,s5,s6,P6,s7,s8,s9,P9,s10,s11,s12,P12,s13,ZR |
| E18 | vr | s13,s14,s15,R15,s16,s17,s18,R18,s19,s20,s21,R21,s22,s23,s0,R0,s1,R12 |
| E7 | vp | s1,s2,s3,R3,s4,s5,s6,R6,s7,s8,s9,R9,s10,s11,s12,ZP,s0 |

Here `Pi` and `Ri` are the preloaded guard vertices at gap `si s(i+1)`. The names of the four seam guards after recharting are the names on the fixed side of the seam.

Every unused two-face guard disk is checked to have two distinct boundary edge classes and identical actual guard-to-pole rims:

| Real station | P disk: private edge → master | R disk: private edge → master |
|---|---|---|
| s3 | E15 (ur) → E12 | E9 (vp) → E7 |
| s6 | E16 (ur) → E12 | E10 (vp) → E7 |
| s9 | E17 (ur) → E12 | E11 (vp) → E7 |
| s15 | E4 (up) → E2 | E21 (vr) → E18 |
| s18 | E5 (up) → E2 | E22 (vr) → E18 |
| s21 | E6 (up) → E2 | E23 (vr) → E18 |

These twelve private edges have degree three. Their link is the two gap endpoints and their private guard. The remaining six bigons also survive:

| Guard | Actual boundary edges |
|---|---|
| P0 | E3—E2 (up) |
| R0 | E20—E18 (vr) |
| P12 | E14—E12 (ur) |
| R12 | E19—E18 (vr) |
| ZP | E8—E7 (vp) |
| ZR | E13—E12 (ur) |

E3,E8,E13,E19 have degree four; E14,E20 have degree three. No extra edge identification is inserted at these disks.

The graph whose vertices are actual boundary edges and whose edges are these eighteen guard bigons has **four tree components**, with vertex counts 5,5,6,6. Consequently no concatenation along whole boundary edges of the existing bigons bridges different banks. Within one bank, two unused bigons join along their common master to give the expected four-face disk: distinct guards have distinct interiors and radial rims, so their only common edge is that master. Across the intervals, the analogous bigons do not share a master. In particular the P3/P15 disks meet only at `u`, and the R3/R15 disks only at `v`; those unions are not the proposed four-face disks.

The script recomputes **all** edge classes, including station and radial edges, and checks every edge link. The tables above isolate the classes relevant to the invariant rather than identifying all edges with common endpoint names.

## Symbolic one-write interval rule

Let the initial station orientation read

```
m,c,...,d,t,a,...,b,m.
```

For an unused prepared gap wholly inside `(m,t)`, its central pole pages and private guard disks lie on the moved side at the `u/v` ends of the seam. Their local `p/r` chart is exchanged. Thus its private U edge and U master attachment become `ur`; its private V edge and V master attachment become `vp`. Gaps wholly inside `(t,m)` retain the `up` and `vr` charts. The two masters are cut and spliced with the fresh-end/dummy edges; they are not carried intact as a single common bank.

This rule follows from the cut-face construction: away from the two endpoint windows, the repeated station-gap blocks have the same boundary incidence, the cone seam is their intervening page face, and the chosen side has a constant pole chart along each open interval. Adding another interior station-gap block adds the same local chart and does not change either endpoint splice. An unused guard disk has no face on the seam, so it travels with that interval, while its master boundary edge is a seam edge whose two link intervals are reattached separately. The explicit cycles above record the endpoint splices, including the endpoint guards that do not fall under the unused-gap rule.

This is a symbolic **single-write transport rule** for the initial guarded join with disjoint windows. It is not an assertion that subsequent material paths or cap spheres continue to exist. Spacers ensure disjoint local windows; they do not supply missing bank identifications.

## Preserved archive and original station order

The two original record tetrahedra remain paired along their original `u s0 s12` and `v s0 s12` faces. Their `s0 s12` edge has degree two after reflection. Both assertions use the actual face table.

The actual `hp` and `hr` edges each have degree 24, and each link cycle is exactly

```
s0,s1,...,s23
```

up to orientation and cyclic starting point. The full order, including every spacer, is checked. The reason is the matched interval exchange in the two h-fans: the reflection exchanges equal station-interval charts at `hp` and `hr`.

## Concrete second pair: source s3, target s15

These are unused real endpoints on opposite first-write intervals, with disjoint spacer windows. The script executes the two prescribed 2→3 moves and the second lune, reaching 200 tetrahedra. They are legal material moves, but their pole charts are:

```
source face u s3 s4:   uv s3 s4 + ur_private s3 s4
                       -> inserts r in the live uv rail
                       -> residual W = v r s3 s4

target face v s15 s16: uv s15 s16 + vr_private s15 s16
                       -> inserts r in the live uv rail
                       -> residual W = u r s15 s16.
```

Hence both new rail cap triangles have pole `r`, with their own actual germs. The original recipe needed one `p` and one `r`. In particular the specified source dummy face `v p s4` is **not a face of its residual W**. Treating this W as `v p s3 s4` would change the true pole vertex, not just rename a parallel edge.

There is also an exact same-endpoint obstruction if one tries to use the available `r` cone at the source. The source rail's `ur` is the old private U3 edge, attached by the P3 disk to master **E12**. At the other end of the proposed old path, the only material triangle `u r s16` after the second preparations belongs to the **fresh target `ur` edge**. The program verifies:

1. This fresh target `ur` is distinct from E12, despite equal true endpoints.
2. Every occurrence of `u r s16` uses that fresh edge.
3. No pre-existing guard bigon has that fresh edge as a boundary edge.

The missing object is therefore a disk joining U3 (or its master E12) to this fresh target `ur`, or an explicitly justified identification of those actual edges. Neither is present in the existing guard network. The ordinary p-cone begins instead at the old `up` master E2, which is also distinct from the source's `ur` bank. Calling both banks “the master” would conceal the failure.

The original +4 recipe does not fix this as written: its source face is absent. Applying the target dummy alone would connect the fresh target `ur` to another new parallel edge, not to E12. This report does not silently substitute a different second seam, perform a further reflection, or assume an arbitrary reset.

The legal partial second construction still passes the global edge/vertex-link checks, with `(V,E,F,T)=(47,247,400,200)`. Thus the diagnosed failure is registration of the proposed cap, not a corrupt face pairing or an overlap of local windows.

## Scope

Verified: the first complete symmetric guarded seam; its actual reflection; all surviving guard bigons and their bank components; the first record lune; both original h-fan orders; and the concrete missing second-write registration.

Not established: arbitrary iteration, availability of a different cross-interval cap using additional faces or moves, or impossibility of another enrichment. The retained guard network supplies same-bank four-face disks, but it does not by itself reset all unused sites to common masters.
