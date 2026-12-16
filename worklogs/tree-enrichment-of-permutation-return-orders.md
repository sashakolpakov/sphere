# Tree enrichment of a permutation return order

Start with a connected alternating directed plane map with \(k\) named arcs. Its two forward facial permutations are \(P_0,\rho_0\), and \(\sigma_0=P_0^{-1}\rho_0\) has \(t_0\) cycles (the sites). Let \(w_a=x_{\mathrm{tail}(a)}^{-1}x_{\mathrm{head}(a)}\) in the rooted site letters, with one site set to one. Specify a permutation \(\Omega\) on the arcs with \(c\) cycles of lengths at least two. The two tests on its order are
\[
 \langle\sigma_0,\rho_0^{-1}\Omega\rangle\text{ transitive},\qquad
 c(\Omega P_0^{-1})+c(\Omega\rho_0^{-1})=k+2-t_0,
 \qquad
 \left\langle x_v\ (v\ne o)\ \middle|\
      \prod_{a\text{ along }C}w_a\quad(C\text{ a cycle of }\Omega)\right\rangle=1 .
\]
These are the connected blue and signed return conditions with the red template fixed. The compressed native table itself has \(2k\) tetrahedra, by the two-planar-table presentation. For a successful order the construction below gives exactly
\[
             \prod_{C} \frac{1}{2|C|-1}\binom{3|C|-3}{|C|-1}                 \tag{1}
\]
different **named chain subdivisions and matchings**, each a sphere on exactly \(4(k-c)\) tetrahedra. The orders of the inputs survive as first returns of the matchings. Formula (3) below gives a lower bound on *unmarked* spheres using just one fixed subdivision.

## Computing what a forest of pairs retains

Replace each base arc \(a\) by a directed chain of length \(d_a\ge1\). Let \(S\) rotate each chain forward, sending its last dart to its first, and let hats extend base permutations on the first darts by the identity elsewhere. The new facial permutations are
\[
                         P=\widehat P_0 S,\qquad \rho=\widehat\rho_0 S .
\]
For a perfect matching \(J\) of the new darts draw a graph on the chain names, one edge for each paired pair. Require this graph to be a forest. Its nonempty components all have at least two vertices, since every chain has positive length. Write \(s=\sum_a d_a\); a forest with \(c\) components has \(s=2(k-c)\). At every chain vertex its darts have the rotation \(S\) with the marked corner just before its first dart. Each ribbon tree has one boundary, visited by \(SJ\) and in reverse by \(JS^{-1}\). Define \(\Omega\) to be first return of the latter to the first darts. There is one cycle on the chain names per tree.

In the [perfect matching presentation](perfect-arc-matchings-on-one-plane-map-for-the-sphere-count.md), give the two darts on a forest edge mutually inverse labels. Eliminating the intermediate site potentials on a chain leaves its ordered label product equal to \(w_a\). Write this as one polygon word, appending \(w_a^{-1}\) after the last dart. Eliminate the edge labels along each tree by splicing the two cyclic words that share a letter with opposite signs. At a spliced side the continuation crosses \(J\) and then advances along \(S\). The remaining word reads the marks \(w_a^{-1}\) in the first-return order of \(SJ\). Inverting the word gives precisely the positive \(w_a\)'s in \(\Omega\)-order. This is an elimination in the free group, including when different base arcs have the same endpoints.

The blue checks also descend exactly. Write \(H=JS^{-1}\). For either \(K_0=P_0,\rho_0\), the lifted permutation \(J K^{-1}=H\widehat K_0^{-1}\) has the same number of cycles as \(\Omega K_0^{-1}\). Every \(H\)-orbit hits the first darts and changing its transition only there gives the indicated first return. There are \(t_0+s-k\) sites after subdivision. These facts give the displayed cycle sum. For connectivity, conjugation by \(S\) sends \((P^{-1}\rho,\rho^{-1}J)\) to \((\widehat\sigma_0,\widehat\rho_0^{-1}H)\). Every orbit of the second permutation reaches a first dart. Its first return there is \(\rho_0^{-1}\Omega\), and the first permutation moves only first darts. Thus connectedness is equivalent as well.

## Counting the enrichments and forgetting their names

On a prescribed set of \(b\) chain names let the degree of name \(a\) be \(d_a\). For positive degrees summing to \(2b-2\), Prüfer strings count \((b-2)!/\prod_a(d_a-1)!\) named trees. Assign their incident edges to the ordered chain darts in \(\prod_a d_a!\) ways. This assignment and the tree recover the entire matching. Summing \((b-2)!\prod_a d_a\) over all allowed degrees gives \((b-2)!\binom{3b-3}{b-2}\), by taking the coefficient of \(z^{b-2}\) in \((1-z)^{-2b}\). Relabelling the chains acts transitively on their \((b-1)!\) possible cyclic first-return orders. Dividing gives the ternary Catalan factor in (1). Independent components multiply. At fixed named degrees one must still count the orders compatible with those degrees.

For a collection \(\mathcal A\) of successful orders on the same rooted base with the same \(c\), the number of possible positive degree vectors is \(\binom{2(k-c)-1}{k-1}\). Choose the one giving the largest total. A named matching on that fixed expanded template has at most \(48s\) readings per unmarked output by the perfect-matching transfer, with \(s=2(k-c)\). This gives
\[
 S_{4(k-c)}\ \ge \frac{\displaystyle\sum_{\Omega\in\mathcal A}\prod_C
             (2|C|-1)^{-1}\binom{3|C|-3}{|C|-1}}
 {48s\,\binom{2(k-c)-1}{k-1}} .                                             \tag{2}
\]

There is an alternative fixed-template bound that directly controls the cyclic spacing of two named positions. Choose an endpoint set \(E\) of \(2c\) chains, give its members degree one and all other chains degree two. Each tree must now be a path. Suppose an \(\Omega\)-cycle has two endpoints with \(p\) chain names strictly between them on one of its two arcs and \(b-2-p\) on the other. There are exactly \(\binom{b-2}{p}\) resulting path matchings for that order. Orient the path from the first chosen endpoint (use its name to choose one). One side of the path reads its marked internal vertices in path order, the other side in reverse. Interleave the two forced lists to obtain the path. At each interior vertex the marked side then fixes the assignment to its two chain darts. This construction and reading are inverse. Any cycle with an endpoint count different from two contributes zero.

Sum over choices of the unordered endpoint pair on a cycle. The total is \(b\,2^{b-3}\), since choosing an ordered start gives \(b\sum_{p=0}^{b-2}\binom{b-2}{p}\) and each unordered pair was read twice. Averaging over all \(2c\)-subsets fixes **one** expanded template and gives
\[
 S_{4(k-c)}\ \ge        \frac{\displaystyle\sum_{\Omega\in\mathcal A}
                     \prod_{C}|C|\,2^{|C|-3}}
             {48s\,\binom{k}{2c}} .                                          \tag{3}
\]
For one cycle the fixed-template factor before forgetting names is \(2^{k-2}/(k-1)\) per input order on average. A sphere with one cycle requires \(t_0=1\), since the abelianized sum of all cycle words vanishes. The multi-cycle formula keeps the full range \(t_0\le c\). Formulae (1)–(3) apply to planar substrates with cycles in the simplified dual. Across one component the logarithm of (1) is \(O(b-2)\), including zero at \(b=2\). The number of added tetrahedra over the compressed table is exactly \(2\sum_C(|C|-2)\). The tree enrichment by itself therefore supplies a bounded logarithmic gain per added tetrahedron.

## A test on independent block cycles before selecting their orders

Fix the sets of arcs in the cycles and allow any full cycle independently on each set. Start with the original site classes. After any identifications already proved, mark a block if each of its surviving nonloop arcs goes between the same two classes \(A,B\). Orient this pair once and take the forward minus backward arc count \(e\). The corresponding relator is the power \((x_A^{-1}x_B)^e\) for **every** within-block order. If the exponents of the blocks marked for this pair have gcd one, identify the classes in the full nonabelian quotient. Recompute on the new classes. If all sites coalesce, all \(\prod_C(|C|-1)!\) independently chosen orders satisfy the group condition. Blue connectivity also follows, since a disconnected blue run graph leaves a nonconstant component potential annihilating every mixed row. This leaves just the permutation cycle sum in the first display. The count needed for superexponential growth is a superexponential number of orders passing that cycle sum; (2) and (3) quantify the further multiplicity available on those orders.

The distinction between a varying generator and the whole sheet action matters here. If \(P_0,\rho_0\) also permute a common partition into \(q\) fibres of size \(b>1\), and \(\Omega\) preserves the partition, the entire compressed native action preserves those fibres. For the special case where \(\Omega\) acts as a full cycle \(\omega_h\) on each fibre \(h\), the remaining count is explicit in wreath-product coordinates. If \(P_0(h,i)=(p h,p_h i)\), one step of \(P_0^{-1}\Omega\) takes fibre \(h\) to \(p^{-1}h\) with internal permutation \(p_{p^{-1}h}^{-1}\omega_h\). Sum the cycle counts of the composed internal permutations around the cycles of \(p^{-1}\), and repeat for \(\rho_0\). Their total must be \(bq+2-t_0\). A block for \(\Omega\) alone need not be a block for the other generators.

There is a sharp distinction in this imprimitive test between one long cycle per fibre and many short returns. For any fixed quotient pair \((\bar\sigma_0,\bar B_0)\), fix the fibre sets and named \(\sigma_0\), with \(B_0=\rho_0^{-1}\Omega\). At fixed \(R=c(\Omega)\), the number of successful named candidates is at most
\[
              C^{bq}q\prod_{A\in\mathrm{Cyc}(\bar\sigma_0)}
                    |C_{S_b}(\eta_A)|\ \le\ C^{bq}q\, b^{t_0}
                    \ \le\ C^{bq}q\, b^R,                                  \tag{4}
\]
where \(\eta_A\) is the wrap of \(\sigma_0^{|A|}\) on one fibre of \(A\). A connected rooted planar blue pair has at most \(C^{bq}\) combinatorial types. Its projection to the fixed quotient is determined by the image of one dart, since both permutations and their inverses propagate images. For each projection the bijections to the named fibres conjugating the white rotation form a torsor for the fibre-preserving centralizer of \(\sigma_0\), if any exist. On an orbit \(A\) one fibre bijection determines all the rest and must commute with its wrap. A wrap with \(j\) cycles has centralizer at most \(b^j\), by choosing the images of one representative from each cycle. The sum of these cycle counts is \(t_0\). Finally the sum of the \(R\) abelianized return words is zero: every directed arc occurs once and the red graph is balanced. Thus a trivial quotient on \(t_0-1\) site generators needs \(R\ge t_0\).

In particular if each fibre is a single \(\Omega\)-cycle, \(R=q\), so the whole sector at fixed quotient has at most exponential growth. This conclusion includes nonregular donor actions and arbitrary fibre sizes. It also holds after summing over red templates and admissible systems of blocks in this single-cycle-per-fibre sector. There are exponentially many rooted connected red plane maps. For each template its transitive red action determines the entire system of blocks from the block containing one distinguished dart, giving at most an additional \(2^{bq}\) choices. The induced \(\bar\Omega\) is the identity, so the system fixes the blue quotient. Quotient blocks can be named canonically from the rooted red template. At fixed quotient a superexponential construction must have \(R\log b/(bq)\) unbounded, as well as enough independent internal choices. For instance fixed-point-free involutions on even fibres have \(R=bq/2\) and \(((b-1)!!)^{q}\) candidates before the tests. Equivalently one may enforce blue planarity at the outset by taking a valid named \(B_*\) and varying \(B_0=\lambda B_*\lambda^{-1}\) in the explicitly computed product of wrap centralizers. Counting the resulting distinct registrations that pass the nonabelian test remains necessary.

The [checker](verify_forest_enrichment_of_return_orders.py) reads the compressed order twice, by signed word elimination and by first return, compares both Euler counts and connectedness, and exhausts all admissible forest matchings through six base arcs. It checks the ternary Catalan multiplicities and the fixed-endpoint binomial formula separately.
