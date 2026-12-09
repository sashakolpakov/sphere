# Local boundary slide to test after two source mutations

The local boundary reset has been checked by root and recognition. It is not a proved iterable ENRICHMENT construction: retaining the source-to-target record without dividing the live gate remains unresolved. Use the notation of the final hexagon construction in `../two-address-octahedral-mutation.md`. Put p=s_(i−1), s=s_i, r=s_(i+1), and use the adjacent inner cut i+1 with the same target j. The outer complementary ball J keeps the original parameter boundary. Its two b–s edges are the two banks of the suffix fans.

The proposed involution V↔s fixing the target is impossible with the required meridian images: the two relevant Jordan curves separate s and t_j before the map but put V and t_j on the same side afterward. The following uses a fresh colour vertex instead.

On the SOURCE boundary of J, subdivide the edge V–t_j once at u. Its hexagonal section becomes the seven-cycle

    (H,p,s,V,u,t_j,t_(j+1)).

On the TARGET boundary of the complementary ball, make these three changes:

1. Subdivide p–s at z. In particular the old H-bank triangle b p s becomes b p z and b z s.
2. Flip the H-bank edge b–s between b z s and the first wing triangle b s r. The replacements are b z r and z s r.
3. Flip s–r between z s r and the OTHER first wing triangle b s r. The replacements are b z r and b z s, with a new b–z edge distinct from the one already present.

The two long wing fans now start at z, and their remaining triangles are unchanged. The section has seven-cycle

    (H,p,z,s,V,t_j,t_(j+1)).

The order-preserving correspondence between these two section cycles sends s→z, V→s and u→V, fixing the other named vertices. The old two wing fans map to the new two wing fans by replacing their starting vertex s with z and keeping every later source colour fixed. This is the intended finite combinatorial replacement for the obstructed involution.

The apparent boundary-edge subdivisions require no ambient edge subdivision. For an edge p–s whose two boundary triangles are a p s and b p s, first layer a tetrahedron with new vertex z on a p s. Then layer a second tetrahedron to flip the old boundary edge p–s between z p s and b p s. The new boundary has a p z, a z s, b p z, b z s; the original high-degree edge remains unchanged inside the ball. Do this on each of the two cut sides specified above. The two further wing flips each require one layered tetrahedron. Thus the local boundary change costs six tetrahedra independently of the original edge degrees. Recognition checked that the sole surviving b–s is the required V-bank and that the two C/J lower hubs align; aH and bH remain fixed.

All old records of colour s inside J would then move to the fresh true vertex z. The active lower hub becomes old s. A fresh record must use z as well. The constant packet W_H can be coned to a private vertex m, retaining m–t_j. A candidate private connection is a 0–2 pillow on the two triangles b s m and b s z. Two tetrahedra b s m z, paired on b m z and s m z, create the degree-2 edge m–z. But they also split b–s into two parallel edge occurrences. Recognition traced the standalone pillow and found that it separates the currently required C and J gate sectors. Therefore that insertion ALONE is not a valid completed reset.

The remaining local task is a finite retriangulation that keeps the private m–z record while restoring the required common lower-hub edge, or a standard active boundary with a reusable passage between its two copies. One possible direction is a bounded pillow slide into a private archive edge. Any claim must specify current internal face pairings; equal endpoint names are insufficient.

Source indices may be spaced (outer i, inner i+1, next outer i+2), so the new active hub s does not coincide with the next source predecessor. This still leaves Θ(q) assignment positions per q-scale sheet. The existing E0=b s_q anchors and target paths supply a conditional uncoloured inverse; they do not supply the missing source-to-target pairing.

A proposed substitute for m–z fails to supply that pairing. The old hub V becomes a retired corner v_i in the link of the new active edge b–s, and m is adjacent to v_i and t_j. However the exact new sector reads z, r, …, t_j, v_i, followed by the untouched J interval. Thus v_i is inserted at the TARGET-side port (the source refinement of V–t_j), while the old source-side port moves to z. Subsequent cuts can cut the prior marker list at an arbitrary target gap. These retired corners are target-ordered, not source-ordered; their order cannot be substituted for the missing private connection. Root, group and recognition checked this distinction.

## A predecessor record and its unresolved upper gate

Before the two mutations, the four sectors at the actual a–s edge are H–p (outer shell), p–V (J), V–r (outer shell), and r–H (C). Insert a two-tetrahedron pillow along the two faces a s H and a s V. Its new edge H–V is wholly in the outer shell. The outer reflection sends it to the true edge t_j–p; the inner reflection leaves it there. This would use the preceding source p as the stable source name. However, the pillow divides a–s into two physical edges: the p-side edge belongs to the outer seam and the r-side edge to the inner seam. C's future lower rail uses the latter; the old J reset uses the former. The b-side rail remains common. All four agents traced this discrepancy; this is not a repeatable enrichment.

Both pillow tetrahedra can instead be assigned to the parameter ball J. The first attaches on a s p with fourth parameter vertex t′, and the second attaches on the disk a p t′ union s p t′. Retaining these internal pairings gives an abstract ball with a second parameter occurrence t′ of the true target t_j. Its boundary now exposes the required r-side a–s edge. But the cyclic order at a is H,p,s_R,t′,s_P,V,t_j,t_(j+1). An attempted interchange of V and s while keeping the relevant hub paths cannot keep t′ at either true-target occurrence: both target occurrences lie on the wrong side of the prescribed image curve. Merely exchanging t′ and the original parameter t_j does not fix that separation. The seven-cycle map on this expanded boundary has not been completed.

An abstract parameter ball is sufficient for a topology-preserving regluing, even if its image in the closed triangulation has boundary self-identifications. One must first undo every boundary face pairing and verify that the retained internal pairings form a ball. A boundary homeomorphism extends over that ball; composing every boundary attachment with it gives a homeomorphic quotient. This argument does not permit changing retained internal pairings or ignoring the resulting true vertex identifications.

## Standard auxiliary construction being tested

Burton–He describe Matveev's arch with membrane in §3.1: a length-ℓ arch has ℓ+2 extra spine vertices, and certain moves can be carried past it by shifting its subdividing vertices. This preserves the represented manifold. Their result does not bound the length of an arch needed to preserve our particular private record, nor establish our next cut surface. [Connecting 3-manifold triangulations with unimodal sequences of elementary moves](https://arxiv.org/pdf/2012.02398)

For example, if the m–z pillow has a neighbouring archive tetrahedron b s m t, a 2-to-3 move through b s m replaces that tetrahedron and one pillow tetrahedron by b s z t, b m z t and s m z t. The second pillow tetrahedron remains. Both m–z and m–t survive, and z–t is created, but the two b–s edges still differ. This explicit local table is a candidate for a future passage through the auxiliary region; it does not itself restore the gate. Keeping a record while accommodating all subsequent cuts at sublogarithmic amortized cost is still the open construction problem.

## A target-side pillow keeps a record, but not the next upper fan

There is a cleaner single-write record. Put t=t_j and w=t_(j+1). Before the two cuts, insert the pillow on the two common seam faces a t V and a t w. Choose the short exterior bank for the outer sphere and the long interior bank for the inner sphere. The two new tetrahedra lie in the intervening shell. Under the outer reflection they both become a H p w, with new private edge p–w; the second reflection does not change them.

Enlarge J by the first tetrahedron along a H p union a H w, then by the second along a p w union H p w. Each attachment is along a two-triangle disk. The relative boundary mesh returns to its original form, with the other a–H edge exposed. The private p–w edge lies inside this parameter ball, and the seven-cycle reset fixes both endpoints. Group, literature and recognition checked these local statements.

The original J tetrahedra over unused exterior target intervals still contain the OLD a–H edge, now buried. The fresh C tetrahedra use the other a–H edge. Thus equality of the relative boundary mesh does not give the next actual fan. The two archived a H p faces form a disk between these two edges. A next sphere could use that disk to bridge its slit, but its prescribed reflection sends a–H to a–t_new; a matching disk there has not been supplied. A separate mirrored pillow on the b-side only duplicates the same issue. No unrestricted repetition or entropy estimate follows from this variant.

## Required induction statement

A successful continuation must provide, after every write, actual cut balls or specified handlebodies for EVERY allowed next source/target choice, and explicit extending maps. It must account for their physical faces and edges, including all accumulated auxiliary disks, rather than just their vertex names or abstract boundary triangulations. The previous private source/target edges or paths must survive with a terminal decoding rule. The total number of tetrahedra added over all writes is the quantity to bound; the number of intermediate moves is unrestricted.

It is permissible to retire selected targets and to use spaced source indices. A fixed positive fraction of q sources and q distinct target windows per sheet still gives a factorial family if all injections are realizable. Reserving one untouched sheet as a source-order reference costs only O(q) setup: its a-side source path remains exterior to mutations in the other sheets. Together with the existing E0 sheet register and target paths this is a possible terminal inverse, conditional on the still-missing iteration and preservation checks. One should also allow a common, explicitly recoverable renaming of previous letters; absolute persistence of every label is stronger than necessary.
