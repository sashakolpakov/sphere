# Fibres over an imprimitive action for the two nonlinear clock words

Write permutations as functions, composed rightmost first. For the [two weighted words](two-weighted-clock-words-from-five-slot-types.md) take the numerical full cycle $a$, put $y=ba^{-1}$ and $C=b y b^{-1}$. Then
\[
                  Cya=yay .
\]
The admissible planar comparisons satisfy $|C|+|a^{-1}C|=n-1$, where $|z|=n-c(z)$ is transposition length. The reduced word equations on a geodesic comparison have presentation
\[
             G(y)=\langle Y_i\mid
                    Y_i=Y_{ai}Y_{ay i}^{-1}\ \text{for all }i\rangle .
\]
The fibre results below use the permutation identity directly. The exponent matrix in the nilpotent result is the matrix of this presentation.

## A reversible partial-permutation decoder

Fix $C$. Start by recording the fixed-point set of $y$ and, optionally, its arrows at $t$ additional sites. Write $D$ for the domain of a reconstructed partial map. If $i\in D$, put $j=y(i)$. The identity
\[
                       y(aj)=C(y(ai))
\]
allows reconstruction at $aj$ from $ai$, or at $ai$ from $aj$. If $i$ is unknown but $ai\in D$ and $C(y(ai))$ belongs to the known image, its only possible arrow is
\[
                       y(i)=a^{-1}(y|_D)^{-1}C(y(ai)).
\]
The last test is equivalent on a true completion to both $ai,ay i$ belonging to $D$. Iterate all three rules. For the true triple of sites $i,ai,ay i$, any two *distinct known positions* force the third. Repeated sites need care: for example $ay i=i$ leaves an equation involving a square and knowing just $ai$ does not determine $i$.

In particular any complete elimination by marking the fixed-point letters trivial, and then using a row with a single occurrence of an unmarked letter, is decoded by the same routine. A specified $C$, fixed-point mask and list of additional arrows have at most one completion recovered in this way. The number obtainable with $t$ additional arrows is at most
\[
            2^n\binom nt(n)_t
\]
per $C$. There are at most $\operatorname{Cat}(n)$ geodesic choices of $C$. Thus seed counts $O(n/\log n)$ give an exponential inventory, including when $y$ has unbounded order.

## Imprimitive defects and the cost of fixed blocks

Write $n=md$ and use the $m$ residue classes modulo $m$ as blocks, with fibre coordinates $0,\ldots,d-1$ in each. Every invariant $m$-block system for the full cycle has this form. Put a bar on projected permutations. For a block-preserving permutation $z$ with induced action $\bar z$, define the defect above a cycle of $\bar z$ as the transposition length of the first-return permutation of its $d$ fibre sites. The sum $r(z)$ of these defects satisfies
\[
                      |z|=d|\bar z|+r(z)
\]
by counting cycles. For a geodesic comparison $C$, applying this to $C$ and $a^{-1}C$ gives
\[
 |\bar C|+|\bar a^{-1}\bar C|=m-1,\qquad
 r(C)+r(a^{-1}C)=d-1 .
\]
Indeed the projected length sum is at least $m-1$, and increasing it by even one makes its contribution at least $dm>md-1$.

Write $A_i,C_i,\eta_i$ for the local fibre permutations of $a,C,y$ from block $i$. One has $A_i=1$ except for the seam, where $A_{m-1}$ is a $d$-cycle. The exact equations at each block are
\[
 C_{\bar y\bar a i}\,\eta_{\bar a i}\,A_i
        =\eta_{\bar a\bar y i}\, A_{\bar y i}\,\eta_i.                 \tag{1}
\]
If $\bar y i=i$, then $\bar C$ fixes $\bar y\bar a i$ and $\eta_i$ is conjugate to $C_{\bar y\bar a i}$. These fixed blocks of $\bar C$ are distinct as $i$ ranges through fixed blocks of $\bar y$. Hence the sum of the transposition lengths of their $\eta_i$ is at most $d-1$. For fixed $C,\bar y$, the lengths are already known from $C$. Encoding each as a shortest sequence of transpositions gives at most $d^{2(d-1)}$ choices for all fixed-block sections together.

If reversible propagation from these fixed blocks and $t$ specified further blocks covers the base, equation (1) recovers all remaining sections, since specifying any two of its three distinct section variables determines the third. There are at most $d^{2(d-1)}(d!)^t$ section tuples for fixed $C,\bar y$ and those seed locations. If $\bar y=1$, choose just one block whose section has least length, at most $\lfloor(d-1)/m\rfloor$. The fixed-block version of (1) determines $\eta_i$ from $\eta_{\bar a i}$ by conjugating back. Iterating backwards round the full block clock gives the stronger bound
\[
                        d^{2\lfloor(d-1)/m\rfloor}.
\]
In particular this fibre has at most one element if $m\ge d$.

## Exact nilpotent fibre without any peeling hypothesis

Let
\[
        M_{ij}=[j=i]-[j=\bar a i]+[j=\bar a\bar y i].
\]
For an abelian coefficient group $D$, fix all $A_i,C_i\in D$. The difference between two solutions of (1) lies in $\ker(M:D^m\to D^m)$. Conversely adding any element of this kernel to a solution gives another. Thus every nonempty fibre is a torsor for $\operatorname{Hom}(G(\bar y)_{\rm ab},D)$.

Suppose now that $M$ is unimodular. For **any nilpotent group** $K$ and any fixed coefficients $A_i,C_i\in K$, (1) has exactly one solution in $K^m$. Induct on the nilpotency class. Modulo the centre there is a unique solution by induction. Lift its coordinates arbitrarily. Each equation now has a central discrepancy. Vary the lifts by central corrections $z_i$. In additive notation for the centre, the change in the discrepancies is $Mz$ when the discrepancy is the right side times the inverse left side. The integral inverse of $M$ gives a unique correction cancelling all discrepancies. This proves existence and uniqueness, including for infinite nilpotent groups of finite class.

In the full permutation problem no common nilpotent overgroup need be supplied. Take $B=\langle A_i,C_i:i\in\mathbb Z/m\rangle\le S_d$. If $B$ is nilpotent it has its own unique solution. Every lift with nilpotent section group $\langle B,\eta_i:i\in\mathbb Z/m\rangle$ must agree with this solution by uniqueness in that overgroup. If $B$ is not nilpotent there is no such lift. This determines the fibre of (1) exactly. The additional requirements that $b=ya$ be a full cycle and that the upstairs presentation be trivial may discard this unique solution.

Every upstairs success projects to a successful base. Indeed send the generator at any site to the generator of its block. The projected rows of the displayed presentation are exactly the base rows and all base generators occur. Hence $G(y)$ surjects onto $G(\bar y)$. The block comparison is geodesic by the defect identity, and the projection of the full clock $b$ is a full block clock.

Consequently an imprimitive tower over a bounded initial stock, with nilpotent sections in these numerical block coordinates at every step, has at most exponentially many successful terminal registrations. Every base of such a successful tower has trivial group and thus a unimodular exponent matrix. At each stage of size $n_j$ there are at most $4^{n_j}$ choices of geodesic $C$ and at most one lift for each. For nontrivial block refinements $\sum n_j<2n$ at terminal size $n$. Even allowing all chains of proper divisors contributes at most $2^n$ choices. Chains with a factor of one are discarded.

For a small nonabelian check, take $m=5,d=4$, $\bar y=\bar a$ and $C=a(0\,10)$ on the 20 sites. Here $M=I-P+P^2$ for the five-cycle $P$, with determinant one. The comparison $C$ is geodesic since its product with $a^{-1}$ on the left is a transposition and $C$ has two cycles. Its sections and the clock seam generate the dihedral group of the square. Encode rotations as $j\mapsto j+t$ by $t$ and reflections $j\mapsto-j+t$ by $4+t$. Direct substitution over its $8^5$ tuples gives the sole solution $(2,4,6,2,5)$. Its $b$ has three cycles. This checks uniqueness where the base has no fixed block for the partial decoder to use.
