# Six words at index 48 in the flag mother

Read products in path order. In
$$
 \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle
       = A_4*_{C_3}S_3
$$
there is one fixed subgroup $H$ of index 48 with a fixed surjection to $F(p,k,u)$, free of rank three. For any transitive permutation representation of this free group, pull it back to $H$ and induce to $\Gamma$. The filled point stabilizer is exactly the point stabilizer in the free group filled at the first returns of
$$
                 p,\quad k,\quad u,\quad u^{-1}kp^{-1},
                     \quad up,\quad ukpk^{-1}.                       \tag{1}
$$

Restrict to degree $d\ge2$ with **both $p,k$ full cycles**. Fix $p=P$ as numerical successor, write $k=K,u=U$, and count modulo cyclic renaming. The number passing (1) is precisely $T_d$ in the [opposite cycles comparison](two-opposite-full-cycles-in-the-four-colour-mother.md). The number of surviving $K$ alone is $L_d$. Thus the growth question is unchanged by these two full-cycle restrictions in this particular quotient. No further hypothesis on $u$ is needed.

## The fixed subgroup and its basis

Send $a,b,t$ to $(0\,1\,2),(0\,1\,3),(0\,1)$ in $\mathfrak S_4$. The images satisfy the relations and generate the group. Both finite factors inject. Their common subgroup cycles the first three positions. The kernel $L$ has index 24 and is free on the three independent returns of a graph with two vertices and four edges $C_i$ from black to white. Here is the graph calculation.

In the Bass–Serre tree quotient by $L$, the two $A_4$ vertices are the cosets of the even subgroup, the four $S_3$ vertices are the four choices of the last colour, and the eight edges are the cosets of $C_3$. Each $S_3$ vertex meets one edge of each parity, so suppress these vertices. All stabilizers are trivial. Equivalently, use a four-position flag list $\lambda$ of the colours. For an image permutation $g$ the new entry in position $i$ is the old entry in position $ig^{-1}$. The step $t$ crosses the matching of the colour in position 3 and changes parity. The word $b^{-1}t$ exchanges positions 0 and 3 and crosses the colour originally in position 0. Its square therefore goes along one colour and back along a second, with the other positions fixed. This gives precisely the six alternating returns up to reversal and choice of starting flag, including all their lifts. This also describes the induction with $24$ blocks of flags.

Choose the free basis of $L$
$$
          x=C_0 C_1^{-1},\qquad j=C_2 C_1^{-1},\qquad r=C_0 C_3^{-1}.
$$
The third element replaces $C_3 C_1^{-1}=r^{-1}x$ by a free change of basis. Define $H$ as the kernel on $L$ of the character sending $r,j$ to one and $x$ to zero modulo two. Its two states are red and blue on black sites. On the four-colour graph the bank changes along colours 2 and 3. Thus the intermediate $\Gamma$-action has the $48$ states given by a flag list and a bank.

The rank-five Schreier basis, using the forward $r$ for access to blue, is
$$
             p=x,\quad u=rxr^{-1},\quad s=jr^{-1},\quad
             r^2,\quad rj .
$$

Require $r^2=j^2=1$ on the fibres. Both are actual returns of the 03 and 21 words at the coarse level. Their lifts have identity transport, so every conjugate is already imposed as a based first return. This kills $r^2$ and gives $rj=s^{-1}$, leaving the free group on $p,u,s$. Put $k^{-1}=su^{-1}$, so $s=k^{-1}u$. This specifies the claimed epimorphism.

## The returns in the quotient

The four other pairs give the following table. Words of a single colour pair can be inverted or cyclically shifted.

| Pair | In $L$ | On red | On blue |
|---|---|---|---|
| 01 | $x$ | $p$ | $u$ |
| 23 | $jx^{-1}r$ | $su^{-1}=k^{-1}$ | $s^{-1}p^{-1}=u^{-1}kp^{-1}$ |
| 31 | $r^{-1}x$ | $up$ after two steps | same orbit |
| 02 | $xj^{-1}$ | $psus^{-1}$ after two steps | same orbit |

The last word is $pk^{-1}uk$, a cyclic shift of $ukpk^{-1}$. Each finer return first goes round its coarse orbit and repeats the indicated word up to its first return on the fibre. This gives exactly (1). The argument takes place at the level of the full point stabilizer since the kernel introduced by $r^2,j^2$ has already been filled.

In the gauge $C_1=1$, the two $x$ permutations are $P,U$, $r$ simply exchanges the banks and $j$ exchanges the banks with transport $K^{-1}U$ on red and its inverse on blue. This is exactly the four-colour action of the comparison. Each $d$-point representation yields $48d$ flags. Induction respects freeness of both finite factors since point stabilizers lie in $L$.

## Direct positive words in the rank-three Schreier graph

When $P,K$ are full, the four connected three-colour restrictions force
$$
     U\le P^{-1},\qquad U\le KP^{-1}K^{-1},\qquad
     c(U)=c(U^{-1}KP^{-1})
$$
on every pass, as in the [pair count](two-opposite-full-cycles-in-the-four-colour-mother.md#checking-the-four-triples-of-colours). Here is a second computation of the group under those equalities, using just (1).

Use all but one $p$ edge as a tree. The $p$ word kills the last $p$ edge. The $u,up$ returns then kill all $u$ labels. Indeed the cycle sets of $U,UP$ have a bipartite incidence graph with one edge per sheet. This graph is connected by $P$ and has $d+1$ vertices by the first prefix equality. The two families of equations on its edge letters kill them by removing leaves.

Give the $k$ edge out of $i$ the label $z_i$. Put $T=KPK^{-1}$. A step $ukpk^{-1}$ out of $i$ has label
$$
                        z_{iU}\,z_{iUT}^{-1}.
$$
Around a cycle of $UT$, the product of these labels is cyclically the product of $z_i^{-1}z_{iU}$ along that cycle. On a $U$ cycle this latter product telescopes. The same tree calculation for $U,UT$ with the second prefix equality kills every difference $z_i^{-1}z_{iU}$. Equivalently one generator $z$ remains per $U$-cycle. Now $u^{-1}kp^{-1}$ out of $i$ reads exactly $z_i$. Its cycles are those of $V=U^{-1}KP^{-1}$.

In fact **one can omit both $p$ and $k$ from the pass test (1) when both permutations are full**. Under the prefix and balance equalities this even preserves the group. The $p$ return is already implied by $u,up$. Use $u$ and $up$ as free generators in place of $u,p$. The first-return relations make the transport along every generator polygon independent of the chosen arc. Their cycle incidence is the first tree above, so joining these polygons successively at their one common site leaves unique transport, including around $P$.

For the other return, $K=UVP$ and the $z$ labels are constant on $U$-cycles, so its cyclic word is the same as the one for $VPU$. The permutation $PU$ has length $c(U)-1=c(V)-1$. Since $VPU$ is full, every step of a shortest transposition factorization of $PU$ joins two current cycles starting from $V$. Each joined cyclic word is a concatenation of its predecessor words up to their choices of origin. The positive $V$ words therefore imply the $K$ word. Conversely a pass with the four rows implies a pass with all six by taking a quotient, so the necessary prefix and balance conditions used here cost no extra tests.

Equivalently put $v=u^{-1}kp^{-1}$ and $w=up$. This changes the free basis. Since $k=uvp$, the last word is conjugate to $v^{-1}u v u^{-1} w$. Thus the [split commutator](splitting-a-commutator-return-in-the-five-generator-mother.md) admits this restriction
$$
 \text{fill } u,\ v,\ w,\ v^{-1}u v u^{-1}w,\qquad
 \text{require }u^{-1}w,\ uv u^{-1} w\text{ full}.
$$
The same growth equivalence holds with these tests. In particular, if $B_d$ counts these passing unrooted triples with both displayed products full then $B_d=T_d\le48S_{4d}$.

[Checks on the 48 blocks, lifted first returns and the four-word quotient](verify_six_index_forty_eight_words.py)
