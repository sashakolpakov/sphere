# Exact sphere count for a fixed partition into consecutive triples

On the \(3q\) cyclic slots fix the target partition
\[
 P=\big\{\{(j,0),(j,1),(j,2)\}:j\in\mathbb Z/q\big\},
\]
with the displayed order inside a triple and the increasing cyclic order of \(j\) between triples. Let \(\delta(j)=j-1\). For permutations of the \(q\) labels write \(u\le v\) when \(u\) lies on a shortest transposition path from the identity to \(v\). Put \(K(v)=\prod_{B\text{ a cycle of }v}\mathrm{Cat}_{|B|}\), the size of \([1,v]\).

The exact number of spherical registrations on this one target is
\[
 W_q=\sum_{b\le\delta}K(b)^2,\qquad
 \lim_{q\longrightarrow\infty}W_q^{1/q}
 =\frac{256}{\pi}-64=17.48733\ldots .
\]
Each registration gives a different named table at exactly \(12q\) tetrahedra. Forgetting the frame costs at most \(24\cdot12q\) here. The common linear-size rigid expanding construction is also available. [Encoding and inverse](two-noncrossing-triple-partitions.md)

## Two independent choices in the same interval

Every oriented noncrossing source triple has one slot of each residue, cyclically ordered \(0,1,2\). Name the source triple by its residue-zero slot \(j\) and write its sites as \((j,0),(a(j),1),(b(j),2)\). Write \(A\) for the triple permutation and \(\nu\) for the successor on all \(3q\) slots. The restrictions of \(\nu^{-1}A\) on the three residues are \(a,ba^{-1},\delta b^{-1}\). The noncrossing identity \(c(A)+c(\nu^{-1}A)=3q+1\), with \(c\) counting all cycles, is thus equivalent to
\[
 |a|+|ba^{-1}|+|\delta b^{-1}|=q-1,\qquad |g|=q-c(g).
\]
Consequently the permitted sources are exactly the chains \(1\le a\le b\le\delta\).

A successful registration preserves residues by the displacement character. Register source \(j\) to target \(\pi(j)\), carrying each slot to the one of the same residue. After naming the target generator \(z_{\pi(j)}=x_j\), its presentation has one positive cyclic word for each cycle of each of \(\pi,a^{-1}\pi,b^{-1}\pi\). The relator order is the permutation order in each family. [Residue preservation and the three cyclic words](two-noncrossing-triple-partitions.md#successful-registrations-preserve-the-three-residues)

For **every** \(a\le b\), choose **any** \(\pi\le b\). On each \(b\)-cycle \(B\), draw the bipartite graph of cycles of \(\pi|_B\) and \((b^{-1}\pi)|_B\), with an edge for each of their shared sites. This graph is connected because the two permutations generate a group containing \(b|_B\). Its vertex count is \(|B|+1\) by the geodesic equality. Thus it is a tree. A leaf's cyclic word kills its last edge generator after all previous leaf generators have been removed. Repeated leaf elimination kills every generator in the two families together. The third family can have arbitrary word lengths.

For the converse, suppose \(\pi\) sends a site between distinct \(b\)-cycles. Give those cycles different integer heights and assign \(x_j\) the height of \(\pi(j)\) minus the height of \(j\). Since \(1,a,b\) all preserve the \(b\)-cycles, the height sums telescope on every return. Heights zero and one exhibit a surjection onto \(\mathbb Z\). Otherwise the presentation splits as a free product on the \(b\)-cycles. On \(B\) the ordinary three-colour anchor is \((1,a|_B,b|_B)\). It is connected and planar: \(b|_B\) is a full cycle, and \(a|_B\le b|_B\) supplies the remaining face count. Triviality of its full group makes its native four-colour table with fourth row \(\pi|_B\) a sphere. The \((1,b|_B,\pi|_B)\) three-colour residue is connected because \(b|_B\) is transitive. As the actual link of a sphere vertex it has Euler characteristic two. Hence
\[
 1+c(\pi|_B)+c((b^{-1}\pi)|_B)-|B|=2.
\]
This forces \(\pi|_B\le b|_B\) on every block, equivalently \(\pi\le b\). The moving permutation recovers the full source partition by conjugating \(P\); its residue-zero action gives \(\pi\). Thus the independent choices \(a,\pi\in[1,b]\) are counted without quotienting by their relative position. [Full native sphere test](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)

## Growth constant

Let \(M(u)=\sum_{n\ge0}\mathrm{Cat}_n^2 u^n\) and \(W(x)=\sum_{q\ge0}W_qx^q\), taking the empty count as one. Decomposing the noncrossing partition of \(b\) at its first block gives \(W=M(xW)\), since a block of size \(n\) has weight \(\mathrm{Cat}_n^2\) and \(n\) circular gaps. The radius of \(M\) is \(r=1/16\). Both \(M\) and its first derivative have finite limits at \(r\), while its second derivative diverges there by Stirling's formula. On \(0\le u\le r\), \(M(u)-uM'(u)>0\). Indeed \(\binom{2n}{n}/4^n\le(n+1)^{-1/2}\) by induction, so
\[
 \sum_{n\ge2}(n-1)\mathrm{Cat}_n^2 r^n
 \le\sum_{n\ge2}\frac{n-1}{(n+1)^3}<1.
\]
Thus \(u/M(u)\) increases to \(r/M(r)\), with positive derivative there. For \(x<r/M(r)\), iteration starting at \(W=1\) is bounded by the positive solution and converges coefficientwise to the generating series. At the endpoint the series cannot be analytic: otherwise \(u=xW(x)\) would have nonzero finite derivative there and the inverse would analytically continue \(M\), contrary to the divergent second derivative. The radius of \(W\) is therefore \(r/M(r)\).

The coefficients of \(\sqrt{1-z}\) in degree \(n+1\) are \(-\mathrm{Cat}_n/(2\cdot4^n)\). Parseval on the unit circle gives
\[
 1+\tfrac14 M(1/16)
 =\frac1{2\pi}\int_0^{2\pi}|1-e^{i\theta}|\,d\theta
 =\frac4\pi .
\]
Finally \(W_{q+s}\ge W_q W_s\) by concatenating noncrossing partitions with their block decorations on two successive intervals. Supermultiplicativity turns the reciprocal-radius upper limit into the stated limit.

## Direct native output at two tetrahedra per label

In the connected case \(b=\delta\), the native tables \((1,a,\delta,\pi)\) used in the proof are themselves spheres on exactly \(2q\) tetrahedra. Both \(a\) and \(\pi\) vary. After the four colours and a black root are chosen, the identity row identifies the two shores and the fixed full cycle \(\delta\) recovers every black address from the root. Thus all \(\mathrm{Cat}_q^2\) named choices give at least \(\mathrm{Cat}_q^2/(48q)\) pairwise nonisomorphic uncoloured unoriented native spheres at that size. The fixed-target \(12q\)-chamber statement instead retains an anchor independent of both choices.

## How the lower bound uses longer words

Even with the source/target incidence graph required to be connected, the choice \(b=\delta\) gives \(\mathrm{Cat}_q^2\) spheres. The two independent noncrossing permutations \(a,\pi\) range on the same \(q\) sites. For every fixed \(a\), all but an exponentially small fraction of its \(\mathrm{Cat}_q\) choices of \(\pi\) leave at least \(q/20\) generators without a singleton relator. Indeed a site \(j\) with a singleton satisfies \(\pi(j)\in\{j,a(j),\delta(j)\}\). If only \(t\) sites lack one, choose them and the images at the other sites in at most \(\binom qt3^{q-t}\) ways. These partial images have at most \(\mathrm{Cat}_t\) extensions with \(\pi\le\delta\). To see this, double each slot into adjacent incoming and outgoing endpoints in the cyclic \(\delta\)-order. The chords from each outgoing site to the incoming site of its successor in its oriented noncrossing block form a noncrossing pairing. The specified images fix its known chords, and the \(2t\) remaining endpoints have at most \(\mathrm{Cat}_t\) noncrossing pairings. For \(t\le q/20\), summing this bound gives an exponential base strictly below \(4\), since \(H(1/20)+\log3+\log(4/3)/20<\log4\), where \(H\) is the binary entropy with natural logs.

One may also prescribe distinct sites at which **all three** incident cyclic words have length at least \(h\), for arbitrary \(h\ge2\). In the cyclic order of \(b=\delta\) reserve \(k\) disjoint intervals of \(2h-1\) sites each. Index each interval internally by \(1,\dots,2h-1\) in this order. Let \(a\) fix the interval and let \(\pi\) cycle its first \(h\) sites in order, fixing the rest. Take arbitrary independent noncrossing \(a,\pi\) on the remaining \(n=q-k(2h-1)\) sites, with no cycles joining the reserved intervals to them. This gives \(\mathrm{Cat}_n^2\) distinct spheres on the same partition. At site \(h\) of each interval the first two returns have length \(h\). The third return \(b^{-1}\pi\) contains the descending chain \(2h-1,\ldots,h\) there, giving length at least \(h\) whatever happens outside the interval. For \(h,k\to\infty\) with \(kh=o(q)\) this still gives \(16^{q-o(q)}\) spheres with connected incidence.

For the full growth constant one can use each reserved interval as its own \(b\)-cycle, ordered by \(\delta\), and allow arbitrary counted data on the remaining interval. The same calculation gives \(W_{q-k(2h-1)}\) distinct spheres with those \(k\) long-word sites. This has the full exponential rate \(256/\pi-64\) when \(kh=o(q)\).
