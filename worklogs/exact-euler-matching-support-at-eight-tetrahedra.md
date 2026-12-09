# Exact Euler-matching support probability at eight tetrahedra

The support-only census is complete:

    q_8 = 2020817 / 2027025 = 0.9969373836040503.

Here q_8 is the probability that a uniformly chosen matching of the
16 cyclic Euler-visit stations admits at least one orientable S³ face
gluing. This is not the probability of a random face gluing, and no
full gluing census or value of p_8 was computed.

| Result | Canonical quartic supports | Numbered station matchings |
|---|---:|---:|
| At least one S³ gluing | 1,616 | 2,020,817 |
| Search exhausted without S³ | 19 | 6,208 |
| Total | 1,635 | 2,027,025 = 15!! |

For each canonical facet pairing F the exact weight is
4N e(D_F)/|Aut(F)|, as in the
[Euler probability identity](euler-tour-sphere-probability-and-automorphism-weights.md).
All three physical transitions at each vertex were included, with loops
and parallel edges retained. The weights sum exactly to 15!!.

The Regina 7.4 search used orientableOnly=True, finiteOnly=True, and no
purge flags. Every candidate was also explicitly checked for validity,
closedness, finiteness and orientability. A positive search stopped on
its FIRST isSphere() result and saved that triangulation's isomorphism
signature. A negative row was committed only when findAllPerms returned
normally. A dedicated Python exception supplied the early stop; a
separate test verified propagation through the native callback after
one call and successful re-entry into the same native search afterward.

Three disjoint worker shards appended under one advisory file lock.
Every completed row was flushed and fsynced, and the aggregate summary
was replaced atomically under the same lock. Interrupted graphs remain
pending and restart from their beginning. Recovery of incomplete final
checkpoint lines was separately tested. The parallel phase took about
14.7 minutes after a 38-second benchmark. Across all completed searches,
317,684 manifold candidates were recognized; positive searches were not
continued after their witnesses.

An independent read-only audit recomputed every Euler count by rollback
union-find instead of the runner's successor-orbit method, checked every
automorphism order and all matching weights, and reconstructed all 1,616
positive witnesses. Each recognizes S³ and has the recorded canonical
facet pairing. It also checked all 19 normal-return negative records.
Negative gluing searches were not duplicated in this audit.

Durable artifacts:

- [Support runner](census_euler_matching_support.py).
- [All canonical pairings and weights](euler-matching-support-n8-pairings.json).
- [Restartable terminal checkpoint](euler-matching-support-n8-checkpoints.jsonl).
- [Complete numerical summary](euler-matching-support-n8-summary.json).
- [Independent auditor](audit_euler_matching_support.py) and
  [its completed report](euler-matching-support-n8-independent-audit.json).

The final checkpoint SHA-256 is
`e5b9517f281682e18e1dc0cf0ba0d51e4ec5fb35a9a804c7dabebd06e21ad4ce`.
Both computations agree on the exact numerator and denominator. This
finite census does not justify extrapolating q_N or the sphere growth
rate to large N.
