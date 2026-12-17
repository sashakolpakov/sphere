# A five-block imprimitive lift preserving the four positive cycle families

Put \(D_h(s)=s-1\bmod h\). Choose permutations \(B,M\) independently on the transposition geodesic from \(1\) to \(D_h\), and any \(P\in S_h\). For \(\pi=1,B,D_h,M\) take the positive cycle words of \(P^{-1}\pi\) on letters \(y_s\), forming the presentation \(G(P;B,M)\). This is the [four-family criterion equivalent to unrestricted sphere growth](four-independent-face-systems-on-doubled-partner-words.md#four-positive-systems-with-independent-noncrossing-permutations), with the inverse convention for the free permutation.

The entire presentation embeds at \(5h\) sites with one fixed five-site quotient. Every one-letter word disappears. The two-letter words form \(h\) pairwise disjoint trees on five letters each. Eliminating them recovers exactly the input presentation for every input. Successful triples already in this imprimitive sector have unbounded logarithmic count per site if and only if unrestricted sphere triangulations have unbounded logarithmic count per tetrahedron.

## A direct four-side table

Put \(L_0,R_0,L_1,R_1,\ldots,L_{h-1},R_{h-1}\) around a directed circle. Edges of colours \(0,1,2,3\) join \(L_s\) to \(R_{\pi(s)}\) for \(\pi=1,B,D_h,M\) respectively. Colours 0 and 2 form the circle. Draw the colour-1 chords inside and colour-3 chords outside. Their noncrossing conditions are \(c(\pi)+c(\pi^{-1}D_h)=h+1\), with \(c\) the cycle count, by the disk and bands test in the four-family criterion. The plane rotation at a left site is \(0,1,2,3\) up to the common orientation. At a right site the rotation is reversed. Parallel edges have distinct side roles. The dual cellulation of the sphere has one square per site. Cone to a ball and pair square \(L_s\) to \(R_{P(s)}\) by its four named sides. In each square call the corner between sides \(j-1,j\) corner \(j\) modulo four. Divide all squares along the \(0,2\) diagonal before coning, obtaining exactly \(4h\) tetrahedra.

In the cell structure with the original ball as one three-cell the dual edge generators are the paired squares. An old edge of colour \(\pi\) is visited from \(L_s\) to \(R_{\pi(s)}\), then across the square pairing to \(L_{P^{-1}\pi(s)}\). Every crossing of a square is in the same direction. Its edge cycle gives exactly the positive word of \(P^{-1}\pi\). The two endpoints of every edge have different named corner types, and the facet pairings reverse boundary orientations. Truncation gives a connected compact orientable manifold whose dual spine has the indicated edge relations. Subdividing the ball preserves this calculation. Trivial group forces spherical vertex links by the boundary-genus bound on first homology, then capping and Poincaré identify the native closed output as \(S^3\). Conversely a sphere has trivial truncated group. [Truncation criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)

Give the apex role 4. A tetrahedron has roles \(0,1,2,4\) or \(0,2,3,4\). Fix any one tetrahedron of the unmarked table. There are at most \(2\cdot 24\) role assignments there. Across a face opposite 1 or 3 the new corner has the other role. Across every other face the missing role stays the same. The gluing therefore propagates the entire assignment. The faces opposite 4 display the square pairings. The faces opposite 1 and 3 pair the two halves of each square. The other faces recover the four coloured side matchings. Choosing the left shore and a left origin costs at most \(2h\). Colours 0 and 2 then recover all numerical addresses and hence \(B,M,P\). If \(W_h\) is the number of successful ordered triples, then
\[
                              W_h\le 96h\,S_{4h}.
\]
For the reverse implication on exponential growth, the [universal tree reduction](a-universal-tree-presentation-for-the-sphere-count.md) already contains all unrestricted inputs at linear size and exponential reading cost inside the same four-family test.

## The lift

Label the \(5h\) sites in numerical order \(5s+i\), with \(0\le i<5\). On the five residues use the following one-line images.

| map | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| \(P_0\) | 3 | 2 | 4 | 0 | 1 |
| \(B_0\) | 2 | 1 | 0 | 4 | 3 |
| \(M_0\) | 0 | 3 | 1 | 2 | 4 |

For \(\epsilon_i=1,1,1,-1,-1\) in residue order set
\[
 \widetilde P(s,i)=(P^{\epsilon_i}s,P_0i).
\]
For \((A,A_0)=(B,B_0),(M,M_0)\) set \(\widetilde A(s,i)=(s,A_0i)\) when \(i\ne0\), and \(\widetilde A(s,0)=(As,A_0(0))\). The numerical clock \(D_{5h}\) has the same form over \(D_5\), with the change \(D_h\) at residue 0. All generators preserve the partition into the five residue fibres. The clock makes the action transitive. The block quotient is independent of \(P,B,M\), and is the full natural \(S_5\) since \(P_0^3=(0\,3)\) and \(D_5\) conjugates it around a connected graph.

Both lifted pages are noncrossing. In each block the original \(B_0\) and \(M_0\) matchings are noncrossing. In the \(B_0\) page the distinguished chord is \(L_0R_2\), and in the \(M_0\) page it is \(L_0R_0\). In either case no old chord surrounds this chord in the linear block order. All remaining old chords have both ends either strictly between its two ends or strictly after them. After dropping these local chords, the distinguished endpoints on the circular order are \(L,R,L,R,\ldots\) in fibre order. The new arcs among these endpoints are exactly the noncrossing page \(B\) or \(M\). Restoring the old chords inside the intervals leaves the new system noncrossing.

The following table displays all base returns, in traversal order. The last column gives the fibre change on leaving residue 0 in the relevant comparison map \(\pi\) before applying \(\widetilde P^{-1}\).

| \(\pi\) | two-cycle | three-cycle | change |
|---|---|---|---|
| \(1\) | \(0,3\) | \(1,4,2\) | \(1\) |
| \(\widetilde B\) | \(2,3\) | \(0,1,4\) | \(B\) |
| \(D_{5h}\) | \(1,3\) | \(0,2,4\) | \(D_h\) |
| \(\widetilde M\) | \(2,4\) | \(0,3,1\) | \(M\) |

Each base two-cycle returns in two steps on every fibre. For each \(s\) its four lifted two-letter relations form one tree on \((s,0),(s,1),(s,2),(Ps,3),(Ps,4)\). The first three letters on this list become \(y_s\), and the last two become \(y_s^{-1}\). These trees have no further relation. No other return has length two.

On the right-hand three-cycle starting at the first displayed residue with fibre \(s\), the successive letters after those eliminations are as follows. Put \(s'=P^{-1}As\) for the original comparison \(A\).

| \(A\) | three letters | fibre on return |
|---|---|---|
| \(1\) | \(y_s,y_s^{-1},y_s\) | \(s'\) |
| \(B\) | \(y_s,y_{s'},y_{s'}^{-1}\) | \(s'\) |
| \(D_h\) | \(y_s,y_{s'},y_{s'}^{-1}\) | \(s'\) |
| \(M\) | \(y_s,y_{Ms}^{-1},y_{Ms}\) | \(s'\) |

Thus one three-step pass reads precisely \(y_s\). Following it until the fibre returns yields one word for each cycle of \(P^{-1}A\), with exactly the old order. These exhaust the returns, proving the Tietze equivalence
\[
           G(\widetilde P;\widetilde B,\widetilde M)\cong G(P;B,M).
\]
From the numbered lift, its arrows leaving residue 0 recover all three original permutations. If \(W_h^{(5)}\) counts successful triples at size \(5h\) of this prescribed form, then \(W_h^{(5)}=W_h\), and
\[
                             S_{20h}\ge\frac{W_h}{480h}.
\]
There are \(h!\) distinct lifted partners even with both pages held fixed, before the group test. The theorem transfers the successful fraction exactly for each fixed pair of pages. Estimating that fraction remains necessary. Taking the identity input on every fibre already gives arbitrarily large sphere examples with no singletons.

## Counting the singleton certificates

A row with one live letter kills that generator. Removing it from every other positive row takes the first return on the remaining indices. The following bound is uniform even when \(B,M\) vary:
\[
 \#\{P:\ \text{some pair of pages gives a full one-letter deletion}\}
 \le \operatorname{Cat}_h^2\,2^{8h+1}.
\]

For fixed pages keep the four current left-to-right side matchings. Queue their \(4h\) arrows in a fixed order. Query whether the endpoints of a current arrow \((a,b)\) are true partners. If they are, delete \(a,b\). In each other side matching whose arrow was not \((a,b)\), splice the old arrow entering \(b\) to the old target of \(a\). Add each new arrow to the queue. This is exactly the first-return update for that colour's cycle words. A path whose next black index was \(a\) now takes its following step. A stale arrow is discarded. At most four new queue entries arise per deletion. The process uses at most \(8h\) yes/no answers. In any deletion transcript the remaining supports are the original cycle supports intersected with the live set. An available singleton remains eligible until deleted. Hence the deterministic queue recovers every fully deletable partner map, independent of the original deletion order. Two independent pages give at most \(\operatorname{Cat}_h^2\) choices.

The [checker](verify_clock_square_pairings.py) compares the exact freely reduced cyclic words on all 4,863 inputs through \(h=4\). It compares the native groups' abelianizations and sphere recognition on the 159 original square tables through \(h=3\), checks the inverse reading, and tests native lifts of sphere and nonsphere inputs. At \(h=1,\ldots,7\) every one of the \(h!\) distinct partners admits some pair of pages with a full singleton deletion certificate. The exponential decoder proves that this finite factorial pattern cannot persist. The lift carries the entire unrestricted counting question into presentations where the singleton decoder cannot start.

## One full wreath image with rigid fixed pages

For any \(h\) there is an input-independent \(H=h+O(\sqrt{h\log(h+2)})\) such that every triple above can be placed in degree \(5H\) with the **same full imprimitive permutation image**
\[
                         S_H^5\rtimes S_5
\]
on its five blocks. For each fixed \(B,M\), all \(h!\) choices of \(P\) use identical new pages, whose centralizer is trivial before the moving partner is even specified. If \(L_h(B,M)\) counts the successful \(P\)'s, the number of unmarked spheres of this fixed size satisfies
\[
                          S_{20H}\ \ge\ L_h(B,M)/96.
\]

Let \(q=q(h)\) be the first prime for which the sum of primes from 5 to \(q\) exceeds \(h\). At least one such prime \(p\le q\) does not divide the order of \(M\). Indeed the sum of the distinct primes dividing a cycle length is at most that length, and the cycle lengths sum to \(h\). The [prime number theorem](https://dlmf.nist.gov/27.12) gives \(\gg x/\log x\) primes in \([x/2,x]\) for large \(x\), proving the estimate on \(q\). Put \(H=h+q+2\). Extend \(P,B\) by fixed sites. In \(M\) put a reversed \(p\)-cycle on the first \(p\) consecutive spare sites and, if \(M\) was even, a transposition on the last two spare sites. Fix all other new sites. The padded permutation \(M'\) is noncrossing and odd. Every spare generator is killed by the identity comparison with the padded \(P'\). In the \(D_H\) rows deleting these spare letters just shortcuts the path from original site 0 around the added interval, recovering \(P^{-1}D_h\). The other three families restrict exactly to the old rows. Hence the padded presentation has exactly the old group.

Use the five-block lift at \(H\). The cube of the lifted \(M'\) acts only on fibre 0, by \(M'^3\). Taking an exponent divisible by 2 and the order of the old \(M\), and coprime to \(p\), in this pure permutation isolates a generator of the consecutive \(p\)-cycle. Conjugating by \(D_{5H}^5\) translates it by one within the same fibre. Two consecutive translates of the forward interval cycle, composed with one inverted, give a 3-cycle supported on \(\{a,a+1,a+p\}\). These triples over all \(a\bmod H\) form a connected hypergraph because every consecutive pair is present. The 3-cycles of a connected triple system generate the alternating group on its vertices. For the elementary induction, adding a triple meeting the old set twice generates its alternating extension by one point. If the triple meets the old set just at \(a\), conjugate it by an old permutation sending \(a\) to a second old point \(b\). Multiplying one of the two triples by the inverse of the other gives a 3-cycle on \(a,b\) and a new point, reducing to the preceding case twice. For the initial extension from three old points their cyclic permutations and inverses already supply all the required conjugates.

As \(M'^3\) is odd, the fixed pages and clock now act by the entire \(S_H\) supported on fibre 0. Translation by \(D_{5H}\) gives five independent copies. The block image after adding **any** partner is \(S_5\) by the fixed five-site calculation. Together these subgroups give the asserted wreath product. The common centralizer of the fixed pages and clock fixes each fibre setwise, since it commutes with its independently supported symmetric group. Its restriction is central in \(S_H\), hence trivial. Once roles and shore are fixed, two numbered identifications with the fixed anchor could differ only by this centralizer. This removes the factor \(5H\) from the inverse count for fixed pages and gives the displayed estimate.

The conclusion concerns the site permutation image of the four comparisons (equivalently the generators \(P',B',D,M'\) after lifting). Indeed \((\widetilde P^{-1})^{-1}(\widetilde P^{-1}\pi)=\pi\). A full flag action on the tetrahedra has a different degree.

In fact two fixed permutations suffice. Let \(a=D_{5H}\) and \(b=\widetilde{M'}\). The pure subgroup proof used only \(a,b\). On the five blocks these two permutations generate \(A_5\), since translates of the three-cycle \((1\,3\,2)\) again have connected triple system and both block permutations are even. Thus
\[
        \langle a,b\rangle=S_H^5\rtimes A_5,\qquad
        C_{S_{5H}}(a,b)=1.
\]
Consequently \(v\mapsto(vav^{-1},vbv^{-1})\) is one-to-one on the whole symmetric group, in particular on all \(h!\) lifted partners. At a fixed input pair of pages, restricting this list of conjugate pairs to successful inputs gives exactly \(L_h(B,M)\) terms. The third permutation enlarges the fixed image to the full wreath product on every input, including the unsuccessful ones. The numerical cyclic origin contributes no multiplicity here. The verifier also checks the two group orders by a Schreier–Sims calculation on 40, 50 and 70 sites.

For the templates in the [universal tree theorem](a-universal-tree-presentation-for-the-sphere-count.md), padding can be dispensed with altogether. In the present convention its \(B,M\) can be taken to be \(V,R^{-1}\) after a common relabelling sending \(VR^{-1}\) to \(D_h\) and the appropriate inverse choice for \(P\). The identities needed here are \(\langle D_h,M\rangle=S_h\) and that \(M\) is odd. Both hold because \(D_h=VR^{-1}\) in these labels, and \(R\) is odd. The stabilizer of residue 0 in \(\langle a,b\rangle\) projects onto \(S_h\) there, by the restrictions of \(a^5\) and \(b\). It contains \(b^3\) purely on that fibre, acting there by the odd permutation \(M^3\). Its conjugates generate a pure normal subgroup of \(S_h\) containing an odd permutation, hence all of \(S_h\) in these prime degrees \(h\ge5\). The rest of the two-generator and full-wreath arguments apply with \(H=h\).

## How far apart the fixed pages must be

There is a uniform exponential estimate for a portion of the exact conjugate sum. Write \(d(B,M)=h-c(B^{-1}M)\) for transposition distance, \(T=P^{-1}\), and \(g=(h+1-c(T)-c(TD_h))/2\). Every successful partner satisfies
\[
                    2g\ \le\ d(B,M).
\]
In particular, for fixed \(B,M\) the successful list has size at most
\[
                   C^h (2d(B,M)-1)!!,
\]
with \((-1)!!=1\) and an absolute \(C\). When \(d(B,M)=O(h/\log h)\) this is exponential, even summed over all such pairs of pages. For identical pages the exact count is \(\operatorname{Cat}_h\). All these conclusions transfer to the common full wreath image by the construction above.

Here is a row-space proof of the constraint. For a permutation \(U\), let \(V_U\subset\mathbb Q^h\) consist of vectors constant on its cycles. This is the span of its abelianized positive cycle rows, and \(\dim(V_U\cap V_V)\) counts joint orbits. Write \(D=D_h\). Since \(\langle T,TD\rangle\) contains \(D\), \(V_T+V_{TD}\) has rank \(h-2g\). For an intermediate page \(B\), put \(r_1=\#\mathrm{orb}(T,TB)\), \(r_2=\#\mathrm{orb}(TB,TD)\). Its additional rank is at most \(c(TB)-r_1-r_2+1\), by subtracting both intersections with the endpoint spaces and restoring their one-dimensional common intersection.

For any permutations \(u,v\) on \(h\) sites, the Euler characteristic of their oriented bipartite rotation map gives \(c(u)+c(v)+c(uv)\le h+2\#\mathrm{orb}(u,v)\). Apply this to \((T,B)\) and \((TB,B^{-1}D)\), using \(c(B)+c(B^{-1}D)=h+1\). Addition gives \(r_1+r_2\ge c(TB)+1-g\). Thus either intermediate page, alone, adds at most \(g\) dimensions. If both together give rank \(h\), each contributes at least \(g\) new dimensions relative to the other page. Put \(r=\#\mathrm{orb}(TB,TM)\). In particular
\[
          g\le c(TB)-r,\qquad g\le c(TM)-r .
\]
Apply the same Euler inequality to \(((TB)^{-1},TM)\). Its product is \(B^{-1}M\), so adding the two bounds gives \(2g\le c(TB)+c(TM)-2r\le h-c(B^{-1}M)\).

For the counting estimate the bipartite rotation pair \(T^{-1},TD\) has full face \(D\), hence one face and genus \(g\). A rooted such map fixes the numerical edge labels by the face order. Cut the \(2g\) complementary edges of a spanning tree. The rooted plane tree, cyclic distributions of \(4g\) loose ends at its corners by unary counts, and the original root positions take \(O(h)\) bits. The ends are now individually specified. Their pairing costs at most \((4g-1)!!\). This also covers a single tree vertex by supplying one corner. Sum over \(g\), absorbing polynomial factors into \(C^h\). If \(B=M\), the rank inequality forces \(g=0\). Conversely at \(g=0\) the endpoint families already present the sphere surface group: glue the two families of polygons with opposite orientations along their same named letters. The full difference \(D\) makes the resulting closed surface connected with one vertex and genus \(g\). Thus all its \(\operatorname{Cat}_h\) genus-zero partners succeed independently of the two additional pages. [Endpoint surface presentation](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation)

For the identical-page slice the [long-word count](full-catalan-rate-for-long-conjugates-of-a-fixed-pair.md) retains full Catalan growth even when the conjugate requires \(\Omega(h^2/\log h)\) factors in powers of the fixed pair. A separate [planar-map registration bound](complementary-planar-maps-in-the-four-page-clock.md) controls all pairs of pages at small endpoint cycle count or small transposition defect from the geodesic between the pages.
