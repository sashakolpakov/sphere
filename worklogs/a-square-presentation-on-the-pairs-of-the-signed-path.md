# A square presentation on the pairs of the signed path

Use the notation of [the signed permutation test in the flag mother](one-signed-permutation-of-the-pairs-of-a-path.md). The final presentation below has one letter and one relation per pair of the fixed path. Any spanning tree of an explicit incidence graph can be used for the deletions.

## Nonabelian propagation around the signed permutation

The group test (2) admits an equivalent version with only one retained
pair condition per cycle of \(\bar p\), after imposing a transport equation.
This equivalence does not require the numerical plane conditions. Use
\(E=pL\), so \(D=E^{-3}\) and \(g=E^3 f E^{-3}\).
Take x inverted by f and pinned at its fixed site, and z constant on S
cycles. Define
\[
                v_i=x_{p^2i}x_{pi}x_i z_{fi}.
\]
Then the additional conditions on x and t in (2) are equivalent, over
**every group**, to the following conditions.

* At every site impose
  \[
                    x_{E^3 i}=z_i^{-1} x_i z_{fi}.                \tag{6}
  \]
* At the L-fixed site j impose \(v_j=1\). For each cycle of
  \(\bar p\), choose one endpoint i of any one of its pairs
  and impose \(v_{L i}=v_i^{-1}\).

Indeed \(z_{fi}=z_{p^{-1}i}\) since \(S=p^{-1}f\), so
\[
 t_{pLi}^{-1}t_{pi}^{-1}
 =x_i z_{fi}\, x_{p^2Li}x_{pLi}x_{Li}z_{fLi}\, x_{p^2i}x_{pi}.
\]
Rotating the first two factors to the end gives \(v_{Li}v_i\).
At the fixed site \(t_j^{-1}=x_j z_j x_j^2\) is cyclically equivalent
to \(v_j=x_j^3 z_j\). Thus the full t test is the full inversion
and pinning test for v.

Write \(h_i=z_i^{-1}x_i z_{fi}\) and \(k_i=x_{E^3 i}\). The identity
\[
                 v_{pi}=k_{Li} v_i h_i^{-1}                     \tag{7}
\]
is unconditional. Indeed \(k_{Li}=x_{p^3 i}\), and cancellation of
\(z_{fi}^{-1}x_i^{-1}\) against the end of v gives
\(x_{p^3 i}x_{p^2 i}x_{p i}z_i\), as \(z_{fpi}=z_i\).
Now h is inverted by f and pinned. The corresponding conditions
on k are precisely inversion of x by g and its pin. Under the
full v test, (7) at both ends gives
\[
        k_i=v_{Ei} h_{Li}v_i,\qquad
        k_{Li}=v_{Ei}^{-1}h_i v_i^{-1}.
\]
Consequently \(h_i=k_i\) holds if and only if \(h_{Li}=k_{Li}\).
It also propagates along f, starting at the f-fixed site, so the
path forces (6) everywhere.

Conversely (6) gives the k test. By (7), now
\(v_{pi}=h_{Li}v_i h_i^{-1}\) and
\(v_{pLi}=h_i v_{Li}h_{Li}^{-1}\). Thus inversion across an L pair
propagates to its p image. The retained conditions give the full
v test, proving both directions.

For instance (6) can be read as
\(z_i=x_i z_{p^{-1} i}x_{p^3 Li}^{-1}\). Along a p cycle
\((i_0,\ldots,i_{b-1})\) this determines all z from one starting
value. With \(i_b=i_0\), consistency at \(i_0\) requires
\[
 z_{i_0}\,(x_{p^3 L i_b}\cdots x_{p^3 L i_1})\,z_{i_0}^{-1}
              =x_{i_b}\cdots x_{i_1}.
\]
The S-constancy and retained v tests still have to be enforced.

## Integration from one letter per pair

Write $m=2n+1$. Start with $n$ free letters, specified as a list $a$
with $a_{Li}=a_i^{-1}$ and $a_j=1$ at the $L$-fixed site. Compute
$x$ by starting at the $f$-fixed site with value one and walking
the alternating path, using
$$
              x_{fi}=x_i^{-1},\qquad
              x_{Li}=a_{pi}^{-1}x_i a_i.                         \tag{8}
$$
The second rule agrees in both directions since $p$ commutes with $L$.
At $j$ it imposes nothing since $pj=j$. Define
$$
     z_{p^{-1}i}=a_i x_{Li}^{-1}x_{pLi}^{-1}x_{p^2Li}^{-1},
     \qquad y_i=x_{E^3i}.
$$
For now the **only** relators are
$$
                         z_{S i}=z_i.                            \tag{9}
$$

Indeed (8) gives $a_{pi}=x_i a_i x_{Li}^{-1}$. Taking one step
and three steps respectively gives the two identities
$$
      z_i=x_i z_{p^{-1}i} y_i^{-1},\qquad
      a_{p^3i}=x_{p^2i}x_{pi}x_i z_{p^{-1}i}.                   \tag{10}
$$
Both hold as free words. When (9) holds, $z_{p^{-1}i}=z_{fi}$.
The first identity in (10) is then (6), and the second says
$v_i=a_{p^3i}$. Thus all the required conditions hold.

Conversely start with a solution of the original test and put
$a_i=v_{p^{-3}i}$. The recurrence (7) with $k=h$ gives
$a_{pi}=x_i a_i x_{Li}^{-1}$. Hence (8) recovers the original
$x$, and the second identity in (10) recovers the original $z$.
The two constructions are inverse over every group.

## Deleting a spanning tree

Use the numerical conditions on $S,T$ here. Make a bipartite graph
with the $S$ cycles on the left and the joint orbits of $f,g$ on
the right. Edge $i$ goes from the cycle containing $i$ to the orbit
containing $E^3i$. Conjugating the left list by $E^3$ replaces it
by the $T$ cycles in those same right-hand coordinates. The graph
is connected since $\langle T,fg\rangle=\langle T,S\rangle$
is transitive. The number of vertices is
$$
                  c(S)+\tfrac12(c(R)+1)=n+2,
$$
using the alternating path and circuits of $f,g$ and the plane count.
Thus the complement of a spanning tree has exactly $n$ edges.

**Retain (9) just on that complement.** At a left vertex the last
missing equality follows by transitivity of equality. For a right
vertex take its orbit in the original indices, namely
$P=E^{-3}\Omega$ where $\Omega$ is an $f,g$ orbit. It is a union
of $f$ cycles. By (10) the equation on edge $i$ reads
$$
                       z_i=x_i z_{fi}y_{fi}.                      \tag{11}
$$
For a two-cycle of $f$ the two equations together force
$y_i=y_{fi}^{-1}$, and in the presence of this inversion either
one implies the other. At an $f$-fixed site the equation just
says $y_i=1$. In terms of $x$ these inversion and pin conditions
are exactly those of $g$ in $\Omega$.

Suppose only one equation in $P$ is unknown. All $g$ conditions in
$\Omega$ except possibly one are now true. But $x$ already satisfies
all the $f$ conditions, so traversing the alternating circuit forces
the last inversion. On the path, propagation from its pinned $f$
end and from the $g$ end if that pin is known gives the same conclusion.
If it is the $g$ pin itself that is missing, propagation from the
$f$ end gives it. A common fixed site causes no exception. Thus (11)
holds at the remaining slot. Stripping leaves of the deleted tree
now proves every omitted relation.

## A determinant test independent of the tree

Let $B$ be the $m$ by $n$ matrix whose rows are the exponent sums of
$z_{S i}z_i^{-1}$ on the $n$ letters. The columns are integral
circulations for the orientation from left to right. The sums on
the left telescope. On each $P$, equation (10) expresses a row as
$x_i+z_{fi}+y_{fi}-z_i$ in additive notation, whose sum is zero
since $x$ sums to zero on both $P$ and $\Omega$.

Let $\kappa$ be the number of spanning trees of the graph, with
parallel edges distinguished. For the matrix $B_0$ on the
complement of any one tree,
$$
                        \det(B^t B)=\kappa\,\det(B_0)^2.
$$
Indeed restriction to the complement of a tree is an integral
isomorphism from the circulation lattice onto $\mathbb Z^n$, by
successively balancing leaves. Thus all these minors have the same
absolute value. All others vanish, since the omitted edges contain a
cycle supporting a nonzero circulation. Apply Cauchy–Binet.
In particular trivial abelianization is equivalent to
$\det(B^t B)=\kappa$. The full test still uses the ordered equations.

[Checks](verify_three_strip_appendix.py) compare the group tests,
the free word formulas and the complementary minors.
