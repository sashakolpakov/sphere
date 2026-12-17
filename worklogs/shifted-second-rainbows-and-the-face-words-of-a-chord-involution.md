# Shifted second rainbows realize the face words of a chord diagram

Let \(p\) be any chord involution on the cyclic sequence \(0,\ldots,n-1\). Fixed points are allowed. There is a linear-size doubled partner order, with a prescribed simultaneous family of native cap curves, leaving the exact group
\[
 F_{2g}*\langle z\rangle .
\]
Here \(g\) is the genus of the orientable one-vertex chord diagram of \(p\), with its fixed endpoints omitted. The surviving face disks and their cyclic orders are accessible in the registered corner ribbon. In particular, the construction produces a factorial family with one distinguished cap of length linear in the number of named chords. Its prefix words have a controlled form on both sides.

## The two sets of turns

Use the [single-bank mirror bouquet with its root seals](single-letter-eliminations-and-four-step-cap-bridges.md). Index \(m=2n\) positive letter edges by \(E_i=2i\) and \(O_i=2i+1\). Define \(\mu(E_i)=O_{p(i)}\) and \(\mu(O_i)=E_{p(i)}\). The input order on the \(m\) doubled blocks is \(\lambda(s)=m-1-\mu(s)\). Both mirror disks have a positive and a negative endpoint per letter, a rung in each gap, and the same linear crossing cost. Traverse every edge from its positive endpoint to its negative endpoint.

On the upper disk use all two-edge curves \((s,\mu s)\), taking just one per unordered pair. Their turns go from negative site \(s\) to positive site \(\mu s\), which is at position \(m-1-s\) in the closing list. These arcs are nested in this disk. On the lower disk use the cycles of \(\mu C\), where \(C(s)=s+1\bmod m\), omitting the cycle that contains \(m-1\). Each turn therefore joins negative site \(s\) to closing position \(m-2-s\) for \(s<m-1\). All these arcs are again nested. Each site lies on at most one curve in its own disk and the two disks use different edge strips. Thus all curves in both sets are simultaneous. Their total number of traversals is at most \(2m\).

The upper rows give \(u_{O_i}=x_{p(i)}^{-1}\) for \(x_i=u_{E_i}\). On even positions \(\mu C\) acts as \(p\), so the even rows of the second batch identify \(x_{p(i)}=x_i^{-1}\) for each two-cycle of \(p\) and kill each fixed-point variable. Thus both parities at index \(i\) now read \(x_i\). On odd positions the successor is \(i\mapsto p(i+1)\), with indices taken cyclically. These cycles are the faces of the ordinary one-vertex ribbon graph in the indicated cyclic order, with opposite ends of an edge reading inverse letters. A fixed point is a spur carrying the trivial word and can be removed. If every point is fixed the single face reads the trivial word. The deleted odd cycle is precisely the face that contains \(n-1\).

After adding all but that face, the usual polygonal presentation is the fundamental group of the orientable surface with one disk removed. Equivalently, eliminate one boundary edge at a time along a dual tree rooted at the omitted face. With \(e\) paired chords and \(f\) faces there remain \(e-f+1=2g\) free generators. The root generator \(z\) does not occur in either set of curves. This proves the group assertion in the actual chart.

## One capped face with an arbitrary partner order

Choose any permutation \(\sigma\) of \(t\) names. Form the cyclic list of endpoints
\[
 d,\quad b_1,A_1,\bar b_1,\quad\ldots,\quad
 b_t,A_t,\bar b_t,\quad
 \bar A_{\sigma(1)},\ldots,\bar A_{\sigma(t)},\quad\bar d .
\]
Pair each positive occurrence to its barred occurrence. The odd successor fixes the last site. Its only other cycle has the following oriented word, starting at \(d\):
\[
 d\, b_1^{-1}\cdots b_t^{-1}\,
 \prod_{j=1}^{t}\left(A_{\sigma(j)}b_{\sigma(j)}A_{\sigma(j)}^{-1}\right).
\]
Indeed the successor sends each barred \(b_i\) to the next barred \(b\), except that the last goes to the \(A\) of the first closing name. In each closing triple the next two steps visit its private \(b\) and its barred \(A\). The last barred \(A\) returns to \(d\). It follows that the genus is \(t\), the entire long cycle is a genuine lower cap, and its row eliminates \(d\). All \(t!\) orders have distinct based chord involutions. The order can be read back from the based mirror input by undoing the reversal and the parity split.

In the quotient setting every \(b_i=1\), the long cap has \(d=1\). All of its prefixes then have word 1 except within the three consecutive turns of a single closing name, where the prefix is \(A_i\). This statement gives the two sets of actual cap-spoke voltages after such relations have been imposed. Completing the remaining \(A_i\) needs compatible curves on the resulting frontier; distinct named spokes alone do not provide those curves. [Physical turn and word checker](verify_shifted_face_caps_for_a_chord_involution.py)

## Simultaneous five-band meridians

All the relations \(b_i=1\) used above are themselves available at total cost \(5t\), on the actual frontier after the upper and shifted lower caps. Number the names from zero in the following port formula. Write \(a=3i+1\), \(j=2a+1\), \(v=2p(a+1)\), and \(u=v+1\). A dart is specified by its disk, its site, the sign of its position and its role, edge or subsequent rung. Take the following five traversals in order:
\[
 (L,j,+,e),\quad (L,u,+,r),\quad (U,j,-,r),\quad
 (L,v,+,r),\quad (U,j+1,-,r).
\]
Choose the surviving side of the first band that closes the route. Its voltage is \(b_i\) and every rung is empty. The five turns take place in five private octagons. Here is their complete rotation table, omitting the disk name. Use \(e_s^+,r_s^+\) for an edge or rung at a positive position, and similarly at negative positions. Each star denotes a new cap spoke. Rows are in arrival order, up to positive cyclic rotation.

| Turn | Successive ports of its octagon |
|---|---|
| 1 | \(e_u^+,*,e_j^-,r_{j-1}^-,e_{j-1}^-,*,e_{j+3}^+,r_u^+\) |
| 2 | \(e_u^+,r_u^+,e_{j+3}^+,*,e_j^-,r_j^-,e_{j+1}^-,*\) |
| 3 | \(e_v^+,*,e_{j+1}^-,r_j^-,e_j^-,*,e_u^+,r_v^+\) |
| 4 | \(e_v^+,r_v^+,e_u^+,*,e_{j+1}^-,r_{j+1}^-,e_{j+2}^-,*\) |
| 5 | \(e_j^+,*,e_{j+2}^-,r_{j+1}^-,e_{j+1}^-,*,e_v^+,r_j^+\) |

To obtain the table, retain the two sides of each used edge. From an arriving side, follow the old disk rotation to the next dart, unless the side starts a turn of one of the two rainbow systems. In that case continue along that turn to its departure and insert one cap spoke. The positive-port partners of the sites used here have closing addresses reversed by \(\mu\), while the lower turn advances the negative numerical site by one. In the private triple \(p(a)=a+2\), \(p(a+1)=v/2\) and \(p(a+2)=a\). Substitution gives the successive ports displayed. In particular, the only negative rung indices in these five rows belong to \(j-1,j,j+1\), disjoint for the different private triples. Within a triple the displayed rows differ in their full order. The five turns are therefore independent across all names. The shared turn and signed-word check also verifies that the indicated edge side is unique. [Octagon certificate](verify_private_chord_meridian_octagons.py)

Every named permutation now has, at linear total volume, free residual \(F(A_1,\dots,A_t)*\langle z\rangle\) and two genuine opposite cap disks with the controlled prefixes above. The \(t\) further relations needed to leave the single root generator still have to be placed on this frontier.
