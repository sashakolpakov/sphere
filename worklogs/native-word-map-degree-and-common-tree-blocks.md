# Degree and blockwise representation tests for the native word map

Let $G,G',G^*$ be the registered plane graphs of the [native common-gradient theorem](nonabelian-common-gradients-in-paired-plane-graphs.md), with $e$ edges and based potential spaces as in the [energy calculation](group-gradient-energy-and-native-hessian.md). For a connected compact matrix group $K$ define the square word map

~~~
Ψ : K^e → K^e,      Ψ_j = grad_G'(z)_j · grad_G*(y)_j⁻¹ .
~~~

Its exponent-sum matrix in the based vertex variables is $M=[\bar B^T,-\bar C^T]$, up to the common orientation conventions. Its determinant is the signed homology cofactor up to sign.

For $K=SU(2)=S^3$ the degree is $\det M$. Indeed multiplication pulls the generator of third integral cohomology back to the sum of the two factor generators: the Künneth formula leaves just those two summands, and restriction to either factor has degree one. Inversion changes its sign. Consequently each component of $\Psi$ pulls this class back to its exponent-sum linear combination. Their top cup product is the determinant since the generators have odd degree. In particular a rational homology sphere gives a surjective map for *all* targets. An integral homology sphere has degree $\pm1$. For a three-sphere its identity fibre consists of one regular point. Surjectivity does not count solutions at arbitrary targets.

For a general compact connected Lie group the classical word-map degree is $(\det M)^{\operatorname{rank}K}$. Fixed coefficients inserted anywhere in the words do not change the degree: choose paths from those coefficients to the identity to obtain a homotopy. We use this established generalization for unitary groups below; the preceding sphere-group calculation is independent. [Gerstenhaber and Rothaus, 1962](https://doi.org/10.1073/pnas.48.9.1531) and [Frøyshov, Proposition 2.1](https://arxiv.org/pdf/1304.0936).

## A square system at each strongly connected block

Choose any edge subset $T$ which is a spanning tree in both $G$ and $G'$, and put $S=E\setminus T$. Then $S$ is a spanning tree in $G^*$. Use as independent variables the $G'$ gradients on $T$ and the $G^*$ gradients on $S$. Each change from based vertex potentials to tree-edge gradients is invertible by multiplication along the unique rooted tree paths, over every group. Its abelianized change of basis is integral unimodular.

For $i\in T$ let $p_i$ be the signed word along the $S$ tree path in $G^*$ between the ends of $i$. For $i\in S$ take the $T$ tree path in $G'$ instead. A loop gives the empty path. Orient the paths from the tail to the head of the relevant directed edge. The common-gradient equations are now the $e$ equations on the $e$ independent edge variables $x_i$

~~~
x_i p_i(x)⁻¹ = 1  (one equation per edge i).
~~~

Inverting the original difference equation for $i\in S$ gives this convention without changing its identity fibre. Its exponent determinant thus agrees with $\det M$ up to sign. Draw a dependency arc $j\to i$ whenever $p_i$ uses $x_j$. Order the strongly connected components so every dependency goes from the same or an earlier component to a later one. All variables and their own pivot equations have the same index set, so the diagonal systems are square and the exponent matrix is block triangular. If the total determinant is nonzero, every diagonal determinant is nonzero. For total determinant of absolute value one every diagonal determinant has absolute value one.

Choose an arbitrary compact connected Lie group $K$. Fix any solution to a downward-closed collection of blocks. In the next block regard its earlier values as coefficients. Its own square word map has nonzero degree by the preceding theorem and therefore takes the prescribed identity value. Repeating gives an extension of the initially prescribed solution to the full homogeneous system. Solutions can also be extended to arbitrary prescribed targets in the later blocks. The extending group here is the chosen compact connected Lie group.

It follows that on a three-sphere, the homogeneous presentation of **every individual block**, with its external variables set to one, has no nontrivial finite quotient. Otherwise embed a nontrivial finite image into the unitary group of its regular representation. Take all earlier variables equal to one, choose the indicated nontrivial solution on that block, and use degree to extend through the remaining blocks. The resulting nontrivial unitary common gradient would contradict simple connectivity. The same argument works directly for solutions into any compact connected Lie group. It also applies to the full presentation on any downward-closed collection of blocks with external dependencies absent.

This conclusion holds for every common spanning tree of every native fan/path choice in the theorem. It uses the global nonabelian sphere condition. The diagonal presentations have not been identified as manifold groups, so no residual-finiteness or triviality conclusion for the abstract block groups is implicit. A bound on the number of allowed edge registrations still requires additional geometric or combinatorial information.
