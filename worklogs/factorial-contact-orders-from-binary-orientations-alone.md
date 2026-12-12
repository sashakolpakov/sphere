# A factorial family of contact orders from binary orientations alone

At width \(j\), the one-cycle construction can generate at least \(j!\exp(-Cj)\) different original numerical matchings using just binary choices of orientation. Every terminal permutation in the recursion is fixed to the identity. The same construction can be stopped much earlier. After \(D\) levels, as long as the last active nodes have at least ten sites, the logarithm of its stock satisfies
\[
     jD\log 2-O\big(\sqrt{j2^D}+2^D\big)
        \ \le\ \log |\mathcal S_{j,D}|\ \le\ jD\log 2 .
\]
Here \(j\) is even, and logarithms are natural apart from explicitly indicated bases. All of these contact orders have marked closed sphere realizations of size \(O(j(1+D))\) on linear-size fixed-knot banks. In particular \(D=\lceil\log^*j\rceil\) gives \((\log 2-o(1))j\lceil\log^*j\rceil\) nats with no unknown terminal ports. Keeping these choices at \(O(j)\) tetrahedra would preserve the iterated-log gain in the sphere count.

## One affine registration for an entire stock

Use the rigid one-cycle template on \(m=2p\) sites with a fixed common run of \(d\) ears on the two banks, leaving \(u=p-d\) fragments per bank. Given a prescribed fragment order \(x_1,\ldots,x_u\) in the canonical circular numbering \(\mathbb Z/u\), its binary signs specify orientations. An accidental join is possible only when consecutive entries in the **linear** order are neighbours in the canonical circle. For such a successive pair exactly one of its four joint sign assignments is forbidden when \(u\ge3\). If there are \(B\) such adjacencies, there are at least \(2^{u-B}\) good sign words. The constraint graph on the sign positions is a subgraph of the path. Start each component with either sign and choose at least one legal continuation on each of its edges. The two good signed orders, one per shore, are recovered from the parent numerical permutation by rigidity of the fixed template. [Ear readout and rigidity](restoring-contact-matchings-from-unordered-path-fragments.md#one-alternating-cycle-with-two-independent-banks-of-additional-adjacencies) · [Pointwise orientation test](iterating-one-cycle-fragment-orders-and-sharing-their-ports.md)

Let \(\mathcal A\) be any nonempty stock of child orders. Postcompose the order on the canonical side by \(x\mapsto ax\pmod u\), for a unit \(a\). For any distinct consecutive entries, the congruence \(a(x_{i+1}-x_i)=\pm1\pmod u\) has at most two solutions among the units. Average over all units, then over the stock. A single \(a\), used on every member of the stock, gives mean
\[
                   \overline B\le 2(u-1)/\varphi(u).
\]
Convexity of \(2^{-B}\) now gives at least \(|\mathcal A|2^{u-\overline B}\) good signed orders in total. The inverse knows \(a\) before reading any input. For instance take the least unit achieving the mean bound for the recursively defined stock. One can also use the two inverse conventions for a permutation by composing on the corresponding side.

The relabelling costs \(O(u)\) tetrahedra with a constant independent of \(a\). On a torus a horizontal curve and the primitive slope \((a,u)\) meet in the two required cyclic orders. Cap the two sides along standard meridians meeting once, then extract the ordered ball port. The torus and its two meridians have \(O(u)\) cells for \(0<a<u\). This applies to every unit, including at composite widths. Composition with a prepared port adds the two sizes and \(O(u)\), and the packet cables for the parent add \(O(m)\). [Multiplier port](distinct-chord-lengths-for-every-knot-contact-matching.md#a-linear-sphere-port-for-every-field-multiplier) · [Additive prepared composition](prepared-strands-for-composition-and-cabling.md)

## All the information can be introduced above fixed leaves

Starting from \(m_0=j\), at every active node take \(m_{i+1}=u\) to be the largest even integer at most \(m_i/2-1\). Thus \(d\) is one or two. Use the same stock and the same single multiplier on both shores; the two order and sign choices are independent. The smallest allowed active width is ten (at width eight one can simply stop). Set the stock at depth \(D\) to the identity and build upwards. The extra logarithmic stock at each node, above the sum of its two children's logarithms, lies between
\[
           2u\log 2-O(\sqrt{u}) \quad\hbox{and}\quad 2u\log 2.
\]
Indeed \(\varphi(u)\ge\sqrt{u/2}\): for each odd prime power \(q\), \(\varphi(q)\ge\sqrt q\), with a factor of at most \(\sqrt2\) lost for the power of two. The upper estimate counts all sign strings.

There are \(2^i\) nodes at level \(i\), and \(m_i=j/2^i+O(1)\) with an absolute rounding error (the error contracts by at least a factor of two at each subsequent rounding). Summing the main gains gives \(jD\log 2+O(2^D)\). Summing the adjacency penalties uses \(\sum_{i<D}2^i\sqrt{j/2^i}=O(\sqrt{j2^D})\). The caps and multiplier ports cost \(O(j)\) per level; the identity leaves together cost \(O(j)\). Composing the final prepared port as the return matching in the original fixed-knot manifold gives the claimed closed spheres and retains their marked graph. [Fixed-knot return surgery](longitudinal-surgery-with-a-different-return-matching.md)

At the maximal depth \(D=\log_2j+O(1)\) all leaves have bounded width and the logarithm of the stock is at least \(j\log j-O(j)\). At depth \(\lceil\log^*j\rceil\), large identity leaves can simply be straight lanes. Thus the geometric problem at this depth has only the costs of composing the orientation levels and their fixed registrations. In counting *unmarked* triangulations one loses at most \(\exp(O(N))\) possible finite-palette markings on a triangulation of \(N\) tetrahedra. Such a loss would be absorbed by the observed sign stock if those layers could be realized together at \(N=O(j)\). The separate level meshes currently give \(N=O(j\lceil\log^*j\rceil)\). [Marking and size transfer to sphere counts](marking-budget-for-iterated-log-sphere-growth.md)

The [independent finite check](verify_affine_orientation_stock.py) enumerates all orientations and unit multipliers on 870 child orders of widths three through six and tests 24 larger composite-width orders. Starting only with the parent permutation it recovers both signed child orders on 3,364 parents at width ten, and on 144 parents at width eighteen using the same nonidentity multiplier on the entire stock.
