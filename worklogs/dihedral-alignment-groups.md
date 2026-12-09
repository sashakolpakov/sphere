# Full groups of the dihedral alignment family

6 December 2026. This calculates one proposed permutation enrichment family. It is not an upper bound for sphere triangulations or for unrestricted compatible three-map alignments.

The geometric construction and compatible rotations are in [the construction note](fixed-link-dihedral-alignments.md). Its full group is
\[
 Q(g,\tau)=\langle x_i\ (i\in I)\mid
             x_{g i}=x_{\tau i}x_i\ (i\in I)\rangle.
\]
In this note assume
\[
 g^2=1,\qquad g\tau g=\tau^{-1}.
\]
Fixed points of \(g\) are allowed. The presentation is a free product over the orbits of \(\langle g,\tau\rangle\), since distinct orbits use disjoint generators and relators.

## Exact calculation on each orbit

An orbit consists of either two distinct \(\tau\)-cycles interchanged by \(g\), or one \(\tau\)-cycle preserved by \(g\). Write their common length as \(m\).

For two cycles choose an index \(i\), put
\(a_j=x_{\tau^j i}\) and \(b_j=x_{\tau^j g i}\), with indices modulo \(m\). The relations on the first cycle eliminate the second:
\[
 b_{-j}=a_{j+1}a_j.
\]
The relations on the second cycle then become precisely
\[
 a_{j-1}a_{j+1}a_j=1,
 \qquad a_{j+1}=a_{j-1}^{-1}a_j^{-1}.
\]
Starting with \(a_0=u,a_1=v\), the sequence is
\[
 u,\ v,\ u^{-1}v^{-1},\ u,\ v,\ u^{-1}v^{-1},\ldots.
\]
These substitutions are reversible eliminations of the displayed presentation. If \(3\mid m\), periodicity modulo \(m\) adds no relation, giving \(F_2\). If \(3\nmid m\), periodicity identifies the three displayed values, giving \(u=v\) and \(u^3=1\). The group is then \(C_3\).

For one cycle write \(g i=\tau^s i\). It is obtained from the two-cycle calculation by adding
\[
 b_j=a_{j+s}.
\]
Equivalently impose \(a_{s-j}=a_{j+1}a_j\). If \(3\nmid m\), the preceding cyclic group has all \(a_j=u\), and this additional relation says \(u=u^2\); the group is trivial. If \(3\mid m\), evaluate the three possible residues of \(s\). For \(s=0\), the additional relations are equivalent to \(v=1\); for \(s=1\), to \(u=1\); and for \(s=2\), to \(v=u^{-1}\). Each case gives exactly \(\mathbb Z\).

Thus the complete list of free factors is

| Orbit of the dihedral permutation action | \(3\mid m\) | \(3\nmid m\) |
| --- | --- | --- |
| Two interchanged \(\tau\)-cycles of length \(m\) | \(F_2\) | \(C_3\) |
| One self-reversed \(\tau\)-cycle of length \(m\) | \(\mathbb Z\) | trivial |

In particular the size-six regular \(S_3\) orbit contributes \(F_2\), and the size-three transitive orbit contributes \(\mathbb Z\). No replacement of the full group by its abelianization or finite permutation image occurs here.

## Fixed involutive link data leave at most one finite-group completion

In the construction, let
\[
 k=\tau^2g\tau^{-1}.
\]
If both \(g\) and \(k\) are involutions, the equation \(k^2=1\) gives \(g\tau g=\tau^{-1}\). Consequently
\[
 k=\tau^3g,\qquad \pi:=kg=\tau^3.
\]
Fix \(g,k\), hence fix \(\pi\). By the preceding full-group calculation, finite \(Q(g,\tau)\) requires that no \(\tau\)-cycle length be divisible by three. On a cycle of any other length \(m\), cubing leaves its support unchanged and the cube root is unique: it is the \(r\)-th power of that \(\pi\)-cycle, where \(3r\equiv1\pmod m\). Therefore there is at most one completion \(\tau\) with finite full group. If \(\pi\) has a cycle length divisible by three, there is none.

This is only a necessary uniqueness statement: the unique cyclewise candidate still has to meet the prescribed equations and planar rotations. Even when it does, its full group is a free product of \(C_3\)'s; it is finite only with at most one nontrivial factor, and trivial only with none.

The usual large family of cube roots groups three equal \(\pi\)-cycles into one \(\tau\)-cycle. That cycle has length divisible by three and supplies a free factor in the table above. Thus the apparent factorial freedom in this particular fixed-link construction is precisely accompanied by nontrivial free factors. To continue the enrichment search one must change these hypotheses, for example by allowing genuinely noninvolutive compatible link data or by a compensated change preserving the parameter record.

## Count in the regular six-point example

Let \(d=6\ell\), fix \(g\) as \(3\ell\) adjacent transpositions, and take \(k=g\). Partition those transpositions into \(\ell\) unordered triples and choose a regular \(S_3\) action within each triple. The choices per triple are bounded above and below by positive absolute constants. The number of named parameters is therefore
\[
 \frac{(3\ell)!}{(3!)^\ell\ell!}\exp(O(\ell)),
 \qquad \log P_\ell=2\ell\log\ell+O(\ell).
\]
Their full group is \(F_{2\ell}\). This does not yield sphere parameters. It also matches the leading entropy of the general inverse to \(2\ell\) monotone handle removals at linear size; subtracting that inverse gives no superexponential lower bound. A smaller inverse for a specified record-preserving reduction would have to be proved separately. [Handle-return count](one-colour-sphere-switch-action.md)
