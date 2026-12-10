# Reconnecting a fragmented lookup and writing pairs through older helpers

In the link of a vertex p, directions stand for individual physical edges out of p. A link edge is an actual triangle occurrence. All operations below take place on triangles omitting the index V. The [direct material inverse](transverse-edge-links-and-batched-permutation-reads.md) reads the permutation from the final sphere.

## A repair whose price depends on earlier cuts

Suppose one physical pv originally contains faces with a set Q of true opposite site names. Make r ordinary pair pillows, always centred at a current daughter of this pv, at two distinct sites. There are now r+1 pv edges. For r≥1 there is a tree of at most **2r** actual edges in the p link meeting every one of their directions. It need only visit the old v directions and at most r site directions. This bound is independent of the length of the initial list.

Start with the one v direction. In the p link a pair pillow replaces one v direction by two, both adjacent to the same physical direction to the first chosen endpoint x. Every old edge incident to v has at least one surviving bank, even if that edge is one of the two opened faces. In a current connected spanning graph retain one such bank for every old incidence and join the two new directions via x. No other direction splits in that operation. Induction gives a connected graph on at most (r+1)+r vertices. Take a spanning tree.

Slit this tree at p, for at most 4r cells, to create a new true vertex h. There is one physical ph. Every v sector in the new link, including those split by this last tree slit, is adjacent to the single h direction. Each original site lookup remains on at least one of these pv edges. Thus all the old sites are now within **two actual link edges** of h. This construction distinguishes the different pv edges throughout. It provides a short route through them without identifying their physical directions.

There is an incremental way to put any requested old sites directly on ph. At a current pv daughter choose a site x and a face pointing to h. A two-cell pillow at that pv edge between x and h creates a phx face on the designated ph. Both pv daughters have an h face on the same ph. Every previous ph entry survives. Repeat. Exposing t distinct requested sites on ph costs at most 2t beyond the repair, regardless of the original width. When ph is used as the central edge of a pair write it can itself split.

## Promotion along a path

Take a path in the current p link from an auxiliary direction R through auxiliary directions d₁,…,dₗ to a site x. Track occurrences, and require each local pillow to have four distinct true names. For example it suffices that interior directions have true names different from R,p,x, with adjacent true names different. No operation on this path has to split pR. There is a pxR face on the designated pR and the designated px after at most l pillows.

At d₁ there is a face with R and a face to the next direction. Pillow at p-d₁ between them. The new face to the next direction uses the same pR and the original radial to that next direction. Both daughters of p-d₁ now have a face using this pR. Work down the path one direction at a time. Each interior direction has split once; **both** its daughters have a direct link edge to R. Every off-path child at that direction retains an incidence with at least one daughter. These assertions follow from the [two-face transport table](propagating-bin-contacts-across-lookup-edges.md). They do not depend on the angular distance from the incoming to the outgoing face.

## A repeatable pair protocol with a moving root

Start in C₄*C₂ₙ, with p=U and initial root R=A. Assign every input site its initial physical p-site direction; all are adjacent to R. Maintain a directory of actual parent incidences leading to the newest root. Each auxiliary origin has its birth time; a daughter of an old p-edge keeps its origin and time. Parent origins are strictly newer along any path of helpers. An unused site starts the path and is never used as an intermediate helper.

For each requested pair x,y of a permutation, promote x to R, then promote y in the actual updated link. When an intermediate h splits, both daughters have a face to R. Off-path children whose parent was h can keep any surviving bank of their old incidence, and hence a parent of the same time. The selected next direction has its own new direct contact to R. The pR and px used by the first promotion remain in place during the second, since the second promotion splits only intermediate auxiliary edges and its final site differs from x. The directory may also use additional verified physical contacts with increasing birth times.

Pillow at pR between the x and y faces. This writes exactly the desired site edge and produces root daughters R₁,R₂ in the p link. The single px on the selected face now has edges to both R daughters. Use the two-edge path R₁–x–R₂ as a bare slit. It is an embedded tree even though the two ends have the same true name. Its tetrahedra have four different true vertices. Both R directions are leaves of the tree and stay unsplit. The new root direction R' is adjacent to both. Only the spent x direction is split in the middle of this tree. Children previously assigned to R can retain a daughter of their old parent with a face leading to R'. No unused site is lost. This proves the induction with one permanent original index V.

Let D be the total number of **interior helper visits** in the two actual promotion paths, counting a pillow each time it is used. The native final size for these rules is exactly

    N = 8n + 2D + (2+4)n = 14n + 2D.

The final reset could be omitted to save four cells. All promotion cores join R to an auxiliary helper or a site, so they add no site-to-site edges. Bare slits have an auxiliary pole p. The only increases in physical site-pair multiplicity come from the n output cores. If X permutations have D≤d, the number of unmarked generalized sphere types up to M=14n+2d is therefore at least X/(16nM). Ordinary subdivision and the named-generator subgroup interpretation are as in the [permutation bound](antichains-from-unrestricted-trees-in-a-sphere-link.md).

This reduces the access price to traversals in a directory where each visit shortens the routes from both resulting copies, and the root moves once per pair. Classical union–find estimates do not apply directly: a later operation can shorten one copy while the other keeps an older parent. A bound on D for an entropy-rich set of permutations is still needed.
