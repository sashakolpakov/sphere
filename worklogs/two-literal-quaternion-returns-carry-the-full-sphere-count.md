# Two quaternion basis coordinates carry the full sphere count

Use the seventeen named free generators from the [quaternion basis certificate](a-balanced-free-basis-of-quaternion-return-words.md). Let $V_k$ count the passing transitive actions up to simultaneous conjugacy when only $U_0=A$ and $U_{15}=B$ may differ from the identity. Then $V_k$ counts precisely the transitive permutation pairs $(A,B)$ on $k$ sheets for which the first returns of $A,B,[A,B]$ normally generate the point stabilizer in the free group on $A,B$.

For the unmarked sphere count $S_N$ and the full quaternion-kernel count $U_k$ of the [induction theorem](inducing-column-subgroups-from-the-quaternion-kernel.md), this gives

$$
S_N\ \le\ V_{36N}\ \le\ U_{36N},\qquad
V_k\ \le\ U_k\ \le\ 1152\,S_{864k}.
$$

Thus a uniform exponential bound for this single two-coordinate specialization is equivalent to a uniform exponential bound for all sphere triangulations. Unbounded exponential bases also transfer in either direction.

## Exact substitutions

In the table $C=AB^{-1}A^{-1}$, the packet index is the right Cayley vertex $g$, and the last column is the ordered product of columns $0,2,1$.

| $g$ | $U_{3g}$ | $U_{3g+1}$ | $U_{3g+2}$ | extra return |
|---|---|---|---|---|
| $1$ | $A$ | $1$ | $A^{-1}$ | $1$ |
| $i$ | $1$ | $1$ | $1$ | $1$ |
| $j$ | $1$ | $1$ | $C$ | $C$ |
| $k$ | $1$ | $1$ | $1$ | $1$ |
| $-1$ | $1$ | $1$ | $1$ | $1$ |
| $-i$ | $B$ | $C$ | $1$ | $BC$ |
| $-j$ | $1$ | $1$ | $A$ | $A$ |
| $-k$ | $A$ | $1$ | $1$ | $A$ |

The table follows by free reduction of the [exact basis inverse](verify_balanced_quaternion_free_basis.py). Its nontrivial peripheral conjugacy classes up to inversion are $A,B,[A,B]$, since $BC=BAB^{-1}A^{-1}$. The fifteen identity coordinates are free generators and their first returns at every sheet have length one. Filling these returns kills the entire kernel of the retraction from the free group of rank seventeen to $F(A,B)$ inside the stabilizer. Indeed every conjugate of each deleted generator by an arbitrary word is its return using that word as an access path, up to conjugation within the stabilizer. The retraction maps the original stabilizer onto the stabilizer of the pair. The two filled groups are therefore isomorphic. Simultaneous conjugacy of the seventeen-coordinate actions is precisely simultaneous conjugacy of the pair.

The seven packets other than $-i$ satisfy the local Euler identity for every pair. At $-i$ the condition is planarity of the rotation $(B,AB^{-1}A^{-1})$ on every joint orbit. Finite abelianization of the pair's filled stabilizer already implies this. Write $m=c(B)$, $v=o(B,ABA^{-1})$, $j=c([A,B])$. Filling just the commutator circuits produces the connected square surface of genus $G=1+(k-j)/2$. Disjoint $A$-circuits span at most $G$ dimensions in its first homology. Finiteness after also filling $B$ requires the $B$-circuits to span at least $G$. Their span has dimension at most $m-v+1$, by summing the commutator returns separately on the $v$ joint orbits. The total genus of the local rotations is $v-(2m-k+j)/2=G-(m-v+1)$, hence it vanishes. The [Schreier homology proof](reading-conjugate-cycle-matchings-in-the-pure-mother.md) gives the incidence relations and their independence. This proves the characterization.

Every $N$-tetrahedron sphere has a recoverable transitive pair on exactly $36N$ sheets with these three return classes killing its stabilizer. Take $A=q$ and $B=p$ in the [pure-triple flag encoding](pure-triple-origamis-encode-sphere-triangulations.md). Its decoder recovers the original face pairings, including self-identifications. This gives the first inequality. The last follows by inducing the quaternion-kernel action to the flag mother and forgetting the flags as in the induction theorem.

## The other choices of two coordinates

Keeping any two of the seventeen named coordinates yields one of four peripheral lists up to inversion and cyclic conjugation. The [symbolic verifier](verify_two_coordinate_quaternion_universality.py) computes their multiplicities by exact substitution. The first coordinate in numerical index order is called $A$.

| Peripheral list | Number of coordinate pairs |
|---|---:|
| $A,B$ | 15 |
| $A,B,AB$ | 51 |
| $A,B,A^{-1}B$ | 62 |
| $A,B,[A,B]$ | 8 |

Each of the first three rows contains at most exponentially many simultaneous-conjugacy classes of passing pairs. In the first row, after filling the two families of permutation circuits the remaining group is the fundamental group of the bipartite incidence graph of those circuits, with one edge for each sheet. This follows by shrinking each filled circuit to a vertex in its mapping cylinder. Triviality forces that graph to be a tree and the two rotations retain just its cyclic orders. In the next two rows, take the bipartite rotation for the signed generator pair whose product gives the third word. The three first-return classes present the closed oriented surface obtained by filling its face circuits. Triviality forces genus zero. Connected plane maps, including plane trees, have an exponential inventory in the number of edges, by encoding a spanning tree and the noncrossing pairing of the remaining sides along its contour. Further packet conditions can only shrink these three inventories.
