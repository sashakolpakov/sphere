# A positive sum over return cycles for sphere-hosted permutations

Let $L$ be odd and fix the numerical full cycle $\gamma$ on $L$ sites. Give each permutation $\beta$ the cost $H(\beta)$ of the smallest triangulated sphere hosting the cubic graph with matchings $\mathrm{id},\gamma,\beta$ as a subdivision. Put
\[
 \mathcal B_{L,f}=\{\beta:\beta\text{ full},\ c(\gamma^{-1}\beta)=f\},
 \qquad \mathcal U_L=\mathcal B_{L,1}.
\]
Here $c(\cdot)$ counts cycles, including fixed points. Write $u_L(t)$ for the fraction of $\mathcal U_L$ having cost at most $t$ and put it equal to zero at negative arguments. The definition also works at $L=1$, using three distinct parallel edges. For a fixed odd $f\le L$,
\[
 u_L(C(L+T+s))\ \ge\
 \frac{|\mathcal B_{L,f}|\,|\mathcal U_f|}
      {|\mathcal U_L|\binom{L-1}{f-1}}\,
 \Pr_{\beta\in\mathcal B_{L,f}}[H(\beta)\le T]\ u_f(s).               \tag{1}
\]
This multiplies two independently supplied geometric fractions. There is also an additive version using the available budget left by each individual $\beta$. For $L\ge3$,
\[
 u_L(C(L+t))\ \ge\
 \frac{1}{2^{L-2}}\sum_{f\ {\rm odd}}
 \frac{|\mathcal B_{L,f}|\,|\mathcal U_f|}{|\mathcal U_L|}
 \mathbb E_{\beta\in\mathcal B_{L,f}}[u_f(t-H(\beta))].              \tag{2}
\]
All probabilities in these formulas are uniform within the indicated finite populations. Every term counts actual inputs. The denominator bounds the number of distinct inputs reconstructed from one output.

## Selecting the order in which the cycles are joined

Given $\beta$, choose the minimum of each cycle of $\delta=\gamma^{-1}\beta$ in the rooted numerical order. Call these $f$ sites $X$. Put $Y=\gamma X$ and let $t_Y$ be the first return of $\beta$ on $Y$. It is a full cycle. Independently choose any full cycle $c$ on $Y$ such that $ct_Y$ is full and extend $c$ by the identity elsewhere. Set $b=c\beta$. The first return of $b$ on $Y$ is $ct_Y$ and every orbit meets $Y$, so $b$ is full. Also $\gamma^{-1}b=(\gamma^{-1}c\gamma)\delta$ joins the $f$ cycles into one. Thus $b\in\mathcal U_L$ for every permitted choice. The earlier construction used the single choice $c=t_Y$. [Full-cycle reconnection on the existing rim](three-full-returns-at-nearly-the-original-schreier-degree.md)

The independent library of choices really is $\mathcal U_f$ with its usual host costs. Use the numerical successor $t_Y^{-1}$ on $Y$, starting at its least element in the original numerical order. This choice works for arbitrary representatives as well. The third-return condition is $t_Yc$ full, equivalent to $ct_Y$ full by conjugacy. The supplied cubic graph therefore has matchings $\mathrm{id},t_Y^{-1},c$.

For a material implementation, the $\beta$-and-identity circle visits the targets in $\beta$ order. Run an open path beside this circle with one short branch to the interior of each incoming $\beta$-edge at a target in $Y$. Choose disjoint vertex and edge charts, opening the path in an empty gap. Its regular neighbourhood is a ball. It meets the old graph in exactly $f$ short transverse edge segments, one in a small tip ball per branch. Along its boundary a visiting circle reads the two ends of each segment consecutively, with the successive pairs in $t_Y$ order. To realize that circle use two longitudinal tracks on the path tubes; at a branch the forward track visits its tip sphere and returns on the other side of that branch. Inside the tip chart it visits the source and target germs in the designated order. The other path track closes the circle at both ends. Each path or branch carries two boundary tracks. The original graph subdivisions and the charts on the frontier cost $O(H(\beta)+L)$.

Replace this ball by the registered tangle from the supplied library graph. In that graph open its identity-and-$t_Y^{-1}$ rim in a gap and remove a path neighbourhood. This gives a ball whose remaining proper arcs pair each source with its $c$-target. Reverse the reading of its boundary rim to put the pairs in $t_Y$ order, and swap the two sites in each adjacent pair if needed. These are fixed two-strand collars, disjoint across the pairs. Interpolate the matched hemisphere disk charts by coned disk products at cost linear in their two boundary sizes. The new segments join the old source at $y$ to the old target at $c(y)$, so the entire graph represents $c\beta$. This is a ball replacement in $S^3$ of total size $O(L+H(\beta)+H_f(c))$, where the last term is the supplied library host size. No isotopy class of the auxiliary arcs is prescribed. At $f=1$ the surgery can be omitted.

Given $b$ and $Y$, compute $X=\gamma^{-1}Y$. The first return of $\gamma^{-1}b$ on $X$ is exactly $\gamma^{-1}c\gamma$ there. Therefore $c$ and then $\beta=c^{-1}b$ are uniquely determined. The minimum of the full numerical order must lie in $X$, so $Y$ contains its known image under $\gamma$. At prescribed $f$ this leaves at most $\binom{L-1}{f-1}$ inverse descriptions. Across all odd $f$ there are $2^{L-2}$ such subsets for $L\ge3$. Counting one output per ordered pair of data records and using these fibre bounds proves (1) and (2).

## Size of the weights

Let $\left[{n\atop j}\right]$ denote an unsigned Stirling number of the first kind. The long-cycle product formula gives
\[
 |\mathcal B_{L,f}|=\frac{2}{L(L+1)}\left[{L+1\atop f}\right]
 \quad(f\equiv L\bmod 2),\qquad |\mathcal U_L|=\frac{2(L-1)!}{L+1}.
\]
For example, the coefficient follows by taking the difference between the rising and falling factorials of length $L+1$ and dividing by $L(L+1)$. [Stanley, long-cycle specialization on p. 9](https://math.mit.edu/~rstan/papers/cycles.pdf#page=9)

Consequently the weight before the inverse divisor in (1) and (2) is
\[
 w_{L,f}=\frac{2(f-1)!}{(f+1)L!}\left[{L+1\atop f}\right]
       \ \ge\ \frac{2}{f+1}.
\]
For the inequality, take permutations of $L+1$ letters with $f-1$ singletons away from one distinguished letter and put the remainder in a single cycle. Their number is $L!/(f-1)!$. Thus even when the prescribed number of return cycles has very small probability in the original sample, the factorial number of allowed joining orders compensates for it at the level of the raw weights. The remaining factors in (1) are explicit unmarking and the two actual host probabilities.

## Marking one site per return cycle brings the loss down to a polynomial

There is a stronger choice of sampling measure for every individual $f$. Weight each $\beta\in\mathcal B_{L,f}$ by
\[
       d(\beta)=\prod_{D\in{\rm cycles}(\gamma^{-1}\beta)} |D|.
\]
Let $\widehat a_{L,f}(T)$ be the cheap fraction for this measure. Then
\[
 \boxed{\quad
 u_L(C(L+T+s))\ \ge\
 \frac{2(L+1)}{(f+1)(L+2)}\,
       \widehat a_{L,f}(T)\,u_f(s) .\quad}                              \tag{3}
\]
Thus the two supplied fractions multiply with at most a polynomial loss, uniformly even when $f$ grows linearly with $L$. The measure is explicit: sample a full second cycle together with one marked representative on each of its $f$ return cycles, uniformly among such pairs. Cheapness is tested on its undecorated cubic graph. Equation (3) makes no claim that this weighted fraction is comparable to the unweighted conditional fraction.

To prove it, use **every** possible choice of $X$ for each $\beta$ in the construction. The count of these choices is exactly $d(\beta)$. The output and $Y$ still recover $\beta,X,c$ uniquely. The divisor is now at most $\binom Lf$. Write $W=\sum_{\beta\in\mathcal B_{L,f}}d(\beta)$. For every fixed conjugacy class of even permutations $\delta$, at least the fraction $2/(L+2)$ of its members have $\gamma\delta$ full. Indeed by simultaneous conjugation the fraction is also the fraction of uniform full cycles $g$ for which $g\delta$ is full at fixed $\delta$. The numerator counts factorizations of $\delta$ into two full cycles, via $\delta=g^{-1}(g\delta)$. Zagier's lower bound is $2(L-1)!/(L-r+2)$ when $\delta$ has $r$ fixed points. Every permutation with $f$ cycles here is even. [Zagier, Application 5 and Theorem 2](https://people.mpim-bonn.mpg.de/zagier/files/tex/CyclesOfElemsSymmGroups/fulltext.pdf)

On all permutations $\delta$ with $f$ cycles, count possible marked representatives first. For a fixed $f$-set, start with the $f$ marked singletons and insert each other letter in increasing order after an already present letter. Deletion in reverse order is unique. This builds precisely the permutations in which every cycle contains one mark, numbering $(L-1)!/(f-1)!$ per fixed set. Since $d$ is constant on each conjugacy class, it follows that
\[
 W\ \ge\ \frac{2}{L+2}\binom Lf\frac{(L-1)!}{(f-1)!}.
\]
When $k=L-f$, every $\delta$ moves at most $\min(2k,L)$ sites, so the denominator $L+2$ in the Zagier estimate can also be replaced by $\min(2k,L)+2$. Multiply $W\,\widehat a_{L,f}(T)$ by $|\mathcal U_f|u_f(s)$ and divide by $\binom Lf|\mathcal U_L|$. The exact long-cycle counts cancel the factorials and give (3). The subset inverse accounts for every multiplicity even when the supplied geometry is strongly correlated with cycle type.

For an unconditional application set $k=L-f$. Every $\delta$ with $f$ cycles moves at most $2k$ letters: a nontrivial cycle of length $a$ moves $a\le2(a-1)$ sites. The corresponding $\beta=\gamma\delta$ admits a host of size $O(L+k\log(2+k))$. First realize only the permutation on the moved letters by a generic two-bank port. Restore the idle positions by a stable binary partition and its inverse at linear cost. This hosts the identity, numerical rim and $\delta$-matching. To obtain $\beta$, shift the targets of that matching by one position along the numerical rim; each rim segment carries one added track. Consequently
\[
 u_L\bigl(C'(s+L+k\log(2+k))\bigr)
       \ \ge\ \frac{2(L+1)}{(f+1)(L+2)}\,u_f(s).                      \tag{4}
\]
In particular one may increase the degree by an even $k=O(L/\log L)$ while paying linear additional stock inside the constant rescaling and losing at most a factor $L+1$ in density. Larger degree jumps are governed by the actual weighted cost in (3).

## What a two-site geometric improvement would buy

At $f=L-2$ the exact coefficient from all choices of representatives tends to **one third**. The only nontrivial parts of $\delta$ are a single 3-cycle or two transpositions. For a chosen triple, precisely one of the two orientations makes $\gamma\delta$ full: the induced successor on the triple is either squared or cancelled. For a chosen quadruple, precisely the crossing of the three pairings keeps it full: the first transposition splits the circle, and the second must join its two pieces. Their respective representative counts are three and four. Thus
\[
 W=3\binom L3+4\binom L4=\frac{L^2(L-1)(L-2)}6,\qquad
 \frac{W|\mathcal U_{L-2}|}{\binom L2|\mathcal U_L|}
    =\frac{L(L+1)}{3(L-1)^2}.
\]
The weighted base fraction equals one at $O(L)$ tetrahedra by the sparse construction in (4). This gives $u_L(C(s+L))\ge [L(L+1)/(3(L-1)^2)]u_{L-2}(s)$ for all odd $L\ge3$.

There is an explicit description of the edits to the auxiliary graph at this step. Write $b=c\beta$ as before. In its cubic graph rename the source $B_{\beta^{-1}y}$ as $B'_y$. The three targets of this source are then
\[
 A_{p(y)},\quad A_{j(y)},\quad A_{c(y)},\qquad
 p=\beta^{-1},\quad j=\gamma\beta^{-1}=\gamma\delta^{-1}\gamma^{-1}.
\]
The first return of $p$ on the old auxiliary sites $Y$ is $t_Y^{-1}$. Thus the first matching extends the old full successor by inserting the two new sites in its specified gaps. The third matching is exactly the old auxiliary $c$ extended by fixed points. The middle matching changes the old identity on just three or four targets. In the crossing case it swaps each of two selected old targets with its new partner, because $Y$ contains precisely one member of each nontrivial $j$-cycle. In the triple case it cycles one old target and two new ones. This description identifies the incidences to be routed even when both insertions occupy the same old gap. Arbitrarily distant chosen targets can still require a large spatial chart.

If the constant-fraction inequality could be retained at consecutive odd degrees with budgets $s_n=o(n\log n)$, iteration would give $\log u_n(s_n)\ge-O(n)$ and preserve the full $n\log n$ leading term. Even a weaker one-step bound $u_{n+2}(s_{n+2})\ge(c/n)u_n(s_n)$ with a positive starting fraction would give
\[
 \log\bigl(|\mathcal U_n|u_n(s_n)\bigr)\ \ge\ \tfrac12 n\log n-O(n).
\]
Either estimate would prove superexponential sphere growth via the [unmarked sphere construction](three-full-returns-at-nearly-the-original-schreier-degree.md#the-fraction-needed-for-a-sphere-lower-bound), using the odd degrees coprime to three. An amortized $o(\log n)$ extra tetrahedra per two-site step would give such budgets. The priced substitution in (3) and (4) builds a fresh ball and includes the old host inside a constant rescaling; the proved $C(s+L)$ bound cannot be iterated as an additive $o(\log n)$ estimate. The sparse edit description alone gives no such cost for the two target swaps.

Exhausting every auxiliary order and every choice of representatives at $L=3,5,7$ gave respectively 4, 98 and 6,928 pairs of outputs and selected subsets. All first-return inverses recovered the inputs. The computed two-site coefficients were $1$, $5/8$ and $14/27$.

## Injection when the return sets are fixed in advance

Partition the numerical circle into $f$ known consecutive nonempty blocks of odd lengths $\ell_i$, with $f$ odd and $L=\sum_i\ell_i$. Independently take $b_i\in\mathcal U_{\ell_i}$ and an auxiliary record in $\mathcal U_f$. There is an injection
\[
                    \mathcal U_f\times\prod_i\mathcal U_{\ell_i}
                    \lhook\joinrel\longrightarrow \mathcal U_L
\]
whose host size is $O(L+T_f+\sum_i T_i)$ for supplied costs $T_f,T_i$.

Indeed let $S$ cycle the block starts in order. Multiply both disjoint unions $\oplus_i\gamma_i$ and $\oplus_i b_i$ on the left by $S$. This gives the full numerical successor $\gamma$ and a full $\beta$ whose relative cycles are exactly the individual block cycles. The fixed starts form $X$. For the geometry, turn each $G(\gamma_i,b_i)$ into a ball tangle with its identity-and-$\gamma_i$ rim and ordered $b_i$ chords. Concatenate the balls in the given block order at empty rim gaps, installing the full numerical rim and leaving all $b_i$ chords in their respective blocks. Then left-multiply the data edges by $S$ along the completed rim; the start-to-start intervals have unit load. These steps implement the two common splices at linear aggregate cost. Apply the variable-order surgery just proved at the fixed set $Y=\gamma X$, using the prescribed auxiliary record in $t_Y^{-1}$ coordinates. Its coordinate order is determined by $\beta$ and can also be recomputed after decoding. From the output, $Y$ recovers $\beta,c$ uniquely, and undoing the known $S$ splits $\beta$ into the original block permutations. The marks specifying block sizes are fixed for this family. This yields multiplicative counts with no collision between different input tuples.

At admissible $L$ the [three-site marker and unmarked sphere estimate](three-full-returns-at-nearly-the-original-schreier-degree.md#the-fraction-needed-for-a-sphere-lower-bound) transfer these counts to full-symmetric actions and then to ordinary sphere triangulations. Equations (1) and (2) still require geometric input: neither the explicit weights nor the fixed-block injection alone makes the supply cost smaller than the logarithmic count.

Fixing an edge in the output gives an exact one-step bijection with one free choice of an old site. Iterating from one letter identifies a family with all rooted matchings at the same counting weight. [Pinned insertion](pinned-edge-two-site-extensions-of-three-full-returns.md) · [Matching correspondence](rooted-matchings-as-pinned-three-return-actions.md)
