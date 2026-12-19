# When the full return generates a normal cyclic subgroup

Use the [cubic mother](two-full-returns-in-imprimitive-actions-of-the-cubic-mother.md) $\Lambda=S_3*_{C_2}S_3$, $p=rs$. Let the index-$6g$ base $D$ have free factors in the permutation action, transitive $\langle r,s\rangle$ and $g+2$ returns. Let $U\le D$ pass normal generation at relative degree $q>1$. Suppose one specified base return $\omega$ is a full cycle on the fibre and $\langle\omega\rangle$ in this finite action is normal in the relative image $G$ of $D$.

**Theorem.** The image is cyclic or dihedral in its natural action. In the noncyclic case exactly two further returns are nonidentity, both reflections. For each choice $i,j$ of these returns the count of **actual** $U$ is at most
$$
       q\,|H_{ij}[q]|\le q\,T_{ij}(2)\le q\,10^{(g+1)/2},
$$
where $H_{ij}$ is the abelianization of the [filled double kernel](abelian-periods-in-the-cubic-mother-and-a-determinant-bound.md#a-test-using-any-pair-of-returns) at $i,j$, $H[q]$ denotes elements killed by $q$, and $T_{ij}(2)=|H_{ij}|$ is odd. At $q>2$ coprime to that order, there are exactly $q$ candidate subgroups before the final upstairs normal-generation test.

Normality here includes the case when no nonidentity element fixes two points. Indeed the $q$ point stabilizers then have only identity in common pairwise. Writing $b=|G|/q$, their union has size $1+q(b-1)$. The remaining $q-1$ elements are precisely the nontrivial powers of $\omega$, which therefore form a conjugacy-invariant set.

## Prime powers

Number the fibre by $\mathbb Z/q$ so that $\omega$ adds one. Normality says that every element is affine, $x\mapsto ax+b$, since it conjugates translation by one to translation by some unit $a$. Every modulus $m\mid q$ is therefore an invariant quotient. Its intermediate subgroup passes. Indeed $U$ lies inside the normal closure of the intermediate returns in that subgroup, and $\omega^m$ is an intermediate return acting transitively on the smaller fibre above the chosen residue. The two together generate the intermediate subgroup.

Write $\ell(\tau)=m-c(\tau)$ on $m$ residues. By the [one full return calculation](two-full-returns-in-imprimitive-actions-of-the-cubic-mother.md#what-one-full-return-forces), the remaining returns satisfy
$$
                         \sum_{i\ne\omega}\ell(\tau_i)=m-1             \tag{1}
$$
at every modulus. Base the returns using the coefficient subgroup $P=\langle r,s\rangle$, in a choice of paths and order giving product one. Such basings come from the tree proof of integration. Erase the arrows of a spanning tree and concatenate the return words across the complementary tree, cancelling opposite occurrences of each edge. This gives the identity as a product of conjugates of the returns. One simultaneous conjugation permits the chosen representative of $\omega$.

At an odd prime $l$, a translation other than identity costs $l-1$. Every other nonidentity affine map has one fixed point and costs at least $(l-1)/2$, with equality exactly for a reflection. Thus there is one translation or two reflections. In the translation case a lift of this return to $l^k$ is full. Indeed $a\equiv1\bmod l$ and $b$ is a unit. In the displacement after $j$ steps,
$$
                 ((a-1)x+b)(1+a+\cdots+a^{j-1}),
$$
the second factor has valuation $v_l(j)$. This follows by factoring off powers of $l$ and expanding the geometric sum of $l$ terms at $1$ modulo $l^2$, with the remaining coprime sum a unit. In the reflection case each lift still has exactly one fixed point, since $a-1$ is a unit. The two lower bounds for their costs exhaust (1), so each is an involution and hence a reflection, as $a-1$ is invertible.

At $m=2^k$ with $k\ge2$ just one other return swaps the two parities. For this map the first factor of the displacement is always odd, so all its cycles have a common length $d$. If $d=m$ the cost is exhausted. Otherwise the residual cost $m/d-1$ is positive. Every nonidentity affine map moves at least $m/2$ sites, its fixed set being empty or a proper coset. Hence its cost is at least $m/4$. This forces $d=2$ and leaves room for just one additional nonidentity. The parity swap is a reflection since its square has zero displacement and the first factor is odd. The product identity with the full translation makes the other nonidentity a reflection too. Degree two alone is cyclic.

## Combining coprime factors

Take an odd prime power $m$ and another coprime prime power $d$ dividing $q$, with the remaining returns $\sigma_i,\theta_i$ on the two coordinates. On $md$ residues, following one cycle $C$ of $\sigma_i$ acts by $\theta_i^{|C|}$ on the other coordinate. Subtraction of $d$ times (1) at $m$ from (1) at $md$ gives
$$
          \sum_i\sum_{C\in\operatorname{Cyc}(\sigma_i)}\ell(\theta_i^{|C|})
                      =d-1=\sum_i\ell(\theta_i).
$$
If the $m$ coordinate has one active index $a$, then $\ell(\theta_a^m)=\ell(\theta_a)$ since the orders on the $d$ coordinate divide $d$ or two. Thus all other $\theta_i$ are identity. If the $m$ coordinate has two reflections at $a,b$, subtraction instead gives
$$
   (m-1)\sum_{i\notin\{a,b\}}\ell(\theta_i)
         +\frac{m-1}{2}\left(\ell(\theta_a^2)+\ell(\theta_b^2)\right)=0 .
$$
So the same two indices support all the other coordinates and act by involutions. For $d=2$ one of the two is identity. Globally the two involutions multiply, in some order, to $\omega^{-1}$ and hence invert $\omega$. This gives two reflections. The multiplier homomorphism is abelian and $D$ passes by the full return, so all its multipliers are generated by the return multipliers. This proves the classification, including the cyclic case where every multiplier is one.

## Counting the actual point stabilizers

Suppose $q>2$ and prescribe $i,j$. There is a unique sign character $\epsilon:D\to\{1,-1\}$ negative on those two returns and positive on the others. Indeed omitting any one return leaves an integral basis of $D_{\rm ab}$. Let $l=g+1$. Choose a free basis of $D$ by the non-tree edges of the quotient graph of the amalgam, with $2g$ vertices and $3g$ edges. Read the returns as cyclic words based along that tree. In an affine homomorphism with the prescribed signs, label the basis by the $l$ unknown translation parts. Evaluate the translation parts of the returns **omitting $j$**. This gives an integral square matrix $B$ by the law
$$
                b(xy)=b(x)+\epsilon(x)b(y).
$$
Work here with left compositions. Conjugating a positive return changes the sign of its translation at most, so we can fix a tree-based representative of $\omega$ for numbering the sheets. The matrix reduces modulo two to the ordinary return matrix, hence has odd determinant.

Each graph edge is used four times altogether by the cyclic words, counting multiplicities before reduction. Indeed a dart is a choice of one end label in a $t$ pair representing an edge. Start a $p$ step going along this edge to its $\langle r,t\rangle$ vertex, turn by $r$, and cross the edge indicated by the resulting dart to a $\langle s,t\rangle$ vertex. Turn by $s$ there to start the next step. Each edge occurs twice in each of the two directions since $r$ permutes all darts. Tree basings use no basis edges. Thus each column has absolute sum at most four and contains an odd entry. Its squared Euclidean norm is at most ten, giving $|\det B|\le10^{l/2}$.

There are $q$ choices for the offset of the first reflection. Keep the full translation at $1$ and set the remaining retained positive returns to zero. For each such right side the number of solutions modulo $q$ is zero or $|\ker(B\bmod q)|$. The omitted return is automatically a reflection by its sign. All resulting actions are transitive since $\omega$ adds one. Every actual subgroup determines a unique such action by naming its basepoint $0$ and numbering by successive powers of $\omega$. Conversely distinct actions in this numbering give distinct stabilizers, since a conjugation preserving both the origin and the full translation is identity.

## The kernel of the signed matrix

Let $E=\ker\epsilon$ and $H=H_{ij}=(E/R_E)_{\rm ab}$. Conjugation by the first reflected word $u$ acts by negation on $H$. Indeed transfer from $D_{\rm ab}$ to $H$ vanishes on every return. An even return gives the sum of its two lifts, and an odd return gives its square. All are killed by definition. For clarity, transfer here sums the two words $a x\,\overline{a x}^{-1}$ for $a=1,u$ in the abelianization of $E$, with the bar denoting the representative of the same coset. Multiplication just permutes the representatives for the second factor, so this is additive. Since the returns generate $D_{\rm ab}$ it is zero throughout. On any $x\in E$ it says $[x]+[uxu^{-1}]=0$.

Consequently
$$
              \ker(B\bmod q)\ \cong\ \operatorname{Hom}(H,\mathbb Z/q).
$$
A homogeneous solution restricts to a homomorphism on $E$ killing all positive return lifts. The squares of negative returns always have translation zero. The solution vanishes at $u$, so this restriction determines it. Conversely extend a homomorphism from $H$ by taking $b(u)=0$. The sign law holds because conjugation negates and $[u^2]=0$. This gives the inverse.

The equality of cardinalities for all moduli shows $H$ is finite of order $|\det B|$ by integer diagonal form. Indeed the left side is bounded and $H$ is finitely generated, so it has no free part. Take a modulus divisible by both the order of $H$ and the determinant. At any modulus the cardinality is then $|H[q]|$. In particular when $q$ is coprime to this order the linear map is invertible and all $q$ right sides work. The [Laurent determinant](abelian-periods-in-the-cubic-mother-and-a-determinant-bound.md#computing-the-determinant-on-the-base-darts) computes the same odd order at $z=-1$ in absolute value.

## A solvability criterion and iteration

The right side for the offset at $i$ is immaterial to solvability. The integer function $(1-\epsilon(x))/2$ itself satisfies the sign law, and adds one precisely at the retained reflection. Let $e_\omega$ denote the vector with one in the full-return row and zero elsewhere. For $K=\mathbb Z^l/B\mathbb Z^l$ the exact number of candidate subgroups at $q>2$ is therefore
$$
          q\,|H_{ij}[q]|\cdot {\bf1}\{[e_\omega]\in qK\}.              \tag{2}
$$
On the [18-state base](two-full-returns-in-imprimitive-actions-of-the-cubic-mother.md#a-balanced-pass-on-eighteen-states), choose the two fixed returns $2,91$ for the reflections. The signed determinant has absolute value $165$, agreeing with $|f(-2)|$. Thus $K,H_{ij}$ are cyclic by squarefreeness. The full return through dart $0$ has $[e_\omega]$ of order $165$, so its candidate count is $q$ for $\gcd(q,165)=1$ and zero otherwise. The return through dart $21$ instead gives order $5$, hence count $q\gcd(q,165)$ if $5\nmid q$ and zero otherwise. These orders follow by dividing $165$ by the gcd of $165$ with the entries of the corresponding adjugate column. No claim that every candidate passes is required.

For any fixed passing base, the whole tower of steps in the theorem, with arbitrary successive degrees and arbitrary choices of the full returns, has at most exponential inventory in the final rank parameter. At parameter $a$ and step degree $d$ there are at most
$$
                   (a+2)^3 (1+d\,10^{(a+1)/2})
$$
choices, allowing the cyclic case too. The intermediate actions retain coefficient transitivity and Euler equality. The sum of the previous parameters along a tower ending at $h$ is less than $h$ since the parameter at least doubles. The product of the degrees is at most $h$ and the choices of the sequence of intermediate integer parameters cost at most $2^h$. Hence the additional log count is $O(h)$ uniformly even over a varying base. In particular these steps cannot create unbounded logarithmic rate over a family of bounded rate.

[Signed matrix, adjugate orders and prime-power checks](verify_normal_full_return.py)
