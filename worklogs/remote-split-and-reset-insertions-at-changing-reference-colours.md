# Counting the paired insertion after both reference colours change

Fix any connected bipartite four-coloured seed of degree \(d\). The number of unlabelled degree-\(n\) endpoints obtainable by the paired insertions below, interleaved with arbitrary proper dipole additions, is at most \(C^n\) for an absolute \(C\). At **every** paired insertion one may choose a fresh ordering of all four colours and remote attachment sites. The estimate is uniform in the seed. Sphere seeds stay spheres. In particular, increasing the size of a finite supply of initial sites cannot produce an arbitrarily large asymptotic exponential base by repeating these operations.

## The two physical moves

Call the colours \(A,P,B,C\) for this step. Normalize white names by \(A\), so its table is the identity. All permutations act from right to left. Select a \(P\)-edge with black end \(x\) and white end \(P x\) in different \((A,B,C)\) components \(L,R\), respectively. Let

\[
                     E=B^{-1}P,\qquad D=C^{-1}P.
\]

Choose any black \(B\)-source \(y\) in \(L\) on the \(E\)-cycle of \(x\), and any black \(C\)-source \(z\) in \(R\) on the \(D\)-cycle of \(x\). These are precisely the same-circle conditions on the selected physical edges, since moving along \(P\) and backwards along the other colour gives these oriented permutations. The \(B,C\) circles containing the other two cuts are necessarily different.

First insert a black \(b\) and a white \(w\), joined by \(A\). Cut the three edges out of \(x,y,z\) in colours \(P,B,C\), respectively, taking their old black ends to \(w\) and \(b\) to their old white ends. This is the two-split, one-merge insertion. On a sphere the two old \(BC\) faces that merge are redundant independently in their different old \(ABC\) spheres. The two splits supply the new transports on a tree of three ports. These statements give the old fundamental group by the [connector presentation](the-group-change-under-single-sheet-insertions-at-one-reference.md). The three marginals containing the internal colour \(A\) are the old plane two-row maps with one edge either dividing a face or joining distinct components. The remaining marginal contains all three cuts in a single old component. Its Euler characteristic is unchanged. After insertion it remains connected there, since cutting two different \(BC\) circles leaves paths from \(b\) to \(w\), and identifying \(b,w\) recovers connectivity of the old component. Thus this step preserves the closed-manifold condition and a sphere stays a sphere.

Next cut the three physical edges \(b\!\to w\) in colour \(A\), \(y\!\to w\) in colour \(B\), and \(b\!\to Cz\) in colour \(C\). Add a new black \(a\) and white \(w'\) joined by \(P\), with the same old-black/new-white rule. The two \((A,B,C)\) components are now \(L\cup\{b,w'\}\) and \(R\cup\{a,w\}\). In \(L\) its old \(B\)-edge has been replaced by a three-edge path, whose middle pair is connected by \(A,C\). In \(R\) its old \(C\)-edge is replaced in the same way with internal \(A,B\). This verifies both connectivity and separation, so the second move is a proper dipole. It is the remote version of the [alternating reference insertion](alternating-a-mixed-insertion-with-a-change-of-reference.md).

Old \(A\)-indices persist. The new \(A\)-edges pair \(b\) with \(w'\) and \(a\) with \(w\). In those final indices the complete endpoint update, with old rows extended by two fixed points, is

\[
            P'=P(x\ a\ b),\qquad B'=B(y\ b),\qquad C'=C(z\ a).
\]

In particular insertions with disjoint source supports in each of the three respective rows commute on the numbered endpoint, whenever both chronological orders are admissible and the fresh names are kept distinct.

## The six intrinsic circle changes

The two searched circles obey literal identities
\[
       E'=(y\ b)E(x\ a\ b),\qquad D'=(z\ a)D(x\ a\ b).
\]
Write the selected old \(E\)-cycle as \((x,J,y,K)\). Its daughters are
\[
                       (x,a,y,K),\qquad (b,J).
\]
For \(y=x\) take the daughters \((x,a)\) and \((b,J)\), with \(J\) the rest of the old circle. On the old \(D\)-cycle \((x,J,z,K)\) the daughters are
\[
                       (x,z,K),\qquad (a,b,J).
\]
Here \(x\in L,z\in R\) are distinct. The formulas follow by evaluating the displayed right-to-left products at the two gaps and their neighbours. They include adjacent cuts and empty intervals. Each split partitions the inherited sites into cyclic intervals, preserving their old senses. If the permanent orientation chosen for a colour pair is opposite, reverse both the parent order and the two daughter orders.

For \((A,P)\), insert \(a,b\) consecutively after \(x\). For \((A,B)\), insert \(b\) after \(y\) and create the singleton \(a\). For \((A,C)\), insert \(a\) after \(z\) and create the singleton \(b\). Finally
\[
                      B'^{-1}C'=(y\ b)(B^{-1}C)(z\ a).
\]
It inserts \(a\) after \(z\) in one cycle and \(b\) just before \(y\) in another. Thus the two opposite circle counts for \((A,P)\) and \((B,C)\) are unchanged. The other four each increase by one. Each triple of colours contains two of the latter pairs, so on spheres its Euler characteristic and number of vertex-link components are also unchanged from the initial to the final graph. This ledger applies to the completed operation, even though the intermediate graph merged two vertex links.

## The endpoint inventory

Keep the physical matchings and six cyclic lists of black slots, with a permanent direction for every unordered pair of colours. Put
\[
             \Phi=\sum_{\text{all six families and circles}}\log(1+s),
\]
where \(s\) is the number of black sites. At degree \(n\), \(0\le\Phi\le6n\log 2\). On one of the two genuine remote splits let \(u\le v\) denote the daughter lengths. They obey \(u+v=s+2\), and
\[
 \Delta\Phi=\log\frac{(1+u)(1+v)}{u+v-1}
             \ ge\ \log(1+u)-\log2 .
\]
This pays for the term \(\log(1+u)\) up to an absolute additive cost per split. All other macro updates have nonnegative potential changes. At proper additions the [positive dipole circle ledger](../positive-dipole-descendants.md) has the same inequality with \(u+v=s+1\). There are at most \(n-d\) additions or macros in a history, so the sum of \(1+\log(1+u)\) over every genuine split is \(O(n)\). No individual reference needs to persist.

For each macro start at arbitrary \(x\), with pointers at its slots in the two searched old circles. In each of their displayed interval formulas the shorter old distance from \(x\) to the other marked black site is at most \(u+1\). The [cyclic-list search and update lemma](../even-cubic-sphere-subgroups.md#exponential-bound-on-all-descendants-under-mixed-square-insertions) therefore gives walks of expected length \(O(1+\log(1+u))\) to \(y\) and \(z\). Retain three pointers. Now all six sets of gap ends are within bounded distance of the pointers, using predecessors as needed. Make the two interval cuts directly on the old lists, and splice the one or two fresh slots into the indicated ends. If the shorter old interval is empty, just start its fresh cycle. Single-gap splices, newly started singleton lists and both new physical flag pairs cost bounded expected work. The same permanent black-slot lists implement proper dipole additions, since each physical gap can be found from its adjacent black site and a split inherits two black intervals up to one new black slot. The three external cut sites of a proper one-dipole are accessible through two of its same-circle tests. Thus every search and update in a mixed history is covered by the one potential bound.

The list towers have independent geometric heights. For any fixed physical history some assignment makes the total initial record and subsequent bounded, connected graph edits \(O(n)\), by their expectation. All starting height assignments within this budget cost \(\exp(O(n))\) possibilities on the fixed seed. The finite temporary pointer roles permit all six simultaneous updates to be made by connected local edits with bounded degree and a fixed finite alphabet. Arbitrarily located starts are allowed. The connected graph grammar endpoint theorem gives \(\exp(O(n))\) terminal records from these starts. Erasing the auxiliary structure gives the asserted unlabelled endpoints. This count permits arbitrary interleaving of the colours and does not count different write histories as distinct outputs. [Sleator–Tarjan–Thurston, Theorem 2.3](https://www.cs.cmu.edu/~sleator/papers/evolving-structures.pdf#page=5)

The [native verifier](verify_remote_two_step_sphere_insertions.py) builds both physical graphs before renormalization and checks their sphere type, the three final rows, the two actual daughter orders and all six circle-count changes. At seed degrees two through four it checked 2, 114 and 8,664 insertions. Of the degree-four moves, 3,960 chose at least one edge beyond the immediate corner of the pivot.
