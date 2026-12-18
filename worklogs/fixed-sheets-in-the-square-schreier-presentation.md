# Fixed sheets in the square Schreier presentation

Fix the black permutations $X,R$ on $d$ named sheets and write $U=RX$. For each possible white matching permutation $S$, compatibility determines $Y=XS^{-1}R$. Assume both colour pairs are connected and planar, so [the square presentation](two-planar-schreier-pairs-with-one-square-relation.md) has generators $e_i$, one selected tree generator $e_0=1$, and rows
$$
           e_i e_{Y^{-1}i}^{-1} e_{SX^{-1}i}e_{X^{-1}i}^{-1}=1.       \tag{1}
$$
Put $A=X^{-1}\operatorname{Fix}(Y)$. This is exactly the set where $S$ agrees with $U$. The row at $i=Xu$ for each $u\in A$ identifies $e_u=e_{Su}$.

## A positive criterion and the exact number of missing joins

Use the known arrows $u\mapsto Uu$ for $u\in A$ to form directed cycles and directed paths, counting isolated sheets as paths of length zero. There are $q=d-|A|$ paths, one for each missing outgoing arrow. A completion $S$ permutes these $q$ paths by taking the end of each to the start of another. Call this permutation $\pi$. The cycles of $S$ are exactly the pre-existing directed cycles and the cycles of $\pi$ with their paths expanded.

Let $v=q-c(\pi)$. This counts the additional identifications needed to connect each $S$-cycle once the fixed-sheet rows have been used. For $v=0$, every path connects its own ends. All generators are then constant along $S$-cycles, so (1) identifies generators along every $Y$-cycle. Connectedness of $(Y,S)$ and the tree generator give the trivial group. The set $A$ reconstructs $S$ by closing the paths. In particular there are at most $2^d$ such registrations for fixed named black pair. More generally, for prescribed $A$ the exact number of formal path permutations of defect $v$ is the unsigned Stirling number of the first kind $\left[{q\atop q-v}\right]$. Enforcing the exact agreement set, planarity, or triviality can reduce this count. Since a permutation of defect $v$ is a product of $v$ transpositions, there are at most $2^d d^{2v}$ registrations at defect $v$.

The group at arbitrary defect also reduces to a system of uniformly bounded size in $v$. Let $D$ consist of the path ends moved to a different path by $S$. Then $|D|=|\operatorname{supp}\pi|\leq 2v$. The initial identifications make $e_u=e_{Su}$ for every $u\notin D$. Every square outside $XD$ therefore identifies $e_i=e_{Y^{-1}i}$. Make these identifications and give the resulting classes one generator each, setting the class containing $0$ to $1$. Only the $|D|$ remaining squares need to be retained. The number of generators left after setting the tree class to $1$ is at most $v+|D|\leq3v$. Indeed, adding $v$ equivalences suffices for the missing $S$-joins. Adding one per exceptional $Y$ arrow then connects all classes by transitivity.

## Complete test when one join is missing

Suppose $v=1$. Exactly two open paths are exchanged, with ends $u,w$. Denote their generators after the initial identifications by $a,b$. All rows except $i=Xu$ and $j=Xw$ now identify $e_k=e_{Y^{-1}k}$. If $i,j$ lie on different $Y$-cycles, each of those last two equalities already follows around its own cycle. One remaining row then identifies $a=b$, and the group is trivial.

If $i,j$ lie on the same $Y$-cycle, the other equalities on the cycle give $e_i=e_{Y^{-1}j}=c$ and $e_j=e_{Y^{-1}i}=t$. The two remaining rows are equivalent and state
$$
                            c t^{-1}=a b^{-1}.
$$
On the set of surviving classes the two undirected edges $\{a,b\}$ and $\{c,t\}$ form a connected graph, allowing loops. Adding them makes all $S,Y$ identifications. Thus there are at most three classes. With one class the group is trivial. With two classes it is trivial exactly when one of the two edges is a loop. Indeed, setting the tree class to $1$ gives $\langle z\mid z^m\rangle$, and $|m|=1$ exactly in that case. With three classes the edges form a tree. An endpoint occurs just once in the relation and can be eliminated, leaving an infinite cyclic group (the tree generator can be chosen at the common vertex by changing the incidence spanning tree). This gives a test using the two missing ends and equality classes only.

## Both products full

For any fixed black pair with $U=RX$ full, impose the condition that the connected planar white pair has $YS$ full as well. The identity $Y=XS^{-1}U X^{-1}$ and the white Euler formula then give
$$
                   c(S)+c(S^{-1}U)=d+1 .
$$
Thus $S$ lies on a transposition geodesic from the identity to $U$, or equivalently is a noncrossing partition permutation in the cyclic order of $U$. The Catalan number $\mathrm{Cat}(d)$ bounds all compatible registrations even before the square group is tested. Extra conditions on the two plane trees can sharpen this count. For example, if $S$ is an involution with $m$ transpositions and $Y$ fixes $m$ sheets, then for $d\geq3$ the $m$ known agreements $Su=Uu$ are $m$ distinct transpositions on disjoint adjacent pairs of the $U$-circle. All other sites are fixed by $S$. This is defect zero and there are at most $\frac{d}{d-m}\binom{d-m}{m}$ choices, by the circular matching formula.
