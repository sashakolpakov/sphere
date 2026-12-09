# Size required for reconstruction from complete vertex links

The [covering construction](logarithmic-cover-forcing.md) assigns to each simplicial triangulation $T$ a subdivision $S$ with a complete oriented vertex-link multiset $\mathcal L(S)$. At degree one, $S$ is the only connected oriented realization of that multiset. The construction also recovers the original tetrahedra of $T$ intrinsically from $S$. For spheres, a version with linear size would address the exponential enumeration problem. Such a size bound is impossible for all closed 3-manifolds simultaneously.

## Exponentially many complete spherical link lists

There is an absolute constant $C$ such that the number of unrooted oriented generalized triangulations of the 2-sphere with $f$ triangles is at most $C^f$. This is the standard exponential bound for planar maps, applied to their cubic duals. Loops and multiple edges are included. The same planar-map bound is used in the [manifold growth proof](planar-link-growth.md).

Consequently the number of multisets of such links with $F$ triangles altogether is at most $(2C)^F$. To see this, overcount by ordering the nonempty components, choose a composition $f_1+\cdots+f_k=F$, and choose the component maps. There are at most $2^{F-1}$ compositions, and each product of map counts is at most $C^F$. Orientations are already included in the component count. No labelling of the components is part of the multiset.

A closed tetrahedral triangulation on $q$ tetrahedra has $4q$ corner triangles across all its vertex links. There is therefore an absolute constant $A$ such that the total number of complete spherical link multisets for sizes at most $Q$ is at most $\exp(AQ)$, after increasing $A$ to cover small sizes.

## A sufficient route to the exponential sphere bound

Suppose every connected oriented $N$-tetrahedron triangulation $T$ of $S^3$ can be assigned a subdivision $D(T)$ of that triangulation, satisfying the following conditions for fixed constants $a,b$. In particular the output is still a closed 3-manifold triangulation and all its vertex links are spherical.

1. The number of tetrahedra of $D(T)$ is at most $aN$.
2. Its complete oriented vertex-link multiset has exactly one connected oriented realization up to combinatorial isomorphism.
3. At most $\exp(bN)$ isomorphism classes of inputs of size $N$ have the same output isomorphism class.

Then the number of sphere triangulations of size $N$ is at most
\[
                \exp(bN)\exp(AaN)=\exp(O(N)).
\]
Indeed every output is determined by one of the exponentially many link multisets of size at most $aN$, and the last condition bounds the loss when recovering the input. A canonical inverse to the construction would give multiplicity one. For this counting deduction the assignment need not be computable in polynomial time: the required properties are its output size and its recovery multiplicity.

This geometric subdivision target is a sufficient condition, not a proved equivalent formulation of the sphere-counting conjecture. The subdivision requirement matters: without a geometric or reconstruction requirement, assigning the same fixed output to every input would give a tautological converse whenever the sphere bound already holds. The existing covering construction has $O(N\log(N+2))$ size and therefore does not establish the desired exponential bound. This attains the worst-case order of the general reconstruction lower bound below.

## Why a uniform linear construction cannot work for all manifolds

Suppose an analogous reconstruction rule applies to all connected oriented closed 3-manifold triangulations of size $N$, still with at most $\exp(bN)$ inputs per output. Let $Q_N$ be its largest output size at input size $N$. The number of inputs is at most
\[
                    \exp(bN+A Q_N).
\]
The explicit manifold construction already gives at least
\[
                    \exp\bigl(\tfrac13 N\log N-O(N)\bigr)
\]
inputs for all sufficiently large $N$. It follows that
\[
                         Q_N=\Omega(N\log N).
\]
This is a worst-case lower bound for any such reconstruction scheme, with the stated multiplicity condition. It does not say that every individual manifold triangulation requires that much enlargement. [Explicit lower construction](branched-lower-bound.md)

Here the factorial lower bound counts generalized face-pairing triangulations. The obstruction also excludes a uniform linear-size rule restricted to simplicial inputs. Two barycentric subdivisions produce honest simplicial triangulations with a fixed constant times as many tetrahedra. Retaining the simplex-rank colours at the two stages reconstructs the original gluing; there are only exponentially many such colour assignments. Thus forgetting the colours leaves factorially many distinct simplicial inputs along that constant-multiple sequence of sizes, which is enough to rule out a uniform linear bound.

The global covering theorem explains the distinction relevant to the sphere problem: ordinary covers of $S^3$ contribute no connected examples of higher degree, while the entire collection of manifold triangulations has factorial growth. A linear-size reconstruction construction restricted to spheres is a meaningful open target; the preceding counting obstruction does not rule it out. Triviality of the fundamental group alone does not supply such a construction.
