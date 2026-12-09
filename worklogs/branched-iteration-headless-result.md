**I do not have a scalable construction. The strongest exact unpaid step is a reusable passage through the two physical doors of an archived packet.** Restoring corner names does not supply that passage. I can make the missing condition precise and give a concrete target-path trace for the proposed core-preserving repair.

I read the note completely, including the sheet-order addition. All work was read-only.

For the corrected two-write proposal, let \(W\) denote the isolated source packet, and \(I,J\) the two outside pieces. **Conditional on obtaining the literal packet decomposition in the branched geometry**, the saved non-affine theorem gives the final attachments
\[
 I|_{f(T)}\sim J|_{f(T)},\qquad
 W^-_x\sim I_{f(x)},\quad W^+_x\sim J_{f(x)}
 \quad(x\in P).
\]
Thus the old direct interface has been replaced on \(f(P)\) by two different packet doors. This remains true when all original outside corner names have returned.

Suppose a proposed subsequent gate meets that interface in a trace \(\alpha\). Wherever
\[
\alpha\cap f(P)\ne\varnothing,
\]
the two outside traces end on **different physical doors**, at the corresponding copies of
\[
f^{-1}\bigl(\alpha\cap f(P)\bigr).
\]
They are not joined by the old \(I\)-to-\(J\) face pairing. A valid next cut must either bypass those traces using current \(b\)-fan faces, or connect them through actual cells of \(W\) and its collars.

This identifies a concrete certificate to seek:

> **Reusable packet-passage lemma.** Give a triangulation of the archived packet and its collars in which every required later source/unused-target gate has a passage between the specified door traces. After cutting along the passage, the retained current internal face pairings must form the required abstract ball. The subsequent corrected write must preserve the archived record and leave another passage of the same permitted form. Over the whole row, retained passage/collar material must cost \(O(q)\), or more generally \(o(q\log q)\).

The passage need not have bounded area. A later seam may traverse many archived packets for free if their existing triangulations support it. Conversely, a bounded repair **per traversal** is insufficient without cancellation or reuse: repeatedly retaining those repairs could exceed the permitted final cost. Temporary subdivisions followed by literal cancellation would satisfy the lemma.

The abstract-ball relaxation applies exactly here. Boundary traces may acquire quotient self-identifications; that is acceptable. What remains unpaid is the actual internal mating table and the ball it defines. Reinstating a former \(I\)-to-\(J\) pairing across \(f(P)\) would skip the packet and is not an allowed application of that relaxation.

There is a useful concrete simplification on the decoding side. For each sheet, select the original tetrahedron occurrences
\[
Q_{\ell,k}=a_\ell Vt_{k,\ell}t_{k+1,\ell},
\qquad 1\le k<q.
\]
For a same-target nested pair \(D_i(j),D_{i+2}(j)\), every \(Q_{\ell,k}\) is outside the source packet:

- If \(k<j\), its \(V\)-fan triangle belongs to both disks.
- If \(k\ge j\), its \(V\)-fan triangle belongs to neither.

Consequently, **if the corrected packet implementation preserves the old tetrahedra of \(I,J\) and restores their original corner identifications**, each \(Q_{\ell,k}\) survives with its four original true vertices. Tapered collars of the saved kind can retain these bottom tetrahedra.

Select the local edge occurrence \(t_{k,\ell}t_{k+1,\ell}\) inside each surviving \(Q_{\ell,k}\). These actual occurrences give the target path
\[
t_{1,\ell}-t_{2,\ell}-\cdots-t_{q,\ell}.
\]
This argument does not assert that a former global edge orbit is restored: it specifies a surviving tetrahedral edge occurrence for every step of the path. The anchor \(a_\ell t_{1,\ell}\) can likewise be selected inside \(Q_{\ell,1}\). Under repeated core-preserving packet operations, the same witnesses would continue to work. Establishing that preservation across later passages is part of the unpaid lemma.

The resulting conditional decoder is therefore concrete: use \(E_0=b s_q\) to order the sheet intervals, their stationary \(t_{1,\ell}\) corners and anchor edges to identify rows, the marked target paths to index targets, and retained record triangles to read source–target assignments. All these are finite occurrence roles. No sheet labels or \(L!\) factor are needed.

For example, take
\[
m=\left\lfloor\frac{q-2}{2}\right\rfloor
\]
separated source positions and \(m\) targets avoiding \(t_1\). If the passage lemma permits every target permutation in every row, with bounded retained cost per packet, then
\[
W=(m!)^L,\qquad N\le 8qL+c\,mL+B(q).
\]
Forgetting occurrence marks and the initial flag costs only \(\exp(O(N))\operatorname{poly}(N)\). Taking \(L\) large enough to absorb \(B(q)\) then gives logarithmic multiplicity per tetrahedron growing proportionally to \(\log q\).

**The unresolved object is therefore the reusable, literally triangulated passage between the packet doors—starting with a different-target write after one archived packet.** Neither the restored long wing suffix nor the restored outside vertex names currently supplies its internal face pairings.