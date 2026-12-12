# Binary orientation marks are dyadic exchanges on one circle

Use the numerical circle of \(j=2^h\) sites. For each depth \(0\le i<D\le h\) and each starting site \(s\), consider the swap of the two consecutive cyclic blocks
\[
                    [s,s+2^i),\qquad [s+2^i,s+2^{i+1}).
\]
There is one fixed order in which to apply these \(jD\) possible swaps. After pinning just \(2(2^D-1)\) specified swaps to be absent, every subset of the others gives a different final matching. The initial matching is the shift by minus one. In particular the number of distinct matchings obtained using exactly \(k\) active swaps is
\[
                \binom{jD-2(2^D-1)}{k}.
\]
Choosing \(k=j\) and \(D=\lceil\exp(\log^*j)\rceil\) gives \(\exp(j\log^*j+O(j))\) matchings. Each allowed address is an ordinary circle site and a binary scale. The physical problem is to retain enough of these independent addresses at \(O(j)\) cost. The fixed order of operations and the exceptional pinned sites can be computed from the two integers \(j,D\).

## Two children and their numerical parent

At a node of width \(m=2u\) put \(x_i^0,x_i^1,y_i^0,y_i^1\) in that order around the equator for \(i\in\mathbb Z/u\). Use just these pairs and the other equator edges, the matching. In canonical order on both shores that matching is \(T_{-1}:x\mapsto x-1\bmod m\). Register the numerical source and target pair indices to their canonical positions by child permutations \(f,g\) on \(u\) entries. For any canonical sign set \(E\subseteq\mathbb Z/u\), define
\[
   A_E(2a+b)=2a+(b\mathbin{\mathrm{xor}}\mathbf1_{a\in E}),\qquad
   \lambda(f)(2a+b)=2f(a)+b.
\]
Thus \(A_E\) reverses just the selected two-site packets and \(\lambda\) is a homomorphism. For source and target signs \(X,Y\), the numerical parent with right to left composition is exactly
\[
              P=\lambda(g)^{-1} A_Y T_{-1} A_X\lambda(f).               \tag{1}
\]
Physically this uses the two prepared child ports with each strand doubled, two-site packet reversals, and the canonical shift cap. It costs at most the sum of the two prepared sizes plus \(Cm\). Repeating at \(D\) levels with identity leaves gives \(O(j(1+D))\) tetrahedra. When all signs vanish and \(D\ge1\), (1) is \(T_{-1}\) at every positive-height node. The two child permutations agree and are translations, whose lifts commute with \(T_{-1}\). The reference itself has a linear-size port. [Equatorial matching](restoring-contact-matchings-from-unordered-path-fragments.md#one-alternating-cycle-with-two-independent-banks-of-additional-adjacencies) · [Prepared cabling and composition](prepared-strands-for-composition-and-cabling.md)

For completeness the equatorial labels can be recovered up to at most \(m\) frames, without any restrictions on signs. The numerical parent gives both pair matchings and the source-to-target matching. Together their edges form precisely the one equatorial cycle in the displayed model. Choose the numerical source of \(x_0^0\). Follow its unique source-pair edge first, then continue around the cycle. This determines all labels, both numerical-to-canonical children, and every sign. Extra adjacencies in either numerical list play no role in this inverse.

One can choose a single frame throughout the recursion. At the leaves put \(t=v=0\), a known site and its known image under the identity permutation. Inductively the two children satisfy \(f(t)=g(t)=v\). Fix \(X_v=Y_v=0\). The parent then sends \(2t+1\) to \(2t\), by (1). Its numerical source \(2t\) is the canonical site \(x_v^0\), which supplies precisely the starting frame for its inverse. Give the parent known site \(2t+1\) and known image \(2t\), then repeat upwards. All other signs can be assigned independently. Each internal node fixes two signs; prior to fixing them every one of the \(D\) levels has exactly \(j\) signs. This proves exact injectivity including for maximum depth, when the bottom active node has width two. At full depth the exact stock is \(2^{j\log_2j-2j+2}\) using just identity leaves.

## How to obtain the address of every swap

Expand the root word (1), using the homomorphism \(\lambda\) and reversing the order and the signs of exponents inside inverses. A translation in a node at depth \(p\) gives a global translation by \(-\epsilon 2^p\), where \(\epsilon=1\) for the forward node and \(-1\) for its inverse. The lift of a single sign at residue \(a\) interchanges two adjacent blocks of width \(2^p\) starting at \(2^{p+1}a\). Read the written factors from left to right, collecting all translations at the right end of the word. At each sign layer add the accumulated translation to every starting address. Indeed \(T_b B(s,w)=B(s+b,w)T_b\) for the indicated block swap \(B\). Update the accumulator by the indicated signed amount only at each translation. With zero signs the total translation at the root is \(T_{-1}\), so the final word is the ordered product of the selected swaps followed on the right by \(T_{-1}\). Applying operations to sites starts with this shift and takes the swaps in reverse written order. Swaps in a single sign layer act on disjoint blocks.

Here is why every possible integer starting site occurs once at each scale. At depth \(p\), just before expanding a node, let \(b\) be the accumulator. The two child subwords start at \(b\) and at \(b-\epsilon2^p\) modulo \(2^{p+1}\). The first child, as a whole, has net shift zero if it is a leaf or a multiple of \(2^{p+1}\) otherwise. The parent shift occurs between the two children. In particular the two child starts agree modulo \(2^p\) and differ in the next bit. By induction the \(2^i\) node starts at depth \(i\) exhaust the residues modulo \(2^i\). Within each node its two sign layers again differ by \(2^i\bmod 2^{i+1}\) and preserve the node start modulo \(2^i\). The \(2^{i+1}\) layers at that depth therefore exhaust the residues modulo \(2^{i+1}\), and the fragment index \(a\) supplies all higher bits. Including the pinned addresses gives every start/scale combination exactly once.

## Building the physically permuted strands after composition

For a permutation on the \(j\)-circle call a gap \(x\) broken when \(P(x+1)\ne P(x)+1\) modulo \(j\). A block swap has at most three broken gaps. For a product \(P Q\), each gap either was already broken by \(Q\) or is the inverse image under \(Q\) of a broken gap of \(P\). Thus any \(k\) selected switches leave at most \(3k\) broken gaps, regardless of their lengths, order or overlaps. In numerical order the resulting strands form at most \(3k+2\) packets on which the map preserves order. To obtain linear end-disk lists cut at the source and target zero seams. Route the resulting packet permutation with a standard binary partition port on \(r\le\min(j,3k+2)\) packets, then cable each strand to its packet width. The actual prepared port uses \(O(j+r\log(2+r))\) tetrahedra, in addition to the separate bound \(O(j(1+D))\). The resulting closed sphere with the original contact graph costs the same order on the linear fixed-knot banks. In particular sparse switches with \(k=O(j/\log j)\) have a joint linear-size physical repair, even if a switch interchanges two very long blocks. At \(k=j\) the port estimate from independently routing each level is \(O(jD)\). [Prepared whole-packet cabling](prepared-strands-for-composition-and-cabling.md) · [Original contact graph through sphere surgery](longitudinal-surgery-with-a-different-return-matching.md) · [Native numerical inscription of the sparse changes](sparse-orientation-changes-on-a-linear-size-sphere.md)

The [independent verifier](verify_homogeneous_dyadic_switches.py) computes the equatorial matching directly, recovers every signed child order by following its cycle, and compares it with the global interval word. It checks all 2,121 legal programs through width eight across every depth, and another 750 through width 64, including the exceptional sites, the number of broken gaps and the exact small sparse inventories.
