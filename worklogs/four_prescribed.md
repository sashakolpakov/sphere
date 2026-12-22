# A minimum distance for the square with prescribed arrows

Use the notation of the
[prescribed-arrow comparison](one-permutation-with-prescribed-arrows-in-the-flag-mother.md).
On the fixed index set, \(A,C\) have only two- and three-cycles.
The prescribed set is \(J\), with prescribed images \(d(J)\)
belonging to transpositions of \(A\). Write \(t=v\) off \(J\)
and \(t=d\) on \(J\). The fixed coefficient pair \(Y,Z\) there
is transitive.

Any two different solutions of
\[
                t v C=A v
\]
passing even the binary test have Hamming distance at least five
as full permutations \(v\). Here the binary test asks for only
the zero solution of
\[
             x_{C^{-1}i}+x_i+\mathbf 1_{vi\notin J}x_{vi}=0.
                                                               \tag{1}
\]
This does not give a distance bound of five on the smaller set
of arrows off \(J\).

## Comparison on the changed sites

The numerical equation makes \(t\) bijective, so
\(v(J)=d(J)\). Compare \(v\) and \(vp\) at distance at most
four. Thus \(p\) preserves \(J\) setwise. Write \(p_0=p\)
off \(J\) and \(p_0=1\) on \(J\). The second prescribed
permutation is \(tp_0\). Comparing the equations gives
\[
           q:=C p C^{-1}p^{-1}=v^{-1}p_0 v .                    \tag{2}
\]
In particular \(p_0\) is even. If it is trivial, then \(p\)
commutes with \(C\) and fixes a point in each of its cycles.
Indeed the \(\ell\)-sites of a \(C\)-cycle contained in \(J\)
would be a separate coefficient orbit. Thus \(p=1\) in this case.

Otherwise \(p_0\) already moves at least three sites, so \(p\)
fixes \(J\) pointwise. Put \(S=\operatorname{supp}p\), disjoint
from \(J\). Now \(p\) is either a three-cycle or two disjoint
transpositions.

For a three-cycle the product in (2) cannot be a three-cycle.
An overlap of \(S,CS\) of size zero or one gives respectively two
disjoint three-cycles or a five-cycle. Full overlap would make
\(C\) restrict to a three-cycle on \(S\), commuting with \(p\).
For overlap two, \(S\) must consist of a whole two-cycle of \(C\)
and one other site, since \(C\) has only lengths two and three.
Writing \(p=(a\ b\ c)\) with \(Ca=b,Cb=a\), the product
\((b\ a\ Cc)(a\ c\ b)\) is two transpositions.

So let \(p\) consist of two transpositions. By (2) it commutes
with \(C p C^{-1}\) since the product of the two involutions
is itself an involution. The supports intersect in a union of
pairs for both matchings. Disjoint supports would give four
transpositions. For identical supports, \(C\) would be two
transpositions there, so would commute with \(p\), giving
\(q=1\). Thus the matchings have exactly one common pair
\(I\), and their other pairs are disjoint. Write \(F=S\setminus I\).

If \(CF=I\) then \(T=F\cup C^2 F\) is the support of \(q\),
with \(F,CF,C^2F\) disjoint. The two sites of \(F\) lie in
three-cycles. Thus \(C^{-1}T\) and \(T\) have symmetric difference
\(S\). Also \(vT=S\) by (2), disjoint from \(J\). Summing the
rows of (1) indexed by \(T\) gives a zero row, contradicting the
binary test for this square system.

## A forced pair of triples

It remains that \(CI=I\). Now \(I\) is a two-cycle of \(C\),
\(CF\) is disjoint from \(I\cup F\), and \(v\) sends the two
pairs \(F,CF\) of \(q\) to the pairs \(I,F\) of \(p\). Write
\[
                     M=v C v^{-1},\qquad A=tM .
\]
If \(vF=I\) then \(MI=F\) and \(AI=tF=I\). Also \(I\)
misses \(d(J)=v(J)\) since \(F\) misses \(J\). The two \(e\)
and two \(\ell\) sites at \(I\) would therefore be a separate
orbit of \(Y,Z\), impossible. This is a proper subset since
\(S\) already has four indices.

Hence \(vF=F\) and \(vCF=I\). Exactly one of \(v,vp\) fixes
\(F\) pointwise. Use that solution as \(v\) from now on,
updating \(M,t\) with it. This keeps \(vCF=I\).

For each \(f\in F\) put \(a=vCf\), \(b=Ca\), \(g=C^{-1}f\).
Thus \(I=\{a,b\}\), and \(g\notin I\cup F\). We have
\[
                    A(vg)=t f=f,\qquad A f=t a=v a .
\]
These give three distinct sites because \(v\) is injective
and fixes \(f\). They must form an \(A\) three-cycle. Hence
\[
                       vg=A(va)=t(vb).
\]
Since \(vg\) lies in a three-cycle of \(A\) it misses \(d(J)\),
so \(g\notin J\) and \(tg=vg\). Injectivity of \(t\) forces
\(vb=g\). Doing this for both \(f\) gives
\[
                         vI=C^{-1}F .
\]
But the two rows at \(F\) in (1) kill the letters on
\(C^{-1}F\), since \(v\) fixes \(F\) and \(F\) misses \(J\).
The two rows on \(I\) then coincide. This contradicts the binary
test for the chosen solution, finishing the proof.

[Local checks](verify_four_prescribed.py)
