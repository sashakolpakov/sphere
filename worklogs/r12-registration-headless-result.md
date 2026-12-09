# R12: exact port action and registration

The direct boundary involution preserves both registration mismatches. It exchanges the two members of each comparison without joining them. It also leaves two distinct working rails, each attached to one of the two long exterior intervals. This rules out this map alone as the required reset, while leaving larger material constructions open.

The independent worker supplied [verify_r12_registration.py](verify_r12_registration.py), which passes with standard-library Python. Root reviewed its tetrahedron-occurrence model and port table. The code never identifies edges merely because their true endpoints agree. This report restores the substantive result after the worker's final-message output overwrote its longer report.

## Parameter ball and computation

Take the four-tetrahedron intervals A*[d,t,m,p,c] and B*[b,m,t,r,a], gluing the two copies of umt and of vmt between the lune tetrahedra. Attach urta on urt and ura, then up′ta on uta; attach vpmc on vmp and vpc, then vr′mc on vmc. Here p′ and r′ are separate parameter occurrences of true poles p and r. The disk-attachment proof establishes the ball property; the script verifies its incidences.

There are twelve parameter vertices, thirty-three edges, fourteen internal face pairs and twenty boundary triangles. Thirty edges lie on the boundary, each with two incident boundary triangles. The interior edges are mt of degree two and ur,vp of degree three.

The boundary map F fixes u,v and exchanges A/B, m/t, b/d, c/a, p/p′, r/r′. Its edge maps from the two incident boundary faces agree for all thirty boundary edges. Its extension over the ball is topological; it need not permute the twelve interior tetrahedra.

## Actual port table

After retabling, an internal port receives the former exterior attachment at its image under F. Transport all attachments, including both ends of exterior self-pairs.

| Ports interchanged | Meaning |
|---|---|
| A*d ↔ B*b | First long-interval door |
| A*c ↔ B*a | Second long-interval door |
| up ↔ up′ | P rail edge and supporting edge |
| vr ↔ vr′ | R rail edge and supporting edge |
| pc ↔ p′a | Source and target P exits |
| r′c ↔ ra | Source and target R exits |

Let E be the equivalence relation on boundary edge occurrences induced by the old exterior. After retabling, `x E_new y` holds exactly when `F(x) E F(y)` holds. Since F swaps up and up′, the new equality of up and up′ is equivalent to their old equality. Likewise for vr and vr′. This proves invariance for every exterior, including additional identifications. The code also checks all four combinations of the two equality statuses.

The old exterior interval c…d at A now closes through internal B, while the old a…b interval at B closes through internal A. These remain separate rails. If both exterior intervals contain stations, no one rail contains all stations. The interior mt edge retains its unordered endpoints, and the exterior reference tetrahedra at h are untouched.

Merely retriangulating the interior of the same parameter ball with its boundary and port correspondence fixed cannot join distinct boundary edges either. A successful repair must change the actual ports or incorporate a larger region with a proved extendible boundary map. The guard disks and larger handlebody constructions are separate attempts. No repeated matching construction or superexponential lower bound follows from this computation.
