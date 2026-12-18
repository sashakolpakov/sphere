# One reversing involution on named three-cycles suffices

Use right actions. For a permutation \(a\), let \(W(a)\) denote the
positive words on sheet letters \(X_i\), one word per cycle, read in
cycle order. The four families are
\[
             W(p),\ W(ps),\ W(pu^{-1}),\ W(pv^{-1}),
\]
where \(s\) is a full cycle and \(u,v\preceq s^{-1}\) in transposition
order. This is the earlier [four-positive presentation](four-independent-face-systems-on-doubled-partner-words.md#four-positive-systems-with-independent-noncrossing-permutations)
as well as the [quaternion-kernel presentation](a-full-clock-for-the-unrestricted-nine-comparison-count.md).
The direct four-side construction uses four tetrahedra per sheet.
Its inverse on numbered triples costs at most \(96d\). The left and
right product conventions agree after a common relabelling as in the
earlier derivation. [Direct construction and inverse](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#a-direct-four-side-table)

## Two involutive returns in a connected action

Assume \(\langle u,v\rangle\) acts transitively and
\(c(u)+c(v)+c(uv^{-1})=d+2\). Put \(\delta=uv^{-1}\).
Take any involution \(\tau\) with \(\tau\delta\tau=\delta^{-1}\)
and put \(p=\tau u\). Write one letter \(Y_j\) for each pair of distinct
\(\delta\)-cycles exchanged by \(\tau\), choosing one cycle as positive.
Label every site of that cycle \(Y_j\), and every site of its partner
\(Y_j^{-1}\). Give sites on unexchanged cycles label 1. The full
presentation is exactly the presentation on the \(Y_j\)'s with the
label products around the cycles of \(\tau u\) as its only relators.
This holds for arbitrary lengths of the \(\delta\)-cycles.

Indeed \(pu^{-1}=\tau\) and \(pv^{-1}=\tau\delta\) are both
involutions. Their words identify paired letters with inverses
and kill fixed letters. Moving by their product \(\delta\) preserves
the letter. On an exchanged pair of cycles these are all identifications.
On an unexchanged cycle both involutions are reflections. At least one
has a fixed site: on an even cycle their reflection parameters have
opposite parities, and on an odd cycle both have fixed sites.

To account for the fourth comparison put \(g=us\). The two prefix
identities and the connected cycle formula give
\[
 |g|+|g^{-1}\delta|=(d-1-|u|)+(d-1-|v|)=|\delta|.
\]
Thus \(g\preceq\delta\), so \(g\) preserves each
\(\delta\)-cycle setwise. Every \(ps=\tau g\) word on a pair of
exchanged cycles alternates the letter and its inverse. On the
remaining sheets its letters are trivial. This accounts for the
fourth comparison in the nonabelian quotient.

## The cubic specialization gives a fixed virtually free mother

Use the [periodic connected three-colour anchor](universal-periodic-sphere-anchor.md)
with \(t=24N,b=1\). Write \(h=432N+6\) for the size of either shore
of its cubic graph. The three named edge matchings are \(f_0,f_1,f_2\),
from left to right. Its positive orientation reads the colours in one
cyclic order at every left vertex and in the reverse order at every
right vertex. On the \(6h\) darts let \(e\) reverse each edge and let
\(r\) rotate the three darts at each vertex according to these orders.
The action of \(A=\langle e,r\mid e^2=r^3=1\rangle\) is transitive.

There is just one moving generator in the following mother:
\[
 G=\langle e,r,t\mid e^2=r^3=t^2=1,\ trt=r^{-1}\rangle
     \cong C_2*S_3 .
\]
Keep the prescribed restriction to \(A\), and let \(t\) exchange
distinct \(r\)-cycles in pairs, respecting the displayed relators.
Each pair of triples is a regular six-sheeted \(S_3\)-orbit.
Let \(B_N\) count the named choices of \(t\) for which the first returns
of the two fixed words
\[
                               er,\qquad te
\]
normally generate the point stabilizer in \(G\). A first return
uses the entire cycle of the word with a path from and back to the
chosen root. Give each pair of triples its own generator. Label
its three darts on one triple by that generator, and the three on the
other by its inverse. The labels around the cycles of \(te\) must
normally generate the free group on the \(h\) generators. The matching
of triples and its three allowed phases per pair specify \(t\) completely.

To see the equivalence, split \(G=A*_{\langle r\rangle}S_3\).
In the coset action the free \(e\)- and \(r\)-orbits are the edge
and vertex rotations of the connected planar cubic map. The stabilizer
in \(A\) is the group of its subdivided graph. First returns of \(er\)
are its face boundaries and normally generate it. The \(S_3\) vertex
stabilizers and \(\langle r\rangle\) edge stabilizers are trivial.
The quotient of the Bass–Serre tree for the full point stabilizer has
one \(A\)-vertex, one vertex for each paired pair of triples, and two
edges from each such vertex to the \(A\)-vertex. After the \(er\)
returns this gives a free basis of size \(h\). A \(t\)-step crosses
from one triple to its mate and contributes its signed basis letter.
An \(e\)-step lies inside the killed \(A\)-vertex groupoid. This
gives exactly the stated cycle words, including their traversal order.

For the lower comparison, each sphere-producing fourth matching
\(P\) of the old periodic anchor gives such a \(t\): pair the
triple at left vertex \(i\) to the triple at right vertex \(P(i)\)
colour by colour. The opposite rotations give \(trt=r^{-1}\).
On left darts of colour \(j\), the successor \(te\) acts as
\(P f_j^{-1}\). Its cycle word is the original positive word. On
right darts the reversed cycles read inverses. Thus the new graph
presentation is the full original group for every \(P\). The
images of the numbered darts recover \(P\). The periodic anchor
supplies at least \(S_N\) such numbered matchings.

Conversely put \(u=e,\delta=r,v=r^{-1}e\). The cycle counts of
\(u,v,\delta\) are the numbers of edges, faces and vertices of the
old cubic map, respectively, so they sum to \(6h+2\). Construct
a full \(s\) with \(u,v\preceq s^{-1}\) by the
[transposition tree](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Set \(p=te\). The involution reduction above shows that the group
given by the four positive comparisons equals the stabilizer quotient
just computed. This treats all phases and same-shore pairings
in \(B_N\), beyond the colour-preserving subclass. Distinct named
\(t\)'s give distinct numbered four-comparison inputs with the
clock fixed, and the direct four-side bound yields
\[
                    S_N\ \le\ B_N\ \le\ 96(6h) S_{24h}.
\]
Since \(A\) acts transitively, its centralizer has order at most
\(6h\). Forgetting sheet names in \(B_N\) therefore loses at most this
factor. Consequently either growth bound for unmarked spheres is
equivalent to the same bound per sheet for these extensions of one
prescribed modular coset action at each input size. The group
\(C_2*S_3\) also occurs in the [free-hexagon construction](one-moving-involution-over-free-hexagons.md).
Here the fixed modular restriction and the two words \(er,te\)
specify the stabilizer test.

There are exactly \(3^h(2h-1)!!\) trial involutions. The centralizer
bound controls relabelling throughout this trial set. In fact every
successful pair must join opposite shores with zero colour shift, so
\(B_N\) equals the number of successful original fourth matchings.
[Proof by a quotient in the three-letter symmetric group](colour-holonomy-of-modular-triple-registrations.md)

Each alternating component of the two fixed-point-free involutions
\(t,e\) gives two oppositely read \(te\)-cycles. A \(t\)-step reverses
its label on the reverse traversal. Keeping one cycle per component
gives the same normal subgroup with total length \(3h\).
[Check of the signed words and clock cancellation](verify_pairing_triples_in_the_modular_count.py)
