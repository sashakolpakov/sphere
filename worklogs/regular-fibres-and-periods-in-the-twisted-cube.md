# Regular fibres and periods in the twisted cube

Use the [twisted-cube equation and its native group](four-active-sites-per-copy-in-the-flag-mother.md#a-twisted-cube-with-two-common-prefixes):
\[
 t^3=y t^2 z,\qquad g_i g_{ti}g_{t^2i}=g_{zi}g_{tzi}.               \tag{1}
\]
A pass means that the displayed group is trivial. On each orbit of a passing action the directed coefficient graph with steps \(y,z\) has period one. On any prescribed tree of blocks with regular coefficient transports, the number of passing \(t\)'s preserving that tree is at most exponential. There is also a classification of the unbounded regular block quotients compatible with a pass.

## Rigidity on regular fibres

Write an invariant block system as \((e,j)\), where \(e\) is a block and the fibre names \(j\) belong to a group \(K\). Write \(T_e,Y_e,Z_e\) for the three fibre transports as permutations of \(K\), and \(\lambda_j\) for left multiplication by \(j\). Suppose all \(Y_e,Z_e\) are left multiplications. Then every \(T_e\) is a left multiplication on a pass. Assign
\[
            g_{(e,j)}=\lambda_j^{-1} T_e^{-1}\lambda_{T_e j}
                    \quad\text{in }\operatorname{Sym}(K).
\]
In a product over a path, the intermediate translations cancel. Across a coefficient step with transport \(B\), use \(\lambda_{Bj}=B\lambda_j\). The permutation cube on fibre transports now gives exactly the word equality (1). All assignments must be the identity, and taking \(j=1\) proves \(T_e=\lambda_{T_e1}\). The same proof works with specified group identifications between successive fibres. In particular, when the coefficient group is transitive and regular, \(t\) belongs to that same group.

Every quotient by common blocks of a passing action passes: assign to each upstairs letter the letter of its block in the quotient presentation. These assignments give an epimorphism. Iteration of the fibre statement on a prescribed block tree forces every local permutation into its specified regular group. A node with \(k\) children contributes at most \(k\) choices. Since \(k\le2^{k-1}\), the product over a tree with \(m\) leaves is at most \(2^{m-1}\).

## The period of the coefficient graph

Suppose there is a phase \(a(i)\in\mathbb Z/d\) with \(a(yi)=a(zi)=a(i)+1\), for \(d>1\). No invariance under \(t\) is assumed. The assignment
\[
                         g_i=a(ti)-a(i)-2
\]
satisfies (1) in the additive phase group by telescoping and the permutation cube. Thus a pass would force \(t\) to add two phases.

Choose \(A=\operatorname{diag}(e^{\pi i/5},e^{-\pi i/5})\) in \(\operatorname{SL}_2(\mathbb C)\). Choose \(B\) with trace \(2\cos(\pi/d)\) and \(\operatorname{tr}(B A^2)=0\): the two diagonal entries are uniquely determined by these linear constraints, and one can take \(B_{12}=1, B_{21}=B_{11}B_{22}-1\). In the projective group \(B\) has order \(d\) by its two distinct eigenvalues. There \(A^5=(BA^2)^2=1\), so \(A^3=BA^2B\). Also \(A\ne B^2\), since for \(d>2\) the upper off-diagonal entry of \(B^2\) is the nonzero trace of \(B\); for \(d=2\), \(B^2=1\) projectively. Now
\[
                    g_i=B^{-a(i)}A^{-1}B^{a(ti)}
\]
satisfies (1) in the projective group by telescoping. At phase zero its value is \(A^{-1}B^2\ne1\), a contradiction. The phase graph of a transitive pair is strongly connected since its steps are finite permutations. Its period \(d\) gives just such a phase, by lengths of directed walks from a reference site modulo \(d\).

## Regular coefficient quotients of order greater than 60

Take a common block quotient on which the coefficient group \(K=\langle y,z\rangle\) acts regularly and transitively. Its coefficient map is plane: if the original transitive plane map has \(k\) sheets over each of \(n\) blocks, each of its three cycle counts is at most \(k\) times the corresponding quotient count. The sum \(kn+2\) upstairs forces a sum greater than \(n\) downstairs. Transitivity and permutation parity force equality with \(n+2\). Put \(n=|K|\). On the regular action this says
\[
  \frac1{o(y)}+\frac1{o(z)}+\frac1{o(yz^{-1})}=1+\frac2n .
\]
If \(K\) is cyclic and \(y,z\) translate by \(a,c\), the three cycle counts \(\gcd(n,a),\gcd(n,c),\gcd(n,a-c)\) are pairwise coprime by transitivity, with product dividing \(n\). Their sum is \(n+2\), forcing two counts equal to one and the third equal to \(n\). Thus one coefficient is the identity, or the two are equal full translations. The period argument excludes the latter. If one is the identity, (1) forces \(t\) to be the other coefficient and its word rows indeed kill all letters.

When \(n>60\) and \(K\) is noncyclic, all three orders are at least two. Sorting the triples with reciprocal sum greater than one leaves \((2,2,q)\): the other possibilities \((2,3,3),(2,3,4),(2,3,5)\) give orders at most 60. Two of \(y,z,yz^{-1}\) are then generating involutions, so \(K\) is dihedral. It cannot pass. By regular rigidity \(t\in K\).

* If \(y,z\) both reflect, \(t\) is a rotation by taking the sign quotient. With rotations inverted by reflections, the cube is exactly \(t^5=yz\). Enlarge the rotation group \(C_q\) to \(C_{5q}\) and retain the reflection. The element \(yz\) has five distinct rotation fifth roots in that overgroup. Choose one \(A\ne t\). It satisfies \(A^3=yA^2z\). On the regular fibre named by \(i\in K\), the assignment \(g_i=i^{-1}A^{-1}(ti)\) satisfies (1) and is nontrivial at the identity.
* If \(z\) reflects and \(y\) rotates, \(y\) generates the rotations and \(t=yz\) is a reflection by the sign quotient and the cube. Write \(R_j=y^j,F_j=zy^j\). The two-step product \(h_i=g_i g_{ti}\) gives \(g_i=h_i^{-1}h_{zi}\), since \(t^2=1\). Thus \(g_{zi}=g_i^{-1}\). Put \(g_{R_j}=x_j\). Both sets of rows become \(x_{j+1}=x_j^2x_{j-1}^{-1}x_j\). Their abelian determinant has absolute value \(\prod_{\lambda^q=1}(3-\lambda-\lambda^{-1})>1\), as the factor at one is one and every other factor is real and greater than one.
* Inverting the labelled cube swaps the two inverse coefficients and replaces each \(t\)-arrow by the inverse of the corresponding reversed arrow. This gives the same obstruction when \(y\) reflects and \(z\) rotates.

Consequently an unbounded sequence of passing regular quotients can only have a full translation and an identity as its two large-quotient coefficients. The argument concerns prescribed regular actions. General nonregular block transports can generate much larger permutation groups.
