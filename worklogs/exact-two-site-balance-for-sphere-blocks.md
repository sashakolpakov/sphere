# Exact two-site balance for sphere blocks

Let \(q_n\) count one-vertex generalized triangulations of \(S^3\) with four-edge-connected dual, rooted at an ordered tetrahedron. Use the uniform distribution on these rooted tables at occupied sizes. For a table \(T\) let \(P(T)\) count unordered pairs of **distinct physical faces** with a choice of one side on each representing the same physical edge. Let \(S(T)\) count degree-two edges at which the native \(2\to0\) collapse gives a one-vertex four-edge-connected table with two distinct restored physical faces. Then
\[
 (n+2)\sum_{|H|=n}P(H)=n\sum_{|K|=n+2}S(K).                 \tag{1}
\]
In particular the left sum is \(q_n\mathbb E_n P\) before multiplication by \(n+2\). Empty levels contribute zero.

## The inverse and its weights

At a pair counted by \(P\), open exactly the specified positions on the link circle of their common edge and insert a lune. All old tetrahedra and true vertices remain. The two new chambers have two internal adjacencies and each receives one bank of each opened face. A two-cut separating them would consist of their two internal adjacencies and would give an old two-cut at the selected faces. A two-cut keeping them together cannot split the old chambers, since each selected old adjacency has a path through the replacement. The two new chambers alone have four outgoing adjacencies. This proves four-edge-connectivity, including a one-tetrahedron parent. [Native moves](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html) · [Lune closure](closing-a-chain-of-sphere-blocks-by-one-lune.md)

Mark the new degree-two edge. Its two incident tetrahedra determine their two opposite parameter edges. Upon collapse these become one physical edge, and each of the two flattened face pairs carries the prescribed **parameter side** on the corresponding restored triangle. This recovers an unordered pair, including its two side choices when the restored face repeats an edge. Conversely a legal collapse counted by \(S\) has four external banks: the two collapsing chambers already have their two internal adjacencies, and the nonempty complement and four-edge-connectivity force all four remaining banks to lead outside. The restored pair of sites inserts exactly the removed lune. No orientation of the carrier, ordering of the two cuts, or choice of a bank is data.

This gives an equivariant bijection for unrooted tables with the indicated decorations. Every symmetry preserving the old pair extends over the canonical lune. A symmetry fixing the old banks pointwise fixes each new chamber and its four parameter corners, so the extension is unique. Weighting an unrooted decorated type by the reciprocal of its stabilizer therefore gives the same total mass on both sides. A connected table of size \(n\) has \(24n\) parameter flags, on which its automorphism group acts freely. Converting these masses to unrestricted root flags on their respective sides gives (1). This counts output flags even when the output flag lies in the new lune.

## Two local statistics characterize the growth alternatives

From any occupied size \(n\ge2\), one tetrahedron already supplies a pair counted by \(P\): its four physical faces are distinct since a four-regular four-edge-connected dual with at least two vertices has no loops. The one-tetrahedron sphere also has a pair. The occupied parity rays begin at \(r=1,4\), as verified below. On either, writing \(N=r+2j\),
\[
 \frac{q_N}{N}=\frac{q_r}{r}
     \prod_{i=0}^{j-1}
       \frac{\mathbb E_{r+2i}P}{\mathbb E_{r+2i+2}S}.             \tag{2}
\]
Thus \(\log\limsup q_n^{1/n}\) is half the larger of the limsup Cesàro means of the logarithms of these ratios along the two rays, in the extended reals.

The input-side statistic can be sampled up to absolute factors by edge degrees alone. With \(m_e(F)\) the multiplicity of \(e\) in the three sides of \(F\),
\[
 2P(T)=\sum_e d_e^2-\sum_{F,e}m_e(F)^2.
\]
The subtracted term is at most \(18n\), and \(\sum_e d_e^2\ge36n^2/(n+1)\) since there are \(n+1\) edges and \(6n\) sectors. Hence \(3\sum_e d_e^2/16\le P(T)\le\sum_e d_e^2/2\) for \(n\ge4\). Put
\[
 M_n=\frac1n\mathbb E_n\sum_e d_e^2,\qquad
 s_n=\frac{\mathbb E_n S}{n+1}.
\]
Away from the initial size of either ray, \(0<s_n\le1\). Equation (1) gives \(q_{n+2}/q_n\) between absolute positive multiples of \(M_n/s_{n+2}\). Consequently the sphere count is exponentially bounded **if and only if**, along each ray, both \(M_n\) and \(1/s_{n+2}\) have bounded prefix geometric means. Unbounded prefix geometric means of either statistic along either ray are necessary and sufficient for the superexponential alternative, in the sense of unbounded roots. The two log means cannot cancel since \(M_n\ge1\) and \(s_n\le1\). The passage from these blocks to the unrestricted sphere count uses [dual promotion](promoting-duals-by-vertex-preserving-pachner-moves.md) and the [one-vertex reduction](../sphere-reduction.md).

The exact balance also gives a direct unconditional lower bound within the four-edge-connected one-vertex stock:
\[
       \liminf_{n\to\infty} q_n^{1/n}\ \ge\ \sqrt{21+12\sqrt2}.
\]
To see this, write \(v=n+1,\ w=n/v,\ s=S(T)/v\) and take \(n\ge3\). Each of the \(S(T)\) edges lies on two distinct internal lune faces and occurs once in each. None of these \(2S(T)\) faces can contain two such edges: that would require the same two tetrahedra to be paired across three faces, leaving a two-cut. On these faces the sum of squared side multiplicities is at most five instead of nine. Thus \(\sum_{F,e}m_e(F)^2\le18n-8S(T)\). Since the designated \(S(T)\) edges have degree two, Cauchy's inequality on the remaining edges gives
\[
 \frac{P(T)}v\ \ge\ A_n+B_n\frac{s}{1-s}+4s,\qquad
 A_n=18w^2-9w,\quad B_n=(6w-2)^2/2 .
\]
The right side is at least \(c_n s\), where \(c_n=4+(\sqrt{A_n}+\sqrt{B_n})^2\), by minimizing \(A_n/s+B_n/(1-s)\). Equation (1) now grows the total rooted \(S\)-count divided by the size by at least \(c_n\) from size \(n\) to \(n+2\). This count is positive at sizes three and six and is at most \((n+1)q_n/n\) after division. Since \(c_n\to21+12\sqrt2\), the product proves the claim along both parities. The [unrestricted lower rate](recursive-stellar-cores-and-the-sphere-growth-rate.md) is stronger.

## A linear density of collapsible edges at the finite growth rate

Let \(q_n^{\le b}\) count rooted blocks with \(S\le b\). For \(n\ge2\) and \(0\le t<n\),
\[
  q_n^{\le b}\binom{n-1}{t}
       \ \le\ q_{n+2t}\,4^t\binom{b+8t}{t}.                     \tag{3}
\]
Choose \(t\) tetrahedra other than the root and replace each by the [relative chain of three tetrahedra](../poincare-600-cell-proper-returns.md). Its adjacent chambers share alternating pairs of faces on opposite diagonals. The dual operation is a vertex sum with a doubled four-cycle, preserving four-edge-connectivity. Both private diagonal edges have degree two. Collapsing either reduces this chart to its remaining tetrahedron relative to all four boundary faces, independently of the other replacements. The two restored faces are distinct since the resulting dual has no loops. [Four-edge vertex sums](edge-degree-tails-at-the-sphere-growth-rate.md#forcing-one-linearly-long-return)

In the new table at most \(S(T)+8t\) edges count toward \(S\). There are two new edges per chart and at most \(6t\) old edges occurring in a selected tetrahedron. Every other old edge keeps its degree and its parameter star. At degree two, the native legality tests use the two incident tetrahedra, the identities of the two opposite physical edges and the identities of their exterior facets, all preserved here. A legal collapse commutes with the chart substitutions since each chart leaves its parameter boundary intact, even if a bank of the collapse touches it. Any two-cut of the old collapsed table lifts to the substituted table by assigning each whole chart to the shore of its original tetrahedron. The two restored face pairings also agree. Thus an eligible edge outside the \(8t\) possibilities already counted on the original table.

Mark one private diagonal per chart according to a fixed convention from the rooted input. Given the set of \(t\) marks, undo them in an order read from the output flag. The other marked stars survive each undo. One of the four outside banks of the removed pair belongs to the third chart tetrahedron; recording which bank recovers the chosen position. This needs at most four symbols per chart and gives (3).

In particular if \(\Lambda=\limsup q_n^{1/n}<\infty\), some \(\epsilon>0\) has
\[
                 \limsup_n (q_n^{\le\lfloor\epsilon n\rfloor})^{1/n}<\Lambda .
\]
Take \(t=b=\lfloor\epsilon n\rfloor\). For small fixed \(\epsilon\), the binomial ratio in (3) is at most \((10\epsilon)^t\) for large \(n\), by comparing its \(t\) factors. For every \(L>\Lambda\), \(q_m\le K_L L^m\). Choose \(\epsilon\) so \(40\epsilon(\Lambda+1)^2<1\), take roots and let \(L\downarrow\Lambda\). Thus along sizes attaining the finite full block rate the proportion with fewer than \(\epsilon n\) such edges decays exponentially. This does not give a numerical bound for the two means along all sizes.

For any fixed odd \(B\ge3\), the unrestricted exponential alternative is already equivalent to exponential boundedness on the subfamily with all \(d_e\le24B\) and \(S\ge(1-1/B)n\). First apply the [degree-24 recoding](../bounded-degree-one-vertex-recoding.md) to a four-edge-connected block. Every lune in that recoding uses two distinct physical faces, so its output is still a block. It has at most seven times the original size and an exponential inverse. Replace each of its \(m\) tetrahedra by the same relative chain of \(B\) cells. Each original edge occurrence gains a factor at most \(B\) in degree. All \((B-1)m\) private diagonal edges are individually admissible: each collapse removes two consecutive chambers and shortens the chain by two, whose capped dual is still a doubled cycle (or the original tetrahedron). The new size is \(Bm\). Finite chart markings per cell identify each original parameter tetrahedron and its four exterior banks, so the inverse costs \(\exp(O_B(n))\). This comparison concerns a restricted family, whereas (2) takes its expectations over complete size levels.

## Exact census check

The [Regina verifier](verify_two_site_lune_balance.py) enumerates closed orientable face tables, filters the one-vertex sphere blocks, and compares the two flag-weighted counts separately for every ordered pair of unrooted source and target signatures. With \(\mathtt{--through}\ 6\) it checks 282 such transitions. The respective rooted block counts at sizes one through six are \(12,0,144,336,8820,57312\). At sizes \(1,3,4\) the forward sums are \(72,6624,22080\); at sizes \(3,5,6\) the reverse sums are \(216,11040,33120\). It also checks the stable-edge bounds after all substitutions at one or two nonroot chambers of the size-three and size-four blocks.
