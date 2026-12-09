# A closed owner aperture with an independent rank owner

Take the five-tetrahedron `output_core()` in [the terminal-transfer checker](selected-seed-terminal-transfer-check.py). Its tetrahedra are R=ZX12, W=Xw12, A=aw12 and S_i=biXw. The symbols 1,2 are the two corners of the true working vertex V. Retain all of that core's face pairings and additionally join the boundary faces b1X and b2X of S_1,S_2, fixing b and X and sending 1 to 2.

The resulting parameter complex is an orientable three-ball with five tetrahedra and six boundary triangles, Regina signature `fHHfGabceavv`. The private tip X is interior. The marked edge ZX remains internal of degree one, in the same folded rank tetrahedron; Z remains a boundary vertex. The old two bVX faces have become one internal face, and their bV rails are identified. The remaining boundary face occurrences are a12, Z12, aw1, aw2, bw1, bw2, with their inherited identifications. These assertions can be reproduced with the existing checker module:

```python
import runpy
data = runpy.run_path('worklogs/selected-seed-terminal-transfer-check.py')
q = data['output_core']()
q.join('S1', 'S2', 'b1X', 'b2X')
assert q.tri.isValid() and q.tri.isOrientable() and q.tri.isBall()
assert q.tri.size() == 5 and q.tri.countBoundaryTriangles() == 6
assert q.tri.isoSig() == 'fHHfGabceavv'
assert not q.tets['R'].vertex(1).isBoundary()
assert q.tets['R'].vertex(0).isBoundary()
assert q.tets['R'].edge(0).degree() == 1
```

This suggests a different initialization: the permanent index of X could be carried by an already-present rank ZX with Z on the reference structure, while its bVX owner aperture is closed from the outset. Closing this aperture then need not make X anonymous. The local core alone does not put many distinct Z's on a common reference path or many X's on a reusable physical working rail. A linear initializer with those incidences, and an operation preserving a new pair edge XY during subsequent transfers, remain unproved.
