# Three free slots in the quaternion kernel contain the unrestricted four-colour table

Let $U_k$ count the index-$k$ subgroup classes of the quaternion kernel $T$ passing its eight permutation Euler tests and its stabilizer normal-generation test. Then
$$
                  S_N\ \leq\ U_{12N},\qquad
                  U_k\ \leq\ 1152 S_{864k}.
$$
The lower comparison is a recoverable embedding of **arbitrary** sphere tables into the seven-compatibility-equation model, using only three of its seventeen independent slots. Thus exponential boundedness of either sequence implies exponential boundedness of the other. This comparison uses the full model, including disconnected local triples. The second inequality is the existing [index-24 induction](inducing-column-subgroups-from-the-quaternion-kernel.md).

## The three-slot embedding

Use the indexing and free basis in the [quaternion word certificate](a-balanced-free-basis-of-quaternion-return-words.md). Set $U_0=a$, $U_1=b$, $U_{23}=c^{-1}$, and give the other fourteen **basis** words identity transport. Here $a,b,c$ are arbitrary permutations of the $k$ sheets generating a transitive group. Write $V_h=U_{3h}U_{3h+2}U_{3h+1}$. Free substitution gives the following exact words before any cyclic reduction.

| $h$ | $U_{3h}$ | $U_{3h+1}$ | $U_{3h+2}$ | $V_h$ |
|---:|:---|:---|:---|:---|
| 0 | $a$ | $b$ | $a^{-1}b^{-1}$ | $1$ |
| 1 | $1$ | $1$ | $1$ | $1$ |
| 2 | $1$ | $1$ | $b^{-1}$ | $b^{-1}$ |
| 3 | $1$ | $1$ | $1$ | $1$ |
| 4 | $1$ | $1$ | $1$ | $1$ |
| 5 | $1$ | $cb^{-1}$ | $1$ | $cb^{-1}$ |
| 6 | $1$ | $1$ | $a$ | $a$ |
| 7 | $ac$ | $1$ | $c^{-1}$ | $a$ |

Every lift of each erased basis word is a singleton return. To identify their quotient inside the stabilizer, take a path from the base sheet to any sheet where an erased loop starts, traverse the loop and reverse the path. These are exactly the conjugates generating the kernel of $T\to F(a,b,c)$, and all lie in the stabilizer. Collapsing them leaves the stabilizer of the same base sheet in $F(a,b,c)$. The other based returns give precisely the first returns of
$$
                     a,\ b,\ c,\ ab,\ ac,\ cb^{-1}.
$$
Changing a peripheral word by inversion or conjugacy preserves its complete family of based first returns up to inversion or conjugacy in the stabilizer. In particular $(a^{-1}b^{-1})^{-1}=ba$ can be replaced by $ab$ here.

Take the four matchings $(1,A,B,C)=(1,a^{-1},b,c)$. Their six peripheral words are $A,B,C,A^{-1}B,A^{-1}C,B^{-1}C$. Under the indicated free change of basis these give exactly the six families above. Thus the native four-row and specialized quaternion filled stabilizers are isomorphic, including when they are nontrivial.

The only packet Euler tests that impose a condition are those at $h=0,7$. If $o(x,y)$ is the number of joint orbits and $c(x)$ denotes cycle count, these are
$$
\begin{aligned}
  c(a)+c(b)+c(ab)&=k+2o(a,b),\\
  c(a)+c(c)+c(ac)&=k+2o(a,c).
\end{aligned}
$$
They are precisely the two three-colour link tests at $(1,A,B)$ and $(1,A,C)$. If the original four-row table is a sphere, both hold. If the specialized quaternion action passes, the original four-row filled stabilizer is trivial, which suffices by the [native sphere criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset). The specialization therefore passes **if and only if** the original four-row table is a sphere. The three distinguished basis slots recover $A,B,C$, so two inputs give $T$-conjugate subgroups exactly when the original numbered permutations are simultaneously conjugate.

For an arbitrary generalized triangulation of $S^3$ with $N$ tetrahedra, take its $24N$ barycentric chambers with their four rank colours. Coherent orientation gives two shores, each of size $12N$. Its four-colour table with chosen shore is recoverable from three relative permutations, and the original triangulation is recoverable from the rank-coloured chamber adjacencies. Indeed the three lower-rank moves group the chambers inside each original tetrahedron, and the fourth move recovers the old face pairing on its flags. Choose either shore for each input. Distinct unmarked inputs have disjoint sets of coloured conjugacy classes. The specialization then proves $S_N\le U_{12N}$.

For example, the fixed full $a$ subfamily has two independent noncrossing choices, giving $U_k\ge\operatorname{Cat}_k^2/k$. The two-generator slice $c=1$ contains exactly all simultaneous-conjugacy classes of connected planar pairs $(a,b)$, equivalently the oriented unrooted planar hypermaps with $k$ darts. It has at least $3\,2^{k-1}\binom{2k}{k}/[k(k+1)(k+2)]$ classes. The native noncrossing count and the general residual-word formula are already known in the four-row coordinates. [Two planar permutation maps](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) · [Mednykh and Nedela, Theorem 5.1 and equation (5.1)](https://garsia.math.yorku.ca/fpsac06/papers/09.pdf#page=7)

## A different three-slot choice removes the mixed returns

Set $U_6=a$, $U_0=b^{-1}$, $U_{12}=c$ and erase the other fourteen basis slots. The nontrivial entries in packets $0,2$ are respectively $(b^{-1},1,ba;a)$ and $(a,1,c;ac)$. All other packets are trivial or contain just one of $a,b^{\pm1},c$ in a single slot and its duplicate as the product. The surviving peripheral families are exactly $a,b,c,ab,ac$.

When the two pairs pass their componentwise Euler tests, the resulting filled stabilizer is free of rank
$$
               c(a)-o(a,b)-o(a,c)+1.
$$
Indeed the two planar systems each give a simply connected component for every joint orbit. They overlap in the $c(a)$ filled $a$-cycles, each a disk. Their incidence graph has one edge for each such cycle, one vertex for each component on either side, and is connected by transitivity. Its fundamental group is the filled stabilizer. Thus in this specialization the incidence tree condition alone characterizes the passing triples. In particular, for full $a$ the two independently registered noncrossing choices pass. In the unrestricted section the additional packet $5$ supplies exactly the mixed return $cb^{-1}$ that can kill incidence cycles.

## All eight packets can be connected in every degree

There is a cyclic family where exactly one upper word per packet survives. Retain the eight indices $1,4,6,9,13,16,18,21$ and set the other sixteen $U_j$ equal to the identity as relators in $T$. In the original cotree coordinates successively eliminate the following pairs (relator index, cotree edge):

    (5,18) (0,13) (7,1) (3,17) (11,22) (15,4) (19,8) (20,7)
    (22,11) (2,12) (23,10) (10,5) (14,23) (12,6) (8,19) (17,9)

At each step that edge occurs exactly once in its relator, permitting substitution. The remaining generator is cotree edge 24, called $t$. Every one of the eight retained words is literally $t$. Give it a $k$-cycle as transport. All eight triples are connected and satisfy Euler equality, and their $t^k$ return kills the whole residual stabilizer $\langle t^k\rangle$. This supplies one such subgroup class in every degree; the unrestricted embedding above uses three trivial packets and does not give a comparison for the sector requiring eight connected triples.

The [free-word verifier](verify_quaternion_three_slot_section.py) checks all 64 entries of the two three-slot tables by substitution, and all sixteen eliminations for the cyclic family in the original cotree basis.
