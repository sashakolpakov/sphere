# Exponential counting after rewiring a three-layer Schreier table

Fix named generators of a free group and a finite list of cyclic words. A permutation table on \(n\) sheets gives a Schreier graph. Attach one polygon for each full orbit of each return word, reading all its generator steps. Let \(b(A)\) be the sum of the binary first Betti numbers of this complex over the components of the table \(A\), and let \(c(A)\) be their number. Each connected component has the point-stabilizer group with the specified returns killed. The following comparison works for arbitrary cyclic words and for arbitrary relabellings chosen to put two tables on the same sheet set.

A changed arrow is an ordered pair (generator, source sheet) whose endpoints differ in \(A,B\). Call a return polygon of \(B\) touched if its boundary traverses a changed arrow, in either direction, in \(B\). Write \(u_B\) for the number of touched polygons, counting different words separately. Then
\[
                b(A)-c(A)\ \le\ b(B)-c(B)+u_B.                 \tag{1}
\]

Indeed give each directed generator edge the same coordinate (generator, source) in both tables. An untouched polygon uses only common arrows. Its starting sheet, all intermediate steps, and its first period in that return word agree in both tables. Thus its binary boundary belongs to both boundary spans. The rank of the boundary span for \(B\) is at most its counterpart for \(A\) plus \(u_B\). In a table on \(n\) sheets with \(r\) permutations, the graph cycle rank is \(rn-n+c\). Subtraction gives (1). It also holds over every field, using signed boundary coordinates. It charges a touched polygon once, however many changed edges its boundary contains. With \(k_g\) changed arrows of generator \(g\) and \(l_g\) occurrences of either sign of \(g\) in the fixed list, \(u_B\le\sum_g l_g k_g\). For each occurrence position the departing sites over all polygons run once through the sheets, and an inverse occurrence uses each positive edge once as well.

### Arbitrary two-generator outputs near a union of three-layer tables

Take the two-generator test with words \(x,y,xyx(yxy)^{-1}\). Suppose \(B\) is an arbitrary transitive table with \(b(B)\le B_0\). Suppose it can be obtained from a disjoint union \(A\) of planar three-layer involution charts on a total of \(n\) sites. Only the input components of the repair have the layer and planarity conditions. Let \(k\) bound the total number of changed arrows. The number of possible outputs up to simultaneous conjugation is at most
\[
             C^n (1+B_0+4k)^{O(B_0+4k)}\ k! .                \tag{2}
\]
The bound allows the changes to alter both generators, to join components, and to change return lengths without a bound on individual lengths. In particular it is exponential when \((B_0+k)\log(2+B_0+k)=O(n)\).

For each chart \(A_j\) let \(b_j\) be its native Betti number. Every three-layer chart has a quotient \(C_2\), so \(b_j\ge1\). Let \(D=\sum_j(b_j-1)\). Formula (1) gives \(D\le B_0-1+u_B\), even if \(A\) has linearly many components. A negative right side excludes the input. Each generator occurs four times in the list, counting its singleton return. The [three-layer estimate](bounded-betti-number-in-the-three-layer-involution-family.md) bounds the number of individual charts at size \(n_j\) by \(C^{n_j}(1+b_j)^{O(b_j)}\). Terms with \(b_j=1\) can be absorbed in \(C^n\). For \(b_j\ge2\) we have \(b_j\le2(b_j-1)\). Sizes and defects can be allocated among ordered components at exponential cost since both their total number and the sum of their *actual* Betti numbers are \(O(n)\). Thus the union has at most \(C^n(1+D)^{O(D)}\) possible readings. Choose canonical sheet names within each representative and concatenate them. For each generator a bitmap marks its changed sources. A permutation of the old values on these sources gives all new values. The product of the corresponding factorials is at most \(k!\). This proves (2) without assigning numerical sheet labels independently.

### Changes of large support with bounded description length

More generally suppose a decoder with \(s\) bits, given a canonically numbered input union, produces the two changes of arrow values. Then the same count is at most
\[
                  2^s C^n(1+B_0+u)^{O(B_0+u)}
\]
when at most \(u\) distinct target polygons are touched. For instance one may permute arbitrarily many sites using a fixed number of noncrossing permutations in a specified traversal order: a noncrossing partition determines the cycles in cyclic order and has at most \(4^n\) readings. Their product still costs \(O(n)\) bits. This form separates the number of changed entries from the number of independent words one must budget. It still requires a low touched-polygon count, or a sharper rank certificate in (1).

The same rank comparison applies verbatim to the [six words of the universal free mother](fixed-closed-manifold-groups-in-the-six-return-count.md). In that setting a proof covering all fixed groups needs an exponential inventory for the starting tables in the *six-word* model and adequate cost for the rewiring. The two-generator theorem alone does not supply this coverage. [Direct finite rank checks in both mothers](verify_rewired_return_ranks.py)

The checker compared 2,472 two-generator and 47,696 three-generator ordered pairs of tables, including all distinct pairs through three sheets. It checks unchanged boundaries, the touched-polygon inequality and the bound from changed generator positions.
