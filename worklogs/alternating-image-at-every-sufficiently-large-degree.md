# Full alternating image at every sufficiently large size

Write $g_m$ for the one-vertex count and $D_N$ for the number of simultaneous conjugacy classes of passing $12N$-site actions of $\Gamma=A_4*_{C_3}S_3$ in which $P=\langle b,t\rangle$ already has image $A_{12N}$. There is **no width condition** on $D_N$ here. For an absolute $C$ we have
$$
             g_m\le 12N\,D_N \qquad
 \text{if } N-m\in5\mathbb N,\quad N-m\ge C\sqrt{m\log(2m)}.    \tag{1}
$$
In particular
$$
                    \lim_{N\to\infty} D_N^{1/N}
                    =\lim_{N\to\infty} g_N^{1/N}
$$
as extended real numbers. This strengthens the [variable substitution](a-variable-alternating-marker-in-the-flag-mother.md) by prescribing the output size and allowing the same linear loss across all possible marker lengths.

## Controlling where the spare copies go

Use $A=a,B=ab,C'=at$ and $p=BC'$. The 60-site [basic table](full-alternating-image-already-in-the-modular-subgroup.md) has a useful second triple. In its local numbering the triple of site 1 is $(1,9,8)$. Each of the three $C'$ pairs there has one end in each of the following interior $p$ circuits, of length nine.
$$
 (1,10,31,19,7,11,2,25,13),\qquad
 (4,16,28,5,6,18,30,9,8).
$$
Neither circuit meets any of the six exposed sites. Inserting any piece with the usual three increments $2,4,2$ at site 1 changes exactly these two widths from 9 to 17.

Put $s=(N-m)/5$. Choose any site of the input, and tentatively insert one basic table there. This fixes the modified host widths, of total $12m+16$. By the [prime selection bound](a-variable-alternating-marker-in-the-flag-mother.md) choose a prime $q=8k+15>17$ with even $k\ge2$ such that no modified host width is divisible by $q$, and $k+3\le s$. The last requirement uses the absolute constant in (1). Finitely many small $m$ can be covered by increasing that constant.

Use $s-k-2\ge1$ basic tables in a chain, the first as just described and each next at **site 1 of the last fresh table**. Insert the variable piece of length parameter $k$ at site 1 of the final basic table. The latter piece costs $k+2$ basic tables. Thus exactly $s$ tables have been spent, and the modified host widths never change after the first step. The intermediate tables have no interior width above 17. The only two cycles with width divisible by $q$ are consequently the intended pair of width $q$ inside the last piece. Its isolated three-cycle forces the full modular alternating group. All steps preserve the entire stabilizer quotient and transitivity of $P$.

## One site decodes all the choices

Supply just the output site corresponding to site 1 of the variable piece. Its $p$ period gives $q$, hence $k$. Its image determines the whole open variable table by following internal arrows. Restore the three pairs on the preceding table. The external partner of site 37 of the removed piece identifies site 1 of that preceding table by the insertion convention. This supplies the root for the next removal. Continue for the now known number of basic tables. The inverse uses $m,N$ and one site of $12N$, proving (1).

Finally choose $m=N-5\lceil C\sqrt{N\log(2N)}\rceil$ for all sufficiently large $N$. Then $m/N\to1$ and $D_N\le 2g_N$ by the orientation choice. The [all-size one-vertex growth limit](supermultiplicativity-and-a-renewal-inequality-for-all-child-sizes.md#the-same-rate-holds-at-all-sufficiently-large-sizes) gives the assertion from (1), since flagging costs only a linear factor.

[Direct permutation inverse on nested tables after simultaneous renaming](verify_alternating_exact_size.py)
