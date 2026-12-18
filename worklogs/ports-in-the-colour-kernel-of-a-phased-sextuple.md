# Port words in the colour kernel and a finite cyclic repair

Orient the edges of the [paired-triple anchor](pairing-triples-in-the-modular-schreier-count.md) from left to right and write the three colours modulo three. The corner at a dart d is the gap from d to dr. The old faces on these corners have successor φ=re, and the corner pairing is j=rt, with jφ=te. Form the graph J whose vertices are old faces and whose oriented edge at left site i and colour c goes to its j-mate and carries the letter Yᵢ. Each old return is a facial word of this ribbon graph.

One may put ports into the two corners of any such edge with equal multiplicity and reverse their orders under t. Join ports in each old face disk by disjoint chords. For a closed circuit prescribed this way the two new te orbits give its word and its inverse up to cyclic shift. The old te words still occur, and the old er face filling stays planar after drawing the face chords. In particular an edge-disjoint collection of simple J-circuits can be installed with one paired pair of new darts for every used J-edge, whenever the turns at each shared face do not interleave.

For opposite-shore registrations with phases εᵢ, the [colour quotient](colour-holonomy-of-modular-triple-registrations.md) survives **every** such port insertion, including chords between ports of the same shore. Give a face the type c if its two bounding colours are c and c+1. At the left gap of the oriented J-edge the type is c. The opposite right gap starts at colour c+1+εᵢ and turns backwards, so has type c+εᵢ. The voltage εᵢ is the difference of the two face types. It sums to zero around every signed closed J-walk.

Concretely let f₀=1,f₁=p,f₂=x and g_c=f_c⁻¹h. Let F_c(i) name the cycle containing i in f_c⁻¹f_(c+1). Then the two ends of the oriented J-edge (i,c) are

    F_c(i),     F_(c+εᵢ)(g_(c+1+εᵢ)(i)).

This permits a direct check of a proposed port pairing using the cyclic order of the original face. In the order around a type-c face, a left corner at i is followed by a right corner at f_(c+1)(i); the next left corner is at f_c⁻¹ f_(c+1)(i).

## Two vertices carry all connections between sextuples

Use the capped pivot/packed-pair family with its exterior order and the inverse rotation on the barred sites as in the [four-role construction](factorial-registrations-at-three-interior-corners.md#one-independent-killing-relation-per-matched-triple-at-linear-cost). For each i assign the pivot pair Dᵢ,bar Dᵢ and the two packed pairs Bⱼ,Cⱼ and their mates to i, where j=π(i). Assign the four added cap sites for j to the same owner. This gives an owner to every original site and to each of its three oriented J-edges.

All vertices of J are single-owner except possibly the type-1 exterior face and the type-2 long x-face. The statement holds for all choices of phases on these fixed h-pairs. Indeed p and h preserve the assignment. The three classes of anchor faces use the left-site orbits of p, u⁻¹ and x⁻¹ respectively. Every u-cusp other than the exterior belongs to one owner. To check x before the caps, its three-step exterior tour has successor fρ⁻¹. On the specified exterior order this has the long cycle through Dⱼ,B_(j−1),D_(j−1) in sequence. Its remaining cycles are the fixed sites bar Dⱼ and bar Cⱼ and the pairs Cⱼ,bar Bⱼ. The intermediate L and R sites of these short tours belong with their exterior sites, and the M-cycles are f-pairs. Caps split only the tours of Cⱼ,bar Bⱼ, using their own four sites. Thus the two stated vertices suffice. For a right corner one can recover its owner using the incident native matching 1 or p, since each consecutive colour pair includes one of them and both preserve owners. The j pair itself also preserves the owner because h does. Consequently all interactions between distinct owners in any port prescription take place at the cyclic orders of these two vertices.

## Actual cyclic group from one capped sextuple

Take k=1. Use positive phase at e_(bar D) and R_(bar C) and zero elsewhere. In the table an entry is an oriented J-edge (site,source colour,sign), and a negative sign traverses that same edge backwards.

| Circuit | First edge | Second | Third | Fourth | Fifth |
|---|---|---|---|---|---|
| 1 | (L_(bar D),0,+) | (e_(bar D),2,−) | (L_D,2,+) | (L_(bar D),2,+) | (R_(bar C),2,+) |
| 2 | (e_D,1,+) | (L_B,1,+) | (R_(bar C),1,+) | (e_B,2,+) | (e_(bar D),1,−) |

These are simple closed walks on distinct edges. Their only shared vertex has noninterleaving turns. In particular ten paired pairs of new darts suffice for this port system. The [word verifier](verify_phase_port_cyclic_repair.py) constructs both permutations on all original darts, reads the face rotations and checks each turn. It eliminates only old cyclic rows of length one or two on distinct remaining letters, substituting into the entire signed presentation. This gives three remaining generators A,B,C and one old relator

    (AC)² (B A⁻¹)² B C.

The two actual port words are A B⁻¹ A² C and A C B⁻¹. They say B=A² C A and B=AC, equivalently C A C⁻¹=A⁻¹ and B=AC. Substituting in the old relator gives A C⁶. Thus A=C⁻⁶, B=C⁻⁵ and C¹²=1. Conversely these substitutions into a cyclic group of order twelve satisfy all three relators. The filled group after these ports is **exactly C₁₂**.

This provides a bounded finite repair at one sextuple. For larger registered families the same edge lists give candidates by using Dᵢ and B_(πi),C_(πi). In the three reported multi-sextuple checks they still close and the unrepaired phase words reduce to 3k generators with just one relator. Two additional circuit words per sextuple therefore cannot give a finite group in those checks for k>1, whatever the incidence of the proposed turns. The verifier also identifies interleaving turns at the long x-face in the indicated schedules. The single-sextuple cyclic computation alone supplies no factorial count.

## Realizing the colour group itself at one sextuple

There is a second pair of permitted curves in the same phased sextuple giving exactly C₃. In the edge numbering 3i+c of the verifier their oriented walks are

    +3, +52, −20, +5, −21
    −5, −68, −4, −51.

Only the edge 5 is shared. Give it two slots in each of its matched corners, with the first walk before the second at the positive end and the order reversed at the negative end. The check of all cyclic turns then has no interleavings. The other used edges each require one paired pair of ports, for nine such pairs in total. In roles the first path uses e_(bar D), R_(bar C), L_D, e_(bar D), L_(bar D), with the stated colours and signs. The second uses e_(bar D), M_C, e_(bar D), R_(bar C). Its only shared-hub turn is wholly inside the four-slot pivot visit at the exterior hub.

In the same A,B,C presentation the two return words are B C A⁻¹ B A⁻¹ and B⁻¹ A B⁻¹ C⁻¹. Up to cyclically changing the start and reversing a word these are wA and w for w=C⁻¹B⁻¹AB⁻¹. Hence A=1 and C=B⁻². The old relator now says B³=1; the nonzero phase maps B to a generator of the colour group, so the full group is C₃.

## Saturating J gives exactly C₃ for every permutation

For the specified two positive phases per owner, impose all closed J-walks, temporarily allowing any crossing between their turns. The resulting **nonabelian group is C₃** for every k and every π. Thus extending the local cyclic repair requires a sufficiently strong set of simultaneously admissible curves. The complete cycle presentation itself retains no extra group.

First take k=1. In addition to the two five-edge paths there is a four-edge J-walk with edges 5, 68, 4, 51, all backwards, using the numbering 3i+c in the verifier. In role names these are (e_(bar D),2), (M_C,2), (e_(bar D),1), (R_(bar C),0). The reduced word is B⁻¹ A B⁻¹ C⁻¹. In the cyclic group from the two earlier ports its value is C³ since A=C⁻⁶ and B=C⁻⁵. All J-walks therefore give a quotient of C₃. The face-type character is still onto C₃, so the result is exactly C₃. This third curve is used for saturation; no simultaneous noninterleaving with the other two is assumed.

For the general case, ignoring the cyclic orders at the two shared hubs, J is made of k copies of the one-sextuple labelled graph with precisely these two hubs identified across copies. Each copy uses its own alphabet of 28 site labels. To see exact agreement of the incidences, identify all six local sites D,bar D,B,C,bar B,bar C by their role in the owner, and the four cap sites by their order. This identifies p,h, the interior cycles of u, the single type-1 exterior vertex and all type-0 vertices. For x it identifies all the short local cycles and the single vertex for the long cycle by the exterior computation above. These are precisely the type-2 vertices. The face at a right corner can be identified using its incident matching 1 or p; these matchings agree under the local identification. The phase at each corresponding site agrees as well, so its three labelled edges have exactly their one-sextuple endpoints. The two hubs are in the same J-component, as the second five-edge walk visits both.

Here is an explicit presentation for saturation. Introduce a potential Z_v at every J-vertex and set one potential per component to one. For every oriented edge e impose Z_s Yᵢ=Z_t, with s and t its ends and Yᵢ its label. Eliminating the potentials along a forest leaves all fundamental-closed-walk relators, so this gives precisely the group in question. Choose the type-1 hub as basepoint of the main component and write z for the potential of the type-2 hub. All other components can be based inside their own copies. Only z is then shared between copy presentations. In each copy the one-sextuple result gives C₃. The element z generates it, since its value under the face-type character is the nonzero difference of the two hub types. Each copy can therefore be replaced by the presentation on z with relation z³=1, identifying every other local generator with its determined power of z. All k copies impose the same relation on z. This proves the claim.

## Same-visit comparisons leave a chord obstruction for every phase

In each owner's local graph split each of the two shared vertices into its pivot visit and its packed visit, with corners grouped by the **physical** site on the cubic anchor. A pivot site has index Dᵢ or its bar in one of the four roles. Packed sites are Bⱼ,Cⱼ and their mates in all roles, together with their four cap sites. On the exterior type-1 face each pivot visit has four corners and each packed visit fourteen. On the long type-2 face each has six. These are contiguous visits, by the exterior and x tours above.

Allow all circuit words of this four-terminal split graph, and allow comparisons between passages from the type-1 hub to the type-2 hub at the *same* visit. This last comparison can use passages at different owners' visits. Regardless of the phases, these relations and the original phased te returns can give a finite quotient only if the matching of the pivot and packed visits on the exterior tour is noncrossing.

For a direct character calculation, take an independent rational coordinate λᵢ per owner. Give its physical pivot sites potential zero and its packed sites potential λᵢ. Every local native face in the split graph has constant potential; this follows from the same list of short exterior and x cycles, now separating the packed and pivot visits of the long cycles. Its three corners at any physical cubic vertex all receive the potential of that site. At left site j assign the letter Yⱼ the potential of the right site h(j) minus the potential of j. This is a J-edge potential difference at **all three** corners, independently of the phase. Thus all local split circuits vanish. Passages between the two hubs at the same visit have voltage zero on both visits. Some letter at each owner has voltage ±λᵢ, for instance the h-pair from its pivot exterior dart to an interior packed dart.

It remains to impose the old te returns on these coordinates. In a left te circuit a t-step contributes the prescribed letter while an e-step traverses a native matching backwards. For 1,p that matching preserves the physical potentials; the same holds for x except at x(e_Bⱼ)=L_(bar Dⱼ) and x(e_D_(j+1))=L_(bar Bⱼ). All other consecutive exterior steps stay in one visit; the inserted cap darts lie in the packed visit. Each of these 2k exceptional native edges occurs exactly once in the disjoint left te circuits, at the unique source colour that arrives at colour x. The right circuits give the inverse words.

Retain these exceptional traversals and contract all the segments between them to turns at owners. In the backwards-matching direction the exceptional edges run from pivot j to the packed visit at j and from there to pivot j+1. Thus they form the original directed circular tour on the 2k visits before identifying the two visits of each owner. Contraction of the actual phased circuits prescribes a bijection between the two incoming and the two outgoing edges at each owner. It can continue through the same visits or switch them. This description makes no assumption about how the phases induce these choices. A circuit avoiding exceptional edges evaluates to zero. The voltage of a recorded circuit is, up to common sign, the sum of potential changes at its turns: zero at a straight turn, and λᵢ or −λᵢ on the opposite turns of a switch.

If any owner is straight, its coordinate never appears. If every owner switches, the number of resulting circuits is at most k+1, and their row sum is zero. If two owner chords interlace, perform their switches on the directed circle first. The first splits the circle; the second joins the two resulting parts. Every remaining switch adds at most one circuit, leaving at most k−1. These rows cannot span all k rational coordinates. A nonzero surviving character has infinite image. This proves the necessity, including the case of arbitrary numbers of within-visit ports. Cross-visit port passages can contribute a nonzero coordinate themselves and are outside this restriction.

## A three-spoke star gives the cyclic quotient with one auxiliary letter

For one owner with the same two positive phases, use three paths from $H_1$ to $H_2$. Number each positive edge by $3s+c+1$ (one more than the zero-based edge numbers in the preceding two-circuit certificate). The signed paths and their reduced words are
```
 +2,+26,+53     AC
 +5,−9          B
 −52,−6,+21     C⁻¹B⁻¹A.
```
The intermediate old face IDs, using the order in the local checker, are $(17,20)$, $(28)$ and $(11,22)$. They are all distinct. The starting angular positions are $(0,16,15)$ in face 14 and the respective ending positions are $(5,6,9)$ in face 21. The orders are opposite. Hence the [paired-star insertion](a-pair-of-stars-for-shifted-cross-visit-schreier-returns.md) pairs the terminal arm of each path with its own initial arm. The three new rows equate the three displayed words to the same auxiliary letter, up to replacing that common letter by its inverse.

Set $d=B^{-1}A$. From $AC=B$ we have $C=A^{-1}B$. The equality $C^{-1}B^{-1}A=B$ then gives $d^2=B$. Consequently $A=d^3$ and $C=d^{-1}$. The old row $(AC)^2(BA^{-1})^2BC$ is precisely $d^3$. Conversely these substitutions satisfy all the original and new rows when $d^3=1$, and generate the presented group. Thus the extension gives exactly $C_3$. These paths end at both the pivot and the packed visits on the long face; running this three-spoke registration once per owner for an arbitrary matching requires simultaneous angular compatibility there.
