# Selected seeds: a protected record and the remaining boundary connection

This continues [the two-address construction](../two-address-octahedral-mutation.md). The census is complete; this note concerns the lower-bound construction. The local moves below do **not** establish a repeatable write operation or a superexponential lower bound.

## Why a seed-only operation would suffice

Prepare $m$ seed tags, each joined to a distinct station on the ordered reference source path, using the linear-size initializer in the main note. At each of $h$ new ordered source stations choose an unused seed, retain an edge to its tag, and never select that seed again. The old seed-target spoke may be consumed. No new source-target receipt is needed. If every such sequence is realizable and decodable, there are $(m)_h=m!/(m-h)!$ marked outputs.

For $h=\lfloor m/4\rfloor$, the logarithm of this count is $\Omega(m\log m)$. Finite cell-role marks and choices of an oriented root cost at most $\exp(O(N))\operatorname{poly}(N)$ for an $N$-tetrahedron output. Therefore total size $N=o(m\log m)$ would already give a superexponential subsequence. In particular, $O(m\log\log m)$ would suffice; a linear-size operator is stronger than required. This count is conditional on realizing and recovering the choices. It does not count arbitrary subgroup presentations as distinct triangulations.

## Move the protected rank edge off the live pole edge

Use $z$ for the current source, $X$ for the selected seed tag, and $w$ for its old target. In the ordinary four-tetrahedron exchange, protect a parallel copy of $zX$ by inserting a two-tetrahedron pillow on the boundary disk $bVz_+\cup bVX_+$. Perform the old four-to-four exchange in its original ball. It restores the seed pair $bVXw$, but the new pillow interrupts one helper attachment along $bVz$.

There is an exact local transfer. The private $bV$ edge has three incident tetrahedra $bVzw,bVwX,bVXz$, with link triangle $z,w,X$. A three-to-two move replaces them by $bzwX,VzwX$. The first meets the outside pillow tetrahedron $bVzX$ on $bzX$. The two-to-three move there gives $bVzw,bVXw,VzwX$. The new helper inherits the outside pillow's $bVz$ face and the interval's $bzw$ face. Thus the helper attachment and live $bV$ are restored.

The two remaining $VzwX$ tetrahedra preserve the marked edge $zX$, sharing their $VzX$ and $zXw$ faces. The protected pillow has moved from the live $bV$ edge to $Vw$. It interrupts the seed's $VXw$ attachment and the two $aVzw$ caps at $w$; the other ordinary interval cancellations retain their previous face pairings.

## A five-tetrahedron record block

After the interval refills, the local five-cycle at $az$ admits the relative five-to-six replacement described in the main note. With parameter copies $V_1,V_2$ of $V$, a subsequent three-to-two move at $zw$ puts the selected record in the following block:

| Tetrahedron | Parameter vertices |
|---|---|
| $A$ | $a,w,V_1,V_2$ |
| $W$ | $X,w,V_1,V_2$ |
| $R$ | $z,X,V_1,V_2$ |
| $S_1$ | $b,V_1,X,w$ |
| $S_2$ | $b,V_2,X,w$ |

Glue $W$ to $A$ on $wV_1V_2$, to $R$ on $XV_1V_2$, and to $S_i$ on $XwV_i$. Glue $S_1,S_2$ on $bXw$. Finally pair the two $zXV_i$ faces of $R$, fixing $z,X$. These are face-occurrence instructions, not identifications inferred solely from true vertex names.

The block is a three-ball with six vertices and eight boundary triangles. Its rank edge $zX$ is interior of degree one. Its old target edge $Xw$ is interior of degree three. The latter admits a three-to-two move, reducing the block to four tetrahedra and leaving $R$ and the rank edge untouched. A used seed can therefore lose $Xw$ locally without losing its selected-source record.

The independent [Regina checker](selected-seed-block-check.py) verifies these claims and the exact face table. With Regina 7.4 the five-tetrahedron ball has signature `fHvaGaaebb`; after consuming $Xw$, the four-tetrahedron ball has signature `eHbbaab`. This verifies the displayed local complexes, not their placement in a full iterated carrier.

There are two incoming passages: $aV_1V_2\cup zV_1V_2$, centred at $z$, and $bV_1X\cup bV_2X$, centred at $X$. Their direction sets at $V$ are disjoint. The first uses the two loop germs and the $Vz$ direction; the second uses $VX$. The outgoing faces are $aV_iw,bV_iw$. Choosing the first passage's centre to be $z$ is essential: using $X$ would make both passages use the same $VX$ direction.

## The tempting eleven-to-nine replacement fails relative to its boundary

During a later write, use $s_1,s_2$ for parameter copies of its current source. The proposed input has the three common-sector tetrahedra $zXs_1s_2,Xws_1s_2,was_1s_2$, the four tetrahedra $az*\partial(V_1,V_2,s_2,s_1)$, the two mixed donor tetrahedra $bV_is_iX$, and the two old archive tetrahedra $bs_iXw$.

In addition to equal-name shared faces, pair $zV_1s_1\sim zV_2s_2$, pair $XV_1s_1\sim XV_2s_2$, and retain the rank fold $zXs_1\sim zXs_2$. The proposed output is the restored five-tetrahedron block above plus the four caps $aV_is_iw,bV_is_iw$.

Both are valid orientable three-balls with twelve boundary triangles and eight vertices. Their signatures are respectively `lLvwGessacaadfihkbababb` and `jHvuKeccaaehibbcf`. However, the equal-name matching of their boundary faces does **not** respect boundary edge equivalence. On the four boundary occurrences of $Vs$, the input pairs the two $a$ occurrences together and the two $b$ occurrences together. The output pairs $a$ to $b$ separately at each parameter index. Correspondingly, the input has two boundary $V$ sectors and one $s$ sector, whereas the output has one $V$ sector and two $s$ sectors.

Thus recognition of both pieces as balls is insufficient: the intended boundary map is not a homeomorphism. It cannot justify this stand-alone replacement. Including a terminal interval repairs the connection, as recorded below; supplying its initial cap during a new record write remains open.

## Concatenating the uncapped blocks

At a marked block label the four exposed \(Vs\) directions \(a_L,b_L,a_R,b_R\), with \(L,R\) the consecutive interval banks. The input connects \(a_L\) to \(a_R\) and \(b_L\) to \(b_R\). The proposed uncapped output instead connects \(a_L\) to \(b_L\) and \(a_R\) to \(b_R\). Suppose the intervening interval joins the two right directions of one block bijectively to the two left directions of the next. Two consecutive inputs still give two paths between the exposed ends. Two consecutive outputs make a complete internal link circle between the blocks, leaving one cap at each exposed end. This circle occurs for either bijection across the interval. Repeating over \(n\) uncapped blocks produces \(n-1\) internal circles as well as the two terminal caps. Thus simply grouping an even number of the uncapped replacements cannot cure the relative boundary mismatch. Absorbing a pre-existing terminal cap into the region changes this calculation.

## A verified terminal transfer for previously selected records

Adjoin to the eleven-tetrahedron input the two tetrahedra of the right interval with apex $s$ and poles $a,b$, and the terminal caps $aVsv,bVsv$, paired on $Vsv$. Use the right physical banks throughout. The resulting fifteen-tetrahedron ball can be replaced by the restored five-tetrahedron selected block, the ordinary two-pole $V$ fan over $[w,v]$, and left helpers $aVsw,bVsw$ paired on $Vsw$. This uses nine tetrahedra.

The complete table is in [the terminal-transfer checker](selected-seed-terminal-transfer-check.py). The ball signatures are `pLvwHfwskbikaadfkhljoonbababociib` and `jHvuKeccaaehibbcf`. Independent checks confirmed equality of all twelve marked boundary faces, all boundary vertex equivalence classes, and all **oriented** boundary edge equivalence classes, including loop directions. Thus the face map is a PL boundary homeomorphism and extends between the balls. The replacement recreates the old rank edge with the same boundary endpoints.

For longer intervals, subdivide the common boundary edge $wv$ on both sides. Exactly two tetrahedra meet it in either parameter ball. Each subdivision adds two tetrahedra on each side and produces the required fan. The six-tetrahedron saving is independent of interval length.

A selected gate uses an eight-tetrahedron folded source donor at $a$ and a six-tetrahedron ordinary source donor at $b$. Under the stated common near/far bank matching, the shortened donors have four removable tetrahedra each. The $a$ remnant consists of $aH E, HY E, au E,uY E$ for $E=[r_1,r_2]$, with the original folds on $HYr_i$ and $uYr_i$. It is the ball `eLPaaabdbba`, bounded by the double of the two-triangle disk $aHr,aru$. Thus the conditional per-gate cost is $14-8-6=0$.

An ordinary unselected gate also propagates a paired terminal cap: use its four-to-four exchange, refill the right interval and terminal pair by the full two-pole polygon refill, and flatten the resulting two-tetrahedron $bs$ pillow against the right helper. Its new $a$ cap meets the left $b$ helper on $Vsw$. These local transfers give a backward induction **provided a correctly attached paired terminal cap is available at the start**.

The [relative-exchange audit](selected-seed-relative-exchange.md) also records the direct $bV$ seed initializer. It uses the correct pole for these transfers and costs four tetrahedra per seed.

## A bounded new-record refill with one remaining collar

Reserve a station $d$ immediately before the chosen unused seed target $w$. After protecting the new rank and cleaning the right tail, include the lower fan over $[d,w]$. An exact eight-to-ten relative replacement produces the five-tetrahedron selected block with rank $sX$, one extra tetrahedron $P=asV_1V_2$, the lower fan over $[d,w]$, and paired caps $aV_2sd,bV_2sd$.

The [export checker](selected-seed-export-check.py) gives all face maps and independently checks balls, marked boundary vertex classes and oriented edge classes. The signatures are `iLfAbqaccdehavaa` and `kLfwrsiicaadhgjjbaaboo`; both have seven vertices and ten boundary triangles. The rank has degree two before and degree one after the refill.

This is **not yet a start for the terminal induction**. The new $a$ cap's $aV_2s$ face meets $P$, whose other $aVs$ face meets the upstream source donor. The transfer requires a direct attachment there. A trial carrying $P$ unchanged through an earlier selected block changes the order of two folded $a$ passages; equal face labels again do not give a relative boundary map. Removing or transporting this collar at controlled cost, or supplying a paired cap from the correct proximal source bank, remains to be verified.

## The source-side cap and the stage-identity requirement

An alternative starts from the actual four-triangle disk with centre $s$ and boundary cycle $V,a,u,b$, using far donor faces $aVs,bVs$ and the common fan faces $asu,bsu$. Its material edge incidences and bank coorientation have been checked separately from the failed three-to-five source refill. Cutting this disk and filling its double with the four tetrahedra $aVu s_+,bVu s_+,aVu s_-,bVu s_-$ supplies a paired cap on the working bank, but splits the source into two daughters.

A proposed stage decoder through $u s_{\rm work}$ is insufficient. The cap and the first interval fan give a complete degree-four star of this edge; it is interior to the next relative refill and can disappear. The slow daughter may retain the ordered reference path while the rank belongs to the working daughter. Likewise, in the one-sheet variant the local four-to-four move can retain the source initially, but the subsequent interval sweep can delete its guard spoke. Merely remembering which vertex was originally the current source is not a decoder in the final unlabelled triangulation.

The remaining counting requirement is therefore explicit: retain a recoverable stage reference for each selected-seed edge, or replace the stage-dependent count by another superexponential family with a proved decoder. The verified seed initializer, relative terminal transfer and local tetrahedron cancellations do not alone establish that requirement.
