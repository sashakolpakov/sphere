# Mixing two extensions of the same action in the cubic mother

In the [index-six free subgroup of the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) $\Lambda=S_3*_{C_2}S_3$, fix the permutations $Z,Y$ of the prescribed subgroup $L=\langle z,k^{-1}z^{-1}k^2\rangle$. Take two numerical images $Q,K$ of $k$ on the same set $\Omega$, so
$$
                    Q^2=YQZ,\qquad K^2=YKZ .
$$
Products act from the right. Put $\pi=Q^{-1}K$ and $D=\{i:Qi\ne Ki\}$. We call a base name in $D$ active.

## An exact count and a necessary condition on arbitrary lifts

Form a graph on $D$ by joining $i$ to $\pi i$ and by joining all active names in each of the lists
$$
                        (i,Qi,Zi),\quad(i,Ki,Zi).
$$
Keep isolated vertices. Let $c$ be the component count.

1. There are **exactly $2^c$** numerical roots $R$ on the original names with $Ri\in\{Qi,Ki\}$ for every $i$. One chooses independently on each graph component. The group test may reduce this number.
2. Take any $m$-sheeted lift of the prescribed $L$-action, with projection $p$ and permutations $\widehat Y,\widehat Z$. Let $R^2=\widehat Y R\widehat Z$, requiring only
   $$
                p(Rs)\in\{Qp(s),Kp(s)\}\qquad\text{at each site }s .
   $$
   In particular $R$ need not permute the fibres. In the fibre over $i\in D$ count the sites using $K$. **This count is constant on each component** of the same graph, even for arbitrary noncommuting transports.
3. If $D=\Omega$ and $\langle\widehat Y,\widehat Z\rangle$ is transitive then every such $R$ permutes the fibres, inducing either $Q$ everywhere or $K$ everywhere.

### The local condition

Give a site over $D$ the label of its choice, $Q$ or $K$. In every lifted triple
$$
                           s,\ Rs,\ \widehat Zs
$$
all labelled occurrences have the same label, and exactly one labelled occurrence is impossible. This assertion concerns occurrences, allowing coincidences.

To prove it let $i=p(s)$ and use the choice $H$ at $s$, taking either root if $i$ is inactive. The projected square compares the two ends of
$$
                    H^2 i=Y H Zi .
$$
The left end can change only by using the other root at $Hi$, the right end only by using it at $Zi$. If both change, the other root $J$ would satisfy $JHi=YJZi=J^2 i$, forcing $Hi=Ji$. Thus when $i$ is active neither of the other labelled occurrences can disagree. Also $Hi,Zi$ cannot both be inactive then, by the same equality. When $i$ is inactive, the two other names are either both active or both inactive, and the two changes must occur together. This proves the condition. Conversely this local agreement implies the projected square, though it need not give the equality of fibre coordinates.

### Counting choices

Write $d_i$ for the number of $K$ labels over $i\in D$. The preimages of the fibre over $Ki=Q\pi i$ consist of the $d_i$ choices of $K$ over $i$ and the $m-d_{\pi i}$ choices of $Q$ over $\pi i$. This gives $d_i=d_{\pi i}$.

When $i,Zi$ are active the label is preserved by $\widehat Z$ there. When $i,Qi$ are active, $R$ gives a bijection between the $Q$-labelled sites over $i$ and those over $Qi$. Indeed a preimage of a $Q$-labelled site over $Qi$ cannot be inactive by injectivity of $Q$, and cannot be labelled $K$ by the local condition. The same argument works for $K$ at $i,Ki$. Finally if $i$ is inactive and $Qi,Zi$ are active, $R$ and $\widehat Z$ take its entire fibre bijectively onto the two fibres with matching labels. These are all the graph constraints.

At $m=1$, conversely, a component choice gives a permutation since it selects whole cycles of $\pi$ before applying $Q$. The lists guarantee local agreement, which suffices here. If every name is active in a lift, the label is preserved by both $R$ and $\widehat Z$, hence also by $\widehat Y=R^2\widehat Z^{-1}R^{-1}$. This proves the transitive assertion.

There is a further rank constraint. Mark by $u_s=1$ the sites of one chosen label, using zero elsewhere. The vector $u_s+u_{Rs}+u_{\widehat Zs}$ over $\mathbb F_2$ is the indicator of triples with **three** active occurrences of that label. If the native test passes, its character matrix is invertible, so a nonempty label must occur in at least one such triple.

## Two noncommuting transports on eight roles

Use the [independent root pair](independent-solutions-of-one-connected-twisted-square.md) with arrays of images numbered from zero,
$$
\begin{aligned}
 Y&=(1,3,4,0,2,6,7,5),& Z&=(2,1,0,3,5,4,6,7),\\
 Q&=(1,5,7,0,2,6,4,3),& K&=(1,2,4,7,3,6,0,5).
\end{aligned}
$$
Let $A,B$ be **arbitrary permutations** on $m$ sheets. Give $\widehat Y$ identity transports and give $\widehat Z$ transport $A$ at role 1, $B$ at role 3 and the identity at all other roles. In this example there are two inactive roles, 0 and 5.

**Theorem.** If $\langle A,B\rangle$ has $r$ orbits, precisely $2^r$ lifts $R$ satisfy the pointwise two-choice restriction and the numerical square. All of them pass the full native group test. On each orbit, choose one of the two roots and use the following transports, restricted to that orbit:
$$
\begin{array}{c|cccccccc}
 &0&1&2&3&4&5&6&7\\\hline
 Q&B&B^{-1}A&B^{-1}AB&1&1&B^{-1}AB&B^{-1}A^{-1}B&A^{-1}B\\
 K&1&A&A&A&A^{-1}&1&A^{-1}&ABA^{-1}.
\end{array}                                                       \tag{1}
$$
The relative permutation of the two pure lifts has return $B^{-1}$ at role 0 and $A$ starting at role 2 on the cycle $(2\,6\,3)$. Thus these two returns realize arbitrary simultaneous permutations in the displayed coordinates. This extends the [two separate cyclic directions](relative-cycles-and-common-voltage-lifts-in-the-cubic-mother.md#two-independent-returns-with-both-lifted-groups-trivial).

The coefficient action is transitive exactly when $\langle A,B\rangle$ is. The other arrows with identity transport already connect the eight roles. In the transitive case the coefficient cycle equality on $8m$ names holds exactly when
$$
                         c(A)+c(B)+c(AB)=m+2 .
$$
Indeed the three cycle counts are $3m$, $4m+c(A)+c(B)$ and $c(AB)$ since the base product $Y^{-1}Z$ has just one cycle. Under these hypotheses this gives two passing imprimitive extensions over the same action, with the pointwise restriction allowing no further ones. For example one may take $A$ a full cycle and $B$ a transposition of two consecutive sheets. They generate $\mathfrak S_m$ since the conjugates by $A$ include all adjacent transpositions, and $AB$ has two cycles.

### Why the sheet choices cannot be mixed further

Write $H_i$ for the set of sheets using $Q$ at active role $i$. All six sets have equal size by the first theorem. Indeed $\pi$ has active cycles $(1\,4\,7),(2\,6\,3)$ and row 1 connects them. The arrows from roles $0,5$ have destinations $1,6$ respectively. Each fills its entire target fibre. Write $f,g$ for their sheet permutations.

In what follows use the local condition above. An arrow of $R$ from an active role to another active role carries its label unchanged. At each of the two inactive roles the two subsequent labels agree, giving
$$
                       f H_2=H_1,\qquad g H_4=H_6 .                \tag{2}
$$
Row 6 on a $Q$ choice has first step to role 4, say at sheet $t$, and second step to role 2 at the same sheet $t$ because $\widehat Z$ fixes role 6 pointwise and $\widehat Y$ preserves sheets. These first steps fill $H_4$ by the equal sizes. Thus role 4 sends every $Q$ choice to role 2 **with unchanged sheet**, giving $H_4=H_2$. The same argument at row 7 shows that role 3 sends all its $Q$ choices to role 0 with unchanged sheet.

The remaining incoming sites at role 0 are exactly the $K$ choices from role 6. Row 6 there implies $f(t)=t$ for every $t\notin H_3$. Also the $Q$ choices at role 2 go onto $H_7$, then onto $H_3$ by the $Q$ choice at role 7. Row 2 says the combined sheet map is $f$. Thus $H_3=fH_2$. As $f$ preserves $H_3$, this gives $H_1=H_2=H_3=H_4$.

Row 4 on $H_4$ now says that the step from role 2 to 7 has sheet map $g$ there. Hence $H_7=gH_2$. Row 0 says that the step from role 1 to 5 on $H_1=fH_2$ lands on the same set of sheets $H_7$. The remaining incoming sites at role 5 are exactly the $K$ choices at role 7. Row 7 there forces $g(t)=t$ off $H_7$. It follows from (2) that $H_6=H_7=H_2$.

Finally the local rule at rows 1 and 3 gives $AH_1=H_1$ and $BH_3=H_3$. Thus the common set is a union of joint orbits. Both $f$ and $g$ preserve this set and its complement. So do all the other arrows, by the active-site rule and the incoming partitions at 0 and 5 just proved.

### Solving each side without commutativity

On either piece the role permutation $D$ is fixed. Write $p_i$ for the transport at role $i$ and $z_i$ for that of $\widehat Z$. The equations are
$$
                     p_{Di}p_i=p_{Zi}z_i.                        \tag{3}
$$
For $Q$, rows 6 and 7 give $p_4=p_3=1$, then row 3 gives $p_0=B$. Rows 4 and 0 give $p_5=p_2=p_1 B$. Row 1 becomes $p_2p_1=p_1 A$, whence $p_1=B^{-1}A$. Rows 5 and 2 give $p_6=p_5^{-1}$ and $p_7=Bp_2^{-1}$. For $K$, rows 6 and 7 give $p_0=p_5=1$, rows 0 and 1 give $p_1=p_2=A$, then rows 2, 4, 5 and 3 give the remaining entries of (1). The deductions reverse, proving existence and uniqueness. Since all the entries are words in $A,B$, the sheet orbits really are independent. For the stated relative returns, the step at $i$ uses $p_{\pi i}^{-1}$ from the $Q$ row after $p_i$ from the $K$ row. For example the product starting at role 2 is
$$
       (B^{-1}A^{-1}BA)\, A^{-1}\,(B^{-1}ABA)=A.
$$

For the full group consider
$$
                x_i(s)x_{Di}(p_i s)=x_{Zi}(z_i s)
$$
on each piece. For $Q$, rows $6,7,3$ kill $x_4,x_3,x_0$ on all sheets. Rows 4 and 0 give $x_2(s)=x_5(s)=x_1(Bs)$. Row 1 becomes $x_1(s)x_5(B^{-1}As)=x_1(As)$, killing these three families. Rows 2 and 5 kill the last two. For $K$, rows 6 and 7 kill $x_0,x_5$. Rows 0 and 1 give $x_1(s)=x_2(s)$ and $x_1(s)x_2(As)=x_1(As)$, killing both families. Rows 2, 4 and 5 then kill $x_4,x_3,x_6$. Now row 3 reads $x_7(As)=1$ for all $s$ and finishes the elimination. These are group eliminations on all sheets, valid for every orbit size.

[Permutation, projection and word checks](verify_mixing_two_cubic_extensions.py)
