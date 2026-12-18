# Every clock registration has a two-phase weighted repair

Fix two circular orders of \(m\) distinct letters. The [weighted clock batch](nonfixed-comparison-cycles-on-the-two-registered-clocks.md#one-batch-realizing-prescribed-weighted-interval-returns) admits a sphere carrying these exact orders. Two phase names per letter suffice. The visit bound proved here is exponential in \(m\), so the construction settles existence for every registration but leaves its economical realization to be estimated.

## Twisted integer intervals using just two phases

On a circle of \(M\) unit positions, place a source and a target interval for each letter \(i\), of equal positive length \(d_i\), in their respective prescribed orders. Map the source interval bijectively to the target interval by a cyclic shift of its \(d_i\) positions. Together these bijections define a permutation \(K\). Use one generator \(y_i\) per letter and, for every \(K\)-cycle, use its cyclic word in the labels of the source intervals it visits.

This is exactly a special case of the weighted batch, up to reversing each circuit and inverting every generator simultaneously. For each label take two phase names in a transposition of \(\pi\). Split its visits into lengths \(s_i,d_i-s_i\). Register the phases in opposite order to implement the requested rotation, with \(s_i\) chosen to put the cut at the required site. A zero part is allowed, so this includes identity rotations. The \(\pi^{-1}\) in the numerical lists merely names the two phases in the opposite order in both lists. The permutation \(\eta\) sends the pair in its source position to the pair in its target position, with either choice of phase matching. It commutes with \(\pi\). The weighted batch permutation is \(K^{-1}\) when expressed in source coordinates. Reversal of each circuit changes its word to the inverse of the word obtained by inverting each individual generator, preserving the presented group. In particular its triviality is identical.

## Inserting a new letter at arbitrary prescribed cuts

Start with a realization of a shorter pair of cyclic orders and specify the source gap and target gap in which the next letter must appear. On the common circle put \(D\) equal to the shorter unit distance between these two cuts, using the existing widths. A new source and target interval of width \(D+1\) preserve the old group exactly.

For the calculation, unwrap the arc of length \(D\) as the consecutive positions \([a,b)\), with \(b-a=D\), first supposing the source cut is \(a\). Put \(L=D+1\). The old source coordinates embed by \(A(x)=x+L\mathbf1_{x\ge a}\) and the old target coordinates by \(B(x)=x+L\mathbf1_{x\ge b}\). On old source positions set \(K'(A(x))=B(Kx)\). This is still the same cyclic shift on every old block. Map the new interval \([a,a+L)\) to \([b,b+L)\) by sending positions in \([a,b)\) to their translates by \(L\), and by fixing the single position \(b\). This is a cyclic shift between the intervals. Each old step reaching \(B(y)\) now reaches \(A(y)\) immediately or, for \(a\le y<b\), after one visit to the new letter. These are all new sites except the fixed one. The old cycles therefore survive with occurrences of the new letter inserted, and the fixed one-letter return kills that generator. Eliminating it gives the original presentation. If the shorter arc has the target cut first, exchange source and target and apply the same construction to the inverse, then invert the resulting bijection. The group equivalence under inversion was just checked. Coincident cuts give an ordinary width-one fixed letter.

Begin with a single width-one letter and restrict the two prescribed orders to the letters already present. This permits every insertion order. If \(M_k\) is the size after \(k\) insertions counting the initial singleton, then
\[
       M_{k+1}\le M_k+1+\lfloor M_k/2\rfloor,\qquad
       M_m\le 2(3/2)^m-2.
\]
The exact total for a specified history is \(m+\sum D\). Only distances on the current weighted circle enter. The induced permutation and its orbit proof apply to arbitrary target orders, without checking examples or assuming a small cycle count.

## Counting at a given visit budget

Let \(H_m(M)\) count target orders with a specified linear naming and cyclic starting position that admit some passing twisted-interval repair using at most \(M\) visits. There is an absolute polynomial \(p\) for which
\[
              H_m(M)\le p(m,M)\sum_{N\le48m+8M} S_N .
\]
In the direct realization the \(2m\) modules contribute \(8m\) edge names before the pins, the fixed \(X\)-pins contribute \(2m\), and the visit batch contributes \(2M\) at most. Increase each of the \(2m\) original four-cycles by one using the [one-dart loop implant](a-fixed-rotation-and-two-banks-of-involutions.md#a-second-choice-with-every-cycle-of-g-of-length-three). Choose its corner at a private module vertex. The total is at most \(12m+2M\) edge names, each costing four native tetrahedra.

From the four named colours recover the intrinsic reference rotation and the \(\beta\)-pairs, as in the [direct inverse](a-fixed-rotation-and-two-banks-of-involutions.md#direct-realization-by-first-returns). Each pair-orbit of \(g\) gives its seam cycle up to inversion. Precisely the original cycles have length five: the visit cycles have even length and the pins are singletons. Each length-five cycle contains one loop at each of the two hubs. One may specify those hubs using two darts at polynomial cost. The implant sits at a private vertex. Read the surviving hub loops in cyclic order at either hub to recover the phase registration, ignoring all other darts. The two successive phase positions per letter recover the requested order after choosing circular origins, hub roles and reading directions, again at polynomial cost. Choosing the four colours and reference shore adds only the usual colour and root factors. This proves the inequality without recording any widths or a repairing history.

Consequently an \(e^{\Omega(m\log m)}\) stock with \(o(m\log m)\) visits suffices directly. The bound on \(M_m\) for all registrations does not reach that threshold.
