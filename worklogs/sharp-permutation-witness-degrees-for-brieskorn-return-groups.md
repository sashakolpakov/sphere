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
