**The nested cancellation works, but I do not obtain a counterexample.** I can prove a scalable marked-word construction with
\[
N=42s\lceil\log_2 q\rceil+2,
\]
and an explicit decoder. The unpaid improvement is making the address machinery reusable across mixed-axis writes at \(o(\log q)\) cost per symbol.

I read the supplied file completely and used three independent agents to check the local geometry and inverse. All work was read-only; no files were created.

**What the two writes actually do.** Write \(U=y_+\), \(V=y_-\), and \(H=\{a,b\}\). For pivots \(p<r<c<d\), take the displayed nested balls \(B_r\subset B_p\). First mutate \(B_p\) by \(\tau=(U\,d)\).

The transported boundary of \(B_r\) is a literal embedded octahedral sphere. Its equatorial cycle is
\[
d\xrightarrow{\text{transported }e_r}V
 \xrightarrow{\text{fixed }e_p}U
 \longrightarrow c\longrightarrow d.
\]
Joining its four edge occurrences with \(H\) gives its eight actual triangles. Crucially, its \(VU\) edge is the **fixed donor-pivot edge \(e_p\)**. It is not an interchangeable edge with the same endpoints.

Apply the inverse exchange on this transported sphere. With
\[
O=\overline{S^3\setminus B_p},\qquad
D=\overline{B_p\setminus B_r},\qquad T=B_r,
\]
the strict interiors undergo
\[
O:\mathrm{id},\qquad D:\tau,\qquad T:\mathrm{id}.
\]
Thus donor markers move from \(UV\) to \(dV\), while strict corridor markers return to \(UV\). Both cuts are embedded spheres bounding balls; the manifold remains \(S^3\), with zero tetrahedron change.

The final edge identifications carry the essential information:

| Final edge | Original occurrences identified |
|---|---|
| Source \(UV\) | pivot \(p\) in \(O\), pivot \(r\) in \(T\) |
| First target \(Vd\) | target edge in \(O\), pivot \(p\) in \(D\) |
| Second target \(Vd\) | target edge in \(T\), pivot \(r\) in \(D\) |

The last two are distinct parallel edges. The other cap edges \(Uc\) and \(cd\) recover their outside–tail incidences.

Consequently, this is a **band transfer**: remove the donor strip from the source bundle and insert it into the target edge. The target’s incidence pattern changes. Restoring corridor vertex names does not restore the original target window.

**A repeatable construction with actual cost and decoder.** A small module exercises precisely this nested move:

- Take \(n=8\), suppress stations \(w_1,w_3,w_5\), and call their edges \(P,M,R\).
- Use target gap \(c=w_7,d=w_8\).
- The module has \(4(8)-4(3)=20\) tetrahedra.
- For bit \(0\), leave it unchanged. For bit \(1\), write at \(P\), then invert on the transported \(R\)-sphere.
- Mark the single data edge \(M\) and distinguish \(d\). The bit is exactly whether \(M\) is incident to \(d\).

For safe connected sums, create two interior port tetrahedra in two distinct tetrahedron occurrences. Within each occurrence, four successive interior stellar subdivisions produce a tetrahedron whose four vertices are new interior vertices: at each subdivision retain a child dropping one remaining original vertex. The two ports have disjoint closures. This adds \(24\) tetrahedra per module and preserves every original data edge.

A chain of \(m\) modules therefore has
\[
44m-2(m-1)=42m+2
\]
tetrahedra and remains \(S^3\).

Mark the connecting spheres, a root end, the data edges, and the distinguished vertices using a fixed finite palette. Cutting along the marked spheres recovers the chain; traverse from the root and read the incidence bits. Symbol boundaries can also receive a fixed flag.

For \(k=\lceil\log_2q\rceil\), choose \(q\) distinct \(k\)-bit codewords and concatenate \(s\) of them. This proves
\[
q^s\quad\text{recoverable marked outputs},\qquad
N=42ks+2.
\]
The flags have at most \(\exp(CN)\) possibilities for an absolute constant \(C\). No history or marker permutation is supplied. This is a valid scalable fallback, but \(A(q)=\Theta(\log q)\); forgetting the flags yields no superexponential conclusion.

**The exact unpaid step.** To improve this construction using shared addresses, one needs a mixed-axis renewal-and-readout lemma:

After every permitted choice, exhibit the actual faces of the next two strip systems, including their distinct seam-edge occurrences; retain usable address windows and two recoverable marker orders; and charge all necessary repairs at \(A(q)=o(\log q)\) per symbol, allowing a finite setup \(B(q)\).

The first concrete geometric gap occurs across a transferred donor. An untouched sector still has its full strip chart. Across the donor seam, however, the transverse pair changes from \(\{U,V\}\) to \(\{d,V\}\). The supplied construction does not exhibit the full disk required for an opposite-axis write spanning that seam. The six-tetrahedron witness eliminates suspension factors, but does not supply those missing strip faces.

The readout has a separate obligation. A persistent reference curve may cross new link edges, but its description must remain bounded. A fixed number of normal curves of total normal length \(O(N)\) would give permissible \(\exp(O(N))\) markings. Topological persistence alone gives no such bound.

Thus the zero-cost donor transfer is established, including its source/target inverse. **Reusable mixed-axis charts together with a bounded-description second order remain unpaid**—not the legality of the individual mutations.