# One-shore chamber replacements retain every graft position up to commuting pairs

Work with four named colours, an untouched black root, and odd-prime sphere donor atoms of at least three pairs. Allow every simple cap and every cap with one double neighbour, using only replacements of black chambers. The double edges of such an atom form a matching. [Donor hypotheses and crossing classification](odd-cut-replacements-with-a-doubled-cap-edge.md)

A graft can *keep* its host chamber \(w\) as a named vertex. Identify \(w\) with the double neighbour of the donor cap, or with its colour-zero neighbour if the cap is simple. The other \(2s-2\) chambers of an \(s\)-pair punctured donor are new. With a double cap of signature \(U\), the two edges of \(w\) in \(U\) retain their old outside neighbours. The graft modifies only the two ports of complementary colours at \(w\). All new chambers, including their roles in the cap-rooted donor, are fixed by colour propagation. There are \(s-1\) newly born black chambers, in addition to \(w\).

## Recovering the positions

In a labelled output, recognize a black-heavy puncture away from the root and retain its marker \(w\) as above. Its deletion removes the even set \(E\) of new chambers. Two exposed punctures are disjoint or meet only in their common marker \(w\). In the latter case both caps are doubled and their signatures are complementary. This follows from the crossing classification and odd primeness; the alternative with a shared even interior requires opposite heavy shores.

In both cases the two deletions give the same graph on the same surviving chamber names in either order. For disjoint punctures the two colour-preserving contractions act on different sets. For a common marker, one deletion reconnects two ports of \(w\), the other reconnects its other two. Each punctured donor, its marker, and the colouring of all its internal chambers survive the other's deletion. Consequently the unordered birth sets \(E\), their actual markers, and their pointed internal donor types are intrinsic. To see this, compare any two first deletions. They can be interchanged as just described and give the same smaller labelled graph. Induction on the number of chambers connects any two complete reductions by such interchanges. It also gives a unique donor-free rooted host.

At each marker record the sequence of its own grafts in forward order. Two successive grafts at the *same* marker may interchange precisely when both are doubled and their two signatures are complementary. Every interchangeable pair operates on disjoint ports there, so the swap does preserve the face table. Any swap of deletions at different markers preserves the individual sequences. Thus the entire record consists of a sequence at each marker modulo exactly these adjacent interchanges, together with records at the newly born black chambers, indexed by their pointed donor. One can reorder operations at different existing chambers because simultaneous replacement there gives precisely the same colourwise reconnections on any edge between them. Every such record on a reduced rooted host is realizable by grafting in any compatible order. The labelled proof descends to rooted colour-named tables since a colour-preserving automorphism fixing the root fixes the connected graph.

There is an explicit bound on the ambiguity of the unquotiented history of positions. At one marker, order the events by precedence in its word except for commuting pairs, then take transitive closure. Any two incomparable events use disjoint active colour pairs. There can be at most two minimal events at any stage of a linear extension. Hence \(h\) events admit at most \(2^h\) word representatives, and \(\ell\) grafts over all markers admit at most \(2^\ell\) ordinary positional forests. This count omits the chronological order of grafts at unrelated chambers, which was never part of the input forest.

## Exact generating function

Let \(d_{s,U}\) count available \(s\)-pair cap-rooted types with double signature \(U\), and let \(d_{s,*}\) count the simple ones. Write \(D(t)\) for the trace records at one black chamber, including the empty record. Put \(v=tD(t)\), since a new event contributes \(s-1\) pairs and \(s-1\) independent new black sites. Define
\[
 e_U(v)=\sum_s d_{s,U}v^{s-1},\qquad
 e_*(v)=\sum_s d_{s,*}v^{s-1},\qquad
 e(v)=e_*(v)+\sum_U e_U(v).
\]
The trace equation is
\[
 D(t)=
 \frac{1}{1-e(v)+\sum_{\{U,U^c\}}e_U(v)e_{U^c}(v)},\qquad v=tD(t).
\]
The last sum is over the three unordered complementary pairs. To prove it, mark a possible last letter of a nonempty trace. Removing that letter leaves an unrestricted trace, giving \(D e\). Two possible last letters must be complementary doubled letters; those traces were counted twice and give the correction \(D\sum e_Ue_{U^c}\). Three possible last letters cannot coexist. This determines the unique series with constant term one. A donor-free \(m\)-pair host contributes \(t^mD(t)^{m-1}\), since the black root stays untouched. This law also proves an exact positive inverse for all rooted atoms using the reduced host series and this one-shore grafting rule.

For the complete non-Hamiltonian stock at \(s=4\), there are eight simple donors and five of each double signature. Two size-four grafts at a prescribed black host slot have \(4\cdot38^2=5776\) ordinary positional forests. The three pairs of complementary signatures remove \(3\cdot5^2\) duplications. The [native checker with the trace option](verify_nonsimple_chamber_replacements.py) reconstructs the entire donor inventory and obtains exactly \(5701\) distinct rooted face tables from those forests. This resolves the positional ambiguity of this graft operation. Contracting the bodies and discarding their positions is a different map and can still have exponentially large fibres.

## Both shores with all doubled caps at white chambers

Allow simple caps at both black and white chambers, and every doubled signature only at white chambers. A crossing would require two doubled caps. Every such pair is now at the same heavy shore, so the preceding common-marker trace proof applies. At each graft the retained marker has the colour of the old chamber. Each \(s\)-pair piece creates \(s-1\) other black chambers and \(s-1\) other white chambers. These receive independent records with series \(D_B,D_W\), respectively.

Let \(a(v)\) count simple types by \(v^{s-1}\), and let \(b(v)\) count types of **one specified** doubled signature. Use a colour-symmetric donor stock, so that the six individual signatures have the same series. With \(v=tD_BD_W\), the two slot equations and parameter are
\[
 D_B=\frac1{1-a(v)},\qquad
 D_W=\frac1{1-a(v)-6b(v)+3b(v)^2},\qquad
 t=v(1-a(v))(1-a(v)-6b(v)+3b(v)^2).
\]
A reduced \(m\)-pair host rooted at a black chamber contributes \(t^mD_B^{m-1}D_W^m=v^m/D_B\). In comparison, assigning three noncomplementary doubled signatures to each shore with no crossing gives parameter \(t=v(1-a(v)-3b(v))^2\). At the same positive \(v\) the asymmetric parameter is smaller by \(v(6+3a(v))b(v)^2\).

For the complete non-Hamiltonian library of sizes four through six,
\[
 a(v)=8v^3+96v^4+2340v^5,\qquad b(v)=5v^3+44v^4+937v^5.
\]
The first possible trace overlap involves two size-four grafts at the same white marker. On one black initial site there are \(8(4\cdot8+3\cdot38)=1168\) graphs after two grafts. On one white site there are \(38(4\cdot38+3\cdot8)-3\cdot5^2=6613\). On a host with \(p\) available black sites and \(q\) white sites, the full two-graft count is consequently
\[
 1168p+6613q+\binom p2\,8^2+pq\,8\cdot38+\binom q2\,38^2 .
\]
The last three terms place the two initial grafts at distinct host sites. The checker enumerates the \(1168\) and \(6613\) single-site cases and compares their rooted face tables.

The non-Hamiltonian descendants of Hamiltonian hosts through total size six have exactly one graft. The Hamiltonian host counts through size three are \(1,3,21\); a host of size \(k\) has \(k-1\) available black sites and \(k\) white sites. The resulting counts are
\[
\begin{aligned}
 m=4:\ &38,\\
 m=5:\ &360+3(8+2\cdot38)=612,\\
 m=6:\ &7962+3(96+2\cdot360)+21(2\cdot8+3\cdot38)=13140.
\end{aligned}
\]
Subtracting these numbers from the complete non-Hamiltonian census leaves \(72,2298,51954\) rooted atoms. Each residual is itself a reduced host: any contraction would leave size at most three, where the census finds only Hamiltonian sphere atoms. It would therefore have been counted among these descendants. If \(J(v)\) is any proved Hamiltonian host inventory through these degrees and beyond, the disjoint rooted stock obtained by decorating all these reduced hosts is
\[
             (1-a(v))\,[J(v)+72v^4+2298v^5+51954v^6].
\]

## The unlabelled sphere rate

Write \(L(t)\) for the stock just displayed, where \(t=v(1-a)(1-a-6b+3b^2)\). Use the exact Hamiltonian coefficients through nine pairs and the lower coefficients \(3i_j-3\) through degree 120 for \(J\). The four-colour insertion decomposition gives \(W(z)=1+L(zW^4)\). The resulting rate per tetrahedron is the minimum of \((1+L(t))^2/\sqrt{t}\) on the positive branch. In particular the finite host stock permits arbitrarily many insertions through both the chamber recursion and the outer four-colour decomposition. The root and colours cost only a polynomial factor on forgetting them, and tetrahedral stellar subdivision supplies the odd sizes. [Growth limit, unmarking and parity](odd-four-edge-cuts-and-recursive-chamber-replacements.md#the-census-and-the-rate)

| Library with all reduced census hosts | Enclosure of the recursive rate per tetrahedron |
| --- | --- |
| Simple caps at both shores | \([4.73164901890326,4.73164901890327]\) |
| Simple caps and three doubled signatures at each shore | \([4.77049479729969,4.77049479729970]\) |
| Simple caps at black sites and all six doubled signatures plus simple caps at white sites | \([4.77435006520961,4.77435006520962]\) |

The resulting lower bound is \(\liminf_{N\to\infty} S_N^{1/N}>4.7743500652096\) for unlabelled generalized triangulations of \(S^3\) on \(N\) tetrahedra. The verifier brackets the unique zero of \(4tL'(t)-(1+L(t))\) by rational arithmetic and bounds the objective on that interval. This expression increases strictly in \(t\) because \(L\) counts actual rooted tables. The parameter map is strictly increasing throughout the search interval. Run `python3 worklogs/verify_chamber_replacement_rate.py --ports trace --enrich-census` for the last row. [Rational certificate and alternative libraries](verify_chamber_replacement_rate.py)

Before the outer insertion decomposition, the same library gives \(\lambda_B^3>2861\) for the upper exponential growth rate of rooted atoms. Indeed the infinite Hamiltonian host series has radius \(v_0=(16/\pi-4)^2/16\). Its substitution diverges immediately beyond \(t(v_0)\) by positivity and local invertibility. The verifier bounds \(t(v_0)^{-3}\) from below, so the size-saving encoding criterion permits 2,861 preimages per three saved pairs. A second criterion measures savings directly against the exact number of positional choices. [Integer-budget proof](odd-four-edge-cuts-and-recursive-chamber-replacements.md#quantifying-the-inverse-loss) · [Marked single-donor criterion](marked-seven-tetrahedron-replacements.md)
