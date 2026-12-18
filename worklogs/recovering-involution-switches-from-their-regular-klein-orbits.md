# Recovering involution switches of the nonlinear clock comparison

Use permutation matrices acting on column vectors, $P_\sigma e_i=e_{\sigma i}$, and identify a permutation with its matrix when taking sums over $\mathbb F_2$. In the [nonlinear two-word action](two-weighted-clock-words-from-five-slot-types.md) write $y=ba^{-1}$ and $C=byb^{-1}=b^2a^{-1}b^{-1}$. Fix the numerical clock $a$, comparison $C$, and one root $b$. A second root $b'=ub$ gives the same comparison if and only if
\[
                         C u C^{-1}=u(bu b^{-1}) .
\]
Indeed $b'^2=Cb'a$ and $b^2=Cba$ give this identity after cancellation. Fullness of $b'$ and the upstairs stabilizer test are additional requirements.

Assume $u$ is an involution. Put $v=bub^{-1}$ and $w=CuC^{-1}$. Then $w=uv$ is an involution, so $u,v$ commute. The resulting Klein action has orbits of size 1, 2 or 4. On each two-point orbit exactly two elements among $u,v,w$ move either point, and they give the same transposition there. On a four-point orbit all three move each point and give the three distinct perfect matchings.

Suppose the reduced stabilizer at $b$ has zero mod-two abelianization. This holds whenever the stabilizer is trivial. Its [reduced relations](rigidity-of-imprimitive-lifts-for-the-two-nonlinear-clock-returns.md) have column exponent matrix $I-a+ay$. Conjugation by $a^{-1}$ gives $I-a+b$. Thus $I+a+b$ is invertible over $\mathbb F_2$. So is
\[
                          L=I+b+C .
\]
Indeed $b^{-1}Lb=I+b+ba^{-1}$. Multiplying this on the left by $b^{-1}$ gives $b^{-1}+I+a^{-1}$, the transpose of $I+b+a$.

Let $S$ be the support of $u$ and $R$ the union of the four-point Klein orbits, using characteristic vectors. Counting the active involutions at each point gives
\[
                              L1_S=1_R .
\]
Therefore the union of the regular orbits uniquely specifies the entire support $S$. In particular any nonidentity involution switch requires a regular orbit.

There is an exact decoder given the partition of $R$ into its four-point orbits and the two assigned perfect matchings $u,v$ on each. There are six choices of the ordered matchings per quartet. Calculate $S$ by the preceding identity. For each $x$ consider the three expressions
\[
               u(x),\qquad b u(b^{-1}x),\qquad C u(C^{-1}x).
\]
They are the images of $x$ under $u,v,w$. At a regular point the input quartet specifies all three, hence determines $u$ at $x,b^{-1}x,C^{-1}x$. At a nonregular point where just two of these expressions differ from $x$, their values coincide. Link the corresponding argument sites in $S$ by the known permutation or inverse permutation transporting one unknown value to the other. Repeated argument sites give loops. The zero-active rows require no link.

Every connected component of this argument-site graph contains a site whose value was specified by a regular quartet. Otherwise let $D$ be such a component. In each nonregular row either none of its moving arguments belong to $D$, or both of them do, counting multiplicity. All arguments in a regular row have specified values and hence lie outside $D$. Consequently $L1_D=0$, contradicting invertibility. Propagation along the links now determines all images of $u$. Conflicting requirements only discard an input record.

It follows that for fixed $a,C,b$ the number of candidate involution switches with $r$ regular orbits is at most
\[
                     \frac{n!}{(n-4r)!\,24^r r!}\,6^r .
\]
In particular $r=O(n/\log n)$ gives at most exponentially many, even before requiring $ub$ to yield a trivial stabilizer. For the independent bound on any family in which *every two roots* differ by an involution, fix one root. All its switches commute pairwise because each product of two is an involution. Their elementary abelian subgroup has rank at most $\lfloor n/2\rfloor$. Indeed its rank is at most the sum of the ranks of its transitive images on the nontrivial orbits; each such image is regular and has rank at most half its orbit size. Such a family has at most $2^{\lfloor n/2\rfloor}$ roots.
