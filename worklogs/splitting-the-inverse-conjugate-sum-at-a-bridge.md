# Splitting the symmetric conjugator sum at a bridge

In the [universal inverse-conjugate slice](the-inverse-conjugate-slice-contains-every-sphere.md), the graph has a vertex per source tetrahedron and an edge per paired pair of faces. A bridge carries at most one relation involving both sides.

Delete the bridge, leaving three open ports on each side. A side has group \(G\) given by its internal cotree letters and closed strand circuits. Every strand component is a path or a cycle, and components ending at a terminal supply no relation. At most one path joins two of the three open ports. Record its two endpoints and its signed word \(a\) if it exists. Root the spanning tree at the vertex of the open face. Reversing the path inverts its word. One can realize \(G\) itself as the group of a closed table of the same size by folding the face with a reflection that avoids joining those two ports.

Write the side records as \((G,a)\) and \((H,b)\), allowing a missing word. If both paths exist, exactly one of the three bridge phases matches their endpoint sets. For that phase the joined group is
\[
       (G*H)/\langle\!\langle ab^{\epsilon}\rangle\!\rangle ,
       \qquad \epsilon\in\{1,-1\},
\]
with relative orientation determined by the phase. For every other phase the group is \(G*H\). This includes all phases when a path is missing. Indeed, use both spanning trees and the bridge as the spanning tree of the join. A closed unoriented strand crossing the bridge must return and cannot use the same port twice. Thus it uses exactly two of the three ports and closes precisely the two recorded paths. All internal relators persist.

For a finite target \(K\) let \(h_G(s)\) count homomorphisms sending \(a\) to \(s\). The number of homomorphisms for the matched phase is exactly \(\sum_{s\in K}h_G(s)h_H(s^{-\epsilon})\). For an unmatched phase it is \(|\operatorname{Hom}(G,K)|\,|\operatorname{Hom}(H,K)|\).

## Localization at all ranks

If the joined group is trivial, one can fold each open face so that both sides separately pass. In the matched case the joined group surjects onto \(G/\langle\!\langle a\rangle\!\rangle\) by killing the other side. The fold pairing the two path ends realizes this group. The other projection works for \(H\). In the unmatched case both internal groups are trivial and one uses a fold avoiding any path. Iterating yields actual successful capped components after deleting all bridges, at exactly the original total size. The converse needs the boundary words. One relation joining two infinite cyclic sides leaves positive first Betti number.

For specified positive ranks \(r_i\) of the components after deleting bridges, the total contribution is at most
\[
                              C^n\prod_i r_i! .
\]
Take a spanning tree in each component and add all bridges. Encode the resulting rooted plane tree, local face slots, bridge marks, folds, cotree-end marks and phase data in \(C^n\) ways. The degree is bounded by four. After deleting the bridge marks, component \(i\) has \(2r_i\) remaining marked ends and at most \((2r_i-1)!!\le 2^{r_i}r_i!\) pairings. Marking an initial flag costs at most a polynomial. The weighted sum counts rooted records after relabelling. Even the union subject only to \(\sum_i r_i\log(1+r_i)\le Kn\) is at most \(\exp(O_K(n))\), since the ranks and their positions already follow from the tree and slot marks. This includes families of linear total rank and complements the [fixed-rank estimates](fixed-rank-asymptotics-of-the-symmetric-conjugator-sum.md).

Alternatively encode the rooted tree of actual successful capped components. Its shape and component sizes cost \(C^n\). In each rooted component designate the face used by its parent and a subset of faces used by its children. Order the children by these slots in a fixed traversal of the rooted table. All these marks and the bridge phases together cost \(C^n\). An exponential bound on successful bridgeless rooted tables at each size therefore gives an exponential bound on the full inverse slice.

## Two source tetrahedra

One tetrahedron with one specified open face has 54 sectors. Of the 27 rank-zero sectors, 12 have a port-to-port path. At rank one nine sectors have trivial internal group, all with a path. The other 18 have infinite cyclic internal group, six each with path exponent of absolute value one, two and three. These counts follow by tracing the three free faces, either all folded or one paired pair and a fold.

There are 16 choices of joining faces. With both groups trivial all three phases pass. With one infinite cyclic side the matched phase alone can pass, and it passes precisely when its cyclic side has path exponent of absolute value one. Two infinite cyclic sides always fail. By rank the passing named counts are 34,992, 25,632 and 5,616. Dividing their sum 66,240 by the simultaneous relabelling factor 12 gives **5,520** out of the full restricted sum **7,681**. The other **2,161** units of weight have no bridge. The [verifier](verify_inverse_slice_bridge_sum.py) computes the sector inventory and independently counts the closed connectors by the original signed returns.
