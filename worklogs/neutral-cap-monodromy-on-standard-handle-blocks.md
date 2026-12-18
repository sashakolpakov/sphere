# Realizing the full surface-word stabilizer by neutral Schreier switches

Fix the full numerical clock \(t\) in the pairwise comparison mother. On \(4g\) consecutive sites, let \(x\) pair the first and third and the second and fourth sites of each four-site block. Any additional sites are fixed and may be put in the gap after the last block. Every automorphism of the free group on \(2g\) generators fixing its standard surface word has its induced action on the **closed** interface \((1,t,x)\) realized by a loop of neutral single switches at \(x\). All these loops use the original clock and the original set of sites. A word of length \(s\) in the Artin–Dehn–Lickorish generators costs \(O(s)\) terminal positions, with an absolute constant.

The conclusion at every state reachable from these blocks by neutral switches follows by conjugating the loop by a fixed access path. Such access is available for every partial matching with a vacancy or with at least two cycles of \(t^{-1}x\). The access argument isolates adjacent crossing blocks. Vacancies can then be collected at the end by adjacent endpoint moves. [Neutral access proof](neutral-strip-access-to-arbitrary-matching-states.md)

## Tracking the interface letters

Collapse the identity edges and use the filled \(t\)-cycle to put identity weights on the clock. The \(x\)-arrows have weights \(X_i\) with cyclic product one around every cycle of \(x\) and of \(\delta=t^{-1}x\). At a switch \(x\mapsto x(i\,j)\), suppose that \(i,j\) share a cycle of exactly one of these permutations. Its cyclic row has the form \(X_i U X_j V\). Its two new rows and the native comparison square give
\[
 z=U X_j=(V X_i)^{-1},\qquad
 Y_i=X_i z,\qquad Y_j=X_j z^{-1},\qquad Y_k=X_k\quad(k\ne i,j).
\]
Here the two expressions for \(z\) agree since the old row is trivial. The two closed interface maps into the bag are isomorphisms, so these substitutions transport legitimate nonabelian markings. [Single-switch elimination](neutral-matching-batches-on-a-passing-strip-of-unbounded-genus.md)

Call the positive letters at sites \(1,2\) of a block \(A,B\). Sites \(3,4\) carry \(A^{-1},B^{-1}\). In descending order of physical blocks the \(\delta\)-word is the product of the factors \(B^{-1} A B A^{-1}\). Vacancy rows eliminate their own letters. For two adjacent physical blocks write \((A,B),(C,D)\) in increasing order and put
\[
 H=C D C^{-1}B^{-1}A B .
\]
The following three loops give the displayed word substitutions and fix every other positive letter. A sign at a transposition specifies the expression for \(z\) above, \(+\) for \(U X_j\) and \(-\) for \((V X_i)^{-1}\). The letters \(d,x\) specify whether the splitting cycle belongs to \(t^{-1}x\) or to \(x\) at that step.

| Switches in physical order | Splits and signs | Result |
|---|---|---|
| \(34,14,13,14\) | \(d-,x+,d-,x+\) | \(A\mapsto A B\) |
| \(34,24,34,23\) | \(d-,x+,d-,x+\) | \(B\mapsto A B\) |
| \(25,41,17,47,17,25\) | \(d-,d+,x+,d+,x+,x+\) | \(B\mapsto B H^{-1},\ C\mapsto H C\) |

For an explicit trace, before inversion at the minus signs the site lists in the three rows are, respectively,

- \((123),(324),(1),(24)\),
- \((123),(4),(3),(13)\),
- \((67412),(1),(27),(267),(5427),(75)\).

Multiplying the current weights on each specified list and applying the displayed rule gives the last column. The permutations return to the original matching. These lists use only the active blocks. Enlarging the complementary clock interval merely extends the opposite arc of an involved \(\delta\)-cycle when that cycle meets the exterior. The indicated local arcs and split decisions persist. The [word verifier](verify_neutral_cap_monodromy.py) follows the actual two permutations, checks the splitting rotation and reads the marked arc afresh at each step.

## Identifying the boundary-word generators

Use \([u,v]=u^{-1}v^{-1}uv\). Number the blocks in descending physical order and take \((x_i,y_i)=(B_i,A_i^{-1})\). The boundary word is now \(W=\prod_{i=1}^g[x_i,y_i]\).

In these coordinates the second loop is \(\alpha_i:x_i\mapsto y_i^{-1}x_i\), and the inverse of the first is \(\beta_i:y_i\mapsto x_i y_i\). To identify the interblock generator, change just the preceding block in the product order from \((x_{i-1},y_{i-1})=(D,C^{-1})\) to \((C,C D C^{-1})\). This is an invertible basis change preserving that handle's exact commutator \(D^{-1} C D C^{-1}\). The genus-one case of the generating theorem puts this fixed change in \(\langle\alpha_{i-1},\beta_{i-1}\rangle\). In particular it and its inverse have absolute bounded cost.

The interblock generator in the new basis uses \(w=y_{i-1}x_i^{-1}y_i^{-1}x_i=H\). The third loop fixes \(H\) and acts by
\[
 x_{i-1}\mapsto H x_{i-1},\qquad
 y_{i-1}\mapsto H y_{i-1}H^{-1},\qquad
 x_i\mapsto x_i H^{-1}.
\]
This is \(\gamma_i^{-1}\) in the conventions of Bacardit and Dicks. Conjugating by the available basis change gives the generator in the original uniform basis. Their generating theorem for \(p=0\) states that the \(\alpha_i,\beta_i,\gamma_i\) generate the full automorphism group fixing \(W\). The substitutions hold in the quotient by \(W\), giving the asserted closed-interface action. [Bacardit and Dicks, definitions 1.1 and theorem 4.1](https://arxiv.org/pdf/1104.5451)

## A fixed cap may be chosen once per wiring

In the crossing-block strip the two standard caps kill respectively \(B_1,\ldots,B_g\) and \(A_1,\ldots,A_g\). In each cap the surviving \(g\) names are free. Indeed the cap end diagram is planar, its arrows become trivial, and the unchanged-pair digons eliminate the appropriate \(g\) names. The comparison squares on the other pairs reduce to their existing inverse relations. The central contour becomes trivial after either deletion. The old three-terminal construction therefore supplies complementary free quotients.

Insert a programmed loop before the chosen central occurrence and its inverse after it. This replaces the two cap maps seen there by a simultaneous transport under the chosen automorphism and preserves the original filled group. An arbitrary fixed tuple in the orbit of a standard meridian system can thus be prescribed as the kernel's normal generators. Its setup length can depend arbitrarily on the wiring and the chosen tuple. Repetitions at that same marked interface do not incur the setup cost again. A choice of a different cap for each entry of a repeated word would need its own cost accounting.

For an algebraic test on a candidate repeated excursion, write \(\alpha:A\to G\), \(\beta:B\to G\) for the two closed interface maps of its bag, with \(A\) the programmed end. Let \(\theta:A\twoheadrightarrow L\) be the chosen cap map and \(K=\langle\!\langle\alpha(\ker\theta)\rangle\!\rangle_G\). Assume that \(\alpha\) induces an isomorphism \(L\simeq G/K\), that \(B\to G/K\) is onto, and that
\[
                    K=\langle\!\langle \beta(B)\cap K\rangle\!\rangle_G .
\]
Then the cap followed by the bag and its reverse induces exactly the original marked cap. Indeed the first attachment gives \(G/K\), and the reverse attachment is \((G/K)*_B G\). Surjectivity from \(B\) identifies that pushout with \(G/\langle\!\langle \beta(B)\cap K\rangle\!\rangle_G=G/K\), with the stated map from \(A\). Thus arbitrarily many excursions meeting this test for **one** cap may be chosen independently. A stock of size \(\exp(n f(n))\) with unbounded \(f\) in this fixed-cap test would give the requested growth by the strip transfer. Cap programming supplies the freedom to choose \(\theta\). It does not establish that stock size.

## One fixed doubling makes every permutation accessible

The same construction applies simultaneously to every permutation \(f\) on a given \(n\)-site clock. Replace \(t\) by the fixed \(2n\)-cycle obtained by inserting a spare \(\bar j\) immediately before each old site \(j\). Extend every original terminal by fixing the spares. This preserves every original strip group, all the interface maps, and injectivity of the registered choices for the given full rooted clock. In the punctured interface graph each spare supplies a new leaf on an old right vertex. In every common graph of a bag, it has its own singleton relative cycle and its own singleton left orbit. On the right it is inserted in an old rotation cycle. The common graph acquires just these pendant edges, and the interface maps extend compatibly. In the closed presentation each spare arrow is killed by its singleton, so its insertion into the contour gives the same filled group. These statements hold for each original terminal list without knowing any subsequent setup path.

For an arbitrary terminal \(f\), the following neutral setup path on this one doubled clock converts it to a partial matching. Write \(i\to j\to k\) in an old cycle of length \(\ell\ge3\), and let \(v=\bar j\). The permutation \(f\) fixes \(v\), and \(\delta=\widehat t^{-1}f\) sends \(i\) to \(v\). First switch at \((i,v)\). It merges the \(f\)-cycles, and the new \(\delta\)-cycle at \(v\) is a singleton. Now switch at \((v,k)\). This splits the long \(f\)-cycle into the pair \((j,k)\) and a cycle of length \(\ell-1\). The latter has \(v\) immediately after \(i\). The second switch merges two different right cycles since \(v\) was fixed there. Thus both switches are neutral.

If the residual has length at least three, take \(h\), the original predecessor of \(i\), as the next pivot. Its present first two successors are \(i,v\). With spare \(\bar i\) the same two switches peel the pair \((i,v)\), leaving the new spare just after \(h\). Continue backwards through the original cycle. Each used spare belongs to a distinct old successor. Each original long cycle of length \(\ell\) requires exactly \(\ell-2\) spares. Every nonempty input leaves at least one spare fixed. The resulting matching is accessible by the previously proved neutral matching reduction. In particular the full cap-programming theorem applies at every extended old state. The setup paths may differ by state. The doubled clock, the old embedded strip, and the sheet budget are uniform in the entire stock.
