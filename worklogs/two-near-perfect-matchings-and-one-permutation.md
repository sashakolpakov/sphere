# Two near-perfect matchings and one permutation

Use the [two-involution test](two-involutions-and-their-conjugator-in-the-flag-mother.md)
for the flag mother, multiplying permutations rightmost first.
On \(n=2m+1\) names fix involutions B,R with one fixed point
each and BR full. They give an alternating path, uniquely named
from the fixed point of R. Vary an arbitrary permutation J. Put
\[
              P=J^{-1}R J^{-1},\qquad P'=J P J^{-1}=R J^{-2}.
\]
Require precisely the following tests.
\[
 \begin{gathered}
             c(PB)+c(P'B)=n+1,                                     \tag{1}\\
 \left\langle w_i\ \middle|\ w_{Bi}=w_i,\quad
          \prod_{j\text{ along }O} w_{J j} w_j=1
                    \text{ for each R cycle }O\right\rangle
                       \simeq C_2 .                                 \tag{2}
 \end{gathered}
\]
Here c counts cycles, including singletons. Each letter in (2)
has one occurrence for each of the two positions i and Ji in
the site list, before imposing B equalities. No pin remains.

The count of J in these names is at most
\[
                        384(2n)^3 S_{8n}.
\]

## The action and the rotations

On \(2n\) sites define
\[
\begin{aligned}
       N(+i)&=-i, & N(-i)&=+i,\\
       K(+i)&=+(J B J^{-1})i, & K(-i)&=-B i,\\
       D(+i)&=-J P i, & D(-i)&=+J i .
\end{aligned}
\]
Consequently \(N'=DND^{-1}\) sends \(+i\) to \(-P'i\), and
\[
 G=N K N'=(B P',\ J B P^{-1}J^{-1}),\qquad F=GD=NKDN .
\]
Thus (1) gives \(c(K)=c(G)=n+1\). The restrictions of \(D^2\)
and \((KD)^2\) to negatives are R and BRB respectively. Hence
\(c(D)+c(F)=n+1\), and \(K,D\) act transitively since B,R
do so and D exchanges signs.

## Exact group calculation

Use temporarily one pin on a negative site, with a constant on
K cycles. Write \(a_{+i}=\alpha_i, a_{-i}=v_i\),
\(u_i=\alpha_{Ji}\), and \(w_i=u_i^{-1}v_i\). Both u and v
are B-constant, equivalently w and v are. The equations
\[
             a_i^{-1} a_{Di}=a_{Ni}^{-1} a_{DNi}
\]
at the negative sites give
\[
          v_i^{-1}u_i=u_{J^{-1}i}^{-1} v_{JPi}.
\]
Substitution of \(i=Jj\) gives
\[
                 u_j=v_{Rj} w_{Jj},\qquad
                 v_j=v_{Rj} w_{Jj} w_j.
\]
After collapsing each B pair, the R pairs form a tree on the
remaining v variables. One equation for each R pair therefore
determines all v uniquely from w and the pin. The other equation
gives the ordered product in (2) for that pair, and the R singleton
gives its own product. Conversely these substitutions reconstruct
every original variable over any group. This proves the isomorphism
without requiring the other connectivity conditions in advance.

## Why no further connectivity tests are needed

The pinned system has n letters and n rows, so its rational matrix
has full rank by (2). A different joint orbit of \(K,N,N'\) from
the one containing the pin would support a nonzero solution by
taking its indicator. Indeed subtracting the values at the two
ends of either matching gives zero. Thus \(o(K,N,N')=1\).

For the remaining transitivity take any rational h invariant under
G and D. Set \(z_i=h_i-h_{Ni}\), which is anti-invariant under N.
Since \(DND^{-1}=N'\) and \(GN'=NK\),
\[
                 z_{D^{-1}i}=h_i-h_{N'i}=h_i-h_{NKi}.
\]
Hence z and its translate by \(D^{-1}\) have the same sum on each
K cycle. For any K-constant values a we get
\[
                    \sum_i z_i(a_i-a_{Di})=0.
\]
Grouping by N pairs gives a rational left dependence of the n
rows unless z vanishes. Thus h is N-invariant, and consequently
also invariant under \(N'\) and K. By transitivity of K,D it is
constant. This proves transitivity of G,D and thus of F,D. All
hypotheses of the two-involution test are now verified.

The two sign classes are recovered up to interchange because K
preserves them, N and \(N'\) exchange them, and the joint action
is transitive. For either sign choice recover B and R on negatives
using K and \(D^2\), name the path from the R-fixed end, and
name positives by N. Read J from D on negatives. Thus each
simultaneous class gives at most two choices of J. Apply the
[order-two transfer](a-matching-between-two-plane-registrations-with-an-order-two-quotient.md)
to obtain the bound.

## One explicit family

Index the path by \(0,\ldots,2m\), with R fixing 0. The reflection
\(J i=2m-i\) gives \(P=B, P'=R\), hence (1). Write
\(x_j=w_{2j}\) for \(0\le j\le m\). The R singleton gives
\(x_m=x_0^{-1}\), and its j-th pair gives
\[
                   x_{m-j} x_{j-1} x_{m-j} x_j=1
                         \qquad (1\le j\le m).
\]
Solve inward from the two ends. Given
\(x_l=x_0, x_{m-l}=x_0^{-1}\), the row \(j=m-l\)
gives \(x_{m-l-1}=x_0^{-1}\). Then the row \(j=l+1\)
gives \(x_{l+1}=x_0\). Stop when the two values meet, meaning
use only the first step if the gap was one. In both cases this
gives \(x_0^2=1\) and determines all letters. For \(m=0\) the
singleton already gives the square relation. Taking all letters
equal to a common involution verifies (2).

[Checks](verify_paired_orbits.py) test the rotations and compare
the signed group words by literal free elimination.
