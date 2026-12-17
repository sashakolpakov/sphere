# Exact matching-conjugate counts at 13 and 25 sheets

In the [single-conjugate sum](one-fixed-conjugate-and-one-matching-in-the-full-wreath-sphere-count.md), let \(N\) index the template on \(12N+1\) sites. The sphere predicate, the full symmetric image and the division by all sheet relabellings are included.

| \(N\) | All named matchings | Named sphere matchings | Relabelling divisor | Inequivalent sphere completions |
|---:|---:|---:|---:|---:|
| 1 | 10,395 | 2,238 | 6 | 373 |
| 2 | 316,234,143,225 | 1,769,087,952 | 1,296 | 1,365,037 |

These count coloured completions on 26 and 50 tetrahedra after compression. Every sphere in the first row was also checked by literal recognition in the entire 10,395-matching pool. In the second row the positive and negative classifications on the reduced presentation list all followed either from simplifying to the empty presentation or from nontrivial integral homology after the binary screen.

## Count with a planar cubic map held fixed

Remove the extra fixed site and first hold only the \(4N\) cyclic triples of \(u\) fixed. The candidate involutions \(v\) pair these triples in opposite cyclic orders. Their number is \(K=(4N-1)!!\,3^{2N}\). The centralizer of \(u\) acts transitively on them. For every sphere the cubic map with rotation \(u\) and pairing \(s\) is a disjoint union of oriented planar maps. For each isomorphism class \(D\) of such maps, count the \(t(D)\) choices of \(v\) giving connected sphere tables. If \(a(D)\) is its oriented map automorphism order, double counting \((s,v)\) first by \(D\) and then by fixed \(v\) gives
\[
       \#\text{inequivalent completions}=12N\sum_D\frac{t(D)}{a(D)}.
\]
Indeed \(|C(u)|/K=6^{2N}(2N)!\), exactly \(12N\) times the marked-chart divisor. The weights hold for disconnected maps, including permutations of equal components.

For completeness of the map catalogue, cut a connected cubic map along the complement of a spanning tree. Root the tree at a vertex with a first cyclic slot. Its root has three child slots and each other vertex two, following its parent. The unused slots on the tree boundary are paired by a noncrossing matching on a disk. Conversely every such decorated tree gives a planar map. Use rooted traversal codes to remove duplicates and count the root images under automorphisms. Take multisets of connected maps, including their internal and component-permutation automorphisms. With \(2,4,6,8\) cubic vertices the numbers of connected oriented maps are respectively \(2,6,26,191\). Their rooted numbers are \(4,32,336,4096\).

At \(N=2\) there are 287 possibly disconnected cubic templates and 8,505 orientation-reversing pairings per template. Among the 2,291,247 connected registrations, 193,917 have trivial binary first homology and 163,867 give spheres. These intermediate numbers use one representative per planar template. The displayed formula restores the exact weights. The numbers of inequivalent completions with respectively one, two, three and four planar components are \(1{,}016{,}123,\ 317{,}818,\ 30{,}330,\ 766\). At \(N=1\) the two contributions are 327 and 46. The largest number of successful named registrations of one *connected* planar map is 15 of 27 at \(N=1\), and 420 of 8,505 at \(N=2\).

The [catalogue and exact weights](census_spheres_from_six_site_face_charts.py) use the [matching enumerator](count_face_chart_matchings.cpp) and Regina. Compile the C++ file with a C++17 compiler and pass its executable path to the Python script in an environment with Regina's Python bindings. The [independent checker](verify_face_chart_matching_counter.py) verifies all 17,037 registrations on three selected maps against the original six-return presentation, including all zero-binary-rank sphere classifications. The main census compares at least one representative of each verdict present after the binary screen at every map with direct sphere recognition.
