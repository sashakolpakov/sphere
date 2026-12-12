# Repairing missing or incorrect contact partners with positional marks

On the original fixed-knot banks, **one \(k!\)-valued inscription and one chosen leaf** repair every sliding interval of at most \(k\) missing partners. The chosen leaf can be marked by a two-module pendant, costing exactly \(52q\) tetrahedra in the native lift of a fixed \(q\)-tetrahedron knot pair. If the numerical inscription already uses a catalogue tree, the location of that same tree selects the leaf at zero additional size. The marks are chosen before the location of the damage is known. The decoder also uses the surviving assignments.

For scattered damage, take \(k=\min(j,e+2t)\) when there are at most \(e\) visibly missing partners and at most \(t\) wrong reports at other source positions. The same \(k!\)-valued inscription, together with \(k\) chosen leaf positions, gives exact recovery on **every input and every permitted corruption**. The positional marks use \(k+(k\bmod2)\) extra modules, with all numerical bank and catalogue choices still available.

## Spending a few modules on positions

There is an unconditional count of bare spheres behind the positional saving. Fix the two original bank trees and every internal slot choice. Put one pendant on each of \(s\) chosen source leaves and unweld all original matching contacts, with \(s\) even. The native sphere lift has exactly \(26qs\) more tetrahedra than the lift without pendants. The rooted actions read the selected leaves, and at most \(24q\) actions give one bare triangulation. Hence this operation produces at least \(\binom js/(24q)\) different bare spheres of that exact size. Its logarithmic yield per **additional** tetrahedron is at least \(\log(j/s)/(26q)-\log(24q)/(26qs)\) for \(s>0\). The original banks already cost \(\Theta(j)\) tetrahedra. This distinguishes the marginal gain from a bound measured against the whole sphere.

Form a finite graph on the starting family of permutations, which may be the whole symmetric group. Join two inputs when the same received data can arise from either. A proper colouring gives a precomputed inscription: enumerate compatible inputs consistent with the received data and keep the one with the inscribed colour. Encoding and decoding require no bound on computation time.

For a sliding interval, one can use the graph joining distinct permutations that agree off *some* window of exactly \(k\) positions. It includes every shorter interval. Its maximum degree is at most \((j-k+1)(k!-1)\), as each window offers at most \(k!-1\) other orders. Hence a fixed greedy colouring uses at most \((j-k+1)k!\) colours. Write each colour uniquely as \(u\,k!+z\) with \(0\le z<k!\) and \(0\le u<j-k+1\). Store \(z\) in the ordinary register below. At source leaf \(u\), counted from zero, attach a path of two modules using spare slot two at the leaf. The extra module keeps the parity even. Reading the bank to its known depth identifies the chosen leaf. Alternatively attach the single nonempty numerical catalogue at leaf \(u\) in slot one, and find both its location and its shape in the bank traversal. Either construction leaves slot eight available for the original matched contact. The numerical alphabet \(k!\) here is supplemented by a positional choice.

On all of \(S_j\) the degree is exactly \((j-k+1)(k!-(k-1)!)+(k-1)!-1\). Assign each neighbour to the first position where it differs. If \(a=\min(k,j-i+1)\) positions are available from that position \(i\), the number of reordered windows moving \(i\) is \(a!-(a-1)!\). The shorter windows at the right end telescope.

For a counting application that uses the \(k!\) states alone, keep the \(k!\) largest classes of the greedy colouring. They contain at least \(1/(j-k+1)\) of **any** starting family, and their colours repair every sliding interval on that subfamily. Or keep every input and store only \(z\). For every received array this allows at most \(j-k+1\) possible completions, one per \(u\). Both conventions cost at most \(\log(j-k+1)\) in the logarithm of the counting bound.

For the scattered case, two compatible permutations differ in at most \(k\) positions. At most \(e\) positions are blank, and outside them each candidate disagrees with the report at at most \(t\) positions. For a nonidentity permutation difference supported on at most \(k\) sites, extend its support to a \(k\)-set. On each such set there are at most \(k!-1\) possible neighbours. Greedy colouring therefore uses at most \(\binom jk k!\) colours, also at \(k=0\) or \(k=j\). Store the remainder \(z\) as before. Use the quotient \(u<\binom jk\) as the rank of a \(k\)-subset of the source bank and attach one pendant module in slot two of each selected leaf. If \(k\) is odd, install one additional module in slot three of the first source leaf. The catalogue uses slot one and the old contacts use slot eight. The reader finds the subset directly in the repaired tree. With \(q\) fixed the extra native lift contains exactly \(26q[k+(k\bmod2)]\) tetrahedra above the chosen numerical register. These positions store the checksum and need not coincide with the eventual damaged positions.

For a polynomially sparse budget the positional marks alone suffice, preserving **every internal slot digit** for other data. Fix \(0<\epsilon\le1\) and \(1\le k\le j^{1-\epsilon}\). With \(v=\lceil2k/\epsilon\rceil\) and all sufficiently large \(j\) depending only on \(\epsilon\), one has \(v\le j\) and
\[
              \binom jv\ge(j/v)^v\ge j^k\ge\binom jk k!.
\]
Indeed \(\log(j/v)\ge(\epsilon/2)\log j\) uniformly in this range. A \(v\)-subset of source leaf pendants holds the entire scattered-error colour, including its numerical remainder. Adding the parity module when necessary costs at most \(v+1=O_\epsilon(k)\) modules in total over the unchanged banks. Choosing \(v=\lceil4k/\epsilon\rceil\) instead gives \(\binom jv\ge j^{2k}\), sufficient to specify any prescribed \(k\) exact pairs with both supports, since \(\binom jk^2 k!\le j^{2k}\). At a fixed positive \(k\) these costs stay bounded as the bank size grows. The pre-existing bank of \(4j-2\) modules supplies the distinguishable positions.

## A numerical inscription for a sliding interval

Let \(\pi\) match two ordered banks of \(j\) leaves. Before cutting any contact, one can write an inscription of
\[
                              \log(k!)+O(k)
\]
nats that recovers \(\pi\) whenever the missing partners lie in **one interval of at most \(k\) source leaves**. The decoder receives the surviving source-to-target assignments with gaps. The interval may be chosen after inscription, and the bound is uniform in \(j\ge k\). Even a predetermined interval of length \(k\) requires \(\log(k!)\) nats because its target set permits \(k!\) orders. Exchanging the banks gives the same result for one target interval.

The inscription fits into the existing choices of contact slots on the binary banks. The size of that physical register, and the distinction between storing the inscription and retaining the other contacts in a sphere, are given below. All logarithms are natural.

## Summing the orders used in a binary merge

If all losses occur in one member of a fixed partition into packets of size at most \(k\), the **exact** alphabet of \(k!\) inscriptions suffices. Rank the order of the values in each packet relative to their own sorted set and sum these ranks modulo \(k!\). The other packet ranks are computable from the survivors. Subtraction gives the bad packet's rank, and the unused targets outside the good packets give its full set of values. A packet of size \(k\) attains the lower bound if it can be erased entirely. In particular a missing subtree of at most \(k\) leaves in the binary bank has this exact budget when \(k\) is dyadic, by taking the fixed partition at that depth.

For \(k=1\), the single missing value is the sole unused target and the inscription is empty. For \(k\ge2\) take \(b=2^{\lceil\log_2 k\rceil}\). Append distinct known dummy values larger than every target to pad the input to whole blocks of \(b\) positions. For each \(B=2,4,\ldots,b\) in the dyadic progression, partition the padded list into aligned blocks of \(B\). In each block sort its values and record for each value whether it came from the left or the right half. This word has \(B/2\) occurrences of each symbol. Give it a rank from zero through \(Q_B-1\), where \(Q_B=\binom B{B/2}\).

Put \(D_B=1+\lceil(k-1)/B\rceil\). For each residue class of block indices modulo \(D_B\), store the sum of the corresponding word ranks modulo \(Q_B\). The possibly damaged blocks at this scale lie in a run of at most \(D_B\) blocks. Their indices are distinct modulo \(D_B\). Every undamaged block's rank can be computed from the surviving entries. Subtraction from the stored sums recovers the missing word ranks separately. This step uses the blank positions and the surviving values alone.

There is one more row of sums. For every two *adjacent* top blocks of length \(b\), rank their merge word modulo \(\binom{2b}b\). Store its sums by the left block's index modulo three. The erased interval meets at most two adjacent top blocks. All adjacent-pair words that meet those damaged blocks therefore have at most three consecutive starting indices. The same subtraction recovers each of these words.

Take the union of the damaged top blocks, including every position of each such block. Its entire set of values is known by removing the exterior values from the padded target set. For two top blocks, their recovered adjacent-pair word divides this set between them. For one top block its set is already determined. In each damaged top block apply the recovered dyadic words recursively to divide the sorted value set between the two children. The singleton sets at the end are exactly the missing assignments. Deleting only some of the partners in the interval also meets the hypotheses.

The logarithm of the number of inscriptions is at most
\[
       \sum_{B=2,4,\ldots,b}D_B\log\binom B{B/2}
                       +3\log\binom{2b}b .
\]
Each level contributes at most \((k+2B)\log2\). There are \(\log_2 b\) levels, their block sizes sum to less than \(2b\), and \(b<2k\). Thus the displayed quantity is at most \(k\log k+O(k)=\log(k!)+O(k)\), including the sums over adjacent blocks. The bound has no start-position header and applies to non-dyadic \(j\) and \(k\).

Independent damage at two locations changes the dependence on \(j\). Consider the identity and each of the \(\lfloor j/2\rfloor\) individual swaps of positions \((1,2),(3,4),\ldots\). Any two of these permutations agree off at most two intervals of two positions. A common code that repairs *all* pairs of such intervals must assign different inscriptions to all \(\lfloor j/2\rfloor+1\) permutations. This holds even when the decoder is told the intervals and at most four partners are missing.

## How many records the two original banks can carry

Use the two complete contact trees of height \(h\), with \(j=2^h\ge2\), joined at their roots by the distinguished contact. The knot's tripod identifies the source and sink roots. The incoming edge fixes slot zero at each module, and the permutation \(BA\) orders the other eight slots cyclically from it. Choose any two of these slots for the children of an internal module, with the smaller slot specifying the first child. There are 28 choices at each of \(2j-2\) internal modules. Breadth-first recovery fixes every such choice, including after unwelding the matching contacts in slot eight of the leaves. The number of distinct rooted records is exactly \(28^{2j-2}\). The two trees together use \(4j-2\) modules. [Physical slots and unwelding](prefix-matchings-recovered-after-unwelding-fixed-knot-covers.md) · [Root and sheet-action inverse](rooted-contact-trees-and-recoverable-cyclic-knot-covers.md)

A second use of this register is to store any *prescribed* \(k\) original pairs, including both sets of positions. There are exactly
\[
                         M_{j,k}=\binom jk^2 k!
\]
partial injections. In each record order the two supports by their original bank positions and take the permutation between those orders. Ranking the two supports and this permutation gives a single index. Every such partial injection extends to a full matching. Thus \(M_{j,k}\le28^{2j-2}\) is necessary and sufficient for an exact record of **every choice** on this fixed scaffold. Distinct native actions can share an uncoloured lift, with the bounded multiplicity given below.

There is also a local version. On each of the \(j\) bottom parents, partition the 28 configurations into four groups of seven. Their group records which of the two children are selected, leaving seven free states there. Conditional on a prescribed pair of supports the remaining capacity is exactly \(7^j28^{j-2}\). A global rank for the supports uses the sharper preceding count when the support sizes are fixed.

To enlarge the register, attach a rooted eight-slot tree with \(t\) modules in slot one of the lexicographically first source leaf. The parent uses slot zero there and the original matching uses slot eight. This graft leaves all 28 choices at every internal module available. The reader stops both banks at depth \(h\) and finds the graft at its prescribed site. With \(T_0=1\) and \(T_t=t^{-1}\binom{8t}{t-1}\) for \(t\ge1\), the exact total number of states is \(28^{2j-2}T_t\). Take even \(t\) to obtain the established full symmetric monodromy. Arbitrary partial records of the specified size then fit exactly when \(M_{j,k}\le28^{2j-2}T_t\).

There is a larger register at the same degree if the extra modules may occupy any terminal slots. On both banks every terminal has seven slots \(1,\ldots,7\) available in addition to its parent and matching slots. Put an optional rooted eight-slot tree in each of these \(14j\) distinguishable slots. Traversing the banks to the known depth still identifies every tree's attachment, its full shape and the matched contacts. For \(s\) added modules the exact inventory of this convention is
\[
 28^{2j-2}[z^s](1+T(z))^{14j}
 =28^{2j-2}\frac{14j}{8s+14j}\binom{8s+14j}{s},\qquad T=z(1+T)^8.
\]
The equality follows by Lagrange inversion, including the constant term separately. For \(1\le s=o(j)\) the forest contributes \(s\log(j/s)+O(s)\) nats, compared with \(O(s)\) for one graft at a fixed leaf. One may rank a whole colour in this forest register directly. The formula counts its terminal slots once, including any slots that the separate positional-mark convention uses for pendants.

For instance let \(a=2\log28\). The largest \(k\) for which every partial register fits with \(t=0\) satisfies
\[
             k=\frac{a j}{\log j+\log\log j+1-\log a+o(1)} .
\]
Indeed \(\log M_{j,k}=2\log(j)_k-\log(k!)=k(2\log j-\log k+1)+O(k^2/j+\log(k+1))\) for \(k=o(j)\), where \((j)_k=j!/(j-k)!\). The threshold is first \(k\sim aj/\log j\). At that scale the logarithmic increment from rounding \(k\) and the displayed error are both \(o(k)\), giving the stated denominator.

## What the closed sphere retains

Set the slots before welding the input matching and encode either a partial injection or the precomputed interval inscription by its index. Unwelding one sheet at each of the \(j\) additional contacts leaves a connected tree of \(4j-2+t\) modules. The fixed-knot theorem gives a sphere cover of the **same knot** of degree \(26(4j-2+t)+4\). Lifting a fixed \(q\)-tetrahedron knot pair gives exactly \(q[26(4j-2+t)+4]\) tetrahedra. For a given uncoloured lift there are at most \(24q\) projected records by propagation from one flag. The sheet action itself reads its slot record exactly. These size statements use the freedom to select the original bank slots before the cuts. [Cover theorem and flag bound](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md)

The partial-register output by itself certifies the specified \(k\) pairs. The interval inscription by itself supplies only the sums. If a closed sphere separately recovers the assignments off one interval, with leaves named in the same bank orders, the two records recover the entire matching. The sums can be put on the pre-existing banks if their slot choices are free and retained. A separate sphere carrying the sums can instead be joined at a marked face, paying its size in addition to that of the survivor sphere. The missing geometric estimate for this application is the size of a sphere retaining those outside assignments. Unwelding all the contacts alone does not provide them.

## Scattered missing or misread pairs

There is a simpler universal inscription when the damage can occur anywhere. Suppose a later sphere record supplies a value in each position except for at most \(e\) visible gaps. Up to \(t\) of the supplied values may be wrong at unknown positions. Fix \(m_0=\min(j,e+2t)\). If \(m_0=0\) there is nothing to repair. Choose a prime \(j\le q<2j\), name both banks by \(0,\ldots,j-1\), and print
\[
               \sum_{i=0}^{j-1} i^\ell\pi(i)\pmod q,\qquad
                            1\le\ell<m_0 .
\]
All permutations have the same zeroth sum. If two candidates fit the later record, they disagree in at most \(m_0\) positions. Subtract their moments through one less than the number of disagreements, including the zeroth moment. On those positions the Vandermonde determinant is a product of nonzero differences modulo \(q\). It forces every differing value to be equal modulo \(q\), hence equal as a bank index. The decoder can enumerate candidates, and for pure erasures it can directly solve this linear system on the known blank positions. This argument permits wrong values that repeat another target.

The extra inscription takes at most \(\max(0,m_0-1)\log q\) nats. **Even scattered gaps and unlocated wrong partners with \(e+2t=O(j/\log^*j)\) can therefore be corrected within the iterated-log tetrahedron budget.** The mark is chosen from the original full matching before any loss occurs. At \(e\asymp j/\log^*j,\ t=0\) its logarithmic alphabet is \((1+o(1))\log(e!)\), asymptotically the least necessary even if the \(e\) erased positions had been fixed beforehand. At the smaller scale \(e+2t\le c j/\log j\) for any fixed \(c<2\log28\), the check fits in the two banks without adding modules. The interval inscription above gives a much smaller price for a single short interval in a very long bank.

The geometric premise is a record of the *indexed* approximate partners in the sphere. A separate registered sphere letter can carry the check when a proposed repair does not preserve the slot choices. Joining two flagged sphere letters costs four additional tetrahedra per letter. One can store the image of the register's flag in the fixed knot-pair base at constant cost to read its projection uniquely, and make the final flag intrinsic by fixed-role subdivision. [Recoverable sphere words](two-pillows-for-flagged-sphere-words.md) · [Encoding simplex roles](expanding-matchings-and-recoverable-sphere-surgery.md)

The [scattered-error verifier](verify_scattered_contact_moments.py) checks all syndrome collisions on small supports and independently reconstructs permutations from noisy survivor arrays. Burst erasures in permutations also have a separate coding-theory literature. [He, He and Zhou, 2021](https://journal.xidian.edu.cn/xdxb/EN/10.19665/j.issn1001-2400.2021.03.006)

There is a quantitative price if the numerical part goes in a separate sphere. For an alphabet of size \(D\), use one donor from \(D\) distinct bare sphere types of the same size, taking a fixed flag on each type. With \(b=10.49241488\), the certified strict lower rate gives such donors on \(\lceil\log D/\log b\rceil\) tetrahedra for every sufficiently large \(D\). For smaller \(D\) enlarge an absolute constant. The flagged two-letter word costs eight further tetrahedra beyond the two input sizes and identifies the donor's bare isomorphism type. Thus the marginal cost for the numerical part, when counting unflagged outputs with the final flag ambiguity of at most \(24N\), is at most \(\log D/\log b+O(1)\). This converts an improvement in the sphere growth rate directly into a smaller coefficient in the marking cost. [Certified sphere rate](recursive-join-floors-and-the-unrestricted-sphere-rate.md) · [Exact flagged join](two-pillows-for-flagged-sphere-words.md)

## A closed sphere retaining clustered outside assignments

For \(j=2^h\), put the inscription in the \(m=4j-2+t\) modules above. Unweld only the contacts that are to be erased. Write \(P\) for the remaining set of source-target leaf pairs. Let \(d\) on \(P\) be the sum of the source-tree and target-tree edge distances, and let \(W(P)\) be the weight of a minimum spanning tree in this metric, with weight zero for at most one pair. A single sphere containing the actual outside contacts and the bank inscription has size
\[
                         O\bigl(m+W(P)\bigr).
\]
When the unwelded source positions fit one interval of length \(k\), the sphere therefore recovers every original partner.

Use the two banks, their joining edge, and the catalogue graft as the initial spanning tree of the contact graph. Partial unwelding gives the actual fixed-knot action of this tree plus the \(|P|\) remaining contacts, whose domain is \(\#^{|P|}(S^1\times S^2)\). If \(P\) is empty the unwelded cover is already a sphere. Otherwise choose one pair as root of a spanning tree of weight \(W(P)\) and insert the other pairs after their parents. For the root contact use its return path of length \(2h+1\) in the initial tree. For a child pair \((u,v)\) with parent \((u',v')\), use the source-tree path from \(u\) to \(u'\), the earlier contact \(u'v'\), and the target-tree path from \(v'\) to \(v\). The resulting return path is simple since the two bank trees are disjoint. Its length is \(1+d((u,v),(u',v'))\).

In the partially unwelded cover, double the \(|P|\) non-tree contact co-cores. The parallel surgery loop for insertion \(i\) crosses its own doubled sphere once, with sign \(+1\) or \(-1\), and otherwise crosses only earlier ones. Applying the punctured-sphere relations in reverse insertion order kills the loop meridians in the exterior. Applying the longitude fillings in insertion order then kills the ambient free generators. The resulting simply connected closed orientable manifold is \(S^3\). The off-spine paths retain the marked three-coloured graph, and the existing surgery construction prices all parallel lanes, tube congestion and filled solid tori additively in the route lengths. The sum of return lengths is at most \(2h+|P|+W(P)\), with \(2h+|P|=O(m)\). Reading the tripod and the three edge roles gives the depth-\(h\) banks and their slots. A slot-eight contact at a leaf identifies its surviving partner, an empty slot eight identifies a gap, and the graft uses the distinct slot one. A fixed role subdivision prices the marks within the stated bound. [Ordered surgery and marked inverse](routing-fixed-knot-surgery-loops-through-a-spanning-tree.md)

There is a direct sufficient condition on the observed prefix pairs. For \(P\ne\varnothing\), let \(C_\ell\) count the occupied pairs of length-\(\ell\) prefixes, so \(C_0=1\). At each occupied prefix pair of depth \(\ell<h\), pick one representative contact from each occupied child and join those representatives in a star, keeping its centre as the parent representative. The union of these local stars joins all contacts in a tree. There are \(C_{\ell+1}-C_\ell\) edges added at depth \(\ell\), each of sum distance at most \(4(h-\ell)\). Telescoping gives
\[
 W(P)\le 4\sum_{\ell=0}^{h-1}(h-\ell)(C_{\ell+1}-C_\ell)
        =4\sum_{\ell=1}^h(C_\ell-1).
\]
Conversely at every depth \(\ell\) any spanning tree has at least \(C_\ell-1\) edges crossing between occupied cells. An edge whose endpoints share \(r\) initial bits in both coordinates, with \(r\) maximal, crosses exactly \(h-r\) such levels and has sum distance at least \(2(h-r)\). Therefore \(W(P)\ge2\sum_{\ell=1}^h(C_\ell-1)\).

In particular, if \(W(P)=O(j)\) and \(k\le c j/\log j\) with a fixed \(c<2\log28\), the entire matching survives in one \(O(j)\)-tetrahedron sphere. All burst sums fit in the original slots since \(\log(k!)+O(k)\le(c+o(1))j\). At the larger budget \(B_j=j\log j/\log^*j\), the same conclusion holds with \(O(B_j)\) tetrahedra whenever \(W(P)=O(B_j)\) and \(k=O(j/\log^*j)\). Indeed the inscription then has \(O(B_j)\) nats and an even \(O(B_j)\)-module graft suffices by the exponential growth of \(T_t\). These are guarantees for clustered survivors. The family of surviving relations with at most \(s\) occupied prefix pairs itself has a description of \(O(s)\) bits by the four child-presence bits at each occupied node. The construction prices the geometric side information used by the repair.

The [decoder check](verify_burst_marks_on_fixed_knot_banks.py) removes actual values from the permutation and reconstructs them from the survivor array and the residue sums. It exhausts every permutation, budget and interval location through six contacts, then tests longer non-dyadic arrays with full and partially blank intervals.

The [sheet-action check](verify_burst_marks_in_sheet_actions.py) builds all three meridian involutions, independently renames their sheets, and reads every bank digit, the first-leaf graft, the positional pendants and the matching from those involutions. It splits the matched sink joints from their source leaves directly in the renamed action, renames the result again, and recovers the digits, graft and pendants from the repaired action. All 28 child-slot pairs and a branching four-module graft are exercised. One case writes the actual residue sums into the slot digits. Another reads the numerical remainder and a nonzero positional quotient of a greedy colour, using the single pendant and known parity module convention. Both repair genuinely blanked partner arrays from their post-unwelding marks. The original thirteen-row plat and monodromy checks run on both actions.
