# Minimal triangular cuts in the suspension family

Every labelled permutation through n=6 admits exactly 2g eligible one-slot cuts ending at a three-sphere. The positive-genus counts are 1 at n=3, 10 at n=4, 78 at n=5 and 588 at n=6. No general existence theorem follows from these counts.

| n | genus 0 | genus 1 | genus 2 | obstructed |
|---|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 | 0 |
| 3 | 5 | 1 | 0 | 0 |
| 4 | 14 | 10 | 0 | 0 |
| 5 | 42 | 70 | 8 | 0 |
| 6 | 132 | 420 | 168 | 0 |

Number O_i by i and E_i by n+i, starting at zero. Use matchings (1,A,B,D). A witness triple (i,j,k) inserts the same fresh label immediately after i in A, j in B and k in D. Equal entries refer to different coloured edges. With S the forward cyclic shift and c the number of cycles, 2g=n+1-c(pi)-c(S pi) by the cubic surface Euler formula. The three face counts on one copy are 1,c(pi),c(S pi).

* For n=3 and pi=S use (0,0,1), (3,3,4).
* For n=5 and pi=S use (0,0,1), (1,4,0), (5,5,6), (5,5,8).

## Structural eligibility and minimality

For distinct colours P,Q among A,B,D the cycles of P^-1 Q are the bicoloured faces indexed on the source bank. The selected P and Q edges must belong to the same face. Equivalently after insertion c(P'^-1 Q')=c(P^-1 Q)+1. Indeed the two cuts in one circle split it, whereas cuts in different circles join them. This also handles a common source or common target by splitting off a short circle. The three pairwise tests put the three physical dual edges on a closed primal triangle whose vertices have distinct colour types. Check that the orbit count of <A'^-1 B', A'^-1 D'> remains two. This is the nonseparating test: the cut caps the triangle on both sides, and the two original surface components must persist.

For the ABD surface union the Euler characteristic is the sum of the three pair counts minus the number of slots. One insertion increases it by at most two. Initially it is 4-4g. A triangular surgery acts inside one component and cannot merge components. Thus reaching spherical links takes at least 2g triangular surgeries, and equality forces all three splits and no separating surgery at every step. A state with positive residual genus and no such triple is dead at the minimal budget. To obstruct an input by this test one must exclude every branch. The three links involving colour 1 stay planar: in each such residue the original two individual permutation cycle counts stay fixed and the difference count and slot count both increase by one. Connectivity within each old component is preserved by subdividing the two chosen cycles and joining them at the new label, and those cycles already belonged to one component.

## Sphere certificate and bounded computation

For every endpoint form positive cyclic relators on the slots from the cycles of D, A^-1 D and B^-1 D in forward order. The connected 1AB anchor is planar. Hence these words present the truncated fundamental group by the fixed-anchor return presentation (worklogs/first-return-free-group-and-hamiltonian-anchor-count.md). Once the links are spheres, triviality certifies a closed simply connected orientable three-manifold and therefore S^3.

For reproducibility, visit permutations in lexicographic one-line order. Depth-first try source triples in lexicographic order, applying the three cycle-increment tests and the orbit test above. At depth 2g, take the first relator containing a variable just once in either sign, then its first such variable. Solve that relation for the variable, substitute throughout the other words, and freely and cyclically reduce. Repeat until all variables disappear (success) or the rule stalls (backtrack). For deterministic word order list families in the order above and start each cycle at the first unvisited entry in the image list of its permutation. Stop a permutation's search at its first success. A stalled simplification is inconclusive. Every permutation in the table reached success. This is a sufficient certificate at arbitrary size, with the orbit and cycle tests giving necessary conditions for every minimal triangular path. Existence for all n remains open here.

## Independent search and sphere recognition through n=8

A separate checker builds the actual tetrahedra for each accepted
endpoint and calls Regina isValid, isClosed, isConnected and isSphere.
It uses mod-two rank only to prune branches; each remaining move
must drop the rank defect by one to reach zero at the minimum budget.
It reproduced the rows through n=6. The extended rows count labelled
input permutations. Rotation-conjugate inputs have isomorphic marked
rows. At n=8 one representative per rotation orbit was recognized
and weighted by its actual orbit size.

| n | genus 0 | genus 1 | genus 2 | genus 3 | no witness found |
|---|---:|---:|---:|---:|---:|
| 7 | 429 | 2,310 | 2,121 | 180 | 0 |
| 8 | 1,430 | 12,012 | 20,790 | 6,088 | 0 |

All 46,233 permutations for 1<=n<=8 attained the lower bound of
exactly 2g inserted slots. This counts source permutations. One
unmarked sphere can supply several of them. Optimality follows
from the normal weight lower bound. [Regina checker](verify_involution_triangular_extensions.py)
