# Private polar loops with material matching records

For every permutation `pi` of `g >= 1` letters there is a generalized triangulation with **15g+4 tetrahedra**. Its compact exterior is the orientable genus-g handlebody. A marked cycle and marked edges recover the permutation. All their vertices are material and all their edges are disjoint from the ideal vertex. Thus truncation, or a filling that retains this interior graph, retains the entire permutation. At the same size and genus the number of unmarked triangulations is at least `g! / exp(O(g))`.

One job has a 19-tetrahedron output and a 25-tetrahedron sphere completion retaining its record. The general construction gives a factorial family before filling. An extension to spheres of size `o(g log g)` on `exp(Omega(g log g))` different permutations would give the desired sphere lower bound.

## A distinct loop for every source

Take the join of the two-edge circle on U,V and a cycle on `3g+2` spatial vertices, numbered from zero. The two genuine UV edges will be called a and b. This triangulates the sphere with `6g+4` tetrahedra. For each `0 <= i < g` make a 2–3 move on the triangle formed by U and spatial vertices 2i and 2i+1. Its two opposite corners have the same material vertex V. The two tetrahedra are distinct. The moves have disjoint tetrahedron interiors. Each inserts a private true loop Pᵢ at V with cyclic tips U, 2i and 2i+1. The two VU sides of its U triangle are a and b. The two VS sides of its S triangle coincide for either spatial tip S. In particular the triangle PᵢS, folded along its two VS sides, is an embedded spanning disk for Pᵢ. After truncating V it is a boundary-parallelism disk for the proper arc Pᵢ.

The target stations are the spatial vertices `2g,...,3g-1`. At each unused target C the two triangles UVC have distinct UV edges and the same two other edges UC and VC. Together they are a 2-disk with boundary a followed by b in reverse, and with C in its interior. A source triangle PᵢU attached along a and b completes this to an embedded disk D with boundary Pᵢ. U and C are interior vertices. For example, the link of V in D is the interval from one endpoint direction of Pᵢ through a, VC and b to its other endpoint direction. This checks the potentially repeated V at the rim of the formal triangle.

## Writing one pair

Slit the three faces of D, keep the two banks, and cone their double from a new material vertex X. This adds six tetrahedra. Equivalently, insert a ball in the slit along D. At the ideal point, truncate first. D meets the truncation surface in one interval and the ball replacement respects its collar. This step preserves the compact exterior. The cut duplicates the interior vertices U and C.

The two copies of the closing PᵢU triangle share Pᵢ. Change their face pairings so that each cone-side triangle attaches to the exterior formerly attached to the other. On both attachments interchange the two ends of Pᵢ. This reunites the two U vertices. If a₀,b₀ and a₁,b₁ denote their UV directions on the two banks, the new pairs are a₀ with b₁ and b₀ with a₁. There are exactly two true UV edges again. Around Pᵢ the three tips originally U, S, S′ now give the cyclic list U, X, U, S, S′ up to rotation and reversal.

In the old link of U, the slit follows the 3-edge cycle from a to UC to b and back along PᵢU. The interiors of the paths through every other unused target, and of the edge for every other unused source triangle, avoid this cycle. They each lie on one shore and their ends remain on distinct UV directions after the cross-identification. The triangles at a different target still share its genuine UC and VC edges, since no cut face contains that target. The other source loops keep their two spatial disks. We can therefore write `(i,pi(i))` in source order for every permutation.

## Compact topology

Each cross-identification attaches one handle by boundary connected sum. Here are the local pair and a finite certificate for its type.

Work immediately after the ordinary slit and cone. Truncate V. Let F be the two copies of the closing triangle joined along the proper arc Pᵢ. They form an embedded disk with two disjoint boundary intervals on the truncation surface, one at each end of Pᵢ. Its diagonal is Pᵢ. The two cone tetrahedra lie on the same side of F along this diagonal, since they share the triangle X Pᵢ. Let J be the private parallelism disk PᵢS from the source. Its intersection with F is precisely the diagonal. J approaches Pᵢ on the exterior side of F. On the compact boundary the other edge of J is an arc joining the two intervals of F. These intervals together with the joining arc form a tree.

A regular neighbourhood of F union J is a ball meeting the old compact boundary in a disk. To see the pair type, split F along its diagonal. The resulting two pages and J are three disks attached along one interval. A thickening of the interval is a product, with the three pages in their cyclic order. The rest of each page thickens a disk along its boundary interval. The boundary trace thickens the tree just described. This also gives a parametrization independent of the rest of the triangulation. The marked pages, the cone side, and the two endpoint intervals agree with the one-job model, up to simultaneous reversal. In particular there is no circle of page attachments carrying an additional framing.

The modified sewing on F interchanges its two pages and reverses its diagonal, a half-turn of this parametrized disk. It changes only the ball just identified. The interface with the rest of the compact manifold is a single disk. The replacement piece can consequently be identified using one fixed input with exterior a ball. In that input the complement of the local ball is another ball attached along a disk, so the compact result has exactly the homeomorphism type of the replacement piece. The verifier constructs this input with `g=1` and runs Regina's solid-torus recognition on the **17-tetrahedron triangulation before the material edge is printed**. It returns true. This fixed finite recognition is used in the proof. The tests at higher widths check the construction and its read.

Starting with a ball at V, each replacement is thus boundary connected sum with a solid torus. After g replacements the compact exterior is a genus-g handlebody with connected boundary.

## Reading after the polar edges are forgotten

A distinct private loop Pᵢ retains both the receipt Xᵢ and the source S at spatial position 2i as angular tips. A 0–2 move on these two sectors prints the material edge SXᵢ. The loops are distinct and this step adds two tetrahedra per job. Every target C was split once, in the interior of its own disk. Its two daughters carry the two original spatial rim edges on their respective sides. Both are joined to Xᵢ by cone edges. The other jobs do not cut a face containing that C or Xᵢ.

Keep the old spatial rim edges and, at each split target, the two edges through its receipt joining the rim ends. These edges give one subdivided cycle. Give the old edges and the inserted paths different colours. Mark an oriented start at position zero and colour the source-to-receipt edges with a third colour. Traversing the cycle gives both numbered banks, and following the third-colour edge from each source reads its target. The two unused spatial stations cause no ambiguity. Equivalently the inserted two-edge path at a split target can be contracted to a single target station in this read.

There are g initial 2–3 moves, six new tetrahedra for each disk, and two for each final 0–2 move. A finite colour set on simplex flags and an oriented start have at most exponential multiplicity in the resulting `15g+4` tetrahedra. This gives the stated unmarked count.

For a single job the checker also finds a two-edge loop in the link of V passing through the directions toward U and X. It cuts and caps along this loop, checks both the resulting 25-tetrahedron sphere and the entire marked read. More generally one job on a larger seed always leaves a solid torus by the local argument. The linear solid-torus extension applies after truncating V and retains the material graph. [Linear sphere extension for every triangulated solid torus](a-linear-sphere-extension-for-every-triangulated-solid-torus.md)

The default check runs the one-job certificate, the six permutations of three jobs, and a four-job example. An explicit zero-based permutation can be supplied on the command line. [Native construction and verification](verify_private_polar_loop_matchings.py)
