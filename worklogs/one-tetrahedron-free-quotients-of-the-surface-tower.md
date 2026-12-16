# A two-generator return test in a fixed genus-two surface tower

Take the index-12 stabilizer of the flag table of Regina's one-tetrahedron three-sphere in the [surface group of signature (2,2,2,3)](two-peripheral-words-in-the-2223-surface-group.md). Force all lifts of the \(mv\) polygons in this 12-site seed to act identically on the additional fibre. This leaves a free group of rank two on that fibre. For arbitrary permutations \(X,Y\in S_d\) acting transitively, the exact remaining sphere test is to normally generate their point stabilizer in \(F(x,y)\) using just the first returns of
\[
                           x,\qquad w=x y^2 x y^{-1}.
\]
The resulting native triangulation has \(24d\) tetrahedra. Reversing the choice of which colour is forced instead leaves a free basis as the two words. In the latter sector the successful rooted actions are exactly the \(\operatorname{Cat}_d\) rooted plane bipartite trees.

## Reading the four words

The three involutions on one numbering of the old flags are
\[
\begin{split}
r&=(0\,3)(1\,6)(2\,9)(4\,7)(5\,10)(8\,11),\\
m&=(0\,3)(1\,5)(2\,6)(4\,10)(7\,8)(9\,11),\\
v&=(0\,2)(1\,11)(3\,4)(5\,8)(6\,10)(7\,9).
\end{split}
\]
Take a breadth-first tree from zero with the ordered moves \(r,m,v\) and direct the other edges from smaller to larger site. The non-tree edges in increasing colour and initial-site order are named \(1,\dots,7\). The four nonagon words are
\[
(4,2),\quad(5,-2),\quad(6,7,-1,-5,-3),\quad(-7,1,-4,3,-6).
\]
Here a negative number denotes inverse. The two \(mr\) polygons give \((-2),(-1,-3)\); the two \(mv\) polygons give \((6,-2),(4,-7,-5,-3)\). Kill the nonagons and the \(mv\) polygons. Substitution gives \(4=2^{-1},5=6=2,7^{-1}=2\cdot3\cdot2,1^{-1}=2\cdot3^2\cdot2\). The remaining relation freely cancels. Taking edge 2 as \(x\) and edge 3 as \(y\), the \(mr\) words give \(x^{-1},xy^2xy^{-1}\). Killing \(mr\) instead gives \(2=4=5=1_{F}, 1^{-1}=3, 6=7^{-1}\) (here \(1^{-1}\) denotes the inverse of edge number 1). Now the remaining \(mv\)-words are \(7^{-1},7^{-1}3^{-1}\), a free basis. These eliminations transfer to every additional coset action. In the free-basis sector collapse a disk per permutation cycle of each basis element. Their intersection has one site per sheet, giving a bipartite incidence graph whose sole obstruction is its cycle rank. A transitive result is a sphere exactly when this is a tree. The cyclic orders of the two permutations supply its plane orders; a sheet root designates an edge directed from the first colour to the second.

For the nonlinear sector, specializing to the identity permutation for \(w\) imposes its full normal closure before the remaining first returns of \(x\). With \(t=yxy\) the word \(w\) is conjugate to \(t^2y^{-3}\), and \(x\) is conjugate to \(ty^{-2}\). Thus the intermediate group is the trefoil group with its ordinary meridian. The general fibre action permits nonconstant lengths of the \(w\)-returns.

## An explicit all-degree family in the nonlinear sector

Fix \(Y(i)=i+1\) on the directed circle \(\mathbb Z/d\), and let \(X\) consist of disjoint swaps of neighbours. Allow any run of one or two adjacent disjoint swaps, separated from the next run by at least one unused site. The complete mixed presentation is trivial for every such choice.

Use path order from left to right. Killing the \(x\)-cycles identifies the vertices of each swap and contracts its remaining tree edge. The resulting graph consists of the directed \(Y\)-ring with one loop \(e_i\) at each identified pair \(i,i+1\), where \(e_j\) was the original directed edge from \(j\) to \(j+1\). For a run beginning at \(i\), the \(w\)-return based at \(i-1\) has length one provided \(i-1\) is unused. After the \(x\)-steps are erased the path traverses \(e_{i-1}e_i e_{i-1}^{-1}\), killing the first loop. For a run ending with \(i,i+1\), the \(w\)-return at \(i+1\) similarly traverses \(e_i e_{i+1} e_{i+1}^{-1}\) because \(i+2\) is unused. This kills the last loop. These are all swap loops. The remaining group is cyclic. On any surviving ring edge the total signed exponent across all \(w\)-elevations is one: every sheet supplies two forward \(y\)-steps and one backward, with their start indices permuted in each position. Hence their powers generate the cyclic group and the whole quotient is trivial.

A rooted sequence of tiles of lengths \(1,3,5\) at sites starting from zero specifies the consecutive runs: a length-one tile is unused, the longer tiles begin with one or two swaps and end with an unused site. The rooted permutation recovers the word of tiles. This proves a lower count
\[
                  [z^d]\,(1-z-z^3-z^5)^{-1}
\]
for rooted returning sphere covers in this nonlinear sector. Distinct rooted pairs remain distinct rooted covers over the seed by the stabilizer correspondence. Forgetting the root and base projection loses at most \(12d\) with named native colours: a cover map of the transitive flag action is fixed by the image of one 12-site flag coordinate, with at most \(d\) fibre roots. At most 48 colour and shore choices remain. This is an exponential successful family with the second return free to move.

## Exhaustive rooted counts

The [checker](verify_one_tetrahedron_surface_tower.py) enumerates each cycle type of \(X\) and all \(Y\) to degree eight. It contracts the \(x\)-cycles, imposes the \(w\)-elevations on the resulting free generators, and simplifies the full group. Any surviving candidate with zero integral homology and no detected subgroup of indices two through five gets exact native sphere recognition. The native table is constructed from the individual edge substitutions above. Rooted counts restore the sheet weights by multiplying native named counts for this \(X\) by \(d/|C(X)|\).

| Fibre degree | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Successful rooted actions | 1 | 1 | 4 | 11 | 31 | 97 | 337 | 1,107 |

At degree five one extra rooted candidate has trivial abelianization and a nontrivial finite quotient. At degree seven one extra has trivial abelianization and is rejected by native recognition. These counts do not give an asymptotic survival probability.
