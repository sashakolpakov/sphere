# Two tests for a third matching in the registered mother

Use the [two simultaneous cycle families](two-permutation-cycle-families-in-one-mother-action.md) on the registered arrows $X_i$ and the neutral paths $S_i,N_i$.

## The alternating form on the selected rotation system

The subgroup's return presentation after the two families is precisely the surface presentation of its selected rotation system capped along every boundary cycle. Indeed, the union of the neutral paths is a tree containing all branch and junction vertices. Collapsing it leaves the $k$ oriented charged edges as a free basis. Reading the boundary cycles after this collapse gives exactly $W(\pi)$ and $W(\pi s)$, reversing one family when orienting all boundaries consistently. Thus the group is isomorphic to the usual closed orientable surface group of genus
```
g = (k+1−c(π)−c(πs))/2.
```
In particular its rank-$2g$ abelianization carries the nonsingular alternating intersection pairing from the specified cyclic orders.

Consider further closed walks using only the selected $S,N,X$ paths, realized simultaneously by consecutive parallel copies and nonalternating turns. Expand the cyclic orders into small vertex disks and edges into strips. The prescribed walks are disjoint after taking their parallel copies. Their algebraic intersection numbers are therefore zero before and after capping the boundary. Over the rationals their classes span an isotropic subspace, of dimension at most $g$. For $g>0$ these additional walks cannot kill the full abelianization, independently of their total length. A second system of walks in other parts of the actual mother is outside this restriction.

## Matching both ends of two copies

There is also a counting restriction on gluing two identical matching stocks by reindexing their registered endpoints. Write products in left function notation in this paragraph. Let $\pi$ be a fixed-point-free involution. Name the reindexing on one bank $u$. The induced reindexing on its actual partners is $v=\pi u\pi^{-1}$. Gluing the registered names would compare the two matchings $\pi$ and $u^{-1}\pi u$. Their product is $v^{-1}u$.

Suppose the two matchings form a single alternating circuit. Their product has two cycles, including the two singleton cycles in the degenerate doubled-edge case. Hence $\langle u,v\rangle$ has at most two orbits on the sheets. For prescribed $u,v$, every possible $\pi$ exchanges $u$ with $v$ by conjugation, because $\pi^2=1$. The quotient of any two such conjugating permutations centralizes both $u$ and $v$. A commuting permutation is determined by the image of one sheet in each orbit of $\langle u,v\rangle$, so the number of matching registrations for this fixed pair of reindexings is at most $k^2$.

It follows that if each bank's allowed reindexings are selected from prescribed collections of at most $\exp(O(k))$ permutations, the simultaneous two-copy alignment with a single alternating circuit covers only $\exp(O(k))$ inputs. This includes a construction that rigidly aligns both banks by separately chosen inexpensive planar turns. A mechanism using the stored matching as part of its own transport, or producing relations other than this aligned conjugate, need not give independently bounded collections on the two banks.
