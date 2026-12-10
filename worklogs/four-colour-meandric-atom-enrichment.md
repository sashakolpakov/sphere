# A sphere family with exponential rate above 4.63755 per tetrahedron

Let \(S_N\) count unlabelled generalized triangulations of \(S^3\) on \(N\) tetrahedra. The following explicit construction gives
\[
                      \liminf_{N\to\infty} S_N^{1/N}
                         \ >\ 4.63755491315 .
\]
It uses infinitely many sphere atoms with a Hamiltonian colour pair, all sphere atoms through five sheets, and 12,204 additional rooted, colour-named six-sheet atoms from the pure-triple census. Gluing these recursively supplies a count at every sufficiently large size. The original stock is evaluated first. The [six-sheet enrichment](#adding-the-six-sheet-atoms) gives the stated bound.

The [full six-pair census and recursive chamber replacements](odd-four-edge-cuts-and-recursive-chamber-replacements.md) subsequently raise the lower bound to 4.7195734814696.

## Atom stock

Let \(i_j,m_j\) be the numbers of irreducible meandric systems and connected meanders of order \(j\), respectively. For \(j\ge2\) the exact count of rooted, colour-named sphere atoms having at least one Hamiltonian colour pair is \(a_j=6i_j-3m_j-3\). The interval-cut proof, incidence weighting and independent checks through \(j=9\) are in the [Hamiltonian atom count](hamiltonian-pair-atom-counts-and-interval-criterion.md). The inequality \(m_j\le i_j\) consequently supplies at least \(3i_j-3\) actual choices for every \(j\ge2\). There is one one-sheet atom.

Write \(I(t)=\sum_{j\ge1}i_jt^j\). Select an arbitrary fixed canonical subset of size \(3i_j-3\) at \(j\ge10\), use all \(a_j\) for \(6\le j\le9\), and take all rooted sphere atoms through \(j=5\). These last counts come from [independent exhaustive sphere recognition](verify_all_colour_sphere_atom_series.py). The resulting stock is
\[
 H(t)=3I(t)-2t-\frac{3t^2}{1-t}
       +3\sum_{j=2}^{9}(i_j-m_j)t^j +110t^4+2910t^5 .
\]
The last two positive differences are \(257-147\) and \(4053-1143\). The rooted closure, with its empty choice included, has exact series \(W(x)=1+H(xW(x)^4)\) by the [all-colour decomposition](four-colour-sphere-atom-series-and-the-radius-gap.md).

## Evaluating the radius

Put \(F(x)=\sum_{j\ge0}\mathrm{Cat}(j)^2x^j\). Its noncrossing moment-cumulant relation is \(F(x)=1+I(x F(x)^2)\). The cumulants are precisely the irreducible meandric systems under the interval convention used here. [Nica, Theorem 1.2](https://doi.org/10.1142/S0219025716500119)

At \(r=1/16\), the Catalan-square boundary values are \(F_0=16/\pi-4\) and \(d=rF'(r)=4-12/\pi\). An elementary beta-integral and telescoping proof is given in the [two-colour calculation](canonical-bc-sphere-atoms-and-recursive-growth.md#radius-and-the-numerical-constant). Thus
\[
 R=rF_0^2,\qquad I(R)=F_0-1,\qquad RI'(R)=\frac{d}{1+2d/F_0}.
\]
Indeed the nonnegative composition bounds the radius of \(I\) from below by \(R\). If \(I\) were analytic at \(R\), the inequality \(2RI'(R)/F_0<1\) and the implicit-function theorem would continue \(F\) through its positive singularity \(r\). Thus \(I\), and hence \(H\), have radius \(R\).

Substituting the tabulated integers gives \(H(R)=0.1235936139978\ldots\), \(RH'(R)=0.2791282397974\ldots\), and \(4RH'(R)/(1+H(R))=0.9936982066113\ldots<1\). The ratio \(tH'(t)/(1+H(t))\) increases on \((0,R)\) because its logarithmic derivative with respect to \(t\), in the sense \(t\,d/dt\) applied to the ratio, is the variance of the exponents weighted by \([t^j](1+H)t^j\). Hence \(x=t/(1+H(t))^4\) is strictly increasing to \(\rho=R/(1+H(R))^4\), with positive endpoint derivative. Its inverse determines \(W\) analytically below \(\rho\). Analyticity of \(W\) at \(\rho\) would analytically invert \(t=xW(x)^4\) there and continue \(H\) past its positive singularity. Thus the radius is exactly \(\rho\).

The one-sheet root with two ordered child slots injects each pair of rooted objects of sizes \(a,b\) into size \(a+b+1\). This gives \(w_{a+b+1}\ge w_aw_b\); the shifted supermultiplicativity and positivity imply a growth limit \(1/\rho\). A tetrahedron count of \(2n\) loses at most \(48n\) rooted colour readings upon unmarking, since a colouring propagates from a named tetrahedron. One stellar subdivision takes \(2n\) to \(2n+3\), with only polynomial ambiguity in the inverse choice. The resulting lower rate per tetrahedron at both parities is \((1+H(R))^2/\sqrt{R}\).

The decimal comparison can be certified with rational arithmetic. Enclose \(\pi\) between \(3141592653589793238/10^{18}\) and \(3141592653589793239/10^{18}\). Propagate the two endpoints through \(F_0,d,R\) with outward bounds, using the opposite endpoint for each subtracted quantity and the lower positive endpoint for an upper quotient. For the weighted derivative of \(3t^2/(1-t)\) use \(3t^2(2-t)/(1-t)^2\), which is increasing. For the final rate use \(4(1+H)^2/F_0\). The resulting rational endpoints lie strictly inside \((0.99369820,0.99369822)\) for the implicit slope and \((4.620351020,4.620351021)\) for the rate. Its square exceeds 21. In the [size-saving recoding criterion](sphere-atomization-and-the-strict-radius-gap.md), this permits up to \(21^\ell\exp(o(n))\) preimages when the output saves one black chamber for each of \(\ell\) recorded cuts.

## Independent words review

The stock coefficients agree with the exact Hamilton-pair weighting, including the low-degree replacements. Nica's Theorem 1.2 and its proper-interval convention were checked directly in [the primary preprint](https://arxiv.org/pdf/1506.01345). The moment-cumulant composition, boundary differentiation and positive-radius argument have the stated exponents. The monotonicity assertion is exactly the variance identity for the distribution with generating function 1+H.

An independent calculation using Fraction arithmetic and the displayed rational enclosure of pi gave slope endpoints 0.9936982066113644558 and 0.9936982066113644743, and rate endpoints 4.6203510207143769541 and 4.6203510207143770070. Both claimed decimal intervals and the strict inequality rate squared >21 were asserted exactly. The atom-enumeration code's rooted canonicalization and physical cut test were also reviewed; no additional brute enumeration was run for this audit.

The [cut reduction in permutation coordinates](cyclic-four-edge-cuts-and-the-sphere-registration-clock.md#a-test-directly-on-the-subgroups-coset-action) gives a complementary target for going beyond this finite constant.

## Adding the six-sheet atoms

The [pure-triple census](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#census-after-forgetting-the-sheet-names) gives 730 distinct sphere triangulations on twelve tetrahedra. For each four-colour graph in the census, retain it if it has no two-edge cut and no pair of colours whose alternating circuit visits every chamber. The first condition is exactly the all-colour atom condition. The second makes the new stock disjoint from the 9,789 six-sheet choices in \(H\). Both properties are invariant under renaming the colours or changing the root.

Regina recognizes 48 distinct unmarked spheres meeting both conditions. Their automorphism groups have the following orders.

| Automorphism group order | Unmarked triangulations | Rooted, colour-named choices per triangulation |
| ---: | ---: | ---: |
| 1 | 38 | 288 |
| 2 | 8 | 144 |
| 4 | 1 | 72 |
| 8 | 1 | 36 |

Indeed, any of the twelve chambers can be the black root, and each of its 24 vertex orderings propagates uniquely across all the faces. Each gives a valid global assignment since one such colouring already exists. An automorphism fixing the root with its four named vertices is the identity by the same propagation. The rooted contribution is therefore exactly \(38\cdot288+8\cdot144+72+36=12{,}204\). The combined six-sheet coefficient is 21,993. [Census with isomorphism signatures and automorphism orders](verify_pure_triple_atom_enrichment.py)

Set \(G(t)=H(t)+12{,}204t^6\). Uniqueness of the four-colour decomposition gives the rooted insertion series \(W=1+G(zW^4)\) with nonnegative coefficients. Write \(R\) for the radius of \(H\) as above. The reciprocal square root of the radius of \(W\), hence the rate per tetrahedron of this closure, is
\[
                 \beta=\min_{0<t\le R}\frac{(1+G(t))^2}{\sqrt{t}}.
\]
For a direct radius argument, a finite value of \(W(z)\) at positive \(z\) gives \(t=zW(z)^4\le R\). Conversely at \(z=t/(1+G(t))^4\), iteration of the rooted equation from 1 stays bounded by \(1+G(t)\). The growth limit and the passage to both parities of the tetrahedron count use the same injection, unmarking and stellar subdivision as for \(H\).

The minimum now occurs **inside** \((0,R)\). The sign of the derivative is the sign of
\[
   4tG'(t)-1-G(t)=-1+\sum_{j\ge1}(4j-1)[t^j]G(t)\,t^j .
\]
This function increases strictly from \(-1\) and is positive at \(R\). To bracket its unique zero use \(t=uF(u)^2\), where \(F(u)=\sum_{j\ge0}\mathrm{Cat}(j)^2u^j\) and \(0<u<1/16\). The identity \(I(t)=F(u)-1\) gives both \(G(t)\) and \(tG'(t)\) using \(F(u)\) and \(uF'(u)\). The normalized coefficients \(\mathrm{Cat}(j)^2/16^j\le(j+1)^{-3}\) bound the tails of both positive series at the two endpoints. With outward rounding the resulting enclosure is
\[
                 4.637554913153\ \le\ \beta\ \le\ 4.637554913154.
\]
Run `python3 worklogs/verify_enriched_atom_growth.py 12204 --order 8192 --bits 60` for the enclosure. Setting the additional coefficient to zero recovers the earlier rate of 4.620351020714 to twelve decimal places. [Rational rate verifier](verify_enriched_atom_growth.py)

A separate finite certificate suffices for the first five decimal places of the lower bound. Truncate \(G\) after degree 300, obtaining the polynomial \(P\) with nonnegative coefficients. The signs of \(4tP'(t)-1-P(t)\) at \(l=74288548786/10^{12}\) and \(h=74288548787/10^{12}\) are respectively negative and positive. The same radius formula and exact arithmetic give \((1+P(l))^4/h>(4.63755)^2\). All coefficients used here come from the original triangular Catalan-square recurrence and the disjoint atom counts above. This finite construction alone gives a lower bound of 4.63755.
