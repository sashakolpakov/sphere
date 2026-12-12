# One port per reversing involution

Write \(\widehat t_j(\pi)\) for the least size of a prepared permutation ball and \(W(j)=\max_\pi\widehat t_j(\pi)\), with \(W(0)=0\). On a permutation with \(c\) cycles of a common length \(\ell\), \(j=c\ell\), one may exchange \(a\) pairs of cycles and reverse the remaining \(f=c-2a\) cycles in place. For every such parent, \(b\le a\) witness pairs can reduce the combined child width to \(j-f-b\). The remaining cycle exchanges and phases are free. There is a separate estimate for obtaining fixed positions directly in the normalized child without first isolating witnesses.

## Turning both lanes of a matched pair back to the same numerical bank

Let \(I\) be an involution of \(j\) ordered sites. Direct each of its \(k\) nontrivial pairs once. In the increasing lists \(A,B\) of the initial and final sites, respectively, the pairs give a \(k\)-permutation \(\tau\). Then
\[
                  \widehat t_j(I)\ \le\ \widehat t_k(\tau)+O(j).
\]

Cable a single prepared ball for \(\tau\) at width two. At \(a\in A\) designate the two slots as input, output, and at \(I(a)\in B\) designate the corresponding slots as output, input. The disjoint lanes now send each input to the other site's output. This includes both directions through one physical tube. By the coefficient-one cabling lemma the old ball and its cable cost at most \(\widehat t_k(\tau)+O(k)\). [Prepared cable and local normalization](prepared-strands-for-composition-and-cabling.md)

Here are the boundary identifications and their cost. On the cabled ball take the two end disks and a narrow rectangle in the lateral annulus joining boundary intervals at the tips of their diameters. Together they form one disk \(D\) whose diameter track visits the two ordered lists in succession, possibly reversing one. Thicken the track at the attachment tips. Using a collar of \(D\), pass to a standard one-diameter chart on its \(4k\) terminals. Its two half-prisms can each be triangulated by coning the boundary, with the terminal tracks running vertically on the diameter rectangle. Both old end charts and the lateral strip have \(O(k)\) boundary size. Flip a reversed run by a disk half-turn. Along \(D\) attach a single ordinary reordering ball. A stable binary separation first puts all inputs before all outputs. Within each half stably interleave the \(A\) and \(B\) lists in the prescribed numerical order. These operations take \(O(k)\) tetrahedra. Each original mate arc now has both ends on the outgoing diameter of this reordering ball. [Stable separation, reversal and disk collars](matching-conjugator-cost.md)

Divide that last diameter at the gap between inputs and outputs. The two subintervals lie in disjoint disks. After the optional reversal of one run, these are the input and output diameters in the standard two-end chart. The complementary boundary annulus has no terminals and size \(O(k)\). To standardize this outer chart, retain vertical terminal tracks in the two end-disk collars, cone their half-prism boundaries, and use a product on the complementary annulus cut along a seam. Equivalently the seam cuts its collar into a ball whose boundary meshes and two seam copies are linear and may be coned. All of this is boundary work. The wires now consist of boundedly many bounded-star prepared arc segments per site: prepare the auxiliary linear-size reordering ball before attaching it and use the bounded terminal charts in these collars. The relative strand-star normalization costs \(O(k)\) on their union. Add the fixed sites in a separate identity interval and stably interleave both ends in \(O(j)\). At \(k=0\) use the identity ball directly. This construction retains the original prepared interior only once.

## The number of reversals and the two widths

Choose origins on the cycles of \(\pi\) and write the action on each as \(t\mapsto t+1\) on \(\mathbb Z/\ell\). A reversing involution \(I\) sends each chosen cycle to itself or exchanges it with another. On a fixed cycle it has the form \(t\mapsto p-t\). On a pair of exchanged cycles it has this same form in both directions with the same phase \(p\). With exactly \(a\) exchanges the number of distinct choices is
\[
                 M_a=\frac{c!}{2^a a!f!}\,\ell^{a+f}.
\]
Now \(J=\pi I\) is also an involution and \(\pi=JI\). Each fixed cycle has precisely two fixed sites counted over \(I,J\) with multiplicity, since their equations are \(2t=p\) and \(2t=p+1\). Exchanged cycles have none. For their transposition counts \(k_I,k_J\) this gives \(k_I+k_J=j-f\). For odd \(\ell\) both widths equal \(k=(j-f)/2\). For even \(\ell\) the parity of each fixed cycle's phase assigns both its fixed sites to one factor. Choose orientations of the transpositions in each factor independently. Their normalized permutations \(\tau_I,\tau_J\) therefore give
\[
       \widehat t_j(\pi)\le O(j)+\widehat t_{k_I}(\tau_I)
                                      +\widehat t_{k_J}(\tau_J).
\]
This uses the coefficient-one composition of prepared ports. A fixed site of either normalized permutation can itself be omitted and restored by stable interleaving at linear cost.

## Prescribing cheap pairs on either child for every parent

Fix nonnegative \(b_I,b_J\) with \(b=b_I+b_J\le a\). Designate two disjoint collections of \(2b_I,2b_J\) cycles and choose one numerical site on each designated cycle. On the first collection sort these sites by their original numerical positions. Exchange the cycles of consecutive sites in this list and set the phase so that \(I\) transposes the two chosen sites. On the second collection do the same for \(J\); its phase is one greater than the phase of \(I\). Each requirement fixes exactly one exchange and one phase.

To implement \(I\), stably extract its \(2b_I\) designated sites into a separate interval. They now require only exchanges of consecutive pairs. On the other interval implement its remaining involution using one port of width \(k_I-b_I\) and identity strands for its fixed sites. Interleave the two ends stably. For \(J\) use its own designated set in the same way. The extracted swaps and the boundary rearrangements cost \(O(j)\), independently of the spacing of the chosen sites in the original order. This proves
\[
          \widehat t_j(\pi)\le O(j)+W(k_I-b_I)+W(k_J-b_J)
\]
for every labelled parent. If \(\ell\) is even, the free singleton phases specify the individual widths as above. For the designated exchanges fixed in this construction there are exactly
\[
       \frac{(c-2b)!}{2^{a-b}(a-b)!\,f!}\,\ell^{a-b+f}
\]
choices on the remaining cycles. In particular when \(a-b\) is a fixed positive fraction of \(c\), their logarithmic count is at least \((a-b)\log c-O(c)\). The designated saving \(b\) can be split arbitrarily between the children. The total saving \(f+b\) reaches \(f+a=c-a\) when every exchanged pair is designated.

## How often the first child has many fixed positions

Take odd \(\ell\), draw a uniform labelled conjugate of type \(\ell^c\), take a uniform one of its \(M_a\) reversers, and orient every transposition of \(I\) by an independent fair bit. The resulting directed matching of \(k\) pairs on \([j]\) is invariant under every relabelling. The symmetric group acts transitively on directed matchings of that size. Conditional on its sets of initial and final sites, every bijection is equally likely, so \(\tau_I\) is exactly uniform in \(S_k\).

For \(k-b\ge2\) this permutation has exactly \(b\) fixed sites with probability at least \(1/(3b!)\). Indeed the exact probability is the derangement fraction on \(k-b\) sites divided by \(b!\), and that fraction is at least \(1/3\) by the alternating sum. Hence at least \(1/(6b!)\) of the original conjugacy class has conditional success probability at least \(1/(6b!)\). Each such parent has at least \(M_a/(6b!)\) distinct reversers admitting a successful orientation. Its first-stage bound becomes \(O(j)+W(k-b)+W(k)\). The conjugacy class before this selection has exactly \(j!/(\ell^c c!)\) members.

For example if \(a\) is a fixed positive fraction of \(c\), \(c\to\infty\), and \(b=\lfloor(1-\varepsilon)a\rfloor\) for fixed \(0<\varepsilon<1\), then \(\log(M_a/(6b!))\ge\varepsilon a\log c-O(c)\). Many different factorizations coexist with an additional fixed-site saving on one child. The count includes the price of restricting the parent population. The second normalized factor is coupled to the first through \(JI=\pi\).

The witness estimate on one child also has a quantitative converse. Allow a library of \(D\) numerical relabellings of its \(j\) sites before normalization; the choice from that library may depend on the input. This includes all binary stable witness extractions with \(D\le 2^j\). If some reverser, orientation and relabelling give that child at least \(m\) cycles, a union bound and the uniform marginal give parent probability at most
\[
        D M_a 2^k\,\binom{2k-1}{k}\,k^{-m}\qquad(k\ge1).
\]
Indeed any fixed relabelling preserves the uniform distribution of the directed matching. For uniform \(\tau\in S_k\) its cycle count \(C\) satisfies \(\mathbb E[x^C]=\prod_{i=0}^{k-1}(x+i)/k!\), by inserting the largest symbol into an old cycle or taking it as a singleton. Use \(x=k\). For odd \(\ell\ge3\), \(j/3\le k\le j/2\) and \(\log M_a\le a\log k+O(j)\): choose the \(2a\) exchanged cycles in at most \(2^c\) ways, pair them in at most \(c^a\) ways, and use \(c\log\ell\le j\) for the phases. Thus if \(D\le\exp(Aj)\) and \(m\ge a+\omega(j/\log j)\), the displayed fraction tends to zero. The \(a\) removable transpositions guaranteed on a single child by taking \(b_I=a\) are fixed ranks after their stable extraction; on their interval each consecutive pair has one source and one target.
