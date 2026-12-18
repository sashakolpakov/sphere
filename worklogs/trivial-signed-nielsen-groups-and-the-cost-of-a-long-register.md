# Trivial signed groups with factorially many registrations

Use the five-site path $0,1,2,3,4$ with $B=(0\,1)(2\,3)$ and $Y=(1\,2)(3\,4)$ on each path index. Write $u_i,v_i$ at the ends of the two $B$ pairs in roles 0 and 2. For any signed permutation $\rho$ of the $2m$ letters the matching equations can be realized by assigning a source $B$ pair to each oriented $BYB$ pair. The $BYB$ targets $(0_i,3_i)$ and $(2_i,4_i)$ read $u_iv_i$ and $v_i$. Send the source pair for $|\rho(u_i)|$ or $|\rho(v_i)|$ to the appropriate target in forward or reverse order according to its sign. Complete $Z$ by sending $4_i$ to $1_{\theta i}$. Then the full material group has the presentation
$$
           \rho(u_i)=u_i v_i,\qquad \rho(v_i)=v_i.
$$
The remaining condition for a sphere is the common-prefix test for $Y,Z$. The following stocks really give the trivial **nonabelian** group throughout.

## A family with two registrations

Give the $m=3r$ path indices names $L_i,M_i,R_i$. For any $\alpha,\beta\in S_r$ let $\rho$ have just these positive cycles:
$$
 (u_{L_i},v_{L_{\alpha i}},v_{M_{\alpha i}}),\qquad
 (v_{R_i},u_{M_{\beta i}},u_{R_{\beta i}}).
$$
The first set gives $v_{L_i}=1$ and $v_{L_{\alpha i}}=v_{M_{\alpha i}}=u_{L_i}$, so all the $v_L,v_M,u_L$ vanish. The second set gives $u_{M_{\beta i}}=v_{R_i}$, $u_{R_{\beta i}}=u_{M_{\beta i}}v_{M_{\beta i}}$ and $v_{R_i}=u_{R_{\beta i}}v_{R_{\beta i}}$. Substitution kills $v_{R_{\beta i}}$ for every $i$ and then all the other letters.

Both registrations survive relabelling of the path indices. The single-$u$ triples identify the $L$ indices and the single-$v$ triples identify the $R$ indices; the remaining indices are $M$. Their pairs of $v$ letters match $L_i$ to $M_i$, and the paired $u$ letters match $M_i$ to $R_i$. One can now read $\alpha,\beta$ up to a single simultaneous conjugacy. With $\alpha$ fixed full, the $r!$ choices of $\beta$ therefore give at least $(r-1)!$ inequivalent signed arrays.

The best possible cycle surplus over all $\theta$ is exactly
$$
       \max_\theta\bigl(c(Z)+c(YZ)-2m\bigr)
                   =c(\alpha)+c(\beta)+c(\beta\alpha^{-1})-r .
$$
In particular, when $\alpha$ is full, exactly the $\mathrm{Cat}_r$ noncrossing choices of $\beta$ pass after a suitable completion. One can take $\theta=F^{-1}$ for the return below.

For the calculation, take $\theta=1$ and cut the outgoing edges at role 4. Write $F,G$ for the first returns there under $Z,YZ$, and $a,b$ for their respective counts of cycles avoiding that role. At general $\theta$ the two counts are $a+c(F\theta),b+c(G\theta)$. Their maximum sum is $a+b+m+c(GF^{-1})$ by transposition distance. In this construction the returns and pure counts are
$$
\begin{array}{c|ccc|c}
 &L_i&M_i&R_i&\text{cycles avoiding role 4}\\ \hline
 Z & M_{\alpha i}&R_{\beta^{-1}i}&L_i &2r+c(\alpha)+c(\beta)\\
 YZ&R_i&L_i&M_i&0 .
\end{array}
$$
For the first row, the lower source ends in roles 0 and 2 follow $\rho^{-1}$ and contribute its $2r$ cycles. The other pure circuits visit only $3_{L_i}$ or only $3_{R_i}$ and follow $\alpha^{-1}$ or $\beta$.

With $j$ denoting the index on the indicated bank, the six lower sources $(0_L,0_M,0_R,2_L,2_M,2_R)$ under $Z$ land respectively at
$$
 (2_{M_{\alpha j}},2_{R_{\beta^{-1}j}},0_{M_j},
   0_{L_{\alpha^{-1}j}},2_{L_j},0_{R_{\beta j}}).
$$
Their upper mates under $Z$ land at the corresponding roles 4 or 3 on exactly the same target indices. Applying $Y$ after each arrow verifies the second row and covers every site. Thus $GF^{-1}$ on its three banks runs $L\to M\to R\to L$, with first return conjugate to $\beta\alpha^{-1}$. This proves the maximum formula. If $\alpha$ is full, the $3_L$ circuit already connects all $L$ indices. Every site connects to one of them by the displayed arrows and $Y$. The surplus two is therefore the required connected planar condition.

## A signed family and a bound for sparse switches

Take $m$ odd. Use one signed cycle, first visiting all $u$'s in numerical order, then all $v$'s in any prescribed order. Keep the internal $u$ arrows positive. Choose signs on the $v$ arrows so that after substitution $v_i=u_0^{\delta_i}$ for prescribed $\delta_i\in\{1,-1\}$ summing to 1. This is done backwards along the $v$ run, starting at its arrow to $u_0$. Choose the sign at the $u$-to-$v$ switch so the last $u$ equation ends positively at $u_0$. The $u$ equations now give a cyclic group with $u_0^{\sum_i\delta_i}=1$; hence every letter dies for every order. The unique switch marks the numerical $u$ origin, so the orders retain their $m!$ choices.

More generally let $k$ be the number of arrows of the underlying permutation $\rho$ from $u$ to $v$. If the group has zero binary abelianization and a planar completion exists, the number of such arrays and completions up to path relabelling is at most
$$
                           C^m(m+1)^{O(k)}.
$$
In particular a superexponential count in this model must have $k$ exceeding order $m/\log m$ along its witnessing sequence. Here signs and arbitrary nonconstant runs are allowed.

A pure $v$ cycle gives a dependent sum of binary rows. A pure $u$ cycle gives a binary quotient by setting its $u$ letters to one in $\mathbb F_2$ and all other letters to zero. Thus every cycle is mixed. With at most $k$ transpositions of images, uncross the two types to obtain separate unsigned permutations $\alpha,\pi$ of their numerical indices, retaining signs on the arrows. They have at most $2k$ cycles in total because the starting permutation had at most $k$.

For one signed permutation $s$ let $N$ be its negative arrow sources (the targets of the corresponding $Z$ step), let $s^{-1}|_N$ denote first return fixing the complement, and set
$$
                        P_s=(s^{-1}|_N)s^{-1}.
$$
In the uncrossed array the two first returns are $P_\pi P_\alpha$ and $P_\alpha P_\pi$. To see the first, follow the walk from role 1 to its first exit from the $u$ sites in role 3. If the previous $u$ arrow of $\rho$ is positive, the walk exits at its source. If negative, it follows role 0 backwards to the next negative source and then exits. This is exactly $P_\alpha$. From 3 to 4 the same calculation gives $P_\pi$. For $YZ$ the walk starts in role 2, follows the $v$ calculation to role 1, then the $u$ calculation to 4. The pure circuits of either chart number at most $c(\alpha)+c(\pi)$: each runs around one all-positive cycle, in roles 0 or 2 for $Z$, in roles 0 or 3 for $YZ$.

Each switch back to the true array uses at most two transpositions of dart images in each chart. A transposition changes its first return by at most one transposition and its pure count by at most one, by cutting the two affected walks. Thus the true $a+b$ is at most $8k$. Since planarity implies $|F\theta|+|G\theta|\le a+b$, both $|GF^{-1}|$ and $|F\theta|$ are at most $8k$. The uncrossed $[P_\alpha,P_\pi]$ has length at most $12k$.

Finally normalize $\alpha$ by simultaneous relabelling; its cycle inventory and all arrow signs cost $C^m$. The permutation $P_s$ has at most $2c(s)$ cycles: its return on $N$ is the square of $s^{-1}|_N$, and old circuits avoiding $N$ are unchanged. Once the commutator is given by $O(k)$ transpositions, $P_\pi$ lies in a coset of the centralizer of $P_\alpha$ with at most $m^{2c(\alpha)}$ elements, by choosing one site image per cycle. To recover $\pi$ from $P_\pi$ and the signs, its missing return $\pi^{-1}|_N$ is a square root of $P_\pi|_N$. On $N$ this last permutation has at most $2c(\pi)$ cycles, so again at most $m^{2c(\pi)}$ choices suffice. Restore the $k$ switches and record $F\theta$ by at most $8k$ transpositions. All these choices give the asserted bound.
