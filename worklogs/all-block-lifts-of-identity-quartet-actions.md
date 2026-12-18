# All block lifts of identity quartet actions, by branch defect

Fix the passing action with moving row $q=1$ on $n$ quartets. Project the numerical quartet indices upstairs by reduction modulo $n$, keeping their four slot roles. At relative degree $d$ the fixed $R,T$ upstairs are the usual ones on $nd$ quartets, including their single numerical long cycle on the exterior slots. Every possible moving-row lift of this parent has four permutations $a,b,c,e$ on the $nd$ indices, one for each slot $l,m,p,r$; each preserves every residue modulo $n$. All these actions are transitive because the fixed anchor is transitive. The formulas below count all their passing rows with that projection and no restriction on their branching. The same total count holds over the parent $q=R$ by the fixed conjugation after rebasing at $R$, which respects reduction modulo $n$.

Within the fixed numerical quartet anchors this projection is forced up to the choice of base origin. For $n>1$ the only upstairs $T$ cycle that can surject onto the downstairs long $2n$-cycle is the one of length $2nd$. Equivariance determines the projection there by one cyclic shift. The images of the private sites are then fixed by $R$. Their $T$ transpositions force the shift to take each exterior pair $l_i,r_i$ to a whole exterior pair, making the shift even. For $n=1$ the four choices of initial image differ by the centralizer of the regular Klein four-group on the four base slots. This argument fixes the quotient map within the stated class of upstairs anchors.

Let $L$ rotate the $nd$ indices by one. Write $K=ea$ and take transposition order on permutations. The exact test is

    K ≤ L⁻¹,    a ≤ K,
    1 ≤ a⁻¹b⁻¹ ≤ a⁻¹c ≤ K⁻¹.

The named count of sphere lifts by relative degree is the series $A_n(x)=1+\sum_{d\ge1}a_{n,d}x^d$. Define

    wⱼ = Cat(j) binom(3j,j)/(2j+1),
    W(t) = 1 + Σⱼ≥₁ wⱼ tʲ,        φ(t) = (W(t)−1)/t.

Then $A_n(x)=W(t)$, where the zero-constant solution $t$ satisfies

    t = x W(t) φ(t)ⁿ⁻¹.

The logarithm of the limiting base per relative sheet is $\log(6en)+o(1)$ as $n\to\infty$. The size of each lifted table is $8nd$ tetrahedra. Its colours, shore choices, and moving-row names can be recovered from an unmarked sphere with at most $192nd$ choices.

## The positive-word calculation

Orient the four sets of letters alternately and set $\sigma=(a,b^{-1},c,e^{-1})$. Use $x_{j,i}$ for an arrow from $i$ to $\sigma_j i$. Substitute $x_{1,i}$ for the $l_i$ letter, $x_{2,bi}^{-1}$ for $m_i$, $x_{3,i}$ for $p_i$, and $x_{4,ei}^{-1}$ for $r_i$. This change just inverts and reindexes generators. The $q$-cycle words are the four sets of pure stage-cycle words, up to reversing or cyclically basing them. The $Rq$ cycles at $l,m$ compare the corresponding two arrow systems. Their two-step word from $l_i$ is $x_{1,i}x_{2,bai}^{-1}$, with the next index $bai$. The $Tq$ cycles at $p,m$ similarly compare stages 3 and 2, while the $Rq$ cycles at $p,r$ compare stages 3 and 4. Each comparison follows one stage arrow forward and the adjacent stage arrow in reverse. Reading a comparison polygon in the opposite direction gives the equivalent reversed convention. Finally the $Tq$ circuits from $l$ through $r$ read $x_{1,i}x_{4,eai}^{-1}$ with the next index $L e a i$. These are precisely the pure, adjacent and closing words of the [exact voltage-chain theorem](exact-voltage-chains-in-a-subdivided-bouquet-of-schreier-circuits.md#all-possible-voltages), at four stages and with closing difference $\sigma_4^{-1}\sigma_1=K$. That full-group theorem gives the displayed test.

At a fixed $K\le L^{-1}$ the remaining stages are recovered from one prefix $a$ below $K$ and the two successive prefixes between 1 and $K^{-1}$. All choices preserve each $K$-cycle. The old colour-residue restriction on the four stage permutations is therefore equivalent, in the passing sector, to requiring just that every $K$-cycle lie in one residue class. On a cycle of length $j$, the endpoint prefix has $\operatorname{Cat}(j)$ choices and the two comparable earlier refinements have $\binom{3j}{j}/(2j+1)$ choices. They multiply independently. Thus $a_{n,d}$ is the sum of $\prod_{D\in\pi}w_{|D|}$ over noncrossing partitions $\pi$ of $nd$ sites with each part monochromatic in the repeating residue pattern $1,\dots,n,1,\dots,n$. Reversing the clock merely reverses all residue names. This computation also explains why the full $4n$ independent fibre permutations in a raw lift need not be enumerated.

The same formula holds over any of $2^n$ passing parent rows, choosing independently $1$ or $R$ on each base quartet. More generally, at any size let $I$ be a union of components of the quartet graph of $q$. Set $H_I=\prod_{i\in I}(l_i\,m_i)$ and $S_I=\prod_{i\in I}(p_i\,r_i)$. The involution $q\mapsto H_I q S_I$ preserves the three-word group exactly. After relabelling all sites by $S_I$, the last word permutation remains $Tq$ because $TH_I=S_IT$. The first two word permutations become $R_Iq,RR_Iq$, where $R_I=H_IS_I$. These simply exchange the old $q$ and $Rq$ systems on $I$, with all their cycles on $I$ or its complement. Apply this switch simultaneously to the fibres of the chosen base quartets. It bijects all lifts of that binary parent with the identity-parent lifts and preserves the exterior-return defect. The named inventories for distinct parents are disjoint. For example, at relative degree two the exact count over each such parent is $1+6n$.

## Branch indices and the generating function

In the base $Tq$ word on the exterior slots, the return upstairs has cycle count $c(LK)$: one follows $l_i,r_{ai},l_{LK i}$ successively. Each $LK$ cycle meets all residue classes and gives one cycle of the return on the $d$-sheet fibre over a fixed base exterior site. Under the prefix condition, $c(LK)=1+|K|$. The ramification defect of this return is therefore

    d−c(LK) = d−1−|K|,       |K| = Σ over blocks D of (|D|−1).

In particular $\lvert K\rvert\le d-1$ independently of the base size. To count solutions of long-return defect $d-1-j$, replace $w_k$ by $w_k y^{k-1}$ in both series and take the coefficient of $x^d y^j$. The other base returns can be read directly from the same tuple. For each residue class they have cycle permutations $a,b,c,e,ba,bc,ec$ up to cyclic conjugacy. Their individual defects are additive over its $K$-cycles, so further commuting markers for these seven restricted lengths may be inserted in the local stage sum.

For the series proof, let $b_s$ count weighted monochromatic noncrossing partitions of a length-$s$ interval of the repeating colour word. The count is independent of its starting colour. In a root block of size $k$ the $k-1$ internal gaps have lengths congruent to $n-1$ modulo $n$, while the suffix is unrestricted. With $G(z)=\sum_{s\equiv n-1} b_s z^s$ and $B(z)=\sum_{s\ge0}b_s z^s$ this gives

    B(z) = 1 + B(z) z φ(zG(z)).

Since $zG(z)$ uses only multiples of $n$, selecting the residue $n-1$ in the geometric series for $B$ gives $G=(z\phi)^{n-1}/(1-(z\phi)^n)$, evaluated at $\phi=\phi(zG)$. The multiple-of-$n$ part is $1/(1-(z\phi)^n)$. Putting $t=zG$ and $x=z^n$ yields both displayed series. This includes $n=1$ and also works with the long-defect marker.

In particular there is a single finite coefficient for each branch count. For $0\le h\le d-1$, the number with long-return defect $d-1-h$ is

$$
 \frac{n}{nd-h}\binom{d}{h+1}[u^h]\,\phi(u)^{nd-h}.
$$

Indeed the marked weight series and its shifted version equal $1+t\phi(yt)$ and $\phi(yt)$ respectively. In the Lagrange coefficient for $x^dy^h$, expand $(1+t\phi(yt))^d$. Only its $t^{d-1-h}\phi(yt)^{d-1-h}$ choice contributes. The remaining coefficient is $d^{-1}\binom{d}{h+1}[u^h](\phi+u\phi')\phi^{nd-1-h}$. Differentiating $\phi^{nd-h}$ gives the formula. For instance $h=1$ contributes exactly $6n\binom d2$.

For fixed $n$, concatenation of two monochromatic noncrossing partitions gives $a_{n,d+d'}\ge a_{n,d}a_{n,d'}$, so the relative-sheet growth rate has a limit. To obtain its large-$n$ value write $F_n(t)=W(t)\phi(t)^{n-1}$. These functions have positive coefficients and are analytic for $|t|<1/27$. Since $\phi(0)=1$ and $\phi'(0)=6$, for sufficiently large $n$ the quantity $tF_n'(t)/F_n(t)$ crosses one in this interval, at $t_n\sim1/(6n)$. Indeed at $t=c/n$ it tends to $6c$, and the quantity is strictly increasing as the logarithmic derivative of a positive series (its derivative with respect to $\log t$ is the variance of the normalized coefficient indices). The inverse $x=t/F_n(t)$ reaches its first critical point there, with nonzero second derivative. The power series reaches it from below: for $x<t_n/F_n(t_n)$ repeated substitution from zero is bounded by the smaller positive root, and the resulting solution is the analytic branch at zero. At the critical point the square-root singularity also occurs in $W(t)$ since $W'(t_n)>0$. Hence the limiting base is $F_n(t_n)/t_n\sim 6en$. The [lift verifier](verify_identity_quartet_block_lifts.py) compares the chain criterion and the marked series with the native sphere predicate.
