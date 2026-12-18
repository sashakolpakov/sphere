# One fixed involution path and two permutations on its rails suffice for the sphere count

In the [complementary three-involution mother](four-complementary-positive-cycle-systems-in-the-repaired-mother.md), the fixed comparison tree can always be taken to be a path. Its two fixed permutations are involutions. The moving fold is also an involution, pairing opposite rails; in fixed coordinates its bijection consists entirely of three-cycles. A sphere input is equivalent to triviality of this filled point stabilizer. Both directions have linear cost. In particular the bounded-port-degree case of the [folded comparison presentation](free-words-on-a-folded-mother-group-comparison-tree.md) already contains the entire counting problem at port degree exactly two.

## The path and the one missing cycle

Let \(t\) be a full cycle on \(n\) labels, choose an origin \(o\), put \(d=t^{-1}o\), and take any permutation \(p\). Set \(q=tp\), \(e=p^{-1}d\). On the two copies \(+i,-i\) of each label define three involutions by their pairings
\[
 S(+i)=-i,\qquad C(+i)=-(pi),\qquad U_0(-i)=+(ti).
\]
Delete the pair \((-d,+o)\) of \(U_0\), giving \(U\) which fixes both endpoints. The \(S,U\) graph is the alternating path obtained by opening the alternating \(2n\)-cycle. Its cycle-incidence graph also is a path, with the two fixed points supplying its ends. Hence \(T=SU\) is a full cycle on the \(2n\) sites and \(c(S)+c(U)=2n+1\). Put \(P=CS\). Conjugating each of the four native permutations \(P,TP,SP,TS^{-1}P\) by \(S\) gives, respectively,
\[
                     SC,\quad UC,\quad C,\quad USC .
\]

Take the two-generator Schreier graph on the original \(n\) labels, with directed edges of permutations \(p,q\). Its three return families are those of \(p,q\) and the commutator \(K=q p^{-1}q^{-1}p\). By an omission of a return we mean omission of its entire first-return word on one orbit, retaining all other orbits. If \(o\) and \(p^{-1}o\) lie in distinct \(K\)-orbits, **the filled path stabilizer is isomorphic to the three-family Schreier quotient with the single \(q\)-return through \(e\) omitted**.

The \(C\)-rows give the letters \(y_i\) at \(+i\) and \(y_i^{-1}\) at \(-(pi)\). On the positive rail \(SC\) reads the \(p\)-cycle products and \(U_0 C\) the \(q\)-cycle products. The other rail supplies their inverses. Cutting the seam to pass from \(U_0 C\) to \(UC\) merges exactly the positive \(q\)-cycle starting at \(+o\) with the negative inverse cycle starting at \(-d\). The first word ends at \(y_e\), the second starts at \(y_e^{-1}\), and their entire concatenation cancels.

For the mixed rows, let \(f=q^{-1}p\). Two successive steps of \(B_0=U_0 S C\) take \(+i\) by way of \(-(pfi)\) to \(+(Ki)\), reading \(y_i y_{fi}^{-1}\). In the independent Schreier graph, replace each \(q\)-edge by the corresponding \(p\)-edge followed by the \(t\)-edge from \(pi\) to \(qi\). This is an invertible change of edge paths. Contract the spanning path of all \(t\)-edges except the seam \(d\to o\) and denote that remaining loop by \(v\). The \(p\)-edge at \(i\) reads \(y_i\) and the \(q\)-edge reads \(y_i v^{[i=e]}\). The four-edge commutator segment from \(i\) reads
\[
 y_i v^{-[fi=e]} y_{fi}^{-1}v^{[p^{-1}fi=e]}.
\]
In the \(B_0\)-walk the negative \(v\) is inserted upon arrival at \(-d\), the positive one upon arrival at \(+o\). There are no other occurrences of \(v\) once the specified \(q\)-return has been omitted. The positive predecessor of \(-d\) is \(+(p^{-1}o)\), so the hypothesis puts the insertions on distinct \(B_0\)-cycles. Start these two rows immediately after their respective insertions. They have the form \(W_1v,W_2v^{-1}\). Eliminating \(v\) leaves their concatenation, up to cyclic origin. Left multiplication of \(B_0\) by the transposition \((-d,+o)\) merges just these cycles at just these cuts, giving the return of \(USC\). This proves the isomorphism.

## The omitted return on the pure-triple stock

Take the [full-circuit pure-triple stock](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) on \(n=3m\) labels. In its notation \(y\) is a product of triples, \(x y=t\) is the numerical clock, and on the compulsory three residue classes \(x\) preserves the classes and \(y\) advances them by one. Put \(p=y^{-1}\) and \(q=x\). Then \(q p^{-1}=t\). Inverting a generator and exchanging the two names preserves the peripheral classes up to conjugacy and inversion, so the three-family group above is the original pure-triple group. The commutator preserves all residue classes, whereas \(o,p^{-1}o\) have different residues. The distinct-orbit hypothesis holds for every such input.

The path and pure-triple groups are trivial simultaneously. Restoring the omitted row always gives a quotient, proving one direction. Conversely suppose the pure-triple input succeeds. Contract the triple disks, all of whose returns have been kept. The source proof identifies this presentation with the six kinds of alternating circuits in a connected four-colour table, with all its three-colour components spherical. The deleted \(q=x\) row corresponds to one alternating circuit through the reference colour. In a three-colour component containing that circuit, the circuit is a single face of its spherical rotation system. The other face words in that component normally imply its boundary word: remove the open face, and its boundary bounds the union of the other faces in the resulting disk. This applies to repeated vertex occurrences on the face contour by using the boundary of a smaller concentric disk inside that face. All the other circuit words are present. Hence the omitted row already holds in the path group.

If \(H_m\) counts path successes on this prescribed numerical stock and \(S_N\) counts unmarked spheres, the exact pure-triple inequalities consequently give
\[
       H_m/(48m)\ \le S_{2m},\qquad
       S_N\ \le\sum_{12N\le m\le19N-1} H_m .
\]
The two freely chosen bijections between adjacent residue classes determine the third, giving \((m!)^2\) candidates before the stabilizer test. There is no additional loss in passing between named inputs: the two rails read \(p\) directly and \(t\) then gives \(q\). The complementary mother realization uses at most \(230(6m+3)\) cosets. The displayed inequalities use the smaller four-colour realization of the same successes.

Finally the folded graph has one edge per index \(i\), between its \(p\)-cycle and its \(q\)-cycle. Indeed the \(S,C\) components are indexed by the \(p\)-cycles and the \(U,C\) components by the \(q\)-cycles; the seam opens one component without disconnecting it. All folded edges come from transpositions. Their cycle rank is \(r=n+1-c(p)-c(q)\), and this equals the folded theorem's \(g\) because \(c(SC)=2c(p)\) and \(c(UC)=2c(q)-1\). Thus all candidates pass the first three-system rank test. For any spanning tree the remaining presentation has \(r\) generators, each occurring twice positively and twice negatively before free reduction. Consequently the [bounded-port decoder](decoding-pruned-word-certificates-at-bounded-port-degree.md) applies uniformly to successful pure-triple inputs admitting its pruning or fixed-size batch certificates in this basis.


## Linear cycle rank and bounded vertex degrees on every encoded input

For the universal injection from an arbitrary input sphere with \(N\) tetrahedra, the folded graph has black degree three and white degree at most nine. Moreover
\[
             b_2=r=m-4N+1\ \ge\ 2m/3+1,\qquad b_3=0 .
\]
Indeed the [flag construction](pure-triple-origamis-encode-sphere-triangulations.md) starts with \(36N\) labels, with \(16N\) cycles of \(x\), all of length two or three. Its product-circuit repair chooses \(j\) distinct sites \(s\) in this original stock, yielding \(m=12N+j\). Each repair inserts one letter after \(s\) and one after \(y(s)\) into old \(x\)-cycles, and adds one fixed \(x\)-site. Each original letter can be an insertion site at most once in each of the two roles because \(y\) permutes the original sites. Thus an old \(x\)-cycle of length \(l\) has final length at most \(3l\). The new fixed sites stay fixed and \(c(q)=16N+j\). Substitution in \(r=2m+1-c(q)\) gives the formula. The marginal pair of permutations \(p,q\) describes a bipartite rotation system with these degrees and one contour \(q p^{-1}=t\).

Consequently, in the upper inequality for \(S_N\), one may count only the successful inputs with these degrees and this exact \(r\) in each summand. Every unmarked sphere enters this subclass. Even here the known return certificates that use free cancellations followed by singleton erasures, or batches of bounded size killed by supported full-rank rows, have only exponential inventory. Simultaneous identifications through longer derived words are still allowed by the exact group test.

[Signed commutator, seam elimination and native four-row checks](verify_two_rail_involution_path.py)
