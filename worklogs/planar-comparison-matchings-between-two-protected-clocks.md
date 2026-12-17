# Planar comparison matchings between two protected clocks

The sparse reversing-interval inputs admit a six-word construction that keeps two full cyclic orders. Its group is trivial on every input. Its tetrahedron cost includes the intermediate relation lengths specified below. There is a uniform family of short comparison permutations, while the required intermediate length estimate for superexponential growth remains open. [Original comparison words](unequal-reversing-intervals-and-a-short-quaternion-repair.md) · [Selective six-word realization](realizing-selected-permutation-cycles-in-the-six-word-action.md)

## The two orders and their common comparison layer

Use \(M\) sites, a full cycle \(B\), and a permutation \(a\) with support \(A\) of size \(p>0\). Assume \(A\cap B^{-1}A=\varnothing\). Denote site \(x\in A\) by \(w_x\) and its predecessor under \(B\) by \(f_x\). Set
\[
 T=aBa^{-1},\qquad D=T^{-1}B,\qquad
 V=\prod_{x\in A}(f_x\, w_{a x}).
\]
We protect the complete layers \(T\) and \(TD=B\). On \(A\), \(D\) acts as \(a\), and on the \(f_x\) it acts as \(a^{-1}\) on the subscripts. Every other site is fixed. Write \(c_A\) for the number of cycles of the restriction of \(a\) to \(A\), and \(c_0=M-2p+c_A\).

The component belonging to an \(a\)-cycle of length \(l\) consists of its \(l\) targets and \(l\) predecessors. On it both \(V\) and \(V^{-1}D\) are perfect matchings (the latter pairs \(f_x\) with \(w_x\)), while \(D\) has two \(l\)-cycles. The defect sum of the cyclic schedule \(1,V,D,1\) on this component is \(l+l+(2l-2)=2(2l-1)\). Including the isolated components, its total is \(2(M-c_0)\). The sought intermediate singleton is literal: \(T f_x=w_{a x}\), so every \(w\) is fixed at \(TV\).

Let \(N\) be the complement of \(A\), and \(K\) the first return of \(B\) to \(N\). It is also the first return of \(T\) to \(N\), and \(TV\) restricts to \(K\) on \(N\). Make a directed graph on the above components with an edge named \(i\) from the component of \(K^{-1}i\) to that of \(i\), for every \(i\in N\). It is connected since \(K\) is full. Choose any undirected spanning tree of named edges \(J\). At the full \(B\) layer insert a separate transposition excursion \((B^{-1}i,i)\) and back for each \(i\in J\). Its intermediate permutation has singleton \(i\). The component of \(B^{-1}i\) always equals that of \(K^{-1}i\), including the case where the former is a \(w\) and the latter its paired predecessor. The excursions connect all \(c_0\) components and cost \(2(c_0-1)\) transposition steps. The total defect is now precisely \(2(M-1)\); this is the planar schedule criterion of the selective realization.

For a concrete fixed size, take \(k=24h+1\) macro positions, with the \(3h\) moving macros at \(8,16,\ldots,24h\). Put any permutation of \(h\) disjoint triples on this fixed moving set. Each moving macro has two reversed three-site intervals and one fixed station. All other intervals have length one. The six active positions of moving macro \(8j\) start at \(28j-4\), for \(1\le j\le3h\). The total packet count is \(M=84h+3\). If \(b\) is the numerical successor, \(B=b^7\) is full and \(B^{-1}A\) is disjoint from \(A\). There are \((3h)!/(3^h h!)\) named inputs. The construction protects the two clocks even though the intermediate matching depends on the input.

## Returning from the second clock

Choose any shortest transposition path for each of the two opposite copies of \(a\) in \(D\) and interleave the two paths when going from \(D\) back to identity. On the corresponding permutation \(P\) of the actual sites, let \(F,G\) denote the following partial permutations of the active subscripts:
\[
 P(f_x)=w_{Fx},\qquad P(w_x)=K(f_{Gx}).
\]
All other neutral sites follow \(K\). At the start \(P=B\) and \(F=G=1\); at the end \(P=T\), \(F=a,\ G=a^{-1}\). The first return to the neutral sites sends
\[
                    f_x\longmapsto K(f_{GFx}).
\]
The full cycle-word traversal passes through the physical occurrence \(w_{Fx}\) on this step. Thus the product \(GF\) determines the projected path, and the separate factor \(F\) determines which target occurrence the unprojected word costs.

Here is an all-input choice giving a trivial group. Fix a shortest decomposition of \(a\) into transpositions inside its cycles. For each next transposition \(s=(x,y)\), start with partial factors \(F=E,G=E^{-1}\). Apply \(F\gets Es\), which gives \(GF=s\). Then apply \(G\gets sE^{-1}\), which restores \(GF=1\). This uses \(2(p-c_A)=|D|\) steps, so the schedule remains minimal. At the one-switch stage the projected permutation is \(K(f_x\,f_y)\). It has two cycles. Retain either of their physical lifts. There are no additional cycles on \(A\) at this stage.

Keep both protected layers, all \(p\) target singletons, the \(c_0-1\) forest singletons, and one daughter per paired switch. In the group, after imposing the target singletons the first full word is the word of \(K\). Use prefix products \(q_i\) ending at the sites in \(K\)-order, with one prefix normalized to \(1\). Either daughter identifies \(q_{f_x}=q_{f_y}\). The transpositions in a shortest factorization form a tree in each \(a\)-cycle, so these identifications equate all prefixes belonging to a common component. The forest pins identify \(q_{K^{-1}i}=q_i\) across the spanning tree. All prefixes become one, proving triviality of the entire positive presentation.

Let \(L\) be the total number of actual sites in the chosen daughters. The literal realization with these selections uses \(10B_{\rm occ}\) tetrahedra, where
\[
               B_{\rm occ}=2M+p+(c_0-1)+L .
\]
A crude bound is \(L\le M(p-c_A)\). More general interleavings can use other choices of whole cycles, with separate verification of normal generation. The normal-generation argument here does not identify a fixed point of a comparison permutation with an equality in the old height group. It builds a new positive presentation and proves its group directly.

For the inverse, a numbered native occurrence chart costs at most \(48 B_{\rm occ}\) readings; mark the sites of the two complete layers in at most \(3^{B_{\rm occ}}\) ways. Their cycles are permutations on the same variable names, since in each protected layer each variable occurs exactly once. The full numerical \(B\)-order supplies these names up to \(M\) possible rotations. Given \(T,B\), two candidates for \(aBa^{-1}=T\) differ by an element of the centralizer of \(B\), which has order \(M\). In the guarded family the named \(a\) gives the input triples by its action on the macro intervals. Thus schedules may depend on the input, and no schedule description is charged to the inverse. In particular, a stock with logarithmic size asymptotically larger than its achieved \(B_{\rm occ}\) would prove the desired growth bound after pigeonholing on size.

## Which repeated letters can be erased

There is a physical saving on the \(D\)-to-identity arc. Place the forest excursions immediately after the protected \(B\) layer and before the chosen shortest return path. In the variable rotation of \(i\in J\), its forest singleton is followed by all its unprotected daughter occurrences before reaching protected \(T\). Apply the local singleton-erasure lemma repeatedly to the immediate successor of this singleton, stopping before \(T\). Each step has a fresh common noncrossing order and preserves the group and both protected layers. Thus one may deduct every occurrence of every forest letter in those daughters. The same argument works for any successful selection along the shortest return path. [Local singleton erasure](projecting-chord-relations-along-a-spanning-tree-of-pins.md#local-version-at-a-singleton-relator)

The singleton of \(w_x\) instead occurs on the **opposite arc**, between \(T\) and \(B\). If both registrations retain \(w_x\), their two occurrences separate its singleton from the daughters on both sides of its variable rotation. The local erasure theorem then gives no way across either protected occurrence. After forest deletion, the still chargeable daughter length is the number of surviving neutral sites **plus** the actual target letters \(w_{Fx}\) visited there. Treating every target as free would give the group presentation after substitution, without the required tetrahedron estimate. Alternative protected subsets need a new inverse that recovers the moving order from the surviving letters.

There is a separate obstruction to using the old powers verbatim. For fixed \(u\) the comparisons \(ab^ua^{-1}b^{-v}\) have common leading permutation and consecutive snapshots would use the powers \(b^{-v}\). On the odd numerical circle of size \(M\), any two distinct powers have transposition distance \(M-\gcd(M,v-v')\ge2M/3\). Therefore a minimal cyclic schedule of total length \(2(M-1)\) cannot visit three distinct powers. This remains a lower bound on travel if a schedule on more sites first-returns to these powers on one common \(M\)-site register, since deleting the same sites in two permutations does not increase transposition distance. The sparse matching above changes the reference permutations themselves.

[Verification of the guarded tables, partial successors and connected prefix relations](verify_protected_rungs_on_unequal_reversing_intervals.py).
