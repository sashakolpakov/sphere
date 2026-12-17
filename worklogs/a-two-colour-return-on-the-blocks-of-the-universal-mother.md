# A surface quotient from any one of the six returns

Use the universal free mother \(F=F_3\). Write the three named permutations of a transitive \(n\)-sheet table as \(x_0,x_1,x_2\) and put \(x_3=1\). Let \(Q\) be the point stabilizer in \(F\) modulo the normal closure there of all based first returns of the six words \(w_{ij}=x_i x_j^{-1}\). The four matching model permits any reference colour, by renaming the white shore. Set \(b=\dim H_1(Q;\mathbb F_2)\). The [linear fixed-manifold reduction](fixed-closed-manifold-groups-in-the-six-return-count.md) applies to this very table.

**Theorem.** Choose any one of the six words \(w\). In the finite permutation image \(G\), form \(D=\langle\!\langle w\rangle\!\rangle_G\). The action on the \(D\)-orbits gives a connected orientable surface \(\Sigma_w\), read from three matchings, and
\[
                          Q\twoheadrightarrow\pi_1(\Sigma_w).
\]
In particular the block table is a planar map whenever \(Q\) is trivial or perfect. For general fixed \(Q\) its genus is at most \(b/2\).

Fix \(s_0\ge 6\). Among all transitive \(n\)-sheet tables with \(b\le B\), the ones for which at least one such \(D\) has no section \(A_s\) for \(s>s_0\) number at most
\[
                        C_{s_0}^{\,n}(1+B)^{O(B)}
\]
up to simultaneous conjugation. A section means the quotient of a subgroup. The group \(G\) itself is unrestricted. This includes a return lying in the solvable radical, with arbitrary derived length and block sizes. The same bound, with an absolute exponential constant, holds when the action induced by \(D\) on one of its own orbits is regular, with arbitrary finite regular group.

## The epimorphism from the actual return group

Let \(H\le F\) fix the chosen sheet and \(K\le F\) stabilize its \(D\)-orbit. Denote the respective return normal subgroups by \(R_H,R_K\). Every first return at \(H\) projects to a power of a first return at \(K\), with its basing path, so \(R_H\le R_K\). On the block set \(w\) is the identity. In particular \(R_K\) contains **all** \(F\)-conjugates of \(w\). Each such conjugate is the based length-one return at some block, up to conjugation inside \(K\). The image of their normal closure in \(G\) is \(D\), which is transitive on the distinguished block. Thus \(K=H R_K\), proving that \(H/R_H\to K/R_K\) is onto. This surjectivity uses the canonical \(D\)-orbits.

Two matchings agree on the blocks. Choose one of them as reference colour. In the six-return presentation, the generator for the duplicate has its length-one loop killed on each sheet. Removing it leaves just the two other permutations \(u,v\) and the first returns of \(u,v,uv^{-1}\), with duplicates immaterial. These are the three face families of the transitive three-colour map. Filling them gives the connected closed orientable surface \(\Sigma_w\). For \(a\) blocks its Euler characteristic is
\[
                   c(u)+c(v)+c(uv^{-1})-a.
\]
This proves both the epimorphism and the genus bound. The number of such bottom tables is at most \(C^a(1+B)^{O(B)}\) by the tree and cotree encoding of surface maps. The local colour and shore data add only exponentially many readings.

## Counting the refinements

Work first in the finite image and write \(P\) for the point stabilizer and \(K_G=DP\) for the stabilizer of its \(D\)-orbit. For every \(P\le U\le K_G\),
\[
                              U=(U\cap D)P .
\]
Indeed if \(u=d p\in U\), then \(p\in P\subset U\) gives \(d\in D\cap U\). At any maximal relative step \(P\le V<U\le K_G\), the normal subgroup \(U\cap D\) therefore acts transitively on \(U/V\). If this primitive action of degree \(s\ge7\) contains the natural \(A_s\), its transitive normal subgroup contains \(A_s\). In that case \(D\) necessarily has \(A_s\) as a section.

Here is the uniform estimate for all the other steps. A parent subgroup of index \(a\) in \(F_3\) is free of rank \(2a+1\). For each primitive image \(L\le S_s\) up to conjugacy there are at most \(s\,|L|^{2a+1}\) based extensions, by choosing the generator images and the base sheet. The primitive image types number \(s^{O(\log s)}\). If \(L\) omits the natural \(A_s\), its order is at most \(4^s\). These two estimates give \(e^{O(as)}\) extensions. Bounded values of \(s\) have the same estimate with a constant depending on their bound. [Pyber–Shalev on primitive image types](https://www.sciencedirect.com/science/article/pii/S0021869396968180) · [Maróti on primitive group orders](https://www.renyi.hu/~maroti/primitive.pdf)

Take a saturated chain above the bottom surface table. The successive absolute indices at least double, so their sum is at most \(2n\). Their possible integer sequences cost at most \(2^n\). Basing the surface table costs at most its number of sheets. This proves the bound, including the union over the six choices. More quantitatively, allow natural \(A_s,S_s\) steps of unbounded degree. If some such chain has
\[
      \sum_{\substack{\text{natural steps}\\s\ge7}}
           (\text{absolute index after the step})\,\log s\ \le L ,
\]
the same proof gives \(C^n(1+B)^{O(B)}e^{O(L)}\), using \(|S_s|\le s^s\) at those steps. An unbounded relative degree can therefore cost only linearly when it occurs sufficiently far below the last stage.

There is a separate bound for a regular action on the fibre. Suppose the image of \(D\) on each of its \(a\) orbits is regular of order \(k=n/a\). Normality makes the regular groups isomorphic by transport. Fix an abstract representative \(J\) and identify each block with its regular \(J\)-set, allowing arbitrary origins and isomorphisms. The three generator arrows over each block now belong to the normalizer of the regular representation, of size \(k|\operatorname{Aut}(J)|\). Indeed an intertwiner is determined by the image of the identity and its induced group automorphism. Since \(J\) has at most \(\log_2 k\) generators, this size is at most \(k^{1+\log_2 k}\). The number of isomorphism types of order \(k\) is \(\exp(O((\log(2k))^3))\). Thus choosing \(J\) once and recording all \(3a\) arrows costs \(e^{O(n)}\), even when \(J\) itself has arbitrarily large alternating sections. Summing over the divisors \(k\) changes only the exponential constant. [Finite-group enumeration bound](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n2-p04-p.pdf#page=42)

## Full alternating image with a recoverable third permutation

A different extension works even on primitive \(S_n\) tables. Take the class coming from closed orientable manifolds. For any \(G\)-invariant partition, including the partition into singletons, use \(a\) block sheets and name the induced triple \(u,v,x\). Forget \(x\) temporarily. The pair \(u,v\) is a list of planar three-colour maps. Indeed the actual three-colour maps upstairs are vertex-link spheres. Each connected component upstairs maps by an equal-fibre permutation projection to its image component downstairs. In an \(e\)-sheet projection the three downstairs cycle counts multiplied by \(e\) majorize the three upstairs counts, so positive Euler characteristic descends. Thus the unlabelled pair has inventory \(C^a\), allowing disconnected restrictions. Order the components and use rooted traversals to give one representative on named sheets at the same exponential cost.

Write \(Y=(u,v)\), \(Y^x=(x^{-1}ux,x^{-1}vx)\), and \(C_0=C_{S_a}(u,v)\). For a fixed named representative \(Y\), suppose the admissible labelled values of \(Y^x\) form a \(C_0\)-invariant set \(\mathcal D(Y)\). Then
\[
       \#\{\text{unlabelled transitive triples over }Y
                    \text{ with }Y^x\in\mathcal D(Y)\}
              \ \le\ a\,|\mathcal D(Y)|.
\]
For triples generating the natural symmetric group at \(a\ge3\), the factor \(a\) can be dropped. Indeed each conjugate pair has exactly \(|C_0|\) conjugators. The remaining action of \(C_0\) on them, allowing all named pairs in the set, has orbit sizes at least \(|C_0|/a\). Its stabilizer centralizes the transitive triple and hence is determined by the image of one sheet. For symmetric image its stabilizer is trivial. Extra restrictions on the filled group only shrink the count.

For a fixed group \(\Pi\), let \(f_\Pi(Y)\) count the successful simultaneous-conjugacy classes with this retained pair and full symmetric image. The same cancellation gives the exact formula
\[
 f_\Pi(Y)=\sum_{Y'\in Y^{S_a}}
     \Pr_{x:\,Y^x=Y'}\big[\langle u,v,x\rangle=S_a,\ Q(u,v,x)\cong\Pi\big],
\]
where the probability is uniform over the conjugators and \(a\ge3\). For the prime sphere test one takes \(\Pi=1\) and planar retained pairs. Since those pairs have exponential inventory, a uniform exponential bound on this sum for each fixed retained pair is equivalent to the exponential sphere bound. The formula retains lost registrations as a fraction within a coset.

This permits both of the following descriptions, even if \(x\) itself moves every sheet.

* Suppose the two conjugates agree with two words in \(u,v\) of total length at most \(\ell\), apart from at most \(t\) arrow entries in total. Their named inventory is at most \(C^{a+\ell}t!\). Choose the words, mark the exceptional inputs by two bitmaps, and permute the old target values at those inputs in each word. The product of the two factorials is at most \(t!\).
* Instead allow a different path in the named \(u,v\) graph for each conjugated arrow. If all but \(t\) of these arrows can be routed with total word length \(\ell\), the same bound holds. Record the lengths as a weak composition across at most \(2a\) entries and the letters in order, along with bitmaps of the unrouted sources. For each permutation the unused targets are then already known and can be assigned in at most the factorial of the number of missing sources. This allows arrows whose endpoints are in different components of the retained pair to be among the exceptions.

In each case admissibility is invariant under \(C_0\). With the earlier refinement estimate this proves exponential inventory for any such block record with \(\ell+\log(t!)+L_{\rm steps}=O(n)\), where \(L_{\rm steps}\) is the weighted cost of the selected primitive refinements. For a primitive table take singleton blocks and \(L_{\rm steps}=0\). As a literal symmetric-image sphere example, take \(x\) a full cycle, \(u\) an adjacent transposition along it and \(v\) a distinct transposition. Filling the return of \(x\) allows all its edges to be set to the identity after choosing a tree. The singleton returns and the squares at the two transpositions leave just two generators. Multiplying a full cycle by a transposition splits it into two cycles, with one exchanged endpoint in each. The returns of \(xu^{-1}\) therefore kill the first generator singly, and those of \(xv^{-1}\) kill the other. The filled group is trivial and \(x,u\) generate \(S_n\). Both conjugates differ from the identity on just two entries each.

For exact prescribed images generating \(\langle u,v\rangle\), there is also an exact count of all completions before checking transitivity. Choose one solution \(x_0\). All solutions form a coset of \(C_0\), and \(x_0\) normalizes \(C_0\). Burnside's lemma makes its \(C_0\)-orbit count exactly the number of \(C_0\)-conjugacy classes preserved by conjugation by \(x_0\). In fact each \(c\in C_0\) fixes either zero or \(|C_{C_0}(c)|\) points of the coset according as its class moves or is preserved. This count is itself at most \(e^{O(a)}\), even when \(C_0\) is factorial. For each component type of size \(s_i\), multiplicity \(m_i\) and automorphism group \(A_i\), the corresponding centralizer factor is \(A_i\wr S_{m_i}\), with \(|A_i|\le s_i\). Its conjugacy classes are described by cycle lengths decorated by conjugacy classes of the products of labels around the cycles, as seen by transporting all but one label per cycle to the identity. Even ordered lists of these lengths and labels number at most \(2^{m_i}|A_i|^{m_i}\). Multiply over the types and use \(\sum_i m_i s_i=a\).

## What a general proof still has to count

In the [recoverable prime encoding](prime-block-symmetric-monodromy-for-all-spheres.md), each of the six differences is nonidentity. On the original flag table each pair has a genuine alternating circuit of length at least four. Inside a tetrahedron the three lower-rank moves are distinct, and across a self-paired original tetrahedron the facet changes when the rank-three move is made. The insertions only lengthen old circuits or add fixed points. The resulting image is \(S_p\), so every one of the six normal closures contains \(A_p\). Each has one orbit and acts nonregularly there. In this encoding the surface quotient is a sphere on one black sheet and the unique primitive step costs \(p\log p\) in the displayed estimate. This happens for inputs of every fixed closed orientable type, including spheres. Thus fixedness forces a genus bound on every canonical quotient, but gives no bound of the required order on the refinement cost in this encoding. Counting those primitive extensions with the actual six-return group constraint, or constructing a different recoverable encoding with linear total refinement cost, would give the general exponential conclusion.

The [finite verifier](verify_block_quotients_of_three_layer_tables.py) compares the genus bound with direct binary first-return matrices on 240 affine block tables, including cases where the bottom surface forces binary rank eight. It also checks the twisted conjugacy count against direct enumeration of 1,431 normalizer cosets, including 12 where an automorphism moves a conjugacy class. Regina independently recognizes all 77 tested members of the primitive transposition example through degree eight as spheres. The [two-generator result](block-quotients-of-the-three-layer-braid.md) proves an exponential count for the entire quotient closure of the planar three-layer family.

A single local insertion now gives a fixed retained pair at every original size, on exactly \(12n+1\) sheets. The finite symmetric point-stabilizer condition is automatic there. On bipartite native flags the conjugation data reduce further to a single matching and one peripheral word. [Single-sheet promotion and matching count](one-marked-sheet-and-one-conjugated-matching.md)

For the six-return count the maximal regular block quotient on a sphere is determined by the six cycle-length gcds. All regular sphere actions through degree \(L\) have exact leading count \(\tfrac32L\log L\) with colours named. On the universal symmetric promotion the gcd test passes on every candidate. In the universal imprimitive doubling its value is always the regular two-sheet quotient, and every transitive candidate also saturates its finite sheet stabilizer. [Regular-quotient proof and census](six-cycle-gcds-determine-the-maximal-regular-sphere-quotient.md) · [Exact wreath-product weights](the-exact-finite-stabilizer-test-on-regular-wreath-blocks.md)

For arbitrary natural symmetric images at even degree, the finite sheet-stabilizer image is also determined by the six cycle types. Uniformly over the fixed pair, only an \(O(d^{-1/2})\) fraction of the pool of all named third permutations can both generate the symmetric group and fail this finite test. [Exact image and mass estimate](the-finite-return-image-in-natural-symmetric-actions.md)

For the universal retained pair every conjugator fibre has sphere weight at most \(n^{-n/3}\exp(O(n))\), by exposing the permutation of its repeated components. The unrestricted question also reduces to one named second conjugate \(x^{-1}vx=v^{-1}\). In that slice the first conjugate determines each successful connector uniquely. [Conditional cycle estimate](return-cycle-tails-in-every-symmetric-conjugator-fibre.md) · [Inverse-conjugate reduction](the-inverse-conjugate-slice-contains-every-sphere.md)

[Deleting the fixed sheets of a colour difference](deleting-fixed-sheets-in-the-universal-six-return-count.md) splits the actual return group as a free product. In sphere counts this removes the fixed-point factorial from the centralizer bound, uniformly over the other rows.

The [one-word cube registration](one-return-over-two-fixed-klein-and-tetrahedral-charts.md) prescribes a Klein four-chart and a transverse regular tetrahedral chart simultaneously. All conjugates with at least \(\log(k+1)\) transitive eligible involutions have at most exponential total weight there. [Two coprime return lengths](unique-cubic-conjugates-for-the-unrestricted-sphere-count.md) put every input sphere in the opposite case with exactly one eligible involution. Consequently the unrestricted exponential bound is equivalent to at most \(k!e^{O(k)}\) successful named conjugates of one fixed cubic permutation in that restricted count.

For every connected planar retained pair generating the natural symmetric group, a [forest of reversible switches](face-tree-packets-for-every-natural-symmetric-pair.md) gives at least \(7^{d/3}e^{-O(1)}\) distinct successful conjugates. A [first-return estimate on any specified subset of sheets](transversal-neighbourhoods-in-the-symmetric-conjugate-sum.md) bounds its rewiring contribution by \(C^k l!\) when \(k\) sheets move and two induced returns differ by \(l\) transpositions. Around the geodesic transversal family this gives an exponential bound to radius \(O(d/\log d)\). A group-preserving injection places arbitrary original inputs at distance at least \(d/6\) at a larger natural symmetric pair.

The unrestricted count also reduces to pairing the edges of **one** plane map. A fixed virtually free mother suffices, all local orbits of the rotation and pairing have at most 12 darts, and the success condition is that a presentation with one generator per matched edge pair and four occurrences per generator gives the group of order two. The reduction embeds each registered pair of rooted input maps in one fixed output map. [Plane-map commutator and order-two test](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md) · [Distance from all three choices of retained colours](three-simultaneous-two-cycle-tests-in-the-symmetric-conjugate-sum.md)

## Evaluations of the natural symmetric sum

When one of the retained relative permutations is a full cycle, the [full-cycle count](exact-natural-symmetric-sum-for-every-full-cycle-retained-pair.md) evaluates the exact \(S_d\) contribution, including its relabelling divisor, in \(\exp(O(\sqrt d))\) bit operations. When two retained cycles have two consecutive common sites, all three retained differences can have several cycles. At \(d=2m\), \(m\) even, the [overlapping-cycle calculation](two-overlapping-cycles-in-the-natural-symmetric-sphere-sum.md) gives \(4^d/(\pi d)\,(1+o(1))\) distinct full symmetric classes from one retained pair. The number of these sphere completions exceeds \(\operatorname{Cat}_d\) by a factor asymptotic to \(\sqrt{d/\pi}\).

A separate restriction concerns actions visible in a free basis. If a signed permutation of the cotree basis of a ribbon graph preserves its oriented boundary conjugacy classes, the peripheral words force a cyclic action on the basis darts. The [exact orbit-pairing count](signed-basis-actions-in-the-symmetric-sphere-search.md) is exponential at planar quotient, uniformly in the block length. Its hypotheses concern a specified basis record. The [universal inverse-conjugate sum](the-inverse-conjugate-slice-contains-every-sphere.md) still has many nontrivial cycles per retained difference and no such restriction on its conjugators.

Adding common fixed sheets to any retained pair generating \(S_m\) gives an [exact count at every cyclic block number](cyclic-blocks-from-common-fixed-sheets-in-the-symmetric-sum.md). The gcd of the positive lengths of the subdivided moving arrows determines the whole symmetric wreath image. At one fixed pair the full natural symmetric sum grows as a constant times \(5^d/d^2\). This also yields a binomial increase for arbitrary core sphere fibres and a quantitative reconnection condition for iterating that increase.

At a fixed reference, one-sheet insertions between closed manifold tables have an [exact free-factor formula and exponential endpoint bound](the-group-change-under-single-sheet-insertions-at-one-reference.md). It includes the improper transition that merges two different marginal components. Flags of every one-vertex input sphere produce a table where every candidate first deletion fails, so estimating the undeletable inputs retains the full counting problem.

A [bounded-batch theorem](bounded-batches-in-the-fixed-reference-sphere-sum.md) gives \(C_K^n\) endpoints from a fixed seed for arbitrary insertions of at most \(K\) sheets at a time, at one fixed reference, whenever the completed batches are rational homology spheres. Partial batches may have nonzero first Betti number. The actual [three-sheet cube extension](three-simultaneous-sheet-insertions-on-the-cube.md) has this property at every one of its six proper nonempty subbatches.
