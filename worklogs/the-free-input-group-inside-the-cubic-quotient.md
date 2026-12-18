# Which relations must kill the free input group?

Work in the [two-transport construction](two-cubic-transports-over-the-same-split-coefficients.md) of $\Gamma=A_4*_{C_3}S_3$ and the [thirteen-site substitution](a-thirteen-site-triangular-chart-for-the-universal-twisted-square.md) on $n$ charts. Assume the relative group is trivial. Allow any disjoint additional sets on which $s=U=1$ numerically and $B$ permutes the added sites. Allow $\ell,J$ to mix all these sites. Use right actions and set
$$
 D=rs=sX,\quad T=XsX,\quad A=D^{-1}B,\quad W=AD,\quad Z=D^{-1}\ell,\quad Y=WZ.
$$
Write $\mathcal G$ for the full group in the [two labelled equations](the-exact-quotient-by-the-first-copy-transport.md).

The following test removes the second transport from a nonabelian quotient. Use a letter $x_i$ on each arrow of $W$, including added sites. Thus $A=WD^{-1}$ and $Y=WZ$ have the same source labels. Form the group $\mathcal K$ by the following equations, with $T,X,J,Z$ pure:

* On the old sites require $TW=W(TD)$ with labels, $W^3=1$, and the label of each fixed point of $W$ equal to 1.
* On added sites require $W^3=1$.
* Everywhere require $Y^3=1$, $x_{iJ}=x_i$, and $x_0=1$ at the distinguished $Y$ singleton.

The **first line alone** on old sites gives the free group of rank $2n$. Its generators can be chosen as the labels on the input arrows of $P,H$ in the thirteen-site substitution.

**Theorem.** There is a quotient $\mathcal Q$ of $\mathcal G$ into which $\mathcal K$ embeds by its indicated labels. Moreover $\mathcal K=1$ if and only if $\mathcal Q=1$. In particular a full pass must kill $\mathcal K$. The embedding uses [Theorem 1 of the October 2026 preprint on nonsingular equations over arbitrary groups](https://github.com/openai/math/blob/main/preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/nonsingular-systems-over-arbitrary-groups.pdf). We specify separately the implications independent of that preprint.

## Arbitrary noncommuting labels on the two input permutations

The involutions after conjugation by $D$ satisfy $DTD^{-1}=s$ and $D(TD)D^{-1}=X$. Thus $TW=W(TD)$ is equivalent to $BX=sB$ with $B=DWD^{-1}$, and the equation on individual labels is $x_{iT}=x_i$.

Start with any two lists of group elements on the $P,H$ arrows. In the thirteen-site chart take $B$ pure and give $s$ these labels in the directions $1\to9$ and $2\to5$ respectively, using inverses on reverse arrows. Keep all other arrows of $s$ pure. Form $X=B^{-1}sB$ with labels. Each component of the transposition graph of $s,X$ is a path. Both involutions have identity labels at fixed sites. Thus one can change the labels on every arrow $i\to j$ from $g$ to $a_i^{-1}g a_j$, taking $a_i=1$ at every site of residue 8 and propagating along each path so $s,X$ become pure. The resulting $B$ has cube 1 and trivial fixed arrows. Now $W=D^{-1}BD$ gives a solution of the old equations.

Conversely take such a solution and put $B=DWD^{-1}$. Change labels to make $B$ pure and the four unit $s$-pairs of the chart pure, with the same normalization at residue 8. The five $B$-cycles in each physical copy are linked in a tree by those pairs, and the product around every $B$-cycle is 1. This determines the change uniquely. Read the two remaining lists on $s$. The two changes are inverse by uniqueness with the given roots, and both use group words. This identifies the old presentation with the free group on $2n$ letters.

## What the quotient adds

Over $\mathcal K$ adjoin labels on $U$ on the old sites only. Require
$$
      sUs=U^{-1},\qquad U^3=1,\qquad C^3=1,\quad C=U^{-1}B,
$$
and put the $U$ singleton labels equal to 1. On the added sites take $U$ pure, so $C=B$. Call the resulting presentation $\mathcal Q$.

It is a quotient of $\mathcal G$. Indeed with these labels $BX=sB$, so $XBX=A$ and $V=XC^2U^2X=A^{-1}$. Then
$$
       G=sCVsrC^{-2}s=R C^{-2}s,\qquad R=Us .
$$
The first equation holds since $C^{-2}X C^2=CXC^{-1}=U^{-1}sU=R$. For the second equation the two labels after the initial $Y$ arrow at $j$ multiply to $x_j^{-1}$, and the shortened site has trivial label. The other side is the label of $V$ at $jJ^{-1}A$, namely $x_{jJ^{-1}}^{-1}$. Finally $W=AD$ and $U=DAC^{-1}$ recover all generators from the two free transports. If $\mathcal K$ is trivial, $\mathcal Q$ is trivial by relative rigidity.

## Only a nonsingular system is adjoined

The $U$-triples in the thirteen-site construction are exchanged in pairs by $s$. On each pair give two arrows of one triple independent letters. Solve for the third by its cube and supply the other triple by reflection. This leaves $4n$ unknowns. There are $4n$ equations, one for the product around each genuine $C$-triple.

The $C$ singleton equations follow over **any** coefficient group. Work on one $\langle U,B\rangle$-orbit. First make $B$ pure by a change of labels, possible since every $B$-cycle has product 1. The products around $U$-cycles remain trivial and the $C$-cycles have trivial products with at most one exception. The [two-tree word argument](triangular-orbits-of-the-second-cubic-transport.md#recovering-exact-labels-from-potentials) on that orbit forces the last cycle product to be 1. No reflection law is needed during this change of labels.

Erase the coefficients in the $4n$ equations. The resulting presentation is the relative group since the $U$ singleton at residue 8 is fixed by $s$, so its arrow label was forced to have square and cube 1. Thus the square exponent-sum matrix presents the zero abelian group. Its determinant is $\pm1$.

The nonsingular systems theorem says that adjoining unknowns and equations whose exponent rows in the unknowns are independent over $\mathbb Q$ preserves the injection of the coefficient group. Applied here it proves $\mathcal K\hookrightarrow\mathcal Q$.

Without that theorem, any solution of the $\mathcal K$ equations in a unitary group lifts in the same unitary group by [Gerstenhaber and Rothaus](https://doi.org/10.1073/pnas.48.9.1531). This includes every finite-group witness via permutation matrices. For a nilpotent group, solve uniquely in successive central quotients. Indeed corrections by elements of a central kernel enter the equations by the same unimodular matrix, so there is a unique correction. In particular the abelian result requires just integral linear algebra.

## A rank requirement on auxiliary permutations

Consider any prescription of the added labels as words in the $2n$ generators above. Evaluate the remaining equations for $\mathcal K$ by free substitution. If the full group passes, the resulting words must normally generate the free group of rank $2n$. Indeed the quotient by their normal closure is a quotient of $\mathcal K$, since the old labels already recover the generators. In particular their exponent vectors must generate $\mathbb Z^{2n}$, a necessary condition independent of the nonsingular systems theorem.

For example, suppose sites in a repeated construction are indexed by a position and an old name. Suppose all added transports are words in the old $W$ and pure coefficients, and after expanding them the added cube tests, $J$-invariance, and origin pin are formal consequences of the old labelled equations and identities of pure coefficients. Use those same words with the universal labelled $W$ to prescribe the added labels. Every resulting word is empty in the free group. This rules out such a prescription even if the numerical action mixes every chart with every other. For a proposed change one can instead keep the words arising where the numerical identities use particular values of the input permutations. One needs at least $2n$ independent equations there. The necessary rank can be checked before attempting to eliminate the remaining labels in $\mathcal G$.

[Checks on free words and the exponent matrix](verify_free_cubic_inputs.py)
