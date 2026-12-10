# How much position information does one punctured donor cost?

Let the size of a rooted four-colour sphere atom be its number of black chambers. Use the single size-four donor with rows \((0123,0231,1032,2301)\) and black cap 1. Its puncture contains seven tetrahedra. The rooted reduction deletes occurrences of this puncture away from the root, including occurrences exposed by earlier deletions. Write \(B_0\) for the series of reduced atoms and \(B(t,u)\) for all rooted atoms, with \(t\) marking size and \(u\) marking the number deleted. Let \(V\) be the radius of \(B_0\) and \(R(u)\) the radius in \(t\). [Unique reduction and explicit donor](odd-four-edge-cuts-and-recursive-chamber-replacements.md#the-inverse-at-arbitrary-depth)

Assume for the argument that \(R(1)>0\). Then \(V>0\) because the reduced atoms are a subset of all atoms. All Hamiltonian hosts avoid the punctured donor, giving \(V\le v_0=(16/\pi-4)^2/16<0.0746599\). Under this assumption we obtain the **exact radius**
\[
                      R(u)=V(1-uV^3)^2
                \qquad (0<u<1/(7V^3)).
\]
Indeed a single-site record has series \(D=1+ut^3D^7\) and the whole record has series \(B=B_0(tD^2)/D\). In the parameter \(v=tD^2\) these equations give \(D=(1-uv^3)^{-1}\) and \(t=v(1-uv^3)^2\). Its derivative is \((1-uv^3)(1-7uv^3)>0\) through \(V\). On the positive real branch up to this point the slot series converges, by iteration from 1 bounded by the displayed solution. Thus the positive host sum converges for \(v<V\). It diverges for \(v>V\) sufficiently close to \(V\), where the same slot branch exists. This proves the formula without any assumption about convergence at the endpoints. [Hamiltonian radius](four-colour-meandric-atom-enrichment.md#evaluating-the-radius)

## Density on any family attaining the full rate

Let \(b_{m,\ell}\) be the number with \(m\) black chambers and \(\ell\) deletions. Their exponential rate \(1/R(1)\) can only be attained with \(\ell/m\) approaching
\[
            \theta=-R'(1)/R(1)=\frac{2V^3}{1-V^3}<\frac1{1200}.
\]
Precisely, for every fixed \(\delta>0\) the count outside \(|\ell/m-\theta|<\delta\) has strictly smaller upper exponential rate. To bound the upper tail \(\ell\ge m(\theta+\delta)\), use \(u>1\) and bound its rate by \(u^{-(\theta+\delta)}/R(u)\). Its logarithm has derivative \(-\delta\) in \(\log u\) at 1. For the lower tail take \(u<1\) and use the threshold \(\theta-\delta\), which gives derivative \(+\delta\). Both bounds improve strictly on \(1/R(1)\). This assertion applies along subsequences attaining the upper rate and requires no estimate for the total count at other sizes. In particular the previous sufficient density of one deletion per 473 pairs is exponentially rare under the finite-rate assumption. [Earlier inverse-budget argument](odd-four-edge-cuts-and-recursive-chamber-replacements.md#quantifying-the-inverse-loss)

## Any fixed saving per deleted occurrence would suffice

For a reduced host of size \(r\ge1\) the exact number of positional records with \(\ell\) insertions is
\[
 F(r,\ell)=\frac{2r-1}{2r-1+7\ell}\binom{2r-1+7\ell}{\ell},
                  \qquad m=r+3\ell .
\]
Suppose inputs of full upper exponential rate can be assigned an integer \(\ell\) with \(r=m-3\ell\ge1\) and encoded into reduced atoms of size at most \(r+o(m)\). Suppose each output has at most
\[
                          e^{o(m)}u^\ell F(r,\ell)
\]
preimages at each \((m,\ell)\), uniformly, for some fixed \(0<u<1\). **This would imply superexponential sphere growth.** For example the saving may be one bit per hundred insertions. The count \(\ell\) in this criterion is an encoding parameter and need not be the actual number of original occurrences.

To prove it, take \(a<V\) close enough to \(V\) that \(a(1-ua^3)^2>R(1)\), using the strict marked-radius difference at \(u<1\). Since \(a<1\), the number of reduced outputs of size at most \(r+o(m)\) is at most \(B_0(a)a^{-r}e^{o(m)}\). The proposed total input count in each degree is therefore bounded by \(e^{o(m)}\) times the coefficient of the positive series
\[
       \sum_{r\ge1,\,\ell\ge0}a^{-r}F(r,\ell)u^\ell t^{r+3\ell}
             =D(t,u)^{-1}\sum_{r\ge1}\left(tD(t,u)^2/a\right)^r .
\]
It converges at each positive \(t<a(1-ua^3)^2\), contradicting the assumed full rate. Hence \(R(1)=0\). Root and colour markings have only polynomial multiplicity on the corresponding unlabelled spheres. [Transfer to general sphere triangulations](odd-four-edge-cuts-and-recursive-chamber-replacements.md#a-sufficient-condition-involving-one-seven-tetrahedron-ball)

Simple erasure realizes every one of the \(F(r,\ell)\) choices at each reduced host. At exact sizes a change in the order of listing these same records gives no saving. The outstanding construction must preserve additional position information in the output or find an appropriate full-rate subfamily. The [commuting replacements](one-shore-traces-for-odd-cut-replacements.md) preserve their own positions in an enlarged atom. The marked-radius calculation specifies the smaller output and the inverse multiplicity that a compression of those positions would have to achieve.
