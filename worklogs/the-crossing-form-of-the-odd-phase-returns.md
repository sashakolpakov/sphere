# The crossing form of the odd-phase returns

Let \(P\) be a full cycle on \(2h\) sites and \(M\) any fixed-point-free involution. Draw its pairs as chords in the \(P\)-order. On the \(h\) pairs let \(B=I+A\) over \(\mathbb F_2\), where \(A_{ef}=1\) precisely when the four endpoints of distinct chords \(e,f\) alternate. The diagonal ones matter. The following computes the return relations in the phase model purely on these pairs.

Specifically take even and odd sites \(U_i,V_i\), with \(C(U_i)=V_i, C(V_i)=U_{Pi}\). Let \(E\) act as \(M\) on each phase and let \(A_0=EC^{-1}\). Both \(C,A_0\) are full: \(A_0^2\) on the even sites acts by \(P^{-1}\). On any active set \(S\), form the cycles of \((A_0)_S C_S\), subscripts denoting first return. The factor read at \(i\) in each such cycle is \(x_i x_{C_S i}^{-1}\). These are the height relations after the neutral letters have been accounted for. The two switched exits move first to the next active site in \(C\)-order and then in \(A_0\)-order. The factors along the first arc telescope to the displayed one. This calculation treats the height system; it imposes no estimate on how many physical letters an arc uses.

The even-only snapshot equates all even heights, since its two first returns are inverse full cycles. Write each height as a relative height times this common height on the right. The factors depend only on relative heights, and the single root pin eliminates the common height. The even relative heights are therefore one. The full snapshot has permutation \(E\); its rows now say \(s_{Mi}=s_i^{-1}\) for the odd heights \(s_i\). We study the additional odd-only snapshots on sets closed under \(M\).

## Exact words and their mod-two span

Let \(J\) be a nonempty union of pairs and write \(Q=P_J\). On these sites the two induced orders are \(Q\) and \(M Q^{-1}M\). Put \(L=Q^{-1}M Q\). The return cycles are those of \(ML\), and the row at an orbit \(O\), in its cyclic order, is
\[
                 R_O=\prod_{i\in O}s_i s_{Qi}^{-1}.
\]
The multigraph of the two matchings \(M,L\) is a union of alternating circuits (a common edge is a circuit of two parallel edges). Each component splits into two \(ML\)-orbits. One row per component suffices even in the nonabelian group. Indeed if \(i_{t+1}=MLi_t\), then the other orbit runs in reverse order through \(M i_{t+1}=L i_t\). Its factor there is \(s_{i_{t+1}}^{-1}s_{Q i_t}\). The reversed product is cyclically the inverse of the original row.

In pair coordinates the span of their mod-two exponent vectors is **exactly**
\[
                           \ker B[J,J],
\]
where here the indices of the principal submatrix are the pairs in \(J\). To see this, give each alternating component an arbitrary binary coefficient, and denote its value at site \(i\) by \(\alpha_i\). A pair \([i]=\{i,Mi\}\) occurs once as a source in the row chosen from the component containing \(i\), and once as a target in the component containing \(Q^{-1}i\). This holds because the chosen half of each circuit meets every \(M\)-edge and every \(L\)-edge once. The resulting exponent vector has
\[
                      z_{[i]}=\alpha_i+\alpha_{Q^{-1}i}.
\]
Conversely integrate this recurrence along \(Q\) for any pair vector \(z\). Its right-hand increments sum to zero, each pair occurring twice, so a solution exists and is unique up to an additive constant. The equality \(\alpha_i=\alpha_{Mi}\) asks that the sum on \((i,Mi]\) vanish. The own pair occurs once on that arc, and the other pairs with odd multiplicity are precisely the crossing chords. These equations are \(B[J,J]z=0\). Once they hold, the recurrence on the two ends of each \(M\)-edge also gives \(\alpha_{Q^{-1}i}=\alpha_{Q^{-1}Mi}\), which is constancy on the \(L\)-edges. This proves the assertion in both directions.

Consequently the rank of the full matrix satisfies
\[
               r=\operatorname{rank}B=h+1-c(M,P^{-1}MP),
\]
where \(c\) counts alternating components. For two crossing chords alone the binary relation equates their two pair coordinates. The exact quotient on those two names is \(C_2\): the numerical cycle can be written \((i,j,Mi,Mj)\), the two orders are inverse, and the four singleton rows equate all heights including both inverses. Thus pair snapshots along the edges of a connected crossing graph would force all heights into a single involution. This last statement concerns the group they present. Realizing those snapshots in one admissible sequence at small cost is a further requirement.

## What a nested sequence can kill

Embed a pair vector on a subset into all \(h\) coordinates by zeros. For nested pair subsets \(J_1\subseteq\cdots\subseteq J_t\), the total row span \(W\) supplied by their odd-only returns is totally isotropic for \(B\): for two rows take the larger support set, where its row lies in the radical and the other row is supported. In particular
\[
                  \dim W\le h-\lceil r/2\rceil .
\]
Indeed on the quotient by the full radical an isotropic subspace has dimension at most half the dimension of the nondegenerate bilinear space. Thus at least \(\lceil r/2\rceil\) independent binary pair generators remain before imposing any additional asymmetric masks, independent phase chains, or root equations. This bound applies also if the entire odd snapshot is included in the chain. It is an obstruction to *normal generation* by this particular family, and does not by itself imply infinitude of a group with binary quotients.

Low rank sharply restricts how many input matchings occur. In a component with \(t\) matching pairs the excess over a single pair is \(t-1\). These excesses sum to \(r-1\). A component with \(t>1\) contains \(2t\le4(t-1)\) sites. On every singleton-pair component \(M=P^{-1}M P\) at both sites. Thus on at most \(4(r-1)\) of the \(2h\) sites can the numerical continuation rule \(M(Pi)=P(Mi)\) fail. When these sites and one image after each break are specified the clock propagates the whole matching. With zero breaks an initial image suffices. In particular there are at most \((2h)^{O(r)}\) named matchings of rank at most \(r\), by encoding each break and its image. More explicitly one can use
\[
      2h+\sum_{b=1}^{\min(4(r-1),2h)}\binom{2h}{b}(2h)^b .
\]
A construction using only this one chain and \(d\) further binary rows to kill all pair coordinates must therefore have \(r\le2d\). The second independent phase and non-pair-closed masks in the [full-clock phase construction](reading-a-matching-on-one-odd-phase-of-two-full-clocks.md) are genuine extra resources.

## Two seam sites and a sliding comparison

There is a complementary constant-support calculation which makes no assumption that a global full snapshot has already supplied the mate inversions. Take the \(P\)-order to consist of two contiguous halves. Require \(M\) to pair the halves. Keep active the even-phase site at the start of each half, call them \(a,b\). Assume their heights agree, and normalize them to one. With just the two odd ends \(u,v=Mu\) active besides these seams, the restricted \(C\) and \(A_0^{-1}\) orders are \((a,u,b,v)\) and \((a,v,b,u)\). Thus the product of first returns has cycles \((a,b),(u,v)\); their height relations give \(s_v=s_u^{-1}\). The even-only stage can equate the two seam heights before the odd sites open.

For two crossing pairs, name their ends in circular order \(u,u',v,v'\) with \(v=Mu,v'=Mu'\). The two orders now read \((a,u,u',b,v,v')\) and \((a,v,v',b,u,u')\). The return permutation has cycles \((a,b),(u',v'),(u),(v)\). The last two give \(s_u=s_{u'}\) and \(s_v=s_{v'}\), in addition to the two mate equations. In particular the row beginning at \(v\) compares the two heights in the second half. Its numerical odd arc stays in that half; in the other order the odd arc corresponds under \(M\) to an arc lying in the first half, so its actual odd labels again lie in the second half. It avoids any odd-site markings confined to the first half.

Along a path of successively crossing distinct pairs, open the next pair before closing the previous one. Each pair's support is active on a single interval. The mate and comparison equations equate one half's heights along the path and give their inverses on the other half. One independent root relation killing that common height suffices on this path. The mate returns running to the two seam sites can still traverse many marked positions. The algebraic comparison and the physical cost of the mate rows are separate. [Direct word and binary checks](verify_crossing_form_of_odd_returns.py)

## One persistent pair and a final two-site return

Number the two halves from 1 to \(h\), and take any bipartite matching sending the first site of the first half to the first of the second. The other \((h-1)!\) assignments are arbitrary. The first pair crosses every other pair. Keep it open, and open and close each other pair separately in any order. At all of these comparisons the first pair supplies the two singleton rows in the six-site computation above. They identify the two heights of the new pair, separately, with the corresponding heights of the first pair. A single four-site comparison with the first pair gives its mate inversion relative to the seam heights.

There is an admissible calibration row for the common remaining value. Start with the entire even phase to equate its heights. Close all even sites except \(a,b\). After the last leaf closes, close \(b\) and the second odd site of the persistent pair. With just \(a\) and the first odd site active, both first returns are the same transposition. Each row of their product is a singleton, and one equates those two heights. Now close that odd site, leaving \(a\) as the final positive station. Choose the origin of the numerical cycle so this site receives the final root pin. Every site has used at most one active interval. The two singleton comparisons per leaf, the initial even comparisons, one mate inversion and the calibration give triviality in the full presentation over the integers and in the nonabelian group. Equivalently, [the flag-mother edge returns normally generate the flag stabilizer](mother-group-permutation-coordinates.md#the-exact-sphere-subset). The resulting stock has a factorial number of marked relative orders. Its literal word budget is at most quadratic. A row supported at one site of the restricted return permutation can traverse a long interval of the unrestricted flag table. No sublogarithmic amortized bound for these intervals has been established by this computation.

The linear-algebra identity above is a form of the mod-two circuit-nullity formula. The integration argument also identifies the coordinate vectors with the exponent sums of the actual return words in this model. [Traldi, *Interlacement in 4-regular graphs*](https://arxiv.org/abs/1204.0482)
