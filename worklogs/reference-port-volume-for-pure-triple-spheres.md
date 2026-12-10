# How much leaf information fits on the reference ports?

Consider a one-contour sphere record on \(3k\) sheets and its four-colour table on \(k\) black and \(k\) white tetrahedra. There is one reference edge per black tetrahedron. The three nonreference edges at each black tetrahedron are the \(3k\) possible insertion gaps along the contour. Under finite exponential growth, a size-preserving map that keeps a large atom and transfers its attached leaves to these reference edges has exponentially large fibres on some inputs. This holds even when it can replace all the leaves by arbitrary new sphere pieces.

## A host exhibiting the loss

For every odd \(k\ge3\), choose the matchings
\[
                 (1,1,A,A),\qquad A=(0\,1\,\ldots\,k-1).
\]
The graph is a doubled \(2k\)-cycle, so it has no two-edge cut. Relative to the Hamiltonian pair \(1,A\), the other two matchings \(1,A\) are noncrossing, which gives a sphere. The three nonreference permutations have product \(A^2\), a full cycle since \(k\) is odd. Its four-colour table therefore gives a crossing-connected one-contour sphere record. [Hamiltonian sphere construction](hamiltonian-pair-atom-counts-and-interval-criterion.md) · [Nonreference cuts and contour intervals](noncrossing-factorization-of-pure-triple-sphere-records.md)

Fix one such named host and retain its sheet zero. In any \(\ell\) of its \(3k\) gaps insert the one-triple sphere record, once per selected gap. Each insertion is a sphere connected sum. The crossing component of sheet zero and its ordered intervening gaps recover the selected subset. This gives exactly \(\binom{3k}{\ell}\) different named inputs in this subfamily. A polynomial factor covers forgetting the root and ranks.

First suppose the output must retain the multiset consisting of this host atom and \(\ell\) one-pair atoms, and all two-edge cuts must have reference colour. With the root returned to the host, its \(k\) reference edges carry stacks of indistinguishable one-pair atoms. A one-pair atom has just one reference edge, so these stacks have no further branching. Even without imposing the single-contour test, there are at most a polynomial times \(\binom{k+\ell-1}{\ell}\) outputs. The polynomial allows the contour root, the rank choices and either shore. For \(0<\ell\le k/2\),
\[
 \frac{\binom{3k}{\ell}}{\binom{k+\ell-1}{\ell}}
       \ \ge\ \left(\frac{3k-\ell+1}{k+\ell-1}\right)^\ell
       \ \ge\ (5/3)^\ell .
\]
At fixed positive leaf density this excludes subexponential fibres. If all \(m\) pieces are one-pair atoms, a connected reference-only arrangement closes to a cycle of pairs. Its three equal nonreference matchings have product an \(m\)-cycle cubed, hence it has \(\gcd(3,m)\) product circuits.

## Allowing arbitrary new sphere pieces

Assume the number of sphere triangulations has finite exponential rate. Write \(S(z)\) for the full named-colour, black-rooted four-colour sphere series by black size, including the empty attachment. The assumption gives \(S\) positive radius because an unmarked \(2n\)-tetrahedron table admits at most \(24\cdot 2n\) choices of ranks, shore and root. There is exactly one one-pair sphere, so \(S(z)=1+z+O(z^2)\) near zero. [Unmarking bound](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) · [Rooted edge-substitution decomposition](four-colour-sphere-atom-series-and-the-radius-gap.md)

Allow any output in which the same large atom is a block of the two-edge-cut decomposition, all its attached pieces enter through reference edges, and the total size is at most \(k+\ell+o(k)\). Rooting the decomposition on the retained atom assigns an empty or rooted sphere attachment to each of its \(k\) reference edges. This even counts attachments that internally use other colours or produce more than one contour. Since a black-rooted piece already determines its reference port, no further seam choices are required. The number of outputs is bounded by a polynomial times
\[
             \sum_{j\le\ell+o(k)} [z^j]S(z)^k .
\]

Choose \(\ell=\lfloor\epsilon k\rfloor\) for a small fixed positive \(\epsilon\) within the convergence radius. Nonnegative coefficients bound the preceding sum by \(S(\epsilon)^k\epsilon^{-\ell-o(k)}\). Its logarithm divided by \(k\) is at most
\[
        \epsilon\log(1/\epsilon)+\epsilon+O(\epsilon^2)+o(1).
\]
For the inputs, Stirling's formula gives
\[
 \frac{1}{k}\log\binom{3k}{\ell}
    =3H(\epsilon/3)+o(1)
    =\epsilon\log(1/\epsilon)+\epsilon+
      \epsilon\log 3+O(\epsilon^2)+o(1),
\]
where \(H\) is binary entropy in natural units. Choose \(\epsilon\) small enough that the difference is at least \(\tfrac12\epsilon\log 3\) in the limit. The maximum fibre is exponential in \(k\), even allowing a subexponential collection of replacement host atoms of the same size. Thus any contradiction to finite growth by a uniform recoding with small fibres must use the large core to carry information on this family, or transfer some of its size to extra decorations. A proof restricted to a different full-rate subfamily may avoid these hosts.

## The single-contour condition at a reference port

Cut a rooted reference edge, keeping its three incoming and outgoing contour phases. If every contour circuit meets the edge, following the three paths across this open piece gives a permutation in \(S_3\). When several such pieces are spliced cyclically through their open reference edges, the first return to the initial cut is the ordered product of their permutations. The output has one contour exactly when that product is a three-cycle. In particular, if every input already had one contour, all factors are three-cycles and their exponents in the cyclic group of order three add. These reference splices preserve the sphere by the triangular-disk connected sum.

The one-pair atom contributes the cyclic shift of the three phases. Each two-pair atom has one identity and two transpositions among its three nonreference matchings. Opening its port gives the phase transpositions \((0\,1),(1\,2),(2\,0)\), respectively, as the identity matching moves through phases \(0,1,2\). For instance, in the first case the three paths started in phases \(0,1,2\) exit in phases \(1,0,2\) and exhaust the six transition steps. Thus open sphere pieces of at most two black pairs, including the empty piece and two consecutive one-pair atoms, realize all six permutations. They give local switches for reconciling contours after reference insertion. The port-volume bound above already allows all such switches at their actual size. [Full Euler-tour construction and native checks](reference-splices-and-directed-euler-tours.md)
