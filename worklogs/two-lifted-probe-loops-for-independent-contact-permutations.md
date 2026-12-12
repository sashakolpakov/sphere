# Two short lifted probes record every contact permutation in sphere covers

For every \(m,p\ge 2\), two fixed probe words read \(m\) independently chosen permutations on \(p\) contacts in genuine sphere covers on exactly \(D=2mp\) sheets. The words have \(3p+2\) letters in total, independent of \(m\). The lifted graph is a spine of a Heegaard handlebody in \(S^3\). Deleting one rim edge and all \(W\)-edges out of old sheets gives a spine of a genus-\(mp\) Heegaard handlebody with the same readout. More generally \(mk\) such handles remember \(mk\) arbitrary partner addresses on \(m(p+k)\) sheets. In either version the marked side admits a triangulation of size \(O(D)\). Counting closed triangulations also requires fitting a complementary handlebody to its boundary.

## One cycle orders the sheets and a second permutation gives the addresses

Use the \((p+2)\)-component unlink, in bridge position as the double of \(p+2\) trivial strands in a ball. A transverse disk has puncture meridians \(T,X,Y_0,\ldots,Y_{p-1}\). Read permutations from right to left and choose meridian paths and puncture order so their displayed product is the oriented boundary loop. Label the sheets \(x_{i,a},z_{i,a}\) with \(0\le i<m\) and \(a\in\mathbb Z/p\). Let \(X\) advance \(a\) cyclically on each \(x\)-row and let \(T\) cycle the \(m\) sheets \(z_{i,0}\) in row order. Both fix every sheet outside their specified cycles. For a tuple \((\pi_i)\), let \(Y_j\) interchange \(x_{i,a},z_{i,a}\) when \(a=\pi_i^{-1}(j)\), with one such transposition in each row. Their product \(U=Y_0\cdots Y_{p-1}\) interchanges every source with its own private sheet.

These permutations act transitively. The sum of their indices, with index equal to the degree minus the number of cycles, is
\[
                     (m-1)+m(p-1)+pm=D-1 .
\]
The completed oriented disk cover is therefore connected with Euler characteristic \(1\), hence is a disk. The branched cover of each trivial tangle is its product with an interval, hence a ball. Doubling gives a sphere. This proof works for every tuple with exactly the same downstairs bridge and meridian paths.

The ordered contact record also exists over a nonsplit link. Use a Hopf link on \(X,T\) with \(p\) copies of the [one-spare plug](independent-phase-rows-in-a-fixed-hopf-link-cover.md) summed along the \(X\)-component. Here \(X,T\) commute. Its central covered pieces are a sphere per \(X\)-row, one directory sphere for \(T\), and singleton spheres at the other private sheets. In each row the plug with \(j=\pi_i(0)\) joins the row sphere to the directory. Each other active plug attaches one private singleton to its row, and unused singleton plugs are leaves. The incidence graph is a tree of spheres. The bridge and placement used below only need the unlink model.

Take the two positive words
\[
        P=T X U,\qquad W=Y_0 X Y_1 X\cdots Y_{p-1}X .                \tag{1}
\]
The single \(P\)-cycle visits a row in the order
\[
 z_{i,0},x_{i,1},z_{i,1},\ldots,x_{i,p-1},z_{i,p-1},x_{i,0}
\]
and passes directly to \(z_{i+1,0}\). Indeed \(XU\) alternates private and old sheets within one row, and \(T\) redirects precisely the arrival at its private zeroth sheet. Thus \(P\) alone orders every site after a root has been specified.

Since \(X^p=1\) on these sheets, the expression for \(W\) telescopes to the product, in increasing order of \(j\), of \(X^jY_jX^{-j}\). At row \(i\) the corresponding factor interchanges \(z_{i,a}\) with \(x_{i,a+j}\) for \(a=\pi_i^{-1}(j)\). Each \(z\) occurs just once. For each \(b\), the factors using \(x_{i,b}\) are transpositions at a common centre with distinct private endpoints. Their product is one cycle consisting of that centre and exactly those endpoints. An empty set leaves the centre fixed. Different centres give disjoint cycles. To read contact \(a\), follow the \(W\)-cycle of \(z_{i,a}\) to its unique \(x_{i,b}\) and return \(b-a\bmod p\).

A root at \(z_{0,0}\) distinguishes all \((p!)^m\) inputs. An unrooted directed two-coloured probe graph has at most \(D\) choices of root, so at least \((p!)^m/D\) distinct graphs survive simultaneous sheet conjugation. Finite directions and edge colours can be specified by bounded decorations per edge. Even if a closed triangulation comes with arbitrary marks specifying a subgraph and its types in its one-skeleton, there are at most \(\exp(O(N))\) choices of such marks at \(N\) tetrahedra. This loss is affordable at any proposed superexponential rate. [Finite checks, including the decoder and the disk Euler formula](verify_fixed_link_contact_probes.py)

## A single downstairs tunnel gives a Heegaard spine in the sphere

The loop \(P\) already has a simple representative, the boundary of the transverse disk. Put this disk on the bridge sphere as an endpoint disk for the upper trivial tangle. Its preimage is a disk \(F\) in the boundary of the upper covering ball \(B\). Its rim \(\Gamma\) is a simple circle with \(D\) stations over a boundary basepoint. Its directed station order is \(P\). This uses the product ordering of the meridians downstairs, before any relations on sheets.

Stabilize the downstairs bridge sphere once along a short lower boundary-parallel arc. Its feet lie in the interior of the endpoint disk near the basepoint, and its parallelism disk avoids the lower strands. The lift consists of \(D\) ordinary simultaneous stabilizations. The new upper side is \(B\) with \(D\) one-handles attached, and the lower side is a genus-\(D\) handlebody. At the basepoint take two short disjoint arms in the endpoint disk leading to the respective feet. The two arms and the handle core initially give a loop of trivial sheet transport.

Push one foot around the word \(W\) in the punctured endpoint disk, fixing its boundary, the other foot and the basepoint. A small disk can follow a representative of any based word by a succession of isotopies in the punctured disk, returning to its initial position and parametrization. Choosing the orientation of the push appends \(W\) to the transported arm relative to the fixed initial arms. The two arms remain embedded, with disjoint interiors, because they are images under the final homeomorphism of the endpoint disk. Use the original handle core between their endpoints. This changes the chosen path through the handle, and its sheet transport is now \(W\). It leaves the actual branch cover and the stabilization in place.

Upstairs all \(2D\) arms therefore lie on \(F\), are embedded, and meet only at the equal starting stations of arm pairs. Together with \(\Gamma\) and the \(D\) handle cores they form exactly the lifted directed bouquet. Remove one open rim segment between consecutive stations. The surviving rim path and the arms, extended to the centres of the attaching spots, form a tree on \(\partial B\). A regular neighbourhood of this tree and its terminal spots in \(\partial B\) is a disk. A thickening of the tree in \(B\) is a ball meeting the spots, with the rest of \(B\) a collar up to rounding. Adding the \(D\) handle cores gives a spine of the whole upper genus-\(D\) handlebody. The direction of the rim path recovers the deleted edge by joining its two ends. The path and the handle edges still read every \(\pi_i\).

Keeping the entire rim gives another Heegaard spine. Its arms and terminal spots thicken with the rim to an annulus in \(\partial B\), whose complement consists of two disks. Model \(B\) as a cylinder with these two disks as its caps. Drill out a thin neighbourhood of the central interval from cap to cap. The remaining solid torus is a regular neighbourhood, up to collar, of the rim and arms relative to the spots on the side of the cylinder. Reattaching the \(D\) handles gives a thickening of the full probe graph. The drilled tube adds one one-handle to the lower handlebody. Thus the full graph and its complement give a genus-\((D+1)\) Heegaard splitting of this same sphere.

There are uniformly \(O(D)\) tetrahedra in the marked upper handlebody chart: thicken one bounded-size vertex and edge block per graph vertex and edge. A genus-\(D\) handlebody also has an intrinsic triangulation on \(O(D)\) tetrahedra. These counts are for the two charts separately. To count closed triangulations the attaching map must be realized between them, or the same graph must be exhibited in a differently triangulated sphere of controlled size.

## One handle per recorded contact, including sparse arbitrary addresses

Fix \(1\le k\le p\). Keep every old \(x_{i,a}\), but only the private \(z_{i,a}\) with \(0\le a<k\). In row \(i\) give each of these \(k\) contacts **any** address \(f_i(a)\in\mathbb Z/p\), with repetitions allowed. The new degree is \(D=m(p+k)\). Keep \(X,T\) as above. For each \(j\), let \(Y_j\) swap \(x_{i,a},z_{i,a}\) at *all* contacts assigned \(j\). Its transpositions are pairwise disjoint; a target meridian can act trivially. This uses the unlink model, whose meridians are free. The index sum is \(m(p-1)+(m-1)+mk=D-1\), the action is transitive, and the same bridge double gives \(S^3\). The same words (1) work. In the rim order within a row, each \(x_{i,a}\) is followed by its private sheet exactly when one exists, with the transition after \(x_{i,0}\) redirected to \(z_{i+1,0}\). The rooted rim therefore identifies every old sheet and recorded source.

In the \(W\)-cycles, each private sheet \(z_{i,a}\) still belongs to precisely one centre \(x_{i,b}\), with \(b=a+f_i(a)\). Keep the single \(W\)-edge **out of each private sheet** and delete all those out of old sheets. Every resulting component is a directed path ending at its one old centre, including an isolated centre when it has no assigned contacts. Tracing the path from \(z_{i,a}\) to that endpoint gives \(b\), hence its full address. Removing the rim edge leading into the specified root supplies the linear order as well. This thinning keeps every entry even when two addresses coincide or two shifted addresses give the same centre.

Only the \(mk\) corresponding stabilization handles need remain. They form a subset of the original \(D\) handles with disjoint lower parallelism disks. Undo every unused stabilization, keeping the arms and spots for the chosen handles; the upper ball and the selected cores still have the rim-path tree as above. Its marked regular neighbourhood is a genus-\(mk\) Heegaard handlebody, and the complement in the actual sphere is a genus-\(mk\) handlebody. A linear number of vertex, edge and spot blocks gives a marked upper chart at \(O(m(p+k))\) tetrahedra. The \(p^{mk}\) inputs give distinct rooted records. Before removing a rim edge, forgetting a root allows at most \(D\) readings, which suffices as a common bound for both versions. Requiring each row to be a partial matching retains exactly \((p!/(p-k)!)^m\) rooted records. For \(k=p\) this gives every original permutation with only half of the stabilization handles.

In particular take \(m=p\) and \(k=\lceil p\log^*p/\log p\rceil\) at large \(p\). Now \(D\asymp p^2\), \(g=mk\asymp D\log^*D/\log D\), and the partial matchings satisfy
\[
 \log\!\left[\left(\frac{p!}{(p-k)!}\right)^m/D\right]
       \ \ge\ mk\log(p-k+1)-\log D
       \ =\ \Omega(D\log^*D).
\]
Thus a linear number of tetrahedra already **in the marked side** retain the iterated-log count at this sublinear Heegaard genus. A compatible filling of average size \(O(D)\) on a subfamily with this log count would suffice for the same rate on closed spheres (by retaining at least half of the subfamily at twice the mean size). In the dense case there is a larger allowable filling budget.

### One lookup edge per address with intrinsic row origins

For odd \(p\) there is a dense subfamily in which every address is readable by following **one edge**, and the two directed edge types identify the starts of the rows without a root. Use \(k=p\) and require that \(\pi\) and \(a\mapsto a+\pi(a)\) both be permutations of \(\mathbb Z/p\). Then every centre receives exactly one private sheet, so \(W\) consists of disjoint transpositions. The thinned graph keeps one edge from each private sheet to its matched centre. Write \(C_p\) for the number of allowed row permutations. The additive-triples theorem, with the first of the two bijections normalized to the identity by reindexing the domain, gives
\[
 C_p=(e^{-1/2}+o(1))\,\frac{(p!)^2}{p^{p-1}} .
\]
Translation of all output values preserves both bijections, so exactly \(C_p/p\) choices have \(\pi(0)=0\). In a row starting at \(z_{i,0}\), the partner of this first private sheet is now \(x_{i,0}\), the final station of the block of \(2p\). This is the unique kept edge in that block of circular rim distance \(2p-1\). All other edges lie between interior stations, and \(m\ge2\) prevents a shorter route around the opposite side of the entire rim. Its private endpoint singles out the row start. Directed rim rotations can therefore only permute whole rows cyclically. Even with the root forgotten there are at least \((C_p/p)^m/m\) such records, with log count \(mp\log p-O(mp)\). [Eberhard, Manners and Mrazović, Theorem 1.2](https://arxiv.org/pdf/1510.05987)

### Simultaneous spanning disks for both readings

There is a second placement in the same branched sphere that makes the geometric markings two families of actual disk boundaries. Use the boundary of the original endpoint disk \(\Delta_P\) as the first probe. For the second probe use the free word
\[
                 W_{\rm disk}=\prod_{j=0}^{p-1} X^jY_jX^{-j}
\]
in increasing order. On these sheets its action agrees with \(W\). The downstairs free words can differ by \(X^p\), so the new embedding is specified independently.

The second word bounds an embedded disk \(\Delta_W\) meeting the branch link once on each \(Y_j\) and nowhere else. It can be chosen to meet \(\Delta_P\) just at the common basepoint on their rims. To construct it, take a tiny oriented meridian disk on each \(Y_j\) away from \(\Delta_P\). Join a small disk at the basepoint to these meridian disks by one band each. The basing paths for the bands give the conjugators \(X^j\) relative to the chosen meridians. They can avoid \(\Delta_P\) except at the basepoint: for each transverse intersection of a path with the disk, slide the crossing to its free rim along a thin strip missing the finitely many punctures. The same procedure avoids other terminal meridian disks. General position then makes the finitely many paths disjoint in their interiors. Prepare their initial ends in the chosen product order on the base disk before thickening them to narrow disjoint oriented bands. This boundary sum of disks is a disk, with the required based boundary word. The root disks can occupy disjoint sectors with just one common boundary point.

Upstairs \(\Delta_P\) lifts to one disk. In \(\Delta_W\) the individual puncture actions are the conjugates \(X^jY_jX^{-j}\). Their connected sheet orbits are exactly the stars at the centres \(x_{i,b}\), including isolated centres. A star with \(s\) private sheets has degree \(1+s\) and total puncture index \(s\); its connected oriented lift is a disk. Thus \(\Delta_W\) lifts to \(mp\) mutually disjoint disks. Their interiors miss the first disk. Each meets its rim just at the sites of its own star, in the two prescribed cyclic orders. The regular neighbourhood of all these disks is a ball per disk joined at \(D\) spots, so its genus is \(D-(1+mp)+1=mk\). Triangulate the rims and cone each disk to its own centre; a bounded local thickening at each marked spot gives an intrinsic size \(O(D)\). In the complete-mapping subfamily, every second disk touches the first in just two sites and directly certifies the two endpoints of one matched pair. The costs of the exterior for this embedding and the earlier Heegaard embedding can differ.

### A closed mesh with only the active positions routed

There is also an unconditional closed sphere mesh with the literal thinned graph, at
\[
                O\!\left(m\,[p+k\log(2+k)]\right)
\]
tetrahedra. It may use a different embedding from the foot push. In a row use one rim segment with \(p+k\) stations. Give each of the \(k\) private sources a short outgoing socket. Give each of their \(k\) actual \(W\)-successors an incoming socket. Successors are all distinct, since \(W\) is a permutation. Add the sockets on opposite sides of the rim so a site can carry both. Only their ranks within the two active banks need to enter a permutation box. A strip from each side of the rim to its bank preserves the order of those sockets. Subdivide it by the ordered disjoint socket arcs and triangulate each intervening polygon by a fan, charging linearly in all the rim vertices and sockets. Equivalently thicken this planar chart to a ball with the two ordered banks on the boundary. The [binary physical sorter](all-permutation-tangles-from-a-single-library-of-sphere-markings.md) routes the prescribed permutation of these banks in a ball with \(O(k\log(2+k))\) tetrahedra. Match its two ordered aperture intervals to the strip ends in one boundary disk. The union is a ball containing the rim segment and all \(k\) directed successor paths. Join the row balls end-to-end along disjoint end disks meeting the respective rim endpoints, cap the resulting ball by a cone over its boundary, and mark the paths with a fixed palette. This gives the stated size in \(S^3\). The original subgraph is read by suppressing subdivision vertices on its marked paths.

Thus \(k=O(p/\log p)\) already allows **every** partial matching to be realized in a closed sphere of \(O(mp)\) tetrahedra. At \(k\asymp p\log^*p/\log p\) the binary routing contribution is \(O(mp\log^*p)\), whereas the geometric budget for a log count of order \(mp\log^*p\) at the requested density is \(O(mp)\). The distinction is the price of registering only the occupied sockets with each other, after their positions have been retained on the rim.

## The cost at which the markings give the requested rate

The records have logarithmic count at least \(m\log(p!)-\log(2mp)\). Suppose a fixed positive proportion of this logarithmic count can be retained with a total of \(O(mp\,a(p))+B(p)\) tetrahedra per sphere, where \(a(p)=o(\log p)\). For each \(p\), increasing \(m\) absorbs the finite setup \(B(p)\). The ratio of the log count to the number of tetrahedra is then unbounded as \(p\) increases, even after the \(\exp(O(N))\) marking loss and grouping outputs by exact size. The recoverable [sphere joins](../GOALS.md) then promote the unbounded subsequence to an unbounded unrestricted growth rate.

For the more specific \(\Omega(N\log^*N)\) subsequence, one sufficient budget is to take \(m=p\) with \(O(p^2\log p/\log^*p)\) tetrahedra in total. Here \(\log^*N=O(\log^*p)\) at the indicated budget. The proven \(O(p^2)\) upper-side chart leaves room for the indicated boundary cost. A compatible closed mesh within that budget is the outstanding estimate.

## A version that reads the target order as a second long cycle

Here the target words may be longer, and both orders are explicit cycles on the same private sheets. Use the Hopf link with \(p+1\) copies of the [one-spare plug](independent-phase-rows-in-a-fixed-hopf-link-cover.md) summed along its first component. Name the Hopf meridians \(X,T\). On \(m\) rows of \(p\) old sites \(x_{i,a}\), \(X\) advances \(a\) cyclically and \(T\) advances \(i\). Add a private \(z_{i,a}\) per old site and a private \(h_i\) per row; \(X,T\) fix them all. For \(j=0,\ldots,p-1\) assign satellite \(Y_j\) the disjoint transpositions
\[
           (x_{i,a},z_{i,a})\quad\text{where }\pi_i(a)=j .
\]
The remaining satellite \(R\) swaps \(h_i,x_{i,0}\) in every row. Each satellite has only one occupied site per \(X\)-row and each private sheet belongs to only one satellite. The individual plug domains are spheres. Above the Hopf piece there is the grid sphere and one singleton sphere per private sheet. In the graph of capped pieces each row plug attaches to the grid once, the individual private sheets are leaves of their active plugs, and unused singleton plugs add only further leaves. Gluing along the lifted splitting spheres therefore gives \(S^3\) for every tuple \((\pi_i)\).

Write products right to left, \([V,R]=VRV^{-1}R^{-1}\), and put \(U=\prod_jY_j\); these \(Y_j\)'s commute. For each \(j\) form the word
\[
          F_j=\left(\prod_{b=0}^{p-1}[X^bY_jX^{-b},R]\right)R .
\]
In row \(i\), \(X^bY_jX^{-b}\) swaps \(x_{i,a+b}\) with \(z_{i,a}\) for \(a=\pi_i^{-1}(j)\). Only \(b=-a\bmod p\) fails to commute with the row transposition in \(R\). The last \(R\) then converts that commutator into the conjugate of \(R\) by this one swap, namely \((h_i,z_{i,a})\). This proves the isolation simultaneously on all rows even when their exceptional \(b\)'s differ. The order in the product over \(b\) is immaterial for these actions.

Use the following two probe words in the fixed meridians:
\[
       P=(RTRT^{-1})\,U R X U^{-1},\qquad Q=F_{p-1}\cdots F_0 .
\]
On the \(h,z\) sheets the factor \(U R X U^{-1}\) is the row cycle \((h_i,z_{i,0},\ldots,z_{i,p-1})\). The leading factor carries \(h_i\) to \(h_{i+1}\) and fixes every \(z\). Thus \(P\) is one full cycle of length \(m(p+1)\), reading the source order and passing from each row to the next. Meanwhile \(Q\) cycles each row starting at \(h_i\) and proceeds through its \(z\)'s in increasing order of \(\pi_i(a)\). The old grid sheets form separate orbits; each has size at most \(m\) under these probes. Hence there is a unique large orbit even when the old sheets are unnamed.

In that orbit the \(Q\)-orbits form consecutive blocks along \(P\). Since \(m\ge2\), the entries of the blocks, precisely the \(h_i\), are intrinsic. The two directions in each block give both source and target orders. Up to isomorphism of the two directed permutations, the exact number of records is the cyclic word count
\[
                  \frac1m\sum_{e\mid m}\varphi(e)(p!)^{m/e}.
\]
Indeed any conjugacy on a full \(P\)-cycle is a rotation. The entries force rotation through whole rows, and every cyclic renaming of the row word is allowed. A root picks a particular starting row. This describes the actual probe component without a different colour for each possible target. The downstairs words can be long as \(p\) varies.

## The original shared-sheet comparison

There is a four-component fixed target with the opposite topology from merely identifying spare sheets. Use the [two orthogonal Hopf plugs](independent-phase-rows-in-a-fixed-hopf-link-cover.md#independent-phase-choices-on-both-axes) on the four-sheet \(2\times2\) grid. At its origin \(o\) give the two satellites cycles of lengths \(a+1,b+1\), with exactly \(u\) common private sheets. The action has degree \(4+a+b-u\). It has exactly \(\binom au\binom bu u!\) unbased records: choose the shared positions in both lists and their bijection. The grid and the origin are recoverable and the two satellite cycles order the positions from that origin. Every capped piece is a sphere. Each shared private sheet adds an independent cycle to their incidence graph, so the domain is \(\#^u(S^1\times S^2)\). In particular \(a=b=u\) gives \(u!\) covers at degree \(u+4\).

For \(a,b\ge1\) this last family already has alternating or symmetric natural monodromy. To see this for the first satellite cycle \(Y=(o,z_1,\ldots,z_a)\), let \(v=Xo\ne o\) and \(Y'=XYX^{-1}=(v,z_1,\ldots,z_a)\). The product \(Y'Y^{-1}\) is a three-cycle on \(o,v,z_1\). Its conjugates by powers of \(Y\) are the three-cycles on \(v\) and successive positions of the cyclic \(Y\)-list. These generate the alternating group on the list and \(v\). For instance conjugation along two incident edges of the list gives a three-cycle with the fixed vertex and the two noncommon ends, so the complete set of such pairs follows along paths. For any other grid site \(w\), repeat the commutator taking a grid translation that sends \(o\) to \(w\) in place of \(X\). The resulting three-cycle on \(o,w,z_1\) shares the two sites \(o,z_1\) with the group already generated. This gives the alternating group on the grid and the first private list. The other satellite gives the same statement for the other list; their grid overlaps in four sites and the two alternating groups generate the alternating group of the union. The action is the symmetric group if \(a\) or \(b\) is odd, and the alternating group otherwise, by the signs of the four generators. The sphere construction above realizes two long ordered readings by *products* of satellite meridians on disjoint private sheets. It avoids introducing the \(u\) handles that direct identification produces.
