# Recording a prescribed subset of edge incidences in a closed sphere

Fix a fully flagged one-vertex sphere triangulation \(T\) of size \(n\) with four-edge-connected dual. Its flag selects a physical face \(F\) and a particular side on a physical edge \(e\). There are \(d=r(T)=\deg(e)-m_F(e)\) remote incidences, where \(m_F(e)\) counts all sides of \(F\) on \(e\). Each remote incidence specifies a physical face different from \(F\) and one of its parameter sides on \(e\). A complete flag on a connected table kills its automorphisms, so these are distinguishable even if a physical face occurs more than once.

Choose **any prescribed \(k\)-element subset** of the \(d\) incidences. Choose an ordered sequence of \(k\) left donors, each also fully flagged with four-edge-connected dual, of arbitrary sizes \(s_1,\ldots,s_k\). In each donor choose one of its remote incidences independently. A single final tetrahedron flag reads the original right sphere, the subset, all the left donors in order, and their individual choices. The result is a one-vertex \(S^3\) with four-edge-connected dual and exactly
\[
                          n+\sum_{i=1}^k(s_i+8)
\]
tetrahedra. For fixed \(k\) the construction is injective. Two choices of terminal edge orientation at every step give a further \(2^k\) distinct fully flagged results per input.

## Recording and reading the subset

At each step use the [two-address join](two-remote-addresses-in-a-repeatable-four-connected-sphere-join.md) with the current table on the right and the next donor on the left. In the right edge link order the surviving candidate sites from the new seam \(I\), in a direction determined by the fully framed construction. Choose the first member of the requested remaining subset in this order. The split at that member and \(I\) has a daughter that contains the subsequent sites. Root in the terminal tetrahedron on that daughter, at its exterior facet on \(I\). All remaining requested sites lie there, away from the rooted physical face. If the remaining set is empty, use the same suffix-bank convention. Either endpoint of the rooted edge can come first in the flag.

For the incidence trace, opening the receiving face inserts short excursions at its parameter sides. The tagged occurrences of other faces keep their order. At the chosen remote face it is possible for another parameter side of that same triangle to lie on the carrier. At this other occurrence the lune inserts a short interval. Trace the site to the descendant on one specified old bank. Banks can be chosen canonically from the current full flag, for instance by a deterministic traversal of the facet table. Different occurrences still give distinct parameter sides. The descendant is on the daughter containing the old occurrence and its face is away from the new receiving facet on \(I\). This convention also works when the two banks of the old face belong to one tetrahedron. The next step may use the orientation from its own flag. It only needs a direction in which to take the first remaining member.

Undo the join at the final flag to recover both framed donors, the two remote parameter incidences, and the terminal flag choice. Repeat on the recovered right donor \(k-1\) times. Starting with the recovered initial flag, replay the deterministic descendant convention to identify the chosen original incidences. This recovers the prescribed subset. Distinct terminal orientations decode to the same previous inputs only at the orientation where they were chosen, and are inequivalent there by rigidity of the recovered donor flag. The proof works with folded receiving faces and with left donors supplied by earlier assemblies.

The [exhaustive subset check on one donor](verify_prescribed_subsets_in_the_two_address_join.py) starts with five remote sites on four physical faces. With a fixed one-tetrahedron left donor at every step, the ten two-subsets yield 40 distinct flagged outputs at size 28, and the ten three-subsets yield 80 at size 37. Regina's flag-isomorphism tests and independent rooted face tables agree. Forgetting the final flag gives 20 and 40 sphere triangulations respectively.

## Counting all sizes together

Write \(q_N\) for the number of these fully flagged sphere isomorphism types of size \(N\). Put \(M_s=\sum_{|D|=s}r(D)\) over the left donor types and \(M(z)=\sum_{s\ge1}M_s z^s\). Then the construction proves the coefficientwise inequality
\[
 \sum_{n\ge1}z^n\sum_{|T|=n}
       \bigl(1+2z^8 M(z)\bigr)^{r(T)}
 \ \preceq\
 \sum_{N\ge1}\bigl(1+\lfloor(N-1)/9\rfloor\bigr)q_N z^N .
\]
Indeed the \(k\)th binomial term accounts for the subset, the two orientations per join and each sequence of left donors with their choices. For a given \(k\) there is just one decoding depth, even when all the sizes vary. An output of size \(N\) admits at most \(1+\lfloor(N-1)/9\rfloor\) candidate depths, since every layer costs at least nine tetrahedra. If one forgets the final flag, the additional loss at size \(N\) is at most \(24N\) for the whole record.

The construction spends eight cells per join in addition to the donor stock. Its right-side record is an arbitrary subset of \(d\) named incidences, with at most \(2^d\) possible readings. Here \(d\le6n\). It is the membership information that survives, with a deterministic order induced by the cuts. For a factorial matching the order carries additional information. In the [fixed-knot construction](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md), preserving a positive fraction of \(\log(j!)\) at \(j\asymp N\log^*N/\log N\) allows a total marking budget \(O(N)\), or \(O(\log j/\log^*j)\) tetrahedra per matched pair on average.

At precisely this density the membership record on any single right donor of size at most \(N\) has
\[
 \log\binom dj \ \le\ j\log(6eN/j)
   = O\!\left(N\frac{\log^*N\,\log\log N}{\log N}\right)
   =o(N)
\]
when \(j\le d\). The \(j\) extra orientation bits have the same sublinear bound. The missing information is the matching order on the chosen sites, which has \(\log(j!)=\Theta(N\log^*N)\) at this density. The count here concerns a fixed original donor and its subset choices; the generating-function inequality also counts the independent left donors.
