# Three arbitrary positive cycle systems in four fixed quartet phases

Let $L=(0\,1\,\ldots\,m-1)$. Given any two prefixes $A,C\le L$ and any $B\in S_m$, the fixed quartet anchor on $4m$ sites realizes the entire positive presentation

    J(A,C,B) = ⟨xᵢ | W(B), W(AB), W(CB)⟩.

Here $W$ gives one positive word on the site letters per permutation cycle, with products acting rightmost first. All three inputs are recovered from the single fourth row. In fact both numerical first returns on the fixed quartet anchor depend only on the two prefixes. Each connects all the quartets when combined with the prescribed within-quartet pairs.

## The substitution

Write the quartet sites as $l_i,m_i,p_i,r_i$ in that order. As in the [fixed quartet model](two-fixed-prefixes-for-the-unrestricted-sphere-count.md), the first prefix $R$ interchanges $l_i,m_i$ and $p_i,r_i$. The second prefix $T$ cycles the long bank $H$ by

    P = (l₀ r₀ l₁ r₁ … lₘ₋₁ rₘ₋₁)

and matches $m_i,p_i$ on the private bank. Use the moving row

| Input site | Its $q$-image |
|---|---|
| $l_i$ | $r_{L^{-1}i}$ |
| $r_i$ | $l_{Ai}$ |
| $m_i$ | $p_{Bi}$ |
| $p_i$ | $m_{Ci}$ |

This gives a permutation for every input. On each of the three variable phases the named output site supplies the corresponding old permutation value.

Call the restriction of $q$ to $H$ the permutation $U$. It is a prefix of $P^{-1}$. Indeed $c(U)=c(AL^{-1})$ and $U^{-1}P^{-1}$ fixes the $l$ sites and acts as $A^{-1}$ on the $r$ sites. Thus $c(U)+c(U^{-1}P^{-1})=2m+1$. The cycle words $W(U)$ and $W(PU)$ kill all the long-bank letters. Their common-letter incidence graph is connected because $(PU)U^{-1}=P$, and it has $2m$ edges and $2m+1$ vertices. At a leaf the single remaining letter is killed by its word, allowing successive elimination.

Identify the $l,r$ site coordinates with $m,p$ respectively across $R$, and let $V$ denote the private restriction of $q$, $E$ the exchange $m_i\leftrightarrow p_i$. The private words from $q,Tq$ are $W(V),W(EV)$. The $Rq$-cycles alternate banks and after the long letters die they read $W(UV)$. The return $EV$ on the $m$ and $p$ slots is $B$ and $C$ respectively. The return $UV$ on these slots is $AB$ and $L^{-1}C$ respectively. The two $p$ systems $W(C),W(L^{-1}C)$ again have a tree as their common-letter graph: their quotient permutation is $L^{-1}$ and $c(C)+c(L^{-1}C)=m+1$ by the second prefix condition. They eliminate every $p$ letter. Finally $V$ alternates $m,p$ and its two-step return on $m$ is $CB$. This leaves exactly the claimed three word families on the $m$ letters, without any assumption on the resulting group.

## The two first returns

Let $T_0$ exchange $m_i,p_i$ and fix $H$. The first return of $T_0q$ to $H$ is just $U$. For the rebasing at $R$, set $D=\prod_i(p_i\,r_i)$ and $q^\dagger=DRqD$. The first return of $T_0q^\dagger$ to $H$ sends $l_i$ to $r_{L^{-1}i}$ and $r_i$ to $l_{Ci}$. This follows by writing $DR=\prod_i(l_i\,m_i)$. The same cycle-sum test with $C$ in place of $A$ makes this a prefix of $P^{-1}$. In either return, the $l_i$ to $r_{L^{-1}i}$ arrows join successive quartets. In particular both entire first-return permutations and their incidence graphs are independent of $B$.

## Count on one anchor

All prefix pairs and their successful $B$ occur on the *same* named fixed quartet anchor, with no collisions even between different prefix pairs. If $\mathcal C_m$ is the set of transitive pairs $A,C\le L$, this yields

    S₈ₘ ≥ (1/(192m)) Σ_{(A,C)∈𝒞ₘ} M(A,C).

Every term counts passing positive registrations on $m$ named old sites. The new table has four matchings on $4m$ sites per shore. Its old connected anchor has centralizer of size at most $4m$, and forgetting the colour and shore names costs at most 48. Choices with $B=1$ can be excluded by replacing each $M(A,C)$ by $M(A,C)-1$. Since the [unrestricted clock reduction](three-positive-cycle-systems-from-complementary-packet-transports.md#exact-factorization-over-the-common-orbits) retains the growth question already on transitive pairs, this single four-phase pattern suffices for both endpoints. On the common fixed anchor any unbounded normalized log count from its unrestricted inventory survives the unmarked inverse. The [regression](verify_four_phase_quartet_transfer.py) checks the two prescribed first returns and compares both stages against native four-matching tables.

## The exact count with all four phases free

Allow $q(l_i)=r_{Di}$ for an arbitrary fourth permutation $D$, retaining the three other rows of the substitution table. These are all permutations with those four prescribed source and destination classes. Such a registration passes exactly when

    A,C ≤ D⁻¹ ≤ L,     and     J(A,C,B)=1.

To see necessity, the native table has rows $1,R,T^{-1},q$. The three-row residue involving $1,T^{-1},q$ on its long bank must be planar for a sphere. Its rotation test is $U\le P^{-1}$ since $P$ is full. Left multiplication of every row by $R$, reordering rows, then conjugation by the exchange $S=\prod_i(p_i\,r_i)$ restores the first three rows and replaces the last by $SRqS$. Indeed $SRS=R$ and $SRT^{-1}S=T^{-1}$. This forces the same test on the rebased long-bank rotation. Their two long-bank permutations send $l_i$ to $r_{Di}$ and $r_i$ to $l_{Ai}$ or $l_{Ci}$, respectively. The cycles of the first permutation correspond to the cycles of $AD$, while its inverse times $P^{-1}$ restricts to $D^{-1}L^{-1}$ and $A^{-1}$ on the two slot classes. Its length equality becomes

    |A| + |AD| + |DL| = m−1,       |v| = m−c(v).

This is precisely the equality along $1,A,D^{-1},L$, since the right-transposition distance from $A$ to $D^{-1}$ is $|DA|=|AD|$. Using $C$ in place of $A$ gives the other chain. This proves the forced prefix conditions.

Conversely assume both chains. The long-bank tree elimination still applies. The surviving $p$ words from $EV,UV$ now have orders $C,DC$. The prefix $C\le D^{-1}$ restricts on every $D^{-1}$-cycle to a prefix of that full induced cycle. In each such block the two products $C,DC$ generate a transitive action and their cycle counts sum to one more than its size. Leaf elimination therefore kills every $p$ letter separately in those blocks. The $m$ words and the private alternating words give $W(B),W(AB),W(CB)$ exactly as before. The resulting test is sufficient by the positive-group criterion on the fixed connected quartet anchor.

Write $Z_j$ for the total number of successful triples $(A,C,B)$ on $j$ positions with $A,C$ prefixes of the one numerical circle, including disconnected old pairs. Then the exact number $F_m$ of spheres in this four-phase sector, before forgetting labels, is

    Fₘ = Σ over π∈NC(m) of ∏ over K∈π of Z_|K|.

Indeed $\pi$ specifies the cycles of the upper prefix $D^{-1}$. The lower prefixes $A,C$ vary independently inside those blocks. A passing $B$ preserves their common orbits by the positive-system free quotient, hence also each block $K$. Conversely successful triples on the blocks give a successful free product on their union. If the old pair is transitive, the only possible upper prefix in this exact formula is $D^{-1}=L$. More generally an individual successful old triple gets precisely as many named readings as there are common upper prefixes between $A,C$ and $L$. The sum over the fully variable fourth phase gives at most a Catalan multiplicity per old input. The count of successful nonidentity $B$ follows by subtracting the terms with $B=1$, which pass for every pair of lower prefixes.

The quartet graph of $q$ joins indices by $D,A,B,C$. For a passing action its components are exactly the cycles of $D$, because all three other permutations preserve them. Thus the phase contribution to the [connected quartet count](noncrossing-factorization-on-the-fixed-four-slot-anchor.md) is precisely $Z_m$. In that connected sector $D=L^{-1}$. Now $Tq$ fixes the $l$ slots and restricts to $A,B,C$ on the $r,m,p$ slots respectively. Its quartet-component partition is the old orbit partition of $\langle A,C\rangle$, since $B$ preserves these orbits. The phase contribution to the [further irreducible count](connecting-quartet-actions-at-the-same-degree.md) is exactly the sum over prefix pairs whose noncrossing join is the one-block partition of their successful $B$ counts. In particular all the original transitive pairs enter this irreducible count at $m$ quartets.

For a concrete nonidentity contribution at $D=L^{-1}$, take any $C\le L$ and $B^{-1}\le A\le L$. On each $A$-cycle, $W(B),W(AB)$ already eliminate every letter by the same tree calculation. This gives at least

    Cat(m) · [binom(3m,m)/(2m+1) − Cat(m)]

different passing registrations with $B\ne1$. Indeed the number of comparable pairs $B^{-1}\le A$ is the sum over noncrossing $A$ of the product of the Catalan numbers of its cycle sizes. For the counting series $Y(x)$ this says $Y(x)=\operatorname{Cat}(xY(x))$ by the gaps of the first block. The Catalan equation gives $Y=1+xY^3$, with coefficient $\binom{3m}{m}/(2m+1)$ by series inversion. Subtract $\operatorname{Cat}(m)$ for $B=1$ and multiply by the independent $C$ count. The logarithm of this particular contribution is $m\log 27-O(\log m)$.

The irreducible part of the same nonidentity stock has explicit limsup growth per quartet. Set $W(x)=\sum_{m\ge0}\operatorname{Cat}(m)\binom{3m}{m}x^m/(2m+1)$. Let $I(x)$ count the triples of this stock with $A\vee_{\rm NC}C=L$, temporarily including $B=1$, and give $I$ zero constant term. Decomposing a triple by its noncrossing join gives $W(x)=1+I(xW(x))$: on each part the induced pair has full noncrossing join, and $B^{-1}\le A$ splits over those same parts. The coefficients of $W$ are $\Theta(27^m/m^3)$ by Stirling's formula, so $W$ and $W'$ are finite at their positive convergence boundary $\rho=1/27$.

The radius of $I$ equals $\rho W(\rho)$. Positivity and the identity give convergence below that point. If $I$ were analytic there, the derivative identity would give $\rho I'(\rho W(\rho))=\rho W'(\rho)/(W(\rho)+\rho W'(\rho))<1$. The implicit function theorem would make $W$ analytic at $\rho$, contradicting its positive-axis singularity (its second derivative diverges). Furthermore

    W(1/27) ≤ Σₘ≥₀ 1/((m+1)(2m+1)) = 2 log 2.

Here $\binom{2m}{m}\le4^m$ and $\binom{3m}{m}\le(27/4)^m$ by the binomial theorem. The irreducible triples with $B=1$ number at most $\operatorname{Cat}(m)^2$. Since $27/(2\log 2)>16$, deleting these terms leaves the same limsup $m$th-root rate, exactly $27/W(1/27)$ (approximately $25.6551$). This counts named registrations on the fixed quartet anchor; there are eight tetrahedra per quartet.
