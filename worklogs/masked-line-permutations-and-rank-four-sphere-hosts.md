# Small permutation balls and full symmetric quotients of the original rank-four group

Take $q=r^2$ with $r\ge2$ coprime to three, and put $n=q^3$. Fix the base $K_{3,3}$ and identify its fundamental group with $F_4$ by one fixed rooted spanning tree. There are $9q^2$ independent input slots for permutations of $q$ letters. For **any** subfamily $\mathcal E$ of these tuples one obtains at least

$$
|\mathcal E|\,\exp\!\bigl(-O(nq^{-1/4}\log q)\bigr) \tag{1}
$$

distinct index-$(n+3)$ point-stabilizer conjugacy classes in $F_4$, with monodromy $S_{n+3}$ and distinct normal kernels. The corresponding base-graph covers have triangulated sphere hosts. For a tuple $(\sigma_i)$ the tetrahedron budget is

$$
Cn+\sum_{i=1}^{9q^2} t_q(\sigma_i), \tag{2}
$$

where $t_q$ is the [minimum size of its two-bank tangle with fixed boundary](rectangular-permutation-products-in-sphere-tangles.md). The loss in the logarithm of the **action** count is $o(n)$, including the changes used to make the actions symmetric. No added generators or retained numerical clocks enter the group inverse.

### The line permutations

Properly edge-colour the base with colours $1,2,3$, with each pair of colours a six-cycle. Use the fibre $[q]^3$ at each vertex. An edge of colour $i$ changes coordinate $i$ and fixes the other two. Its $q^2$ lines have independent input permutations. If a base edge colour $i$ is erased, every surviving cycle in the covering graph has constant coordinate $i$. Let $B$ denote the sum of the numbers of those cycles for the three choices of erased colour. For an unlabelled table **over the fixed base**, there are at most $q^B$ assignments of the three coordinates compatible with this line model. Indeed assign one value to every such cycle. At every sheet all three coordinates are then determined. Retain assignments that are bijective on all six fibres. Each valid assignment recovers the numbered edge table. This works also for a disconnected table.

For the geometry, use the six cubical boxes and nine macro tubes of the [square-slice construction](cubic-cover-hosts-with-square-slices-in-a-cube.md). For each direction use $q^2$ paths along its coordinate lines in each box. At every cell the satellite has a private stub to each of the three paths. The paths have disjoint tracks and terminate on the face normal to their direction. The $q^2$ roots appear in a square grid indexed by the two unchanged coordinates. A square times an interval carries the $q^2$ parallel strands to the matching face of the next box with $O(q^2)$ tetrahedra. If the two oriented face parametrizations differ by a grid reflection, install that correction in an end collar. For reflection within rows, enclose each row in its own thin disk symmetric about its midpoint. A half-turn in that disk reverses its marked diameter. Take a product of its $O(q)$-triangle mesh with an interval, attaching the top by the half-turn. A surrounding annular collar extends the turn to the identity on the outer row boundary, using a fixed number of bands with $O(q)$ cells. The row disks are disjoint, giving $O(q^2)$ in total. Column reflection uses the same construction on columns. The remaining tube is a straight product with every labelled root matched. Corresponding line paths joined by one such strand form disjoint trees. Remove their ball neighbourhoods, keeping the satellites outside. Each resulting boundary has two ordered banks of $q$ stubs. Standardizing these boundaries costs $O(q)$ per tree and $O(n)$ altogether. Filling the holes by the supplied balls yields $S^3$ with the required graph. All further modifications below can take place in additional sockets in this shell.

### A linear-cost perturbation for short cycles

For an arbitrary initial table we want $B$ small, and we also want few cycles in the returns around two specified fundamental base loops. Use independent random maps on **each** of the $9q^2$ target lines, after the supplied permutations. Identify a line with $(\mathbb Z/r)^2$ in row-major order. A round sends $(L,R)$ to $(R,L+f(R))$, where $f$ is an independent uniform function $\mathbb Z/r\to\mathbb Z/r$. Use three successive rounds per line. Each round is a rectangular transpose followed by an independent cyclic shift in each row. There is a fixed-boundary $O(q)$ port for all such shifts and the transpose. Thus all perturbations together cost $O(n)$, and there are at most $r^{27rq^2}=\exp(O(nq^{-1/2}\log q))$ possible joint descriptions. [Transpose and cyclic-shift port construction](expanding-actions-from-link-partitions.md#four-fixed-permutations-on-exactly-n-stations)

Here is the forward sampling estimate used in the argument. In an exploration making at most $k$ distinct queries in total to any collection of these independent line permutations, the law of the answers differs from that of independent uniform line permutations by at most

$$
2\binom{k}{2}/r+\binom{k}{2}/q
$$

in total variation. To see this, write the three rounds as $A=L+f_1(R)$, $D=R+f_2(A)$, $E=A+f_3(D)$, with output $(D,E)$. Compare first with an exploration receiving independent uniform pairs $(D,E)$ at fresh inputs. Keep the first functions independently sampled, and assign the second and third functions the values $D-R$ at $A$ and $E-A$ at $D$. Until a repeated $A$ or $D$ on the same line, these are exactly fresh uniform function entries. In the independent-answer experiment all queried inputs are fixed conditional on the full transcript, and the first functions are still independent of it. Distinct inputs on one line with the same $R$ have distinct $A$; for different $R$ the collision probability is $1/r$. For the $D$ collision, condition on the history just before the later answer, when its line is already chosen and $D$ is still uniform. Sum over pairs of queries. Replacing independent pairs by sampling without replacement on each line adds at most $\binom{k}{2}/q$. An exploration may cache and reuse answers. In particular this is one total budget across the lines. The three-round permutation is the classical Luby–Rackoff construction. [Forward sampling theorem](https://www.di.ens.fr/reports/1998/liens-98-8.A4.pdf)

For any one of the five simple base circuits, choose an edge it traverses and orient the circuit so that this edge is traversed forward. Orientation does not affect cycle count. Condition on all other masks. The return has the cycle count of $FP$ by cyclic conjugation, where $P$ is fixed and $F$ is the direct sum of the independent line masks on that edge. Start at any one sheet and follow at most $k$ steps, stopping on return. With ideal uniform line permutations, a fresh query closes the orbit with conditional probability at most $1/(q-k)$: it must output the particular starting point if that point is available on the current line. For the orbit length $L$ of any starting sheet this gives $\Pr(L\le j)\le j/(q-j)+O(j^2/r)$ for $j<q$. Count cycles by summing $1/L$ over the sheets. The telescoping identity
$$
\mathbb E(1/L)=\sum_{j\ge1}\frac{\Pr(L\le j)}{j(j+1)}
$$
retains the weight of each short orbit. Up through $K=\lfloor\sqrt r\rfloor$ the contribution is $O(\log(K+1)/q+K/r)$. The remaining tail is at most $1/(K+1)$. The expected number of cycles of one circuit is therefore $O(n/\sqrt r)=O(nq^{-1/4})$. Each single-orbit test uses only forward queries to the chosen edge. Summing over the five circuits gives, for **every input**, a choice of masks with total cycle count $s=O(nq^{-1/4})$. The two fundamental loops here are selected by any two distinct chords of the fixed tree.

### Joining the two returns and adding three sheets

Write $T_v$ for tree transport from the basepoint to $v$. For a chord $e$ oriented from $v$ to $w$ with physical transport $p_e$, its based generator is $a_e=T_w^{-1}p_eT_v$. On the actual target fibre take one representative of each cycle of $T_wa_eT_w^{-1}$. Left-multiply $p_e$ by the single cycle on these representatives in increasing numerical target order. This joins all the cycles into one. Perform this separately for the two chosen chords. Only the corresponding two free generators change, since every other fundamental loop uses the tree and its own chord only. Call the two resulting full permutations $a,b$. In particular the action is transitive.

The welds have $O(n)$ geometric cost even when the representatives come from different coordinate lines. Before inserting the original balls, put a whole-fibre target socket after each chosen chord's line sockets. A serpentine path through its target box gives the two ordered banks, with fixed local stubs from the line outputs to the new input bank and from its output bank to the satellites. Only a bounded number of tracks cross each cell. Stably extract the selected representatives, shift them cyclically by one, and undo the extraction. This is an $O(n)$ port on the actual target order. The line masks likewise stack on standard end disks with $O(q)$ shell cost per line. The weld makes no assumption that the resulting edges still preserve two coordinates.

Add three sheets $u,v,w$ with identity tree transports there. Write $\delta=(u\,v\,w)$ and choose one old based sheet $x$. On the four free generators replace $a,b$ by

$$
a'=(x\,u)(a\sqcup\delta),\qquad b'=b\sqcup\delta,
$$

and extend the other two generators by fixed points. At the physical chord target the splice uses the tree image of $x$. The three new sheets have private pockets in the boxes and three parallel tracks in each macro tube, bypassing the line balls. The chosen whole-fibre sockets can accommodate the three extra sites and the splice within their linear budget. The original fillings all remain literal balls in the new triangulation, proving (2).

Since $3\nmid n$, the support of $(b')^n$ is precisely the tag triple. It is consecutive in the full $a'$-cycle. Conjugating its 3-cycle by $a'$ gives all adjacent triples, which generate $A_{n+3}$. The signs of $a'$ and $b'$ are opposite, hence the image is $S_{n+3}$. The same support intrinsically recovers the old action by taking first returns on its complement. Unbased actions of the named free group are equivalent to conjugacy classes of point stabilizers. Equal normal kernels would induce an automorphism of $S_{n+3}$ between the two surjections. At these degrees every such automorphism is inner. [Consecutive triples and the symmetric-group kernel inverse](three-full-returns-at-nearly-the-original-schreier-degree.md#a-three-site-marker-for-full-symmetric-monodromy)

The [permutation verifier](verify_line_cover_welds.py) checks 256 assignments on two chords for $q=2$, 36 one-line assignments on two chords for $q=3$, and 36 identity or seeded random tables across $q=2,3,4,9$. It checks recovery after independent fibre renumberings and both chord reconnections. At the coprime degrees it also checks recovery of the three tagged sheets and the generator parities. The tetrahedron estimate follows from the shell construction above.

### The fibre and the fraction

Starting from one recovered old action, form its graph cover over the based graph in a fixed representative. Undo the two target welds by specifying their support and reconnection on the physical target sheets. This takes $O((s+1)\log n)$ bits even without knowing their old numerical order. Now the three deleted-colour cycle lists are available before welding. Recording their labels costs at most $B\log q\le s\log q$. The resulting numbered masked table determines the input up to the subexponential mask library counted above. This proves (1), uniformly over library restrictions, including dependent choices in different lines.

For example take a single library $A\subseteq S_q$ of port cost at most $t$, with fraction $f=|A|/q!$. The resulting fraction among **all** index-$(n+3)$ subgroup conjugacy classes of $F_4$ is at least

$$
 f^{9q^2}\exp(-6n-o(n)),
$$

with a host budget $Cn+9q^2t$ for every output. Indeed the total number at degree $d$ is at most $d(d!)^3$, since a transitive permutation action has centralizer of order at most $d$. Stirling's formula gives $9q^2\log(q!)-3\log((n+3)!)=-6n+o(n)$. The full library therefore achieves $3n\log n-O(n)$ logarithmic count at the original free rank, with full symmetric monodromy.

The sublinear logarithmic fibre estimate applies to subgroups. Forgetting a fixed set of graph and projection marks in an $N$-tetrahedron sphere can cost $\exp(O(N))$ readings. Consequently unbounded logarithmic count per tetrahedron would still transfer to ordinary sphere triangulations. It would suffice, for example, to find libraries with $\log|A|/(q+t)$ unbounded. The generic $O(q\log q)$ local bound still prices the full library at its entropy scale. This is the unresolved geometric estimate.

An alternative construction at degree $q^3$ reserves a fixed subset of the lines for an expander. All choices in the other lines then yield expanding cubic covers with symmetric monodromy. [Uniformly expanding rank-four actions](expanding-four-generator-actions-from-line-libraries.md)
