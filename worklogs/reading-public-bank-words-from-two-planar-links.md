# Reading the public-bank words from two planar links

Let \(\mathcal W_{\le L}\) be the set of words writable with at most \(L\) tetrahedra by the [single public bank and its phase shortcuts](marking-an-alphabet-by-shortcuts-in-one-vertex-link.md). Use the direct source lookup and the prescribed two guard switches. Allow the bank occurrence, the shortcut path and the order of the writes within each phase to depend on the entire word. Then, for an absolute \(c\),
\[
                         |\mathcal W_{\le L}|\le e^{cL}.
\]
Here the input alphabet is the chain of phases actually created, including empty phases. The estimate concerns the words these particular moves record. It makes no estimate of the number of arbitrary triangulations of the sphere.

## The order in the working link

Write \(U\) for the final working vertex, \(A\) for the public vertex and \(z\) for the pole. A vertex in a link is a direction along one true edge. In particular there may be several directions from \(U\) to the same \(A\). Colour each original \(UAC_i\) face at its birth, and carry the colour to both copies when that face is slit. These colours require one bit per final face.

Before the first lookup, these faces occur around a single \(UA\) edge in order \(C_1,\ldots,C_n\), and all the available bank faces occupy the gap between the last and first marks. To see the order, follow \(UA\) through the [source preparation](a-source-clock-for-words-on-reusable-target-edges.md). The consecutive triples occupy successive intervals in the initial rotation. Detaching a triple from the public vertex replaces that interval on the public side by the cap on its two end faces. The new central direction occurs there between its old neighbours. The lune on that central direction inserts the one \(UAC_i\) face there. A shared end gap for consecutive triples is reused on its public side, which preserves their order. The choice of bank is outside all triples. The first phase pillow duplicates its bank face without introducing an intervening source. Later phase pillows avoid \(U\).

At a direct lookup the slit on \(UA\) meets its rotation at the chosen \(UAC_i\) and \(UAz\) faces. The two resulting rotations consist of the two complementary intervals, each with its copies of both cut faces. Thus each daughter inherits a consecutive list of sources ending or beginning at \(C_i\). Its bank occurrences lie in the gap around the outside of the list. All surviving occurrences of a bank face were in the old bank gap, and the two new copies bound the new intervals there. The two subsequent switches are along \(C_i z\) triangles. The passive centre has one direction to each of \(C_i,z\) across the two guard faces. The switches attach those faces on opposite shores, identifying the two working directions to \(C_i\) and the two to \(z\). They make no identification of the daughter directions to \(A\). The cuts and transfers at this job leave every other working source direction intact. The phase shortcuts and the final stamp lune have no \(U\) corner.

Equivalently each write subdivides the corresponding interval at its chosen source. After all writes the coloured faces in the \(U\)-link form an alternating path on \(n+1\) directions to \(A\) and \(n\) directions to the distinct \(C_i\). Choosing an endpoint of the path reads the original order. This uses the cut faces themselves and works for every chronological permutation allowed by the phase rule.

## Passing from a source in one link to its receipt in the other

The same induction leaves one true \(Uz\) edge. The cone on the source side of the lookup contains a tetrahedron \(UzC_iw_i\). Its two relevant rays in the final links are the \(UC_i\) on the path and the \(zw_i\) to that write's receipt. Later sources use different guard materials, and the subsequent administrative moves cut stamp or bank axes. The witness tetrahedron persists, the two source rays reunite as above, and the one \(zw_i\) edge never splits.

Mark one witness corner per source in the \(U\)-link. The triangles around its \(Uz\) direction and those around the \(zU\) direction in the other link correspond in cyclic order, since both are the tetrahedron sectors of the same edge. Specifying one pair of starting flags and a sense of rotation identifies the entire correspondence, including repeated material names. The corner of the matched \(z\)-link triangle designating \(w_i\) takes a fixed number of bits. This gives the ordered list of true receipt directions in the \(z\)-link.

## Reading the letter at each receipt

At \(z\), colour the two link triangles of each intermediate shortcut, each final stamp lune, and each phase pillow after the first. Mark the first stamp direction at birth by a corner of the first pillow. For the other pillows distinguish the fresh and preceding stamp corners. For a final lune distinguish the receipt and stamp ends of its printed side. The marks distinguish roles, without giving the numerical identities of stamps or sources.

In a lune the two new link triangles share one internal side. Their four outer sides occupy the two banks of each of two cut sides. A pillow has two internal sides and two outer sides at the cut. Mark the internal sides on their original triangles. For each operation one can describe in a bounded number of bits which of its outer sides continue each other across an old gluing, with the corresponding endpoint identifications.

These pairs can be decoded without recording their dates. Follow an old dual gluing through each new pair of continuing outer sides. Cutting a gluing subdivides such an interval. Gluing two internal sides at birth starts an interval whose endpoints belong to that operation. All sides of the administrative triangles have endpoints at \(z\)-directions of types \(A,R_j,w_i\). Subsequent source lookups slit the \(zU C_j\) and \(zU A\) faces at \(z\), and the passive split and switches use \(zC_j\) faces with a passive, working or fresh central tip. Each therefore misses all the sides of the administrative triangles. Only another administrative insertion can intervene on an internal gluing, or on the segment continuing outwards through its subdivisions.

Hence two marked internal sides glued directly together belong to the same birth pair. For a pillow require both internal gluings. At least one remaining birth pair is intact, since the chronologically last remaining insertion has no remaining subdivisions on its internal gluings. Remove any intact pair by a deterministic rule using the side numbering of the encoded map. Read its bounded outer-side data and splice the exterior sides through the specified continuations. Splicing restores the intervals even if a different intact pair could have been removed first. Repeat until all the marked pairs have been identified. This is a decoding of finite side tables and requires no topological operation in the reverse order.

To identify stamp materials, start with the equivalences of corner tokens at each final \(z\)-link vertex. At each decoded pair also identify the corresponding endpoints across its old cut sides. These additional identifications are true material equalities. Each \(zR_j\) is unique at birth. Only an intermediate lune on that very stamp direction can split it, and the endpoint identification across the cut reunites the two copies. Thus the decoder recovers all copies of each stamp. The \(zw_i\) directions stay unique. Each pillow now specifies the predecessor of its fresh stamp. This reads the chain starting at the first stamp, including its empty phases. The marked side of each final lune reads the stamp incident to its receipt, completing the word.

## Cost of the description

Both spherical links together have at most \(4L\) triangles, counted by tetrahedron corners. A rooted planar map of this size has a binary description of length \(O(L)\), including loops and parallel sides. For instance record a rooted plane spanning tree, the positions of the other half-edges in its contour and their noncrossing matching in the complementary disk. The triangle colours, the bank continuations and the distinguished corners take \(O(L)\) further bits. The relative rooting at \(Uz\) and the endpoint specifying the source order cost \(O(\log(L+1))\) bits. No list of tetrahedron identifications between the two maps is needed. This proves the estimate.

If a fraction \(p\) of the words of length \(n\) on \(g\) letters can use at most \(q\) shortcuts, the exact size of the construction gives
\[
             n\log g+\log p\le c(24n+2+2g+2q).
\]
For \(g\le n\), \(g\to\infty\) and \(p\ge e^{-O(n)}\), this forces \(q=\Omega(n\log g)\). In particular the sharing of shortcuts at this bank cannot supply the proposed sublogarithmic cost per letter on that many words.

The [Regina check](verify_phase_marks_on_one_public_bank.py) reconstructs the alternating path from actual final link incidences, checks its order and matches the true source and receipt edges around the common \(Uz\). The removal argument above handles the bookkeeping for arbitrarily interleaved stamp shortcuts.
