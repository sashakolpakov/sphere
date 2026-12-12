# Almost every bit of an old-strand braid word survives in the bare genus-two knot

Use the [fixed degree-four sphere cover of the two-component unlink](one-spare-sheet-for-all-phases-in-a-fixed-unlink-cover.md). For each $L\ge 2$ there are at least

$$
 \exp\!\left(L\log 2-O\left(\frac{L}{\log(2+L)}\right)\right)
$$

distinct Alexander polynomials of genus-two fibre knots in this one cover. Each knot is the full lift of an unknot braid axis, and each ambient sphere and knot has a triangulation of $O(1+L)$ tetrahedra with the knot in its edges. The bound counts unoriented knot types after erasing the page, cover and all component labels. The earlier single integral winding on this cover gives only $O(L)$ values from winds of absolute value at most $L$.

## Two letters that leave the four-sheet tuple fixed

Take the three successive old winding parameters $0,5,1$ in the preceding construction and its right-to-left meridian convention. The six branch values in the final disk have ordered permutations $X,Y,Y,Y,Y_2,Y_1$, where $X$ cycles three sheets and $Y_a$ exchanges the spare with sheet $a$ on that cycle, with $Y=Y_0$. Name the adjacent positive generators $\sigma_1,\ldots,\sigma_5$. Use the two letters $A=\sigma_2$ and $D=\sigma_3^{-1}$. Both interchange equal meridians on old points, so both fix the entire tuple including its boundary sheet registration.

Given a binary word $H$, replace the last stabilizing half twist $W$ by $HWH^{-1}$, leaving the preceding return $B$ fixed. The product remains a Markov stabilization up to conjugation: $W$ already had the form $K\sigma_5K^{-1}$ with $K$ supported on old points, so the new last move just uses $HK$. The half twist at that step exchanges the new point with a point of the old transposition component (the only other old component carries $X$). Forgetting the axis again gives the ordered two-component unlink. Its monodromy is the fixed degree-four action, since the three-cycle and the only kind of transposition meeting its spare sheet determine that transitive action up to conjugacy. In particular the source is $S^3$ for every word. The page tuple is unchanged, so the cover of the page is again connected of genus two with one boundary circle. The complete inverse image of the axis is its one fibre knot.

The new downstairs braid uses six strands and only $2L+O(1)$ ordinary crossings. A constant chart for one crossing layer, the closure and its axis gives an ambient mesh of $O(1+L)$. Refine to place the branch link and the axis in the edges, then lift that mesh in fixed degree four. This prices the actual closed three-sphere, with its knot, without meshing paths that wind exponentially many times in a reference page.

## Computing the polynomial from the word

Read $H$ from right to left starting at $(p,q)=(1,1)$. For $A$ replace $(p,q)$ by $(p+q,q)$; for $D$ replace it by $(p,q+p)$. The homological trace of the return is

$$
 F(p,q)=4p^2-28pq-7q^2-4p-7q-29.
$$

Here are finite matrices and their derivation for checking conventions. Use rows for images of homology basis loops. Lift the meridian rose of the page to four sheets. In each cycle of one puncture permutation delete its last edge using the relation that the sum of the cycle edges is zero on that puncture disk. Scan the remaining edges first by puncture, then by sheet in the cycle starting at its least sheet. Retain a spanning tree greedily; the four other edges give a cycle basis after contraction. A positive braid crossing on consecutive based meridians sends $(a,b)$ to $(aba^{-1},a)$. Lift the two substituted paths from every sheet, adding signed chord coordinates. After the full braid close the image of each basis chord by its two image tree segments. This computes the return on the filled page. The elementary path substitutions, also used for the original [winding calculation](verify_one_spare_unlink_phase_pages.py), give the following matrices:

$$
 B=\begin{pmatrix}-6&5&-1&0\\36&-30&5&0\\43&-36&7&0\\50&-42&7&1\end{pmatrix},\quad
 A=\begin{pmatrix}1&0&0&0\\1&1&0&0\\1&0&1&0\\1&0&0&1\end{pmatrix},\quad
 D=\begin{pmatrix}0&1&0&0\\-1&2&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}.
$$

The last twist alone has matrix $I+ab$, for the column $a=(-1,0,0,1)^t$ and the row $b=(1,0,0,1)$. These convention choices give $M_{UV}=M_VM_U$ for successive written braid words. The full trace after inserting $H$ is consequently $\operatorname{tr}B+(bM_H)B(M_H^{-1}a)$. For the positive pair $(p,q)$ defined above the two transported vectors are

$$
 bM_H=(1+p-q,q-1,0,1),\qquad M_H^{-1}a=(-q,p-q,p-1,p)^t.
$$

The vectors give $b,a$ at $(1,1)$. Prepending a letter right-multiplies $M_H$ by its displayed matrix, which verifies both vector formulas by induction. Multiplication by $B$ gives the stated polynomial $F$. The first-homology return of a fibre knot gives its Alexander polynomial as the monic characteristic polynomial. Its cubic coefficient is $-F$. Inverting the return gives the same characteristic polynomial by symplectic reciprocity. Thus unequal traces distinguish even unoriented knot types and their mirrors.

## Counting integral values of the trace

The terminal pair determines the word uniquely: away from $(1,1)$ subtract the smaller coordinate from the larger one to invert the last arithmetic operation. All $2^L$ vectors have $p,q\le 2^L$. For every one of them the integer norm in $\mathbb Q(\sqrt{14})$ obeys the identity

$$
 \operatorname{Norm}\!\left(7(16q+3)+4(2p-7q-1)\sqrt{14}\right)=-224F(p,q)-6279.
$$

The algebraic integer on the left determines the pair injectively. Each of its two real embeddings is bounded in absolute value by $C2^L$. Its norm $n$ is nonzero, since its rational part $7(16q+3)$ is positive and $\sqrt{14}$ is irrational.

For fixed $F$ the principal ideal of this integer divides $(n)$ in the ring of integers of $\mathbb Q(\sqrt{14})$. If $p^e$ divides $|n|$ exactly, at most two prime ideals above $p$ occur, each with exponent at most $2e$ in $(n)$. Unique factorization of ideals bounds its possible ideal divisors by $\prod_{p^e\parallel n}(2e+1)^2\le \tau(|n|)^4$. The divisor bound makes this $\exp(O(L/\log(2+L)))$, since $|n|\le C^2 4^L$. [Ideal factorization and norms, MIT 18.785, lectures 3 and 6](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/pages/lecture-notes/) · [The divisor bound, Terence Tao](https://terrytao.wordpress.com/2008/09/23/the-divisor-bound/)

Two generators of the same ideal with this fixed norm differ by a norm-one unit. Any such unit whose absolute first embedding is $u>1$ has $u+1/u$ an integer at least three, so $u\ge(3+\sqrt5)/2$. Accordingly the distinct absolute first embeddings of generators in one ideal are multiplicatively spaced by at least this constant. Their range is from $1/(C2^L)$ to $C2^L$, since their other embeddings have the same upper bound and $|n|\ge1$. There are $O(1+L)$ possibilities per ideal, including signs. Each trace therefore has $\exp(O(L/\log(2+L)))$ preimages, proving the count.

The [verifier](verify_old_braid_word_knot_traces.py) obtains the matrices from the lifted meridian paths, compares the formula with direct returns on complete short words, and checks the norm identity on the continued-fraction pairs. The geometric price in this construction is linear in binary word length. The knot polynomial reads almost every bit at that price. An unbounded number of bits per tetrahedron would require a different size estimate or a larger family of inexpensive operations.

## Ambient size of the genus-two record

In fact the linear ambient size above has the right order for a typical word. For any genus-two fibre knot write its monic Alexander polynomial as $t^4-a t^3+b t^2-a t+1$. Since its value at one is $\pm1$, we have $b=2a-2\pm1$. Its value at minus one is consequently $4a\pm1$. The absolute value is the order of first integral homology of the double branched cover. [Knot determinant and double-cover homology](https://stanford.edu/~sfh/knot.pdf#page=57)

If the knot is an edge subcomplex of a sphere with $T$ tetrahedra, a fixed subdivision and degree-two lift give that cover $O(T)$ tetrahedra. Collapse a spanning tree in its one-skeleton for the cellular homology presentation. Every triangular face relation has column norm at most three, including repeated incidences. The presentation has $O(T)$ rows and full rank over the rationals; the torsion order divides any nonzero maximal minor. Hadamard's inequality yields $|4a\pm1|\le\exp(CT)$. There are therefore at most $\exp(O(T))$ polynomials of genus-two fibre knots of this ambient size. Combined with the construction, the total through $T$ has logarithm $\Theta(T)$ for all large $T$, already with the lower count in this one degree-four cover.

More specifically, for any $0<c<\log 2$ at most $\exp(cL+O(L/\log(2+L)))$ of our words have $|F|\le\exp(cL)$ by the norm fibre estimate. All others require $\Omega(L)$ ambient tetrahedra, in every triangulation carrying their knots. The linear diagram cost measured here is therefore achieved in optimal order for a fraction tending to one.
