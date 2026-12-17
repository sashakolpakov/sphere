# Sharp permutation witness degrees for Brieskorn return groups

For every prime \(p\ge 7\), the six-return quotient of a connected mother-group table on \(O(p)\) sheets can have smallest nontrivial permutation degree exactly \(p\) and smallest transitive imprimitive degree exactly \(2p\). Thus tests for nontriviality of the quotient that only inspect permutation degrees sublinear in the table size miss examples even among integral homology spheres.

### Lower bound on the witness degree

Take \(Q_p=\pi_1\Sigma(2,3,p)\). The group has generators \(x,y,z,h\) with \(h\) central, \(xyz=1\), and \(x^2,y^3,z^p\) prescribed powers of \(h\). It is perfect since \(\Sigma(2,3,p)\) is an integral homology sphere. Killing \(h\) gives the ordinary triangle group \(\Delta(2,3,p)\). [Hikami, equations (1.4)–(1.6)](https://arxiv.org/pdf/math-ph/0405028)

For any homomorphism \(Q_p\to S_d\) with \(d<p\), the order of the image \(Z\) of \(z\) is coprime to \(p\). Consequently \(Z\) is a power of \(Z^p\) and is central in the image. Then \(XY=Z^{-1}\) is central, which implies \(XY=YX\). The image is abelian and perfect, hence trivial. In any transitive imprimitive action, the action on its \(b>1\) blocks is transitive and nontrivial. It follows that \(b\ge p\), and the common block size is at least two.

### Primitive and imprimitive witnesses

Write \(p=3w+r\), \(r\in\{1,2\}\). Arrange \(w\) white vertices in a chain with one black bivalent vertex between each consecutive pair. Attach black leaves to bring the degree of every white vertex to three. This gives \(3w\) edges and \(w+2\) black leaves. At \(r\) of those leaves attach one new white leaf apiece. The resulting tree has \(p\) edges and \(w+2-r\ge2\) black leaves.

Choose a plane embedding. Let \(X,Y\) rotate incident edges around the black and white vertices, respectively, using the surface orientation. Then \(X^2=Y^3=1\), and \(XY\) is a \(p\)-cycle. Indeed, taking every second step of the unique contour of the plane tree visits each edge once in the same direction between the two colours. Thus \(x\mapsto X,\ y\mapsto Y,\ z\mapsto(XY)^{-1}\) defines a transitive \(\Delta(2,3,p)\)-action on \(p\) points. The degree is prime, so the action is primitive.

Choose a set \(S\) of two \(X\)-fixed edges. On pairs \((i,t)\), with \(t\in\mathbb F_2\), put
\[
   \widehat X(i,t)=(Xi,t+\mathbf 1_S(i)),\qquad
   \widehat Y(i,t)=(Yi,t).
\]
The lifts still satisfy \(\widehat X^2=\widehat Y^3=1\). One circuit of \(XY\) visits both flips once, giving \((\widehat X\widehat Y)^p=1\). A flip interchanges the two sheets above a fixed edge, and transitivity downstairs transports the full two-sheet fibre everywhere. We have a transitive degree-\(2p\) action with \(p\) blocks of size two. Both bounds are attained by actions of \(Q_p\) through its triangle quotient. The finite check constructs both actions for all 165 primes from \(7\) through \(997\). [Permutation verifier](verify_prime_index_return_witnesses.py)

### Linear cost in the six-return table

Write \(p=6k\pm1\). Up to orientation the Seifert data are \(b=-1\) and \((2,1),(3,1),(p,k)\). Absorbing \(b\) into the first numerator gives \((-1,1,k)\), with \(6p(-1/2+1/3+k/p)=6k-p=\pm1\). Changing all numerator signs if necessary gives precisely Hikami's normalization in (1.5). Hence one fixed pair-of-pants product with the first two fillings already attached suffices, with the remaining filling slope \((p,k)\) in the section and fibre basis. [Brieskorn surgery description, Figure 1](https://arxiv.org/pdf/math-ph/0405028)

For an explicit size estimate let the torus twists act by \(U(a,b)=(a+b,b)\) and \(V(a,b)=(a,b+a)\). For \(p=6k+1\), \(U^6V^k(1,0)=(p,k)\). For \(p=6k-1\), \(U^6V^{-k}(-1,0)=(p,k)\). The two starting vectors describe the same unoriented meridian. Glue a fixed triangulated mapping cylinder for each of the \(k+6\) twists, then a fixed solid torus. Both boundary triangulations of each cylinder have fixed parametrizations, so each gluing costs a bounded number of tetrahedra. The closed input has \(n=O(p)\) tetrahedra. [Jaco–Rubinstein, triangulated Dehn fillings](https://arxiv.org/abs/math/0603601)

The flag construction with marked dipoles converts an \(n\)-tetrahedron input into three permutations generating \(S_q\), with \(q<24n+12\). Its six families of based first returns present \(\pi_1\) of the input. This produces the claimed linear-size mother-group table with quotient \(Q_p\). Here \(q\) is the degree of the mother-group table, while \(p\) is the least degree detecting its return quotient. As the intrinsic minima \(p\) are distinct, these tables have unbounded size. [Transfer to the mother group](fixed-closed-manifold-groups-in-the-six-return-count.md#from-a-triangulation-to-the-three-permutations)

## Exact witness degrees exponential in the number of sheets

There is a constant \(c>0\) and an unbounded sequence of sizes \(n\) with at least \(e^{cn}\) pairwise distinct perfect return groups at size \(n\). Each has least nontrivial permutation degree a prime \(p\ge e^{cn}\) and least transitive imprimitive degree \(2p\). Size can be measured in tetrahedra of the input or sheets of the promoted symmetric action. The quantity bounded below is the degree needed to detect a nonsphere by a nontrivial homomorphism.

**Choice of orders.** Bourgain and Kontorovich prove that for \(\gg X/(\log X)^2\) primes \(p\le X\) there is a numerator \(a\) for which the partial quotients of \(a/p\) are bounded by an absolute constant. Thus
\[
        |ja-pb|\ge c_0 p/j\qquad(1\le j<p,\ b\in\mathbb Z).
\]
Indeed, between consecutive convergent denominators the earlier convergent is a best approximation of the second kind; bounded consecutive denominator ratios give the inequality, including at the penultimate convergent. Conversely such a bound for a reduced rational forces bounded partial quotients, by applying it to each convergent before the last. Choose the odd member \(r\) of \(a,p-a\). The inequality persists and \(\min(r,p-r)\ge c_0p\). Thus \(2,r,p\) are pairwise coprime and \(r\ge3\) for large \(p\). [Bourgain–Kontorovich, Theorem 1.25](https://arxiv.org/pdf/1107.3776)

**Cost.** Both \(r/(2p)\) and \(((2r)\bmod p)/p\) have absolutely bounded partial quotients. For the first fraction, use \(|jr-2pb|\ge c_0p/j\) when \(j<p\), and integrality with coprimality when \(p\le j<2p\). For the second, use the bound at \(2j\) when \(2j<p\), and integrality when \(p/2\le j<p\).

For coprime \(n,t\), \(0<t<n\), let \(L(n,t)\) be the sum of the Euclidean quotients. Both replacing \(t\) by \(n-t\) and replacing it by its inverse modulo \(n\) preserve this sum. For the sign, the subtraction algorithm reaches the unordered pair \(\{t,n-t\}\) after one step in either case. For inversion, the continuant matrices \(\left(\begin{smallmatrix}0&1\\1&a_i\end{smallmatrix}\right)\) of \(t/n\) are symmetric. Reversing the digits transposes their product, whose off-diagonal entries have product \(\pm1\) modulo its bottom-right entry \(n\). Combining a terminal digit 1 into the previous digit preserves the sum. Bounded digits and denominator at most \(2p\) imply \(L=O(\log p)\) by Fibonacci growth.

Choose normalized numerators \(\beta_2=1\), \(\beta_r=(2p)^{-1}\bmod r\), \(\beta_p=(2r)^{-1}\bmod p\) between zero and their denominators. The sum \(rp+2p\beta_r+2r\beta_p\) is 1 modulo each of \(2,r,p\). Hence \(b\in\{-1,-2\}\) gives
\[
      2rp\left(b+1/2+\beta_r/r+\beta_p/p\right)=1 .
\]
This gives the integral homology sphere with multiplicities \((2,r,p)\). The two varying meridians have costs
\[
       L(r,\beta_r)=L(r,(2p)\bmod r)\le L(2p,r),
       \qquad L(p,\beta_p)= L(p,(2r)\bmod p).
\]
Both are \(O(\log p)\). Euclidean subtraction builds a slope with one fixed torus twist per subtraction up to bounded end corrections. The fixed core and three fillings therefore take \(O(\log p)\) tetrahedra. The [fixed-pair promotion](one-marked-sheet-and-one-conjugated-matching.md) uses \(12n+1\) sheets for \(n\) tetrahedra.

**Sharpness.** Triviality below degree \(p\) used only perfectness, centrality of \(z^p\) and centrality of \(xyz\), so the argument applies. In the tree replace the trivalent white vertices by \(\lfloor p/r\rfloor\) vertices of degree \(r\) and append \(s=p\bmod r\) white leaves to distinct black leaves. Before appending there are \((r-2)\lfloor p/r\rfloor+2\) black leaves. When \(\lfloor p/r\rfloor\ge2\), at least \(r-1\ge2\) remain. When that quotient is one, the number remaining is \(2r-p\ge c_0p/2\) by the original inequality at \(j=2\). Thus the \(p\)-cycle and the two-flip lift give transitive actions of degrees \(p\) and \(2p\) through the triangle quotient \(\Delta(2,r,p)\).

In the prime theorem discard primes below \(\sqrt X\), losing at most \(\sqrt X\) cases. The others have distinct least witness degrees and sizes \(n\le C\log X\). Some single size supports \(\gg X/(\log X)^3\) distinct groups, each invisible below \(\sqrt X\). These sizes tend to infinity since a fixed number of tetrahedra gives finitely many groups. This proves the exponential estimates after reducing \(c\).

Since the promoted pair depends only on \(n\), all these examples at any one size use the **same two named permutations**. Their third permutations complete that pair to the same natural symmetric image. The failure of small-degree tests occurs inside the one-pair counting problem itself.

**One target for the exact inventory.** For an arbitrary finite group \(D\), if \(p\nmid |D|\) the central-power argument gives \(|\operatorname{Hom}(Q_p,D)|=1\). At the sizes above, any one finite target detecting every nonsphere group must have order divisible by at least \(e^{cn}\) distinct primes, each at least \(e^{cn}\). Thus \(\log |D|\ge cn e^{cn}\). The same lower bound holds for the sum of the log orders of any list of finite targets that jointly detects them all. This limits exact detection by the [face inventory](finite-group-face-inventories-for-the-one-shore-count.md). An exponential upper bound on the number of tables passing a smaller collection of tests could still prove the sphere upper bound.
