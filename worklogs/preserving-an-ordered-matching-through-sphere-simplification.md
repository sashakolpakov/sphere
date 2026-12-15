# Preserving an ordered matching through sphere simplification

A triangulated sphere with 761 tetrahedra carries the permutation `(2,1,5,0,4,3)` on six vertex-disjoint paths of length four. The two orders come from the link of a single edge. The fixture contains the face pairing, one root, and three unordered sets of marks. The verifier recovers the permutation twice, including after transportation to the canonical isomorphism signature. It recognizes the underlying closed manifold as the three-sphere. [Fixture](fixtures/puncture-protected-square-matching.json) · [Verifier](verify_puncture_protected_matching.py)

## What the marks cost

In a triangulation with at most $n$ tetrahedra choose one edge, a starting tetrahedron around it and a direction to walk around its link. A marked sector specifies the occurrence of the edge in one tetrahedron, one of the two opposite corners, and a source or target colour. The selected corner supplies the endpoint of a path. Read the sources and targets separately in the order encountered. A set of marked actual edges specifies paths. When these components are disjoint paths from one source to one target, following them gives the permutation of the source ranks in target order. An unmarked edge joining two different paths does not affect this reading. Further occurrences of a marked vertex in the edge link do not affect it either. Marking the angular sector distinguishes the desired occurrence.

There are at most $24n$ possible coloured sector flags, from six local edges, two opposite corners and two colours per tetrahedron. A subset of them and a subset of at most $6n$ actual edges suffice. An ordered root tetrahedron with a selected exit facet has at most $48n$ choices. Consequently the number of different permutations readable on any one unmarked triangulation is at most $48n\,2^{30n}$. In particular, for any family $P$ of distinct permutations represented on spheres of size at most $n$,
\[
 \sum_{i\le n} S_i \;\ge\; \frac{|P|}{48n\,2^{30n}}.
\]
This permits arbitrary simplification of a construction before charging its tetrahedra, provided the selected flags still occur in order and the marked paths remain disjoint. A factorial-size family whose final sizes are $o(k\log k)$ would suffice at width $k$.

## Keeping path vertices separate

Start with the closed 5,469-tetrahedron output of the transposed four-pole construction at width six. At this stage there are twelve paths, including six auxiliary paths. Their 60 vertices are distinct. Lock one tetrahedron carrying each marked path edge and each chosen angular sector. These witnesses occupy 72 tetrahedra in this example. Locks on these tetrahedra alone allow unrelated edges to collapse and identify vertices from different paths.

Give each path vertex its own spherical boundary component. For a vertex $v$, use an unlocked tetrahedron incident to it and remove an open tetrahedron meeting $v$ whose other vertices avoid every other marked vertex and every preceding puncture. To obtain such a tetrahedron inside a tetrahedron with distinct corners, star the tetrahedron, keep a child containing $v$ and omitting one other old corner, and repeat. After three such subdivisions the other three corners are private interior points. Removing that tetrahedron has net cost at most eight. In the fixture run, puncturing at 60 vertices added 264 tetrahedra in total. Lock one boundary facet incident to $v$ at each puncture. During topology-preserving simplification these facets stay on distinct boundary components. Thus the marked vertices cannot coalesce.

In this run local simplification reduced the punctured triangulation from 5,733 to 641 tetrahedra. Its 60 boundary spheres then had two triangles apiece. Coning them used 120 tetrahedra and recovered the closed sphere. The angular flags were checked after simplification. Protecting distinct vertices alone supplies no guarantee about the order or continued coincidence of their axis edges. In the final fixture only the six data paths are marked. The short computation below verifies the final object independently of the sequence of simplification moves.

```shell
python worklogs/verify_puncture_protected_matching.py
```

The size 761 concerns one input. The counting inequality requires a bound on the final size over a growing family.
