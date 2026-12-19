# One full cycle and three fixed permutation distances

Apply the [simultaneous forest theorem](a-common-forest-for-the-three-flag-permutation-pairs.md) after its joins. The remaining three orders can be reduced to **one unknown full cycle** on the original $n=12N$ sites. The three numerical requirements are exact distances in transposition length. The only group words still needed are fixed before varying the cycle.

Use the fixed tree factors $X_A,X_B,X_C$ of the theorem, and set $r_i=|X_i|$ for $i=A,B,C$. The $r_i$ sum to $n-1$. Take three further permutations with
$$
 |U_i|=r_i,\qquad X_A^{-1}U_A X_B^{-1}U_B X_C^{-1}U_C=1.         \tag{1}
$$
Define
$$
 P_A=X_A,\qquad P_B=X_B U_A^{-1} X_A,\qquad P_C=U_C.            \tag{2}
$$
Require
$$
              |P_i P_j^{-1}|=r_i+r_j\qquad(i\ne j).             \tag{3}
$$
Here and below products act rightmost first. For these fixed data count **full cycles** $L$ satisfying
$$
                   |L P_i^{-1}|=n-1-r_i
                                  \qquad(i=A,B,C).              \tag{4}
$$
Use $A=L P_A^{-1}, B=L P_B^{-1}, C=L P_C^{-1}$. Keep a cycle if the group below is trivial. Write $J_n$ for the maximum number kept over the fixed data.

## The group test on fixed words

Write $D=P_A P_C^{-1}$ and $E=P_B P_C^{-1}$. Use site letters $b_0,\ldots,b_{n-1}$. Before selecting $L$ prescribe
$$
             b_0=1,\qquad
          \prod_{i\ \mathrm{around}\ \delta} b_i b_{E i}^{-1}=1
                               \qquad(\delta\text{ a cycle of }D). \tag{5}
$$
The sole change with $L$ is the identification
$$
                         b_{L i}=b_{P_B i}\quad\text{for all }i. \tag{6}
$$
In particular it suffices to know the **unordered** cycle partition of $L P_B^{-1}$ for the group calculation.

To check this, (4) gives $A,C\le L$. Their joint permutation map is planar in each component by the common-prefix construction (draw the two partitions on opposite sides of the same order). Equations (3),(4) give $c(A)+c(C)+c(A^{-1}C)=n+2$, so they are transitive. Condition (6) uses exactly one letter per $B$-cycle. In the triangle presentation $a_i b_i c_i=1$, regard $a_i$ and $c_i^{-1}$ as the values of potentials at the corresponding $A$ and $C$ cycles. The step across site $i$ from $A$ to $C$ has value $b_i=a_i^{-1}c_i^{-1}$. Such potentials with $a_0=1$ exist uniquely precisely when the products on closed walks vanish. The face words suffice, by contracting a spanning tree and then using the dual tree of faces. They take a forward step $i$, a backward step $Ci$, and continue at $A^{-1}Ci$. Thus $D=A^{-1}C$ and $b_{Ci}=b_{B^{-1}Ci}=b_{Ei}$ give exactly (5). This computation works in arbitrary groups.

If $AB$ had more than one orbit, the triangle group would have a free quotient by taking the $a,b$ values inverse to one another on each orbit, $c=1$, and setting the value on the orbit of 0 to one. The same argument applies to $BC$. Thus triviality forces all pairs transitive, and (3),(4) give all three compatibility equalities. The test does not require building the other two full cycles used to obtain (1).

## Comparison with the sphere count

For some absolute $K$ we have
$$
                   g_N\le K^n J_n,\qquad J_n\le48n S_{2n}.     \tag{7}
$$
Here $g_N$ counts one-vertex inputs. For the second inequality use the three-row transfer. With $P_A,P_B,P_C$ fixed, simultaneous conjugacies of the resulting triples centralize both $A^{-1}B,B^{-1}C$. When these two permutations generate a transitive group this costs at most $n$.

This transitivity is automatic. The cyclically consecutive differences $P_i P_j^{-1}$ are $U_i X_j^{-1}$ by (1),(2). By (3) the cycles of each such product are exactly the joint orbits of its two factors, since a shortest transposition list for the product is a forest. Therefore the joint orbits of the three differences already contain all $X_i$ orbits, and (1) of the [forest theorem](a-common-forest-for-the-three-flag-permutation-pairs.md) gives transitivity. Also $L$ is recovered from $A$ in the fixed names. This proves the claimed factor.

For the first inequality, take the three full cycles of the simultaneous forest theorem. Put
$$
       L=L_A,\quad U_A=A^{-1}L_B,\quad
              U_B=B^{-1}L_C,\quad U_C=C^{-1}L_A.
$$
Taking differences around the three full cycles proves (1). The prefix conditions give $|U_i|=|X_i|$, and compatibility gives (3). The three original rows in these names are precisely $L P_i^{-1}$ with (2). This proves (4)–(6).

For each fixed tree triple, moving the $X_i^{-1}$ factors to the left in (1) leaves a product of three explicitly conjugated copies of the unknown $U_i$ equal to
$$
                           X_C X_B X_A .
$$
This is a full cycle since the transpositions of the three $X_i$ form a tree in any order. The lengths of the three conjugates sum to $n-1$, so they are each prefixes of this same full cycle. This costs at most $4^{3n}$ choices. It proves the first inequality of (7).

## The third distance

Two constraints in (4) are ordinary noncrossing conditions, $P_A,P_C\le L$. Put
$$
                         e=(|P_B|-r_B)/2.
$$
For any nonempty count $e$ is a nonnegative integer by the triangle inequality and parity. If $e=0$, all three permutations are prefixes of the same $L$. Naming $L$ in cyclic order leaves at most $4^{3n}$ choices for their images. Since their differences are transitive, each choice admits at most $n$ identifications with the original names. This gives an exponential bound in this case.

More generally there are at most $K_0^n (4e)^{2e}$ candidates for $e\ge1$ with some absolute $K_0$. Indeed the two rotations $P_B,P_B^{-1}L$ in the cyclic naming have product the specified full cycle, and their incidence graph is connected with $n+1-2e$ vertices. Remove $2e$ edges outside a spanning tree. The remaining ordered bipartite tree costs exponentially many choices. Insert $4e$ half-edges in the tree corners, recording the weak composition of their number into at most $2n$ ordered corners. This too costs exponentially many choices. Their pairing has at most $(4e)^{2e}$ possibilities. Mark one edge to restore all labels by the product rotation. Including the other two prefixes and the final identification proves the bound.

Thus even $e=O(n/\log(2n))$ gives an exponential upper bound. A superexponential construction in these coordinates must allow larger excess. This conclusion uses only the permutation distances.
[Verifier for the factorization, fixed words and distances](verify_three_fixed_distances.py)
