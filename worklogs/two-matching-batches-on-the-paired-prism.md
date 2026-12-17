# Two successive matching relations in the paired prism

Let the first nonroot opening in block \(b\) be \(a=2b+1\), and let \(s=a+1\). Write \(j_t,l_t\) for the closing and dummy addresses matched to opening \(t\). Begin with the [paired prism](simultaneous-pair-cancellation-on-doubled-partner-orders.md) with \(m\) blocks and \(k=2m+1\) openings. Read the closing block numbers backwards. Thus a block permutation \(\mu\) is entered in the root-broken table as the doubled order of \(m-1-\mu(b)\).

Write \(g_b=z_a=z_s^{-1}\) after the six-band cuts. There are also three free root letters. A linear-size retiling gives six disjoint two-band paths per block, each directed from one common disk \(U\) to a second common disk \(L\). The following table specifies their words and both circular orders. It applies to every block permutation.

| Path | Native address \(t\) | Word |
|---|---|---|
| \(A_b\) | \(a\) | \(g_b\) |
| \(O_b\) | \(s\) | \(1\) |
| \(B_b\) | \(j_a\) | \(g_b^{-1}\) |
| \(b_b\) | \(l_s\) | \(g_b^{-1}\) |
| \(C_b\) | \(l_a\) | \(1\) |
| \(c_b\) | \(j_s\) | \(1\) |

In the first part of the upper row, run through \(b\) in increasing order. In the second part, run through the blocks in decreasing order of \(\mu(b)\). The two parts of the lower row run through \(b\) in decreasing order and \(\mu(b)\) in increasing order respectively. Read each whole row cyclically.

\[
 U=(B_b,b_b,O_b)_b\,(C_b,A_b,c_b)_b,\qquad
 L=(O_b,A_b)_b\,(c_b,b_b,B_b,C_b)_b .
\]

## Reading the disks

In the old and new layer notation of the paired prism, take the opening path through \(B^+_{C_i,2},T^-_{A_i,0},T^+_{D_{l_i},0}\). Its intermediate octagons and its endpoints on the lower main disk are the ones in the six-band proof. The middle dart uses the old copy of the same \(a_i\) letter. The two paths in a block give the row \(z_a z_s\). Their turns on the common disk cut off a private pocket on each of the opening and closing runs. The two cap disks of the resulting curve each meet the central piece at one of these two turns and a private pocket at the other. Take the two incident cap edges at turns 2 and 5 on each of the two cap disks, numbering turns from zero after the respective band traversal. Their incidence graph is the tree obtained by putting a separate two-edge arm from the central piece to each pocket. Contract this tree of disks and bands once. Its regular neighbourhood is a disk. Keeping all exterior attachments in their induced cyclic order implements this change on a boundary collar at cost linear in its total number of sides. The upper main disk is disjoint from the contraction.

The path at address \(t\) uses the new upper darts \(T^+_{C_t,2},T^+_{B_{\rho t},0}\). The intervening ordinary disk is private to this address. The upper port list on the opening run has addresses \((j_a,l_s,s)\) in block order and that on the closing run has \((l_a,a,j_s)\) in closing order. On the lower opening run, going around each merged pocket inserts the second and first opening \((s,a)\) together. On the lower closing run the corresponding insertions give \((j_s,l_s,j_a,l_a)\). The two runs of this disk follow their respective banks backwards. These are the two displayed rows in the chosen closing coordinates. They can also be read directly by tracing the disk rotation \(F\). At a removed port \(t\), continue with \(FQ(t)\) until the next retained port. Here \(Q\) is the actual band involution. If \(h_D\) is the tree word from the central disk to disk \(D\), the voltage of a retained dart \(w:D\to D'\) becomes \(h_D w h_{D'}^{-1}\). Substitution of the paired prefix values \(b_a=1,b_s=g_b^{-1},b_{j_a}=1,b_{j_s}=g_b\) gives the words in the table. The disk changes use a collar, so the original marked partner order is recoverable.

## Two simultaneous batches

Take \(m=2h\) and write \(E_i=2i,O_i=2i+1\) for the two *indices*, keeping the subscript on \(O_b\) when it refers to the path. Choose any involution \(\pi\) on the \(h\) indices and set
\[
 \mu(E_i)=O_{\pi i},\qquad \mu(O_i)=E_{\pi i}.
\]
First follow \(A_{E_i}\) and the reverse of \(B_{\mu(E_i)}\). On \(U\) the turn connects the two runs at the common odd coordinate \(\mu(E_i)\). On \(L\) it connects the two runs at the common even coordinate \(E_i\). The opposite orders in both pairs of runs make these simultaneous turns nested. The private paths have disjoint bands. These \(h\) four-band curves impose
\[
               g_{E_i}g_{\mu(E_i)}=1 .
\]
Write \(x_i=g_{E_i}\), so \(g_{O_i}=x_{\pi i}^{-1}\).

The upper gap at even coordinate \(E_i\) contains \(B_{E_i}\) and the adjacent copy of \(B_{O_i}\). They also end in the same lower gap, the one at \(\pi i\). Indeed their lower closing coordinates are \(O_{\pi i}\) and \(E_{\pi i}\) respectively. In the displayed lower row their slots are on the same side of the cut at \(E_{\pi i}\). When \(i\) is an endpoint index the same argument uses the outermost gap between the last and first marked ports. Thus one can traverse \(B_{E_i}\) and the reverse of this surviving side of \(B_{O_i}\). Their internal turns belong to their original private paths. Distinct upper gaps and distinct lower gaps make all these second four-band curves disjoint. The word is
\[
                    x_i^{-1}x_{\pi i}^{-1}.
\]
Consequently, when \(h\) is even and \(\pi\) is fixed-point-free, one curve per transposition leaves exactly \(F_{h/2+3}\). The other direction of each transposition gives a redundant row. The number of such rooted involutions is \((h-1)!!\). If \(\pi\) has fixed points, each fixed point instead contributes a factor \(C_2\). Both batches and the disk retiling use \(O(h)\) added tetrahedra by [adaptive polygonal cost](adaptive-compression-cost-on-an-untriangulated-polygon-frontier.md).

The unused zero paths \(O_{E_i}\) and \(O_{O_i}\) give a two-step connection from upper gap \(i\) through lower gap \(i\) to upper gap \(i+1\), including the two outer gaps. Their ordered chain is independent of \(\pi\). The remaining group on the matching still has one free generator per transposition. These rows alone do not give a sphere transfer.

The [verifier](verify_two_matching_batches_on_paired_prisms.py) constructs each cap, checks the contracted tree, traces the six port families in both disk orders, checks all band voltages and submits each entire batch to the simultaneous cut test. Its examples include a six-index fixed-point-free involution.
