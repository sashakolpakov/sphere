# The sphere census and subgroup symmetries give a rate above 7.41124

For unlabelled, unoriented generalized triangulations of the three-sphere counted by tetrahedra,
\[
                       \lim_{n\to\infty} S_n^{1/n}>7.41124300287 .
\]
This is a lower bound on the all-size growth rate from finite inventories. The argument uses marked sphere words and positive coefficients throughout. [Word injection](two-pillows-for-flagged-sphere-words.md) · [Existence of the extended exact-size limit](../sphere-growth-alternatives.md)

## Turning unlabelled census counts into flagged letters

Let \(S\) be the census count at one fixed size \(n\) and on a fixed set of vertex counts. Let \(O\) count oriented isomorphism classes in the same stock and \(b\) count classes with an ordered tetrahedron distinguished. An oriented class with orientation-preserving automorphism group of order \(a\) contributes \(12n/a\) flags compatible with its orientation. Forgetting the orientation of such a flag is bijective onto the unrestricted flagged stock, since the flag chooses an orientation. Thus
\[
       24nS-b=(12nO-b)+12n(2S-O).
\]
The first summand is the total contribution of the nonidentity orientation-preserving symmetries. Indeed each oriented class contributes \(12n(a-1)/a\). These are exactly the nonidentity orders in the cyclic subgroup-count columns. The integer \(2S-O\) in the second summand counts classes fixed by orientation reversal. Both errors are additive, nonnegative and bounded above by the corresponding *ambient* errors, including all connected orientable face tables at the same sizes and vertex counts. This gives a lower bound on the sphere flags without any assumption of asymmetry. [Cyclic and mirror census conventions and checks](../verify_cyclic_counts.py) · [Subgroup enumeration](../subgroup-enumeration.md)

| Tetrahedra | Vertices allowed | Unlabelled spheres | Ambient preserving error | Ambient reversing error | Lower bound on sphere flags |
| ---: | --- | ---: | ---: | ---: | ---: |
| 8 | all | 3,185,275 | 16,428,901 | 3,269,760 | 591,874,139 |
| 9 | all | 43,461,431 | 91,704,351 | 19,510,092 | 9,276,454,653 |
| 10 | one | 391,515,746 | 311,930,532 | 43,642,080 | 93,608,206,428 |

At ten tetrahedra the one-vertex count is the difference of the two published cumulative counts, \(422{,}533{,}279-31{,}017{,}533\). Through seven tetrahedra the completed local census counts flags directly. In ascending sizes the counts are \(15,79,1233,13237,198214,2702239,40739444\). [Burton, Table 1](https://arxiv.org/pdf/1011.4169#page=6) · [Burton and He, §1.2](https://arxiv.org/pdf/2303.06321#page=3) · [Local census and counting convention](sphere-census-independent-review.md)

## Using the letters recursively

Write \(B(z)=\sum b_nz^n\), \(a=6z^4\). The sphere word construction gives a series of unused flags \(E=B-aB/(1-aB)\) with nonnegative coefficients. For \(0<z<R=\operatorname{rad}B\), where \(aB<1\), set \(y=1-aB\). Then
\[
 E=1+1/a-y/a-1/y\ \le\ (1/\sqrt a-1)^2.
\]
The same upper bound at a positive \(R\) follows from below. Hence for a candidate \(q>6^{1/4}\), any certified residual polynomial \(E_0\le E\) with \(E_0(1/q)>(q^2/\sqrt6-1)^2\) forces \(R<1/q\).

A word of length two requires at least ten tetrahedra. Through size nine the only used flags in degree \(n\) for this word construction are the \(6b_{n-4}\) single-letter flags, with zero contribution for \(n\le4\). At size ten the one-vertex stock consists entirely of unused flags, since every assembled word retains three distinct seam vertices. Thus the coefficients of one valid \(E_0\), in degrees one through ten, are
\[
 15,\ 79,\ 1233,\ 13237,\ 198124,\ 2701765,\ 40732046,\
 591794717,\ 9275265369,\ 93608206428 .
\]
At \(q=7.41124300287\) the strict test holds in exact rational arithmetic. The test compares \(1+a-aE_0\) to \(2\sqrt a\) using the sign and a squared rational comparison. A fixed finite library produces a fixed lower rate. The unrestricted problem requires certificates for arbitrarily large bases. [Executable rational certificate and input tables](verify_slit_word_census_rate.py)
