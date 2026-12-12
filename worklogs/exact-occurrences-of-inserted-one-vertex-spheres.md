# Exact occurrence counts for the four-tetrahedron one-vertex join

Let $a_n$ count fully flagged one-vertex spheres with $n$ tetrahedra and let $A(z)=\sum_{n\ge1}a_nz^n$. The four-tetrahedron preparation turns a flagged sphere $X$ of size $m$ into a two-bank ball $B_X$ of size $m+4$. An occurrence in a flagged output is a genuine prepared ball disjoint from its flagged tetrahedron, separated by two face pairings, with connected exterior. The six incoming corner alignments are counted by the join. We use libraries invariant under exchanging the banks, including any prescribed set of guest sizes. The preparation, laminarity of all occurrences, four private collar tetrahedra, and a fifth private old tetrahedron are proved in the [four-tetrahedron join note](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md).

If $R=\operatorname{rad} A>0$, then the limiting frequency per tetrahedron of guests of size $m$ is $12a_m R^{m+4}$. This holds simultaneously in the sum norm over all $m$, with exponentially small exceptional counts at every fixed positive tolerance on a subsequence attaining the full growth rate.

## Marking and removing occurrences

For a library $L$, let $C_L(T)$ count its occurrences in $T$ and write $A_L(z,y)=\sum_T z^{|T|}y^{C_L(T)}$. In an isolated prepared ball $B$, let $c_L^\circ(B)$ count its proper occurrences. For their connected-exterior test, regard the two exterior banks as connected via an external vertex in the dual. This gives the same answer in every ambient placement since the exterior of the whole ball is connected and has exactly those two incidences. Every proper occurrence is contained in the old child tetrahedra.

Every disjoint set of occurrences can be removed. For a single one, match the two boundary triangles using their three distinct rim vertices and pair the two outside face germs by this map. To check this at folded faces, regard one exterior incident tetrahedron as a parameter tetrahedron, temporarily forgetting its other exterior pairings. Gluing the prepared ball to one of its faces along a single triangular disk makes a ball with the same four parametrized boundary faces. A PL homeomorphism extends their identification. Reinstating all other pairings preserves the quotient topology, even when the other bank belongs to that same tetrahedron. The three rim vertices are also the complete list of vertices of the isolated ball. Matching them preserves the identifications of the remaining vertex occurrences. The old root tetrahedron always survives. Removing a different disjoint ball replaces a connected two-terminal region in the exterior by the edge between its terminals. This preserves the connected-exterior test and the intrinsic contents of each remaining ball.

Mark an arbitrary subset of the $L$-occurrences with activity $u$ per mark. Remove its maximal marked balls. They are disjoint by laminarity. Traversing their banks reconstructs an ordered list on each restored parent face, with its frame and its flagged child. In each removed ball, the other marks form an arbitrary subset of its proper occurrences. Conversely these lists and inner marks reconstruct the marked output. Any additional occurrences are unmarked and do not affect the inverse. Define

$$
 P_L^\circ(z,y)=6\sum_{X:B_X\in L} z^{|X|+4}y^{c_L^\circ(B_X)}.
$$

There are $2n$ face lists on a parent of size $n$. The bijection gives the formal identity

$$
 A_L(z,1+u)=
 A\!\left(\frac{z}{(1-uP_L^\circ(z,1+u))^2}\right).                 \tag{1}
$$

Every fixed $z$-coefficient is polynomial in $u$. At $u=-1$ only inserted balls with no proper $L$-occurrence survive in $P_L^\circ(z,0)$.

For example, if $L$ consists of all guests in a five-consecutive-size window $J$, its occurrences are pairwise disjoint. Then $P_L^\circ(z,y)=P_L(z)=6\sum_{m\in J}a_m z^{m+4}$. For a single size $m$, with $d=m+4$, the exact binomial moment is

$$
 \sum_{|T|=N}\binom{C_m(T)}k
 =a_{N-kd}\binom{2(N-kd)+k-1}k(6a_m)^k,                             \tag{2}
$$

where the right side is zero if $N-kd<1$.

## Critical consequences for a finite library

Assume $R>0$. For a finite library, $P_L^\circ$ is a polynomial. With $t=\log y$ sufficiently close to zero, its weighted radius $r(t)=\operatorname{rad}_z A_L(z,e^t)$ is determined by

$$
 r(t)=R\{1-(e^t-1)P_L^\circ(r(t),e^t)\}^2.                           \tag{3}
$$

At $t=0$ the argument of $A$ in (1) is the identity. For small real $t$ it has positive derivative on a fixed neighborhood of $[0,R]$, is analytic there, and has no pole there. It first reaches $R$ at the simple solution of (3). Pringsheim's theorem and (1) rule out an earlier radius. A continuation at the solution would continue $A$ through $R$ by the analytic local inverse. Hence $\gamma_L(t)=\log(R/r(t))$ is analytic at zero and $\gamma_L'(0)=2P_L^\circ(R,1)$.

For any subsequence with $a_n^{1/n}\to1/R$, exponential Markov bounds at small tilts of both signs give exponential concentration of $C_L(T)/n$ about this derivative under uniform sampling of the flagged objects. Equivalently, the exceptional absolute counts have exponential rate strictly smaller than $1/R$. In particular four-edge-connected one-vertex spheres miss every fixed prepared pattern and, under finite growth, have a strictly smaller rate than the whole one-vertex class.

Avoidance also gives a lower-growth test without taking moments. For a nonempty finite nonnesting library, (1) at $u=-1$ implies

$$
             R\le\max_{x>0}\frac{x}{(1+P_L(x))^2}.                    \tag{4}
$$

Otherwise the composition in (1) is analytic on the entire positive real axis. Pringsheim's theorem then gives infinite radius for the nonnegative avoidance series. On that axis the composition tends to $A(0)=0$ at infinity, whereas the avoidance series has a positive coefficient at size one. In particular, maximizing the right side of (4) for a single size gives

$$
     12d\, a_m R^d\le
        \left(1-\frac1{2d}\right)^{2d-1}, \qquad d=m+4.               \tag{5}
$$

The right side tends to $e^{-1}$, improving the previous disjoint-volume bound of $1$. Every finite stock entering (4) gives an unconditional lower bound on the growth rate by taking the reciprocal of the maximum. The infinite-rate case already satisfies that bound.

## All guest sizes at the radius

Let $C(T)$ count all true occurrences and let $A_*(z,y)$ be the corresponding series. For every flagged child $X$,

$$
              C(X)\le c^\circ(B_X)\le C(X)+1.                          \tag{6}
$$

Let $v$ be the flagged tetrahedron of $X$, incident to its old entry face. A rooted-away occurrence in $X$ cannot contain both banks of that face since it excludes $v$. Replacing the old face by the collar and a connected ambient exterior leaves its isolated tetrahedra, internal face maps and exterior connectivity intact. Conversely every proper occurrence in $B_X$ lies in the old $X$ cells. If it excludes $v$, reversing this substitution preserves its internal data and connected exterior for the same reason. An occurrence containing $v$ has one of its two exits on the edge from $v$ to the collar, making $v$ one of its two private outer tetrahedra. At most one occurrence can use $v$ in that role. This proves (6), including when the two old face germs belong to the same tetrahedron.

The previous private-volume estimate gives $A(R)<\infty$ at positive radius. Set $P_0(z)=6z^4A(z)$ and $y=1+u$, $u\ge0$. Equations (1) and (6) majorize $A_*(z,y)$ by the least nonnegative formal solution

$$
          W=A\!\left(\frac{z}{(1-6uz^4y W)^2}\right).
$$

Indeed (6) first gives the corresponding coefficientwise upper inequality with $A_*$ in place of $W$. The coefficient of $z^n$ on its right side only uses strictly earlier coefficients. Induction gives the comparison. For $u$ small, real monotone iteration from zero stays below $A(R)$ whenever

$$
                 0\le z\le R\bigl(1-u(1+u)P_0(R)\bigr)^2 .
$$

The argument of $A$ in each iteration is then at most $R$. Thus the right derivative at zero of $\gamma_*(t)=\log(R/\operatorname{rad}_z A_*(z,e^t))$ is at most $2P_0(R)$. This all-size pressure is finite near zero since $C(T)\le n/5$. It is convex by the coefficientwise Hölder inequality followed by a limsup in $n$.

For $t<0$ the all-size tilt is coefficientwise at most the tilt counting only sizes through $K$. Dividing the pressure comparison by negative $t$ gives a left derivative for the all-size pressure at least $12\sum_{m\le K}a_m R^{m+4}$. Let $K$ tend to infinity and use convexity to conclude

$$
                    \gamma_*'(0)=12R^4 A(R).                           \tag{7}
$$

The finite-size and total-count Chernoff bounds now give the sum-norm law. Given a tolerance, choose $K$ so the tail of $\sum_m12a_mR^{m+4}$ is small. Outside a union of exponentially rare sets the total count and each of the first $K$ coordinates are within any fixed precision of their predicted frequencies. Subtracting the first $K$ coordinates from the total controls the empirical tail.

There is also an intrinsic volume test. Let $h(B)$ be the number of tetrahedra of a prepared ball remaining outside all its maximal proper candidate balls, counting candidates of every size. For every output these private sets are mutually disjoint. Weighting the exact single-mark count by $h(B)$ and summing at $0<z<R$ gives

$$
      12\sum_X h(B_X)z^{|X|+4}\le1 .                                  \tag{8}
$$

The factor $zA'(z)$ from the receiving flags cancels against the output volume bound. Monotone convergence extends (8) to $R$. For any proposed finite rate a finite sum exceeding one at its reciprocal disproves that rate.

The frequency law quantifies one cost of using a prepared child as a sparse marker. For every fixed size the background frequency includes the entire critical weight of its multiplicity $a_m$ and its cost $m+4$. The sum-norm law controls total occurrence density at growing sizes; it provides no relative accuracy for a single size whose limiting density tends to zero. An unbounded saving per selected face would still require additional information about decoding or a construction on atypical hosts with sufficiently small selection cost.

## Moving marker sizes and the cost of clean parents

Take a nonempty bank-invariant library of markers all of size $d$, with $P(z)=cz^d$. This may be a small substock. Put $p=cR^d$ and consider a sequence of libraries with $dp\to0$. For each library the limit in the triangulation size is taken first. Let $r_0$ be the radius of parents avoiding that library. Since $dp$ is small, the function $x/(1+cx^d)^2$ reaches $R$ on its increasing branch. The analytic inverse argument for (3) applies at $y=0$ and gives $r_0/(1+c r_0^d)^2=R$.

Insert arbitrary marker stacks at all faces of an avoiding parent. Every occurrence in such an output is one of the planted markers. Indeed, another occurrence of the same size would be disjoint from the planted ones, survive their removal, and belong to the avoiding parent. Thus all placements are recovered without additional marks. The radius $r_e$ of this one-round family satisfies $r_e/(1-c r_e^d)^2=r_0$. In units of the full radius these two equations give

$$
 \frac{r_0}{R}=1+2p+(4d+1)p^2+O(d^2p^3),\qquad
 \frac{r_e}{R}=1+(4d-2)p^2+O(d^2p^3).                                 \tag{9}
$$

For uniform remainders, write $a=r_0/R$. The increasing-branch solution of $a=(1+pa^d)^2$ is between $1$ and $1+3p$ for $dp$ small, by substitution at those endpoints. Expand $a^d=1+d(a-1)+O(d^2p^2)$ there to obtain the first formula. For $b=r_e/R$ use $b=a(1-pb^d)^2$, first obtaining $1\le b\le a$ and $b=1+O(dp^2)$. A second expansion gives the displayed coefficient. All constants are absolute for sufficiently small $dp$.

Consequently clean-parent selection loses $2p+O(dp^2)$ in log growth per tetrahedron, while clean-parent selection followed by one recoverable round loses only $(4d-2)p^2+O(d^2p^3)$. There is an exact test for a further construction. Suppose it gives a uniquely decoded family from those same clean parents, with face-list series at least $1/(1-\widetilde P(z))$ and the same $2n$ independent sites. Then it contradicts the proposed finite radius $R$ whenever

$$
 \widetilde P(R)>1-\sqrt{R/r_0},
 \qquad
 \frac{1-\sqrt{R/r_0}}{p}
 =1+(2d-1)p+O(d^2p^2).                                                  \tag{10}
$$

Indeed the argument of the clean-parent series then exceeds $r_0$ already at $R$, or the new list series diverges earlier. For instance a uniform fixed fractional gain in critical marker weight would suffice along any sequence with $dp\to0$. The construction must distinguish its extra outputs from the ordinary stacks and account for all costs, including any changed parent library. Using a rare child as its own marker and summing the ordinary stacks produces (9); it supplies no such extra weight by itself.
