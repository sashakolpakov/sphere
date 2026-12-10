# Rotated wall disks and fixed-power handlebody sources

Rotating one of the two nontrivial wall disks gives a linear-size family
of marked handlebodies with a fixed incoming page and fixed boundary
annuli. A fixed permutation with many equal cycles has factorially many
full-cycle roots, all retained by the outgoing page. The known reflected
homology obstruction then depends on the fixed power, rather than on the
whole root. This is a controlled-defect source; no sphere cap or product
recognition is asserted here.

Use the actual cheap outer-excursion halves and their wall registration
from [the reflection-kernel note](two-cheap-braid-halves-have-a-wall-reflection-kernel.md).
Their linear relative meshes use the bridge disks described in
[the disk-wall construction](a-disk-wall-and-one-linear-handlebody-for-transposition-words.md).

## One actual wall rotation

Let q=2k+1, let c advance on Z/q, and put

    X={1,3,...,2k-1},      E=c^-1 X.

Let Y be a full k-cycle on X, fixing the other sheets. Write

    w=c^-1 Y c,           a=Y^-1 cY,           b=w c w^-1.

A minimal transposition word for Y has k-1 events. Its wall has precisely
three disk components: D_X, D_E, and the singleton-sheet disk. Each cheap
half is a genus-(k-1) handlebody. Glue D_X and the singleton disk as before,
but rotate D_E by r complete boundary slots before gluing it.

The bottom slot tags on D_E have cyclic order Y. Its top slots have the
same induced shift because Y commutes with Y^r. Consequently this is an
actual disk-boundary rotation at both ends, not a new arbitrary matching
of the interior ports. In the sheet frame of the first half it changes
the second half's sheet registration by

    sigma=w^r=c^-1 P c,       P=Y^r.

The incoming factor pair is therefore

    (c, sigma^-1 c sigma),

and the outgoing pair is

    (a, sigma^-1 b sigma).

Both products are the SAME permutation:

    c sigma^-1 c sigma
      = a sigma^-1 b sigma
      = P^-1 c P c.                                      (1)

For the second equality use [Y,w]=1 and cw=Yc. Thus fixing P fixes the
entire incoming marked page and the outer boundary successor, not merely
its genus. The outgoing first factor a still recovers Y: if two such
conjugates of c agree, the quotient of their conjugators centralizes c
and fixes every point outside X; a power of the full cycle with a fixed
point is the identity.

Each disk rotation extends over the disk. Synchronize its boundary
subdivisions and insert a disk-times-interval collar between the two
wall charts. Coning that collar's triangulated boundary costs the sum of
the chart sizes. Thus all these marked manifolds have O(k) tetrahedra.
Their topology is an abstract genus-2k handlebody: two genus-(k-1)
handlebodies are joined along three disks. The incoming and outgoing
pages and their connecting boundary annuli remain material parts of its
boundary. Being an abstract handlebody does not make this a product of
the incoming page with an interval.

## The actual number of boundary components

Let kappa be the cyclic order on X, and write p=P|X. The common page in
(1) has

    b_P = c(kappa p^-1)+c(kappa p)-1                       (2)

boundary components, and genus (2k+1-b_P)/2.

To check (2), write X_i=2i+1, E_i=2i, and o=2k. The first-return maps of
P^-1 cPc on the X and E lists are p^-1 kappa and kappa p. The transition
through o joins one distinguished cycle from each list into a single
cycle. The remaining cycles are untouched, proving the formula. In
particular a rotation need not preserve the original one-boundary page;
the boundary components in (2) must be retained when choosing a cap.

## Many roots of one fixed power

Suppose P has d cycles of equal length l, with k=dl. Take r=d. The number
of full k-cycles Y satisfying Y^d=P is exactly

    (d-1)! l^(d-1).                                      (3)

Indeed Y commutes with P and cyclically permutes its d cycles. Choose the
cyclic order of those cycles in (d-1)! ways. Each consecutive transport
commuting with P has l possible phases. The sum of the d phases must be
one modulo l, leaving l^(d-1) choices. This condition also makes Y a
single k-cycle. Conversely every full root has precisely this form.

For a fixed P, all roots in (3) therefore give different outgoing
marked pages at O(k) relative mesh cost, while the incoming page and all
boundary annuli are fixed. With a marked origin and direction on the c
clock the inverse is exact. Forgetting such finite cell roles and the
clock frame costs at most exp(O(k)), as in the existing marked-to-ordinary
counting reductions; this statement does not supply an unmarked sphere.

If d tends to infinity and l=o(log k), then

    log((d-1)! l^(d-1)) = (1-o(1)) d log k,

whose ratio to k=dl diverges. Thus the relative family has the desired
entropy scale even when l tends slowly to infinity. What is missing is a
sphere-producing cap or replacement whose cost and inverse loss stay
below that entropy.

## The surviving reflected obstruction

Work over F_2, and let L be the zero-sum subspace on the k X tags. The
part of the incoming theta-graph homology that is zero in the
three-edge graph of handlebodies is L_X direct-sum L_E. Before rotating,
each cheap half reads the same slot partition on the two summands.
After rotating D_E by P, one half has the paired registration (v,v),
whereas the other has (v,Pv), up to replacing P by its inverse.
Consequently the common reflected kernel contains

    {(v,v): v in L and Pv=v}.                            (4)

This conclusion uses actual bottom-slot partitions, not the transported
transposition incidence matrices. The latter do not give the correct
boundary-slot map without their access paths.

For uniform l-cycles the dimension in (4) is d-1 if l is odd, and d if l
is even. An invariant vector is constant on each P-cycle; its zero-sum
condition is l times the sum of those constants. Thus slowly increasing
odd l reduces this known obstruction to d-1=k/l-1 dimensions. It does
not erase it. In the literal sheet-cut implementation, where either
half's co-core arcs cut each nontrivial wall disk into regions containing
one bottom slot each, these partition maps have rank k-1. Under that
additional checked chart condition, (4) is the entire mod-2 kernel.

No integral torsion formula is inferred here from a formal I-P matrix:
that needs the oriented bridge-bank signs. Nor does a mod-2 rank
calculation certify normal generation or simultaneous geometric
one-/two-handle cancellation. A useful next positive target is a cap for
this fixed-P family with O(k) or o(d log k) total additional cost that
retains the outgoing root Y.

## Arithmetic verification

The standard-library
[verifier](verify_rotated_wall_fixed_power.py) rotates the actual four
boundary-side types in every D_E slot, evaluates both products in (1),
and independently traverses the alternating halfedges of each endpoint
ribbon graph to check (2). For every full cycle on k<=6 sites and every
0<=r<=k, all 1,025 checks passed. Exhaustive permutation arithmetic also
verified (3) for every factorization k=dl with k<=6. Binary elimination
independently checks the dimension of the invariant zero-sum subspace
in (4); it does not test the optional geometric full-rank hypothesis.
The [saved output](rotated-wall-fixed-power-verification.json) is reproduced by

```sh
python3 worklogs/verify_rotated_wall_fixed_power.py \
  --output worklogs/rotated-wall-fixed-power-verification.json
```

These checks concern the displayed finite permutation identities, not a
triangulation census or a sphere-recognition assertion.
