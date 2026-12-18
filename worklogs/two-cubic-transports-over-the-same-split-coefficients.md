# Two cubic transports over the same split coefficients

In the [seven-residue action with many product cycles](linearly-many-product-cycles-in-passing-cubic-actions.md), all the $Q$ transports were equal. They can be separated. At fixed coefficients, even fixing the first transport, the second can be changed while the full nonabelian test and both numerical tests continue to pass. The free parameter solves a three-letter equation. For two involutions this leads to an action of
$$
                \langle U,B,s\mid U^3=B^3=(U^{-1}B)^3=s^2=1,\ sUs=U^{-1}\rangle .
$$
This is a special case of the copy equations below, with an additional relative normal-generation test. We derive it inside the [split cubic test](commutators-splitting-the-cubic-return-into-many-cycles.md) of $\Gamma=A_4*_{C_3}S_3$. Use right actions.

## One new variable

On $m$ copies fix a successor $\ell$. Take permutations $A,J,r,s$ with
$$
 A^3=(A\ell)^3=1,\qquad 0A\ell=0,\qquad I=A^{-1}J^{-1}A\le\ell,\qquad
 \ell=r s J k
$$
where the last product is shortest in transposition length. Define $X=s^{-1}rs$, $B=rsA$. Choose $C$ with
$$
             C^3=1,\qquad C X C^{-1} s C=B.                            \tag{1}
$$
The remaining tests are the second return and the $7m$-letter word system specified below. For fixed $A,J,r,s$ we count each passing $C$ once. No division by a centralizer of $B$ or $s$ is needed.

Use the same residues as in the linked construction. Put
$$
 S=s A,\quad N=A^{-1} S^{-1},\quad G=C s^{-1}r^{-1},\quad
 E=A^{-1}C^{-1}s^{-1},\quad F=G^{-1} E^{-1}.
$$
The transports not specified are trivial.

| Permutation | On residues | Copy transports |
|---|---|---|
| $b$ | $(0\,1\,2\,3\,5)$ | $s^{-1},s,r$ at $3,5,6$ respectively |
| $f$ | $(0\,1)(2\,6)(3\,4)$ | |
| $d$ | $(0\,6)(4\,5)$ | $s^{-1}$ at 0 and $sJ$ at 6 |
| $h$ | $(0\,2)(5\,6)$ | $I$ at 2 |
| $Q$ | $(0\,1\,6)(2\,5\,3)$ | $A,N,E,F,C,G,S$ in numerical order |

Use $L$ the full successor on $7m$ sites. The lengths of $b,d,(bd)^{-1}L$ are $4m+|r|,2m+|J|,|s|+|k|$. Indeed the last factor fixes every residue with moves $s,k$ at 4 and 0 respectively. The sum is $7m-1$. The other shortest factorization $f,h,(fh)^{-1}L$ is unchanged.

For $u=b^{-1} f b$ the conjugate $H=u h u^{-1}$ has residues $(0\,1)(3\,4)$ and transports $I,rs,(rs)^{-1}$ at 1,3,4 respectively. Thus $dQ=QH^{-1}$ by $J A=A I^{-1}$ and the definitions of $G,S$. Next $T=u f^{-1}L$ induces $(0\,2\,1)(3)(4\,6\,5)$ with transports
$$
           1,\ell,1,r,s^{-1},s,r^{-1}.
$$

The cube of $Q$ is trivial by $A N S=E G F=C^3=1$. The permutation $P=QT$ has residue cycles $(0),(1\,5\,3),(2\,4\,6)$. Its return at 0 is $A\ell$ fixing zero. At 2 the return is $E s C s^{-1} S=1$. At 1 it is
$$
 N r^{-1} G r F=A^{-1} S^{-1} r^{-1}(C X C^{-1}) s C A=1
$$
by (1). This proves the two cube conditions.

## Full check and recovery

Use the second-return word from the previous construction, with each lower-case symbol standing for the corresponding permutation and each upper-case symbol for its inverse. In this string q and p denote $Q$ and $P$.

    qBfbhqBfbFbQBFbqBfBFbQpqBfbhqdPHBFbQp

It must be full on $7m$ sites. The group on the $7m$ letters must be trivial with rows
$$
        z_{iP} z_{iP^2}= z_{i d^{-1}Q} z_{i d^{-1}Q^2},                  \tag{2}
$$
shortening the left side at zero to $z_0$. To see the changes to the rows explicitly, equip each of $A,N,E,F,C,G,S$ with an independent label at each copy, keeping all other permutations pure. Concatenation reads labels in traversal order. The rows are
$$
\begin{array}{c|l}
0 & \ell ((A\ell)^2)^* = I A N s J\\
1 & r^{-1}G r F = S A\\
2 & s C s^{-1} S = G F\\
3 & N r^{-1} G r = E G\\
4 & s^{-1} S E s = (rs)^{-1} F E\\
5 & r F N r^{-1} = r s C^2\\
6 & E s C s^{-1}=N S s^{-1} .
\end{array}
$$

The star skips the first $A$ label starting at 0. As in the split cubic calculation, start the comparison at residue $i$ just after its $Q$ arrow. The two paths are the $T$ step followed by the next two $P$ arrows and the $H$ step followed by two $Q$ arrows and the final $d$ step. The substitutions defining the numerical table need not hold with labels.

The table recovers $A,C,r,s,J$ from named transports. Thus if $M_m$ counts passing tuples over all these choices, then
$$
                 S_{72(5488m+1)}\ \ge\ M_m/1728 .
$$
This is the split cubic count with $7m$ names.

## A second action on the same copies

Suppose $r,s$ are involutions and $B X B^{-1}=s$. Then $r=s X s$ and $A=X s B=B^{-1}(s B s) B$, so $B^3=1$. Under these assumptions (1) is equivalent to
$$
      U=B C^{-1},\qquad U^3=1,\qquad sUs=U^{-1},\qquad
                          (U^{-1}B)^3=1.                              \tag{3}
$$
Indeed substituting $C=U^{-1}B$ gives $sUs=U^2$. Applying conjugation twice gives $U=U^4$.

Every pass requires rigidity of (3) with $s,B$ pure. More explicitly, give the arrows of $U$ labels in any group. If (3) holds with labels, all labels must be trivial. To prove this define $C=U^{-1}B$ with the induced labels, take $A$ pure, and define $N,E,F,G,S$ by the displayed transport formulas with labels. The full derivation of $Q^3=P^3=1$ and $d Q=Q H^{-1}$ then holds on labelled arrows. Comparing $P^3=Q H Q^2 d$ after cancelling the first $Q$ gives all the unshortened rows. The label deleted at zero is trivial since $A$ is pure. Thus (2) kills all the $C$ labels and hence all the $U$ labels.

For instance $U$ must preserve each orbit of $\langle s,B\rangle$. Give each orbit a separate symbol $v$ in a free group and put $v(i)^{-1}v(iU)$ on each $U$ arrow. These labels telescope and (3) holds, so they vanish.

## Two passes at identical numerical coefficients

On copies $0,\ldots,6$ take
$$
  A=(0\,6\,4)(2\,3\,5),\quad J=(3\,4)(5\,6),\quad
      r=(0\,1),\quad s=(0\,6).
$$
Then $X=(1\,6)$, $B=(0\,1\,4)(2\,3\,5)$ and $B X B^{-1}=s$. There are two passes
$$
\begin{array}{c|c}
 C & U\\ \hline
 (1\,4\,6)(2\,3\,5)&(0\,6\,4)\\
 (0\,6\,4)(2\,3\,5)&(0\,1\,6)
\end{array}
$$
They use the same $T,d,H$ and first copy transport $A$. The [verifier](verify_two_split_transports.py) checks the shortest products, cubic actions, full return and the ordered labels of all 49 relations. For each pass it eliminates 49 letters using rows in which the letter to be solved occurs exactly once, with free reduction after substitution. It also checks $U=1$ at the same data. That choice gives trivial group but has three cycles in the extra return.

These are distinct named registrations. The constant loss in passing to unmarked outputs must still be applied to the entire inventory. The calculation establishes a choice at fixed data without proving independent choices on an arbitrary number of copies.
