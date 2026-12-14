# A two-face waist with a bipolar sphere continuation

The archived 325-tetrahedron triangulation of $S^1\times S^2$ admits a four-tetrahedron cut-and-cap giving $S^3$. Seven donor stations and seven target stations all retain a three-edge path between their directions in one vertex link. A subsequent class write joins two of these stations and leaves their common material vertex readable at exactly those two positions on the original numerical register.

## The waist

In the face numbering of the stored table, faces 444 and 479 have the same three distinct true edges. Each has corner materials $q,X,X$. The edge opposite each corner identifies the matching corner of the other face, including the two corners with material $X$.

Slit both faces. On each side attach a cone on the two-triangle sphere. This takes two tetrahedra per side. The verifier specifies all four gluings of the old banks to the cones. Regina simplifies the input to the triangulation supplied by `Example3.sphereBundle()` and recognises the connected orientable 329-tetrahedron output as $S^3$. The table check matters here because the two abstract $X$ corners of the waist have the same material before the slit.

## Continued writing

Two originally coincident $X$ corners become distinct material vertices $X_d,X_t$. In the link of $q$, the checker reads a path from each donor direction to each target direction through a $qX_d$ direction and a $qX_t$ direction, in that order. It tracks true edge directions and actual face flags. This gives 49 available pairs.

The checker performs the write for donor 5 and target 13. It inserts the two-face pocket, performs the three-face switch and fills along the three recorded panels. The result has 339 tetrahedra and is again recognised as $S^3$. Reading the original marked numerical edge now finds the merged material at positions 5 and 13 and nowhere else.

This is a finite relative chart. A lower-bound induction would have to reproduce enough available routes and identifiable receipts after arbitrarily many writes. The verifier establishes one continuation through the waist.

[Native table and flags](fixtures/two-face-waist-and-bipolar-write.json) · [Verifier](verify_two_face_waist_and_bipolar_write.py)
