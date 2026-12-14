# Private radial pages with a common face

A single triangulated disk supplies a separate working vertex for each original numerical slot. This removes the far-vertex split from the [radial splice](reading-a-radial-splice-history-at-two-opposite-edges.md). In the native replays all unused sites stay available through a full batch. Both opposite-edge readings follow the numerical order. They consequently do not recover the order in which the sites were chosen.

## The sphere and its ten-triangle disks

Start with the join of the circles \((u,v,m,w,t,k)\) and \(R=(a,b,l,x_0,\ldots,x_{D-1},r)\). Remove the ball \([m,w,t]*R\). Its boundary is the suspension \(\{m,t\}*R\). Fill it by \(\{m,t\}*\Delta\), where \(\Delta\) is the triangulated disk with boundary \(R\) obtained as follows. Fan the polygon from \(b\), then subdivide each interior diagonal \(b x_i\) at a private vertex \(w_i\). Subdividing successive diagonals means subdividing their incident triangles in the current disk. Both the old and the new pieces are balls with the specified boundary, so the result is a sphere. Finally subdivide \(tkab\) at \(h\). The four edges of the first circle outside the removed path contribute \(4(D+4)\) tetrahedra. The disk starts with \(D+2\) triangles and gains two per subdivision. Its two cones and the stellar operation give an initial total of \(10D+23\).

For each \(s=x_i\), the true faces \(m w_i s\) and \(t w_i s\) come from the very same edge \(w_i s\) of \(\Delta\). Its edge \(bw_i\) also gives \(m w_i b\). Use the fan from \(s\) over the six-cycle \(u,v,m,w_i,t,k\) and the four triangles

\[
                       mva,\qquad mab,\qquad w_i m b,\qquad bah.
\]

The first three added triangles form an ear along the two-edge boundary interval \(v,m,w_i\), and the last attaches along \(ab\). All named vertices of this disk are distinct. Its edge gluings agree with the true edges of the two cones and the untouched join. Thus these are embedded disks for **every** initial site, in the same sphere. The face \(mva\) is common to all sites and its boundary edge \(va\) is exposed. The receipt tetrahedron \(tkah\) reads the numerical location at \(tk\) and the chosen cap sector at \(ah\).

## One native write

Use a fresh copy with three data vertices \(D',s',E'\). The selected disk on each side has the same labelled incidence pattern. Slit both spheres on the disks and identify their doubles crosswise. The complements of regular neighbourhoods of the disks are balls, so the result is again a sphere. The interior vertex \(m\) has two copies. Each unused \(w_j\) was outside the slit and remains a distinct material vertex, with its attached old triangles. No vertex standing for all the unused pages has to be split.

In the tested repairs, first perform the 2-to-3 move at \(uva\) on either the donor or the host. Give one repeated neighbour direction at \(v\) a private midpoint, with the bias toward the donor's \(D'\) in the [native routine](verify_repeated_radial_splices.py). Re-cone the part of the \(v\)-star opposite \(u\) and flatten the new edge between the two copies of \(m\). The PL hypotheses for this move are in [the receiver replacement](a-relative-reset-of-two-radial-receivers.md). This completes the write. Future choices use the original individual \(w_j\)'s. In particular the two different ears \(mw_i b\) and \(mw_j b\) can meet different true copies of \(mb\); finding the compatible \(mab\) and \(bah\) is part of each subsequent disk check.

The host version also supplies a material marker for the latest write. The donor's private endpoint \(r'\), opposite its uncut side of \(mva\), becomes an opposite corner of the common \(mva\) in the repaired chart. The verifier follows the actual donor vertex through the moves and checks this fact at each step of the host replay. The angular order at the cap edge records the location where the corresponding \(mb,ab\) bank was used. The observed cap order is numerical even when the selected sites jump between separated numerical intervals.

## Verified scope

The [Regina replay](verify_private_radial_pages.py) matches the actual ten faces and all their true edge IDs for **every** remaining numerical site at every prefix. It checks that all those disks use one and the same \(mva\) face. The splice and the receiver repair check that their results are spheres. To read the two circles, the program transports the tagged donor tetrahedra but reads their order directly from the cyclic links of the two true edges. It checks the two numerical readings up to reversal at every prefix. Tags identify the original receipts during verification.

For the deterministic donor-flip shuffle with seed 23, widths 5, 12, 21 and 48 gave respectively 362, 838, 1450 and 3286 final tetrahedra. In each run the first write added 57 tetrahedra and each further write added 58. The twelve-slot host replay and the exhaustive three-slot host census can be run with

```sh
python3 worklogs/verify_private_radial_pages.py --width 12 --host-flip
python3 worklogs/verify_private_radial_pages.py --width 3 --host-flip --all-orders
```

The initial sphere, the availability of every initial disk and the sphere conclusion for each admissible splice follow from the disk and ball descriptions above. The repeated true-edge availability and the volume increments reported here are checks on the stated histories. A distinct-sphere lower bound from arbitrary permutations requires a chronological record that survives alongside the numerical one.

The two guard vertices matter in comparing finite censuses. With the precise stock above, the host-flip model gives six unmarked Regina isomorphism signatures on the six histories of width three. It gives 19 on the 24 histories of width four, with 14 singleton fibres and five fibres of size two. At width five the 120 host-flip histories give 76 signatures, with 45 singleton fibres, 24 double fibres, three triple fibres, three quadruple fibres and one fibre of size six. The donor-flip model at width four gives four signatures with six histories apiece. Thus the host-flip face table can retain distinctions beyond its two numerical receipt orders. These finite counts do not identify an asymptotic inverse.
