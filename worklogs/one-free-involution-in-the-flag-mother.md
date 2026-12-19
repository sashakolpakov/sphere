# One free involution suffices for the whole count

Use the coset permutations of the flag mother $\Gamma=A_4*_{C_3}S_3$. There is a count with just one varying matching, no auxiliary conjugator and a group test on products of two letters.

Write $n=12N$. Call permutations $X,Y$ compatible if
$$
         \langle X,Y\rangle\text{ is transitive},\qquad
         c(X)+c(Y)+c(XY^{-1})=n+2.
$$
Fix a compatible pair $A,B$, with letters $a_i,b_i$ indexed by the cycles containing $i$. Fix a site $j$. Count the fixed-point-free involutions $C$ compatible with **both** $A$ and $B$ such that
$$
     \langle a,b\mid a_j=b_j=1,\quad a_i b_i=a_{Ci} b_{Ci}
                 \text{ for each pair }\{i,Ci\}\rangle =1.       \tag{1}
$$
The choice of $j$ is immaterial. This is the [three-row test](native-sphere-tables-from-three-set-partitions.md) after eliminating one letter per pair.

For inputs with $V$ vertices we can restrict the fixed pair to
$$
 \begin{array}{ll}
 c(A)=N+2,      &\text{all lengths divisible by three},\\
 c(B)=5N+1-V,   &\text{all lengths even}.
 \end{array}                                                    \tag{2}
$$
Let $D_{N,V}$ be the maximum count over these pairs, zero for an empty range. Write $S_{N,V}$ for the corresponding unmarked input count. Then
$$
             S_{N,V}\le 4^{4n}D_{N,V},\qquad
             D_{N,V}\le 48 n S_{2n}.                            \tag{3}
$$

In particular (1) has exactly $6N$ pair equalities on $6N+1-V$ unpinned generators. For $V=1$ the numbers are equal. A construction for the second inequality can drop all of (2) and use any even $n$.

## Proof

Use [the three joins](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites) directly on the flag action before introducing the three copies. The original pair orbits $AB,AC,BC$ record flags with respectively the tetrahedron, face, edge fixed. Indeed the suppressed rank-zero change pairs the two shores, and allowing the other two named rank changes fixes precisely the missing rank. Thus the orbit counts are $N,2N,N+V$ by the incidence and Euler counts. Originally the cycle counts are $4N,6N,6N$. We join $N-1$ and $2N-1$ times on $A$, then $N+V-1$ times on $B$. Each join preserves the whole based presentation up to changing the spanning tree. This proves (2) and leaves $C$ untouched.

The final pair $A,B$ has a [common full cycle above it](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions). Name that cycle in order. Then $A$ and $B$ are noncrossing prefixes, giving at most $4^{2n}$ choices together. Once the named triple is specified, the two original rows are prefixes of the final rows, giving at most $4^{2n}$ further choices. The original flag action determines the input. This proves the first inequality.

For the other direction, the [direct three-row table](native-sphere-tables-from-three-set-partitions.md) recovers all three rotations up to simultaneous conjugacy at cost at most $48$. Two named triples with this fixed $A,B$ can be conjugate only by an element of $C_{S_n}(A,B)$. Its action is free since $A,B$ generate a transitive subgroup. Thus its order is at most $n$, proving (3).

## An imprimitive form of the unknown

Any perfect matching can be written as
$$
                   C(L_i)=R_{\pi i},\qquad
                   C(R_i)=L_{\pi^{-1}i}
$$
after choosing a split into two named sets of $n/2$ sites and listing each in increasing order. There are at most $2^n$ splits. Thus a single fixed split retains at least $2^{-n}D_{N,V}$ choices of $\pi$. In fact, for the maximizing pair the average count over splits is $2^{n/2}D_{N,V}/\binom{n}{n/2}$, since each matching has exactly $2^{n/2}$ transversals. Only the moving row is required to exchange the two blocks.

The [verifier](verify_universal_order_three_pin.py) checks (2), the joins and both versions of the ordered words on flag actions with one and several vertices.
