# Routing involutions with every cyclic displacement present

Suppose \(\mathcal E\) is any collection of \(m\)-row permutations with \(h\) ordered sites per row. Every entire array has a registered permutation ball of at most \(t\) tetrahedra. The rows of an array may be correlated. There are two ways to transfer this collection to routed involutions \(F\) on cyclic rows for which \(F(x)-x\) is also a permutation. These involutions have one fixed site, at zero, so the [full probe contact](two-lifted-probe-loops-for-independent-contact-permutations.md) gives an intrinsically identifiable first pair in every row.

* With \(a=\lceil\log(2+h)\rceil\) independent copies there are at least \((|\mathcal E|\exp(-Cmh))^a\) resulting arrays on \(am\) rows of width \(3h\), at joint cost \(O(a(t+mh))\). Here \(h\) is odd; an even width may first be padded by one fixed site per row.
* There is an **injection of all** of \(\mathcal E\) into \(m\) rows of width \(O(h)\) at joint cost \(O(t+mh)+\exp(O(h))\). Every original row, including all choices of which permutation goes in which row, is recoverable. The additive term is shared by the entire array.

Both conclusions have absolute constants. They impose the involution and displacement constraints on an existing routed family. To derive a superexponential sphere count one still needs the starting family to have superlinear log count at its actual routing cost.

## Completing displacements with a shared correction

Write \(\mathcal O_h=\{\tau\in S_h:x\mapsto\tau(x)-x\text{ is a permutation of }\mathbb Z/h\}\). For odd \(h\) its uniform mass \(\beta_h\) is at least \(\exp(-Ch)\). This follows directly from the asymptotic for cyclic complete mappings, since changing signs interchanges the sum and difference definitions. Finitely many small odd \(h\) are covered by \(\tau(x)=-x\). [Eberhard, Manners and Mrazović, Theorem 1.2](https://arxiv.org/pdf/1510.05987)

Choose \(m\) independent uniform permutations \(g_i\). For a fixed array \(A\), the probability that all \(g_i A_i\) belong to \(\mathcal O_h\) is \(\beta_h^m\). Some single vector \(G\) therefore succeeds on a subfamily of cardinality at least \(\beta_h^m|\mathcal E|\). This works even on a nonproduct input collection. Take \(a\) independent members of this subfamily and concatenate their balls. The vector \(G\) has one generic ball of size \(O(mh\log(2+h))\), by ordinary binary routing within each row. Transpose the copy index into a parallel cable, cable this **whole completed ball once**, then undo the transpose. The added cost is \(O(amh+mh\log(2+h))=O(amh)\), including the two linear transpose and mating charts. This charges neither the routing of \(G\) nor the input geometry a second time at each of the \(a\) copies. With \(G\) fixed the translation is injective on the successful subfamily. [Prepared cabling and diagonal repetition](prepared-strands-for-composition-and-cabling.md)

## A constant-width enlargement gives the involution

For each \(\tau\in\mathcal O_h\) define a permutation on \(\mathbb Z/(3h)\) by
\[
 F(3i)=3\tau(i)+1,\qquad F(3j+1)=3\tau^{-1}(j),\qquad
 F(3i+2)=3(-i\bmod h)+2 .
\]
The first two cosets are exchanged and on the third \(F\) is an involution. The unique fixed point in these coordinates is \(2\); translating the entire construction by \(-2\) puts it at zero. The displacement values on the first coset range once over residue 1 since \(\tau(i)-i\) is bijective. The opposite arrows cover the negative displacements, residue 2. The third coset supplies all of residue 0 since \(h\) is odd. The \(0\)-to-\(1\) arrows before translation recover \(\tau\). The translated and untranslated charts differ by one cyclic shift.

Place the completed array and a reflected copy in two banks to provide \(\tau_i\) and \(\tau_i^{-1}\). Reversal of each third bank supplies negation; the distinction between reversal of a linear order and \(-i\) on a cyclic order is one cyclic shift. Exchanging the two residue banks and transposing the three cosets from consecutive blocks to interleaved sites costs \(O(h)\) per row. On a joint array first change from row-major order to three copies of the original entire banks by a fixed rectangular transpose on the packet indices and uniform cabling; reverse at the other end. The new joint ball has cost \(O(t_{\rm corrected}+mh)\). This proves the first conclusion. A logarithmic amplification in the number of rows preserves an input margin of order \(\log^*N\), since multiplying its size by \(O(\log(2+N))\) changes \(\log^*N\) by at most an absolute constant.

## Retaining every input with the correction index inside the involution

Pad \(h\) to the next odd multiple of three if necessary, adding at most five sites in each row. On a joint input this uses a direct sum with dummy strands and a fixed order-preserving split into old and dummy packets, at \(O(mh)\) additional cost. Write \(h\) for this padded width. There is a fixed list of \(L=\exp(O(h))\) permutations such that every right translate \(\mathcal O_h A^{-1}\) meets the list. Indeed sample
\[
 L=\left\lceil\beta_h^{-1}\bigl(1+\log(h!)\bigr)\right\rceil
\]
times uniformly. The union bound over \(A\) shows that the probability of a missed translate is at most \(h!\exp(-\beta_hL)<1\). Fix one such list and, for each actual input row \(A_i\), take the first successful \(g_{\ell_i}\). Then \(\tau_i=g_{\ell_i}A_i\) and its index \(\ell_i\) suffice for exact recovery.

Use an ordinary stable binary sorter of the \(m\) macro-row indices by \(\ell_i\), costing \(O(m(1+\log L))=O(mh)\) **before** cabling it to width \(h\). For each occupied list entry, use a diagonal repetition of its single prepared width-\(h\) ball on all its consecutive occurrences. The cost over entries is \(O(mh+Lh\log(2+h))\). Reflect the original selector to put the rows back in their initial order. The assigned joint mask therefore costs \(O(mh)+\exp(O(h))\) for every array. [Catalogue selection and registered repetition](independent-catalogue-addresses-and-young-coset-selectors.md)

It remains to put the index into the actual output permutations. Let \(b=h/3\), and for a ternary string \(f\) on \(\mathbb Z/b\) put
\[
                        H_f(i)=-i+b f_{i\bmod b}\pmod h .
\]
Both \(H_f\) and \(H_f-\mathrm{id}\) are bijections. On cosets modulo \(b\) they induce \(-r\) and \(-2r\), bijective because \(b\) is odd. Inside each triple \(\{r,r+b,r+2b\}\) the corresponding fibre slopes are \(-1\) and \(-2\) modulo three. The table recovers every digit from \(H_f(r)+r\). Its port is linear: first negate, then transpose the \(3\times b\) arrangement into consecutive triples, shift each triple according to its original coset and transpose back. Independent digits on every row still cost \(O(mh)\).

Choose an absolute odd integer \(Q\) so that \((Q-3)/2\) ternary strings of length \(h/3\) can hold any \(\ell<L\); the growth bound on \(L\) makes one \(Q\) suffice. Work on \(\mathbb Z/(Qh)\). Exchange each residue coset \(r\) with \(-r\bmod Q\), using an orthomorphism on its \(h\) positions in one direction and the inverse in the other. Use \(\tau_i\) on one such pair and the ternary headers on the others. On the unique fixed coset 0 use \(i\mapsto-i\). The displacement residues \(-2r\bmod Q\) are all distinct. Inside a positive representative's coset, subtracting old positions gives the corresponding complete displacement table up to a fixed cyclic carry. The opposite arrows have negative displacement and are bijective there too. The fixed coset covers residue 0. Thus the whole \(F\) is an involution with bijective displacement and has exactly one fixed site \(0\).

The \(Q\) residue transports use a constant number of copies or reflections of the joint corrected data and linear-size joint headers. The required fixed interleavings cost \(O(mh)\). Recovering every \(\ell_i\) and \(\tau_i\) in their prescribed cosets gives the original \(A_i=g_{\ell_i}^{-1}\tau_i\). The dictionary is common to the entire construction and known to the decoder. This gives the lossless bound independently of repetitions or correlations among the input rows.
