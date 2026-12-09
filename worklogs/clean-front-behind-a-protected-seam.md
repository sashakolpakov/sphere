# Inserting a clean four-sector front while retaining the old seam

Let P be the embedded four-edge path A--U--B--V--C. Let x,y be distinct vertices outside P. Assume the eight actual triangles

    K = {x,y} * P

form an embedded disk in the current sphere, with exactly the indicated physical edges. Its boundary is A--x--C--y--A. Its interior vertices are U,B,V, and the four edges of P are interior edges of K. The arc fan at x and the arc fan at y must use the same physical P rails before the move.

## The eight-tetrahedron inserted ball

Take two copies P_0,P_1 of P, with their endpoint vertices A,C identified but their three interior vertices separate. Each join P_i*[x,y] is a three-ball of four tetrahedra. Its boundary is K_i together with the two triangles Axy,Cxy. Glue the two balls along that two-triangle disk. Their union is a ball of eight tetrahedra, whose boundary is exactly the double of K. This proves ballhood without a recognition calculation.

Slit the original K and insert this ball with its two K_i banks attached to the two old banks. The ambient sphere is preserved, every old tetrahedron remains, and the surcharge is exactly eight. The old x,y,A,C remain single true vertices. The three interior P vertices and its four physical edges split according to the two banks. Each new bank contains the literal four-sector join P_i*[x,y]. There is one fresh physical xy edge; its two exterior faces on each bank are attached to the other new bank through Axy and Cxy.

If a physical rail e in P had link arcs of lengths l_0,l_1 between its two K triangles, its two output rails have degrees l_0+1 and l_1+1. In particular the size of a new small rail depends on the OLD small link arc, not on the size of the opposite working fan.

## The single-bank condition makes this a reusable live front

Suppose the two native fine arms ending at x and y put all four of their working rail fans on bank 0. This is an occurrence-level condition, including the choices of the U,B,V copies. Then the four bank-0 tetrahedra extend those arms across the fresh xy edge with the same physical A--U_0--B_0--V_0--C rails. The two active sheets and their shared B_0 rim faces are literal joins over the concatenated interval.

Any reference graph whose edge interiors and vertices avoid the interior of K survives unchanged. It may meet the boundary of K. The old seam, source paths, cap arcs and private witnesses may therefore stay behind the new front if they satisfy this disjointness condition. The four bank-1 tetrahedra remain on that archival side. They need not be the passive sector of a closed five-cycle join. Requiring a whole fourteen-face isolated child ball would defeat the purpose of retaining exterior references.

The old AC edge is not an edge of K, and A,C lie on its boundary. It remains the same physical edge. An unspent pickup page ACs, with s different from x,y and its native flanks on the retained fine arms, is not cut. Its actual radial edges and face pairings consequently survive. No passive ACxy tetrahedron over the new retired gap is required by this argument. A later operation may use the common AC rail and the surviving pickup pages, but must justify any additional passive-chart assumptions separately.

## Bounded archive routes and buffered endpoints

If all modifications of the old seam used only O(1) cells, the old small link arcs of the four working rails have bounded lengths, and all relevant cap/ear sectors lie on bank 1, then those output small rails have bounded degree. A subsequent material route around those small rails can be priced independently of the large live fan. The last clause about the cap/ear sectors is essential: a two-face path in a page need not have a cheap physical collar if it crosses the large rail.

The source punctures may refine or alter the original station end frames. A sufficient way to avoid them is to preinstall disposable buffer guards in each candidate's constant-size fine neighbourhood and use the adjacent untouched guards as x,y. Then the old small seam includes the consumed source stations and only boundedly many extra fine sectors. This requires checking that the entire source refinement is behind the guarded K, that both native arms use the same large bank, and that no unspent candidate is bypassed. It is a proposed invariant for the punctured chart, not a conclusion of the abstract eight-cell construction.

The lower geometry agent proposed this clean-front replacement and is checking its complete native bank assignments. Root supplied the relative-ball proof and the exact small-rail degree accounting here. Applying it to a particular punctured fold still needs those material bank and support checks.

## The first private-ear placement does not yet give both short locator paths

The initial native audit found precisely why the preceding bank condition cannot be omitted. Put both private ears on the live old seam bank and take adjacent fine guards for x,y. The two physical UB edges incident with the private Q then have bounded degrees 2 and 5, whereas the new working UB edge still carries the long fine arms. This is consistent with the relative-front proof.

However, the old large-bank UVB hole face remains on that long working UB edge. The old UBQ ear face is on the small degree-five edge. In the exact long-arm replay their edge IDs/degrees were respectively 6/79 and 138/5; the tiny-bank pair both used edge 1929 of degree two. The lower topology agent independently read the old cyclic link word: the guard interval contains Q and the two live source ends, while the opposite U-minus direction of the UVB face lies on the other arc. Extending either fine arm does not change that order.

Thus the old two-triangle page annulus is itself cut by K on its large bank. The fact that Q is now low-valence does not give a material path from that bank's cap to Q. Such a path needs an additional actual connector across the new front, or a different inverse based on retained orders. The current eight-cell front restores the fine working strips but does not finish the private-switch-witness construction.

The [durable occurrence checker](verify_buffered_ear_front.py) asserts the clean-front disk, inserted ball, final sphere, both native fine arms and this precise mismatch for either ear-bank choice. Root independently read the parameter construction and reran its two orientations: each output had 750 tetrahedra, the live rail had degree 12, the small rail degree 5, and the tiny rail degree 2. In the live-ear orientation the two Q corners used degrees 5 and 2, but the old hole and Q page faces still used different rails on the other bank. This tests a relative construction and its obstruction, not a growth census.
