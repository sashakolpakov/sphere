# A retirement potential for the multiple-rail alternative

The unflattened extended ear preserves short bridge disks between distinct physical AC rails. The next temporal open-strip split uses the four active fan quadrants, but the ordinary refined source pillow requires its two H pages to share the same physical AC edge. The proposed extension would connect different rails through a chain of actual bridge disks. This note states the amortization sufficient for the clock lower bound. It does not assert that a native gate satisfies it.

At a temporal node v let b_v be a nonnegative potential of its current, usable bridge system. Let m_v be its number of spatial packets or ordinary gate sites. Suppose its two children satisfy

```
b_child0 + b_child1 <= b_v - delta * k_v + C * m_v,
```

where k_v is the total length of the actual bridge chains traversed at that node, delta>0, and C is uniform. The geometric move and its retained inverse marks must cost O(m_v+k_v) tetrahedra and bits. At leaves the potential is still nonnegative. Summing the displayed inequality over the full temporal tree gives

```
sum_v k_v <= (b_root + C sum_v m_v) / delta.
```

This is a telescoping inequality over BOTH children. An estimate only along each individual temporal branch is insufficient. For the clock program sum m_v=O(Bh)=O(n). With b_root=O(n), constant delta yields total bridge work O(n). More generally any realization with 1/delta=o(log h), and the same scaled geometric and inverse budgets, still leaves an unbounded ratio of clock entropy to tetrahedron count, since the established input family has log cardinality (1/3+o(1))n log h.

A particularly concrete sufficient invariant is to let b count unused bridge resources: every traversal retires one, no retired resource is reinstalled, and at most C m_v fresh usable bridges are born. Retirement here concerns the working source system. The old marked anchor may remain permanently in an exterior archive. A shared name or an unchanged true vertex does not establish retirement or preservation of its physical reference ports.

The geometric obligations are substantive. The chosen chain must be an embedded source disk with the required boundary germs. If a parallel copy is used to avoid old private Z vertices, its construction and its new working bridges must be included in the cost and child potentials. In particular, silently copying each traversed bridge to both children defeats the displayed decrease. Every old anchor, receipt port, unspent H page, and actual station attachment must survive in the specified bank. The potential can be replaced by weighted resources, but its two-child inequality then needs a proof for those actual resources.

This gives an independent discrete cost-accounting target for resolving the rail defects. It uses no interval-pairing theorem or continuous logarithmic-width analogy. An all-size relative chart satisfying the inequality remains to be constructed.
