# Printing two numbered target edges at a common source

A written target can be read from the endpoints of an actual edge. Moreover, both endpoints can be numbered before the decoder inspects any edge incident to them. The numbering below uses the cyclic link of one flagged edge $WV$. A root tetrahedron, the local edge in it, and the order of its opposite corners specify where and in which direction to start the cyclic list.

**Local construction.** Let $E$ be a true edge whose endpoints both have material vertex $X$. Suppose four consecutive entries of its oriented edge link are $D,H,q,T$, in either order. The three sectors are tetrahedra with formal corners $XXDH$, $XXHq$, $XXqT$. Assume that the two successive $2\to3$ moves described here are legal; in particular each pair to be flipped consists of two different tetrahedra. Flip first the $XXq$ face between $H$ and $T$. The new diagonal joins $H$ to $T$. Exactly one of the three new tetrahedra contains the old edge $E$, with corners $XXHT$. Now flip the $XXH$ face between $D$ and $T$. This gives a true $DT$ edge and a tetrahedron $XXDT$ in which it is opposite $E$. The old occurrence of $E$ survives both steps. Each flip costs one tetrahedron and preserves the PL manifold. The argument applies without any restriction on the number of other sectors of $E$.

**Numbering the source.** A donor $D$ can itself occupy a numerical position. Suppose a face $VHU$ has tetrahedra with opposite vertices $W$ and $D$. A legal $2\to3$ flip adds $WD$. The old sector $WVHU$ at $WV$ is replaced by two sectors $WVDH$ and $WVDU$. Thus $D$ appears between $H$ and $U$ in the numerical list. The source position costs one tetrahedron. This preparation and the two target flips use different faces. Whenever the source and target positions persist, a second application of the local construction at the same $D$ can print a second edge. An old written edge survives a Pachner move if an old occurrence representing that edge remains outside its support.

The [native replay](verify_two_numbered_receipts_at_one_source.py) starts from a [closed face table](fixtures/two-numbered-receipts-at-one-source.json) with one written edge. It checks by sphere recognition before and after the two flips. All three endpoints are read on the same degree-49 edge. In the resulting 252-tetrahedron sphere the vertex at position 3 is joined to the vertices at positions 38 and 32. The verifier recovers the same root chart after both moves and checks the new opposite-edge tetrahedron as well. The two auxiliary corner flags locating $q$ and $X$ choose the forward moves; decoding the two target positions only needs the numerical register and the written edges.

**Counting threshold.** Suppose $p$ distinct prescribed sources on such a register can be written successively, with at least $L$ independently available choices at each step after every allowed history. Suppose the final register still numbers those sources and the candidate targets, and each selected source-to-target edge survives. With $N\le Ck$ tetrahedra, binary colours on the true edges suffice to select the written edges at an exponential cost in $k$. There are at most $6N$ true edges and at most $24N$ register roots. If needed, a finite marking of the $O(k)$ numerical positions specifies the source and target roles at the same exponential cost. Hence
$$
\log\max_{N\le Ck} S_N \ \ge\ p\log L-O(k).
$$
In particular, for $L\ge ck$ it suffices to keep the direct registered edge at $\omega(k/\log k)$ prescribed sources. This allows most of the sources to be spent on routing or restoring access.

The two flips address endpoint recovery. The outstanding step for this construction is a sequence long enough to meet the threshold. A later fold through $D$ can split it. The corner at the numbered source can then lie on a different daughter from the edge to the target. The [strip operation](rejoining-all-marks-on-a-folded-strip-with-one-handle.md) reunites many such marks when they lie on a common admissible disk, with a cost depending on the total strip length and the number of handles used.

## A mixed pair closed directly in the sphere

There is also a distinct way to keep the two target marks together across a change of working edges. The [mixed-pair certificate](verify_sphere_mixed_carrier_publication.py) starts from a [351-tetrahedron sphere](fixtures/mixed-carrier-before-publication.json) in which the two marked faces use different true loop edges. It inserts the two-tetrahedron pillow, performs the four-face fold while the pole still has a genus-two link, then fills along paths of five and two faces. The new edge already joins the two mark daughters before the fillings. The final table is a recognized 379-tetrahedron $S^3$. The two consecutive-guard receipts for slots 14 and 18, and the angular occurrences of both ends of the new edge, lie on one true loop. All nine combinations of the three remaining donors and three remaining targets have length-three routes. One old loop splits between two output edges, so conclusions about later routes require the actual incidences. The certificate also lists the old stitch occurrences. This establishes a mixed step with zero residual handles for that input. A lower bound needs a family on which enough such choices can be made and decoded successively.

**Arbitrarily large unused banks.** The same mixed step has size $351+10s$ before and $379+10s$ afterwards, for every $s\ge0$. The $s$ extra stations can be distributed arbitrarily over the six remaining station intervals. Every donor in an enlarged donor interval has a length-three route to every target in an enlarged target interval, with the same middle loop choices as in the certificate. Thus the number of available choices for the *next* targets need not be bounded by the size of the mixed operation.

Indeed, in each of the six intervals the station tip and guard are the endpoints of a true edge $I$. Its closed star is the join $I*C_5$. The five vertices of the link pentagon are distinct, and the two interval endpoints are distinct from one another and from that pentagon. The six stars have disjoint tetrahedron sets. Replace $I$ by a path of $2s_I+1$ edges to add $s_I$ tip-guard pairs. This is a subdivision relative to the boundary of the star. It costs $10s_I$ tetrahedra and introduces the new tip-guard pairs, in order, at the same numerical edge $WV$. All radial edges of the pentagon retain their old identifications. None of the faces cut by the pillow, fold or two fillings contains any of the six interval edges. Subdivision leaves each such face intact, even at an interval endpoint, so it commutes with the face operations. The spheres and the old marked edges survive.

In each new station its direction in the link of $q$ is adjacent to the direction of the true $qX$ edge of its own pentagon, by the face from that edge to the new tip. The [verifier](verify_sphere_mixed_carrier_publication.py) checks that those specific donor and target directions are joined by the recorded $qXX$ face. Taking one new tip on either side therefore gives the same length-three route. Extending unused intervals proves uniformity in bank size. Repeatedly consuming arbitrary members of the banks still requires control of the directions and receipts after each new write.

## Counting cross-bank choices with unequal access

Suppose a sphere construction begins with two disjoint, numerically readable banks of $k$ slots apiece. Make $m=\lfloor\delta k\rfloor$ successive writes, with fixed $0<\delta<1$. A write chooses an unused slot in each bank and retires both. Assume the following for every history being counted.

- In round $r$ there are at least $b_r$ different **pairs of slots** that can be written. Multiple routes for the same pair count once. Choose a deterministic successful realization for each pair and history.
- In the final table each chosen pair is still joined by a three-edge path. All its internal vertices are private to that path, distinct from the registered endpoints. The register, the bank roles and the selected paths can be marked with a fixed finite palette of incidence flags and a bounded number of roots. The final size is at most $Ck$.

Then
$$
 \log\max_{N\le Ck} S_N
 \ \ge\ \sum_{r=1}^m\log b_r-\log(m!)-O(k).
$$
The history tree has at least $\prod_r b_r$ leaves. Mark the union of the selected paths. The connected components of this marked edge graph recover the unordered pairs since the endpoints are used once and the path interiors are private. A recovered matching admits at most $m!$ write orders. For each order the slot choices determine the history. Forgetting the finite decorations costs $\exp(O(k))$, including the polynomial costs of the roots and size pigeonhole.

In particular $b_r\ge kL(k)$ throughout these rounds gives
$$
\log\max_{N\le Ck} S_N \ \ge\ m\log L(k)-O(k).
$$
Any $L(k)\to\infty$ suffices. For instance $L(k)=\log^* k$ gives a gain of order $k\log(\log^* k)$. More generally it suffices that the geometric mean of the $b_r/k$ tends to infinity. Multiple working edges in one bank may realize these pairs, and their identities play no part in this decoding. The geometric requirement is to establish the branching count for a positive fraction of $k$ rounds while keeping the actual paths intact.
