# An exact sphere count for permutations between high-genus pieces

For every even \(l\ge2\) there is one pair of rigid plane trees of prime size \(p<10l+20\) with a distinguished family of \(l!\) inequivalent equal-valence vertex bijections. Every registered table in this family has the same full imprimitive flag group of order \(96|A_p|^{24}\). **Precisely \(\operatorname{Cat}_l\) give \(S^3\).** They are the noncrossing permutations of the \(l\) pieces in their cyclic order. On each successful registration, both partial surface presentations have genus at least \(l/2\). This gives \(4^{l+o(l)}\) successful nonlocal registrations under extensive cancellation. Here the count remains exponential in tetrahedra.

## The permutation between pieces

Start with the chain of \(l\) copies of the first six-site piece from the [linear-genus construction](extensive-surface-genus-in-successful-star-bijections.md#a-piece-with-two-choices), with all bits zero. On the black shore put \(X_j=\{6j+1,6j+2\}\), a two-valent \(V\)-star. Its white destination is \(Y_j=\{6j+1,6j+5\}\). For \(\pi\in S_l\), send \(X_j\) to \(Y_{\pi j}\) by moving its two arrows in each of colours 1 and 3, preserving their order. All other arrows remain those of the joined table. The black 13 permutation stays fixed because both arrows move together. On the white side these two-valent stars have identical cyclic orders and the same set of supports. Each white 13 transposition is retained. Both 02 permutations are unchanged. Thus the two trees stay fixed throughout.

Use indices modulo \(l\), write \(\rho(j)=j-1\), and abbreviate \(\sigma=\pi\rho\), \(\kappa=\pi^2\rho\). The \(5l+1\) white sites have names

\[
 A_j=6j,quad B_j=6j+1,quad D_j=6j+3,quad E_j=6j+4,quad F_j=6j+5,
 \qquad z=6(l-1)+2.
\]

The exceptional white site \(z\) is the final unglued exit. These are names of generators of the [tree-shore presentation](positive-cycle-presentations-on-tree-shore-maps.md), in which the mixed cycle words are read on white sites.

## A vertex link detects crossings

In the 023 residue, the white \(02\)-rotation \(f_0 f_2^{-1}\) has \(2l+1\) cycles. They are \((A_0\ B_0)\), the triples on \(A_j,D_{j-1},B_j\) for \(j>0\), the pair \((z\ D_{l-1})\), and the pairs \((E_j\ F_j)\). The 23 permutation takes \(B_j\) to \(B_{\pi j}\), \(F_j\) to \(A_j\), and \(A_j\) to \(F_{\sigma j}\), passing first through \(z\) when \(j=0\). It also swaps each \(D_j,E_j\). These two rotations are transitive. Indeed \(A_j,B_j,A_{\pi j}\) lie in the same component, and the 23 path from \(A_{j+1}\) to \(F_{\pi j}\) to \(A_{\pi j}\) joins consecutive \(A\)'s. Every other letter lies in their component.

The 23 cycle count is \(l+c(\pi)+c(\sigma)\). The 03 count is \(c(\pi)+c(\sigma)\): the circuits containing the \(F\)'s follow \(\pi\) on their indices, and the circuits passing through the \(A\)'s follow \(\rho\pi\). The full list of traversals is given below. The connected 023 surface therefore has Euler characteristic
\[
   2l+1 + l+c(\pi)+c(\sigma) + c(\pi)+c(\sigma) -(5l+1)=2-4g,
   \qquad 2g=l+1-c(\pi)-c(\sigma).
\]

Its genus is \(2g\). The full cycle \(\rho\) implies \(g\ge0\), and equality is exactly the geodesic condition for \(\pi\) to be a noncrossing permutation in the forward cyclic order. Thus every crossing permutation gives an actual nonspherical vertex link. [Noncrossing permutation characterization](https://doi.org/10.1016/S0012-365X(96)00139-2)

## Sufficiency of the noncrossing condition

The 12 family first supplies the singleton relators \(D_j=E_j=1\) for every \(j\). After deleting these letters, the mixed cycle families are listed in the table. An entry consisting of an index permutation \(H\) and a word \(U(j)\) means concatenate \(U(j)\) in the order of each \(H\)-cycle, once per cycle. A displayed bracket \([z]_i\) is the single letter \(z\) when \(i=0\) and the empty word otherwise.

| Colours | Index permutation | Word per index |
|---|---|---|
|23|\(\pi\)|\(B_j\)|
|23|\(\sigma\)|\(A_j[z]_j F_{\sigma j}\)|
|12|\(\kappa\)|\(A_j[z]_j B_{\sigma j}F_{\kappa j}\)|
|03|\(\rho\pi\)|\(A_j B_{\pi j}[z]_{\pi j}\)|
|03|\(\pi\)|\(F_j\)|
|01|\(\pi\)|\(A_j F_{\pi j}\)|
|01|\(\sigma\)|\(B_j[z]_j\)|

For a direct derivation apply \(f_b f_a^{-1}\) for \(a\in\{0,2\}, b\in\{1,3\}\). The source black labels are all six labels of each piece except \(6j\) for \(j>0\). In rows 1 and 3 the exceptional surviving entrance goes to \(z\), label \(6j+5\) goes to \(A_j\), and the two moved letters go to \(B_{\pi j},F_{\pi j}\) in opposite orders. Label \(6j+3\) goes to \(D_j,E_j\) respectively, and \(6j+4\) to \(E_j,D_j\). In row 2 the only redirected old exit at \(6j+2\), \(j<l-1\), goes to \(A_{j+1}\). In row 0 the old exit arrow from \(6j+3\), \(j<l-1\), goes to \(B_{j+1}\). All other row-0 arrows are the original transpositions \((01)(23)(45)\) within their pieces. These formulas yield the table including the exception at index zero.

Assume \(g=0\). The incidence graph between the cycles of \(\pi\) and \(\sigma\), with one edge per index, is connected since \(\pi^{-1}\sigma=\rho\) is full. It has \(l+1\) vertices and \(l\) edges, hence is a tree. The analogous graph for \(\pi,\rho\pi\) is also a tree. Use the elementary fact that one word per vertex containing all its incident edge letters once, in any order, kills every edge letter in a tree. It suffices even to omit one vertex relation and peel leaves towards that root.

1. Apply this to the 23 and 01 words in the \(B_j\)'s, omitting the unique 01 word containing \(z\). This kills every \(B_j\); the omitted word then kills \(z\).
2. Set \(d_j=F_j A_j\). The 23 \(\sigma\)-words and the 01 \(\pi\)-words, after a cyclic rotation of their initial letter, read precisely \(d_j\) in their respective orbit orders. The same tree argument kills every \(d_j\). Thus \(A_j=F_j^{-1}\).
3. The two 03 families now read words in \(F_j^{-1}\) on \(\rho\pi\)-cycles and words in \(F_j\) on \(\pi\)-cycles. Their incidence tree kills all \(F_j\) and therefore all \(A_j\).

This proves triviality of the full presentation and gives \(S^3\). For the genera of its two partial surface presentations take their pairs of opposite mixed families. The 23 and 01 cycle counts sum to \(l+2(c(\pi)+c(\sigma))\). The 12 and 03 counts sum to \(2l+c(\kappa)+c(\pi)+c(\sigma)\). At \(g=0\) the two surface genera are \(l\) and \((2l+1-c(\kappa))/2\), respectively. Since \(c(\kappa)\le l\), the latter is at least \(l/2\). The original cancellation is thus present simultaneously with the exact obstruction to permuting its sites.

## A single maximal imprimitive target on all registrations

The unpadded chain has no triple-parallel chamber pairs for any \(\pi\). Its 02 return has no fixed site, so the colour-0 and colour-2 exits always differ. The 1 and 3 exits coincide only at the first entrance and at the \(6j+5\) letters. At the first entrance their common value is \(z\), distinct from its 0 and 2 exits. At \(6j+5\) the common value is \(A_j\), distinct from \(E_j,F_j\).

Insert three colour-0 melons on the edge out of the first black site 4, extending its surviving 02 transposition to a five-cycle. Insert two colour-1 melons at the first entrance. Finally insert \(p-(5l+1)-5\) colour-3 melons at that entrance, for the least prime \(p>5l+10\). Use each colour as its own chain, splitting its external edge. No insertion changes the marked two-valent star destinations. The matchings at the selected positions are common to all registrations, so both named shore maps remain fixed. Each melon adds a pendant on both shore trees, preserves the represented space and preserves the two partial surface genera. The latter follows since in each opposite pair of mixed returns one cycle is prolonged while the other return gains a singleton. Bertrand's postulate gives the asserted size bound.

On either shore the 02 return before padding is the product of the initial \(3l\) transpositions with two replaced by one three-cycle per join. Its sign is even when \(l\) is even. Its final sign is odd, and its sixth power is a single 5-cycle. Jordan's theorem on the connected prime-degree tree gives \(S_p\). The four missing-colour counts of triple-parallel pairs are now \((3,2,0,p-5l-6)\), all different, ruling out every nonidentity deck colour symmetry. The order formula for the induced action gives \(96|A_p|^{24}\). Also the block sign character is identical across all choices of \(\pi\) in the same named coordinates: permuting an ordered set of two-site blocks in the transport induces an even permutation. Thus the entire factorial family lies over the same signed quotient and has all 24 independent alternating factors. Rigidity of the shore maps makes different \(\pi\)'s different named covers, and at most 48 readings give the same unmarked sphere. [Flag-image order](flag-images-and-spherehood-in-two-prime-tree-censuses.md) · [Prime-cycle and full-image argument](a-universal-tree-presentation-for-the-sphere-count.md#rigidity-and-the-fixed-imprimitive-image)

The [verifier](verify_nonlocal_port_permutations.py) builds all unpadded matching tables through seven pieces, compares sphere recognition with noncrossing, and checks both the surface genera and the fixed-map prime padding on a smaller complete range. The successes are \(1,2,5,14,42,132,429\). This family rules out an iterated-logarithmic gain from freely permuting this one bank. The remaining counting problem allows coordinated changes to multiple banks of incidences.

## A second bank cannot remove the first link obstruction by itself

Keep the same assignment of star roles and additionally send the old black star \(\{6j+3,6j+4\}\) to its old type of white star in piece \(\tau j\), for an independent \(\tau\in S_l\). Its colour-3 destinations become \(E_{\tau j},D_{\tau j}\) and its colour-1 destinations become \(D_{\tau j},E_{\tau j}\). The two fixed shore maps again survive. Write \(g(\alpha)=(l+1-c(\alpha)-c(\alpha\rho))/2\). The connected 023 link now has genus
\[
                   g(\pi)+g(\pi\tau)+\frac{l-c(\tau^2)}{2}.
\]
Indeed, the connectivity proof for the \(A,B,F\) letters is unchanged. The 23 orbits on \(D,E\) alternate the two types while applying \(\tau\) at each step, adding \(c(\tau^2)\) cycles. The 23 count is now \(c(\pi)+c(\pi\rho)+c(\tau^2)\). In the 03 words a lap from an \(A_j\) to the next \(A\) visits \(A_{\tau\rho\pi j}\), and a lap between \(F\)'s visits \(F_{\pi\tau j}\). The 03 count is therefore \(c(\pi\tau\rho)+c(\pi\tau)\) by cyclic conjugacy, giving the genus formula.

Consequently a spherical registration in this two-bank sector requires \(\pi,\pi\tau\) both noncrossing and \(\tau^2=1\). There are at most \(\operatorname{Cat}_l^2\) successful choices among \((l!)^2\), since \(\pi\) and \(\pi\tau\) determine \(\tau\). This is a necessary test in the two-bank sector. The one-bank theorem above gives sufficiency when \(\tau=1\). The bounds leave open transports exchanging the two white star roles across pieces.

## Small census allowing the two destination roles to mix

Take all \((2l)!\) bijections from the two marked black stars per piece to the two marked white stars per piece. Keep the canonical cyclic phases of the two six-site seeds: the ordered black pairs are \((1,2)\) and \((3,4)\) within a piece; into the first white role use \((B,F)\), and into the second use \((D,E)\) from the first black role and \((E,D)\) from the second. The colour-1 transport reverses the colour-3 order on each pair. The number of successes by \(k\), the number of first-role black stars sent to second-role white stars, is

| Pieces | Candidates | Sphere counts at \(k=0,1,\ldots,l\) | Total spheres |
|---:|---:|---|---:|
|1|2|1, 1|2|
|2|24|2, 4, 2|8|
|3|720|5, 15, 15, 5|40|
|4|40,320|14, 56, 84, 56, 14|224|

Only the destinations of the two marked stars move. The preceding fixed-image proof extends: the two stars have two sites each, the 13 permutation on either shore retains its cycles, and the only equal 1 and 3 exits are still at the entrance and the \(6j+5\)'s. The individual matchings on ports can change sign with the chosen phases, so equality of the signed character throughout this enlarged pool is asserted only after naming colours compatibly. The table agrees with \(\binom{l}{k}\operatorname{Cat}_l\) over this range. No claim for larger \(l\) follows from the finite computation. The [mixed-role verifier](verify_mixed_role_flag_registrations.py) rejects nonzero mod-two homology and applies Regina sphere recognition to all remaining candidates.
