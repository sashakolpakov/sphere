# Routing sparse catalogue supports by density and degree

Let \(E\) be a nonempty **set** of \(R\) cells in a rectangular array, with \(a\) occupied rows and \(b\) occupied columns. Let \(t(E)\) be the size of a relative triangulated disk port carrying each individual cell from its place in the exact numerical row-major order to its place in the exact numerical column-major order. The order of the occupied rows and columns is inherited from the original array; arbitrary gaps can be removed from the two index lists. All logarithms below are base two.

Two unconditional bounds are
\[
 \begin{aligned}
 t(E)&=O\bigl(R[1+\log(ab/R)]\bigr),\\
 t(E)&=O\bigl(R[1+I(X;Y)]\bigr),
 \end{aligned}
\]
where \((X,Y)\) is a uniform occupied cell. The second bound can be improved further if the row and column degrees predict one another. Both bounds retain the specified order inside every row and every column.

For example, take the product of two full symmetric catalogues on \(q\) letters with \(s=q!\) entries each. For **every** \(R\)-element subset of the \(s^2\) candidate products one obtains an ordinary triangulated \(S^3\) with at most
\[
                 C\left(q(R+s)+R[1+\log(s^2/R)]\right)
\]
tetrahedra. At least \(\binom{s^2}{R}/(4q)!\) of the spheres are pairwise nonisomorphic. The construction and the distinction between the cost of lookup and the cost of the two full libraries are given below.

## Relative port operations

A binary stable partition on \(m\) ordered sites has a relative disk port of size \(O(m+1)\). Its reflected port supplies the inverse. A complete rectangular transpose on \(A B\) sites costs \(O(AB)\). This is obtained by visiting the same planar grid in row-snake and column-snake order on opposite ends and reversing alternate packets. A completed coarse port of size \(T\) whose strand \(e\) is replaced by an ordered packet of width \(w_e\ge1\) costs \(O(T+\sum_e w_e)\). The latter operation replaces whole strand tubes, including their aperture collars, retaining the packet order. Thus the length of a coarse strand is paid once even if its packet is large. These are relative constructions with the ordered end diameters and outer annuli included. [Stable partitions, grid transposes and additive cabling](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

We shall use an entropy bound for grouping records by a key. Given a binary prefix code of word lengths \(l_c\) for the occurring keys \(c\), first stably separate the two first bits, then recurse on the now consecutive sublists. Each internal code node costs linearly in its own list size. The two child ports can be placed in disjoint subdisks with bounded outer frames, attached to the parent output list with a collar linear in that parent's list size. An inactive packet can terminate there. Equivalently, form the parallel union of the two completed child ports before composing the parent partition. Thus the cost is \(O(m+\sum_c m_c l_c)\), where \(m_c\) counts the records with key \(c\). A prefix code with \(l_c\le\lceil\log(m/m_c)\rceil\) exists by Kraft's inequality for two or more keys. A single key needs no split. The resulting groups occur in the chosen code-tree order; within each key the sort is stable.

If the groups must end in a prescribed **numerical** order, use an alphabetic prefix code with average length at most \(H+2\). In numerical key order, take the consecutive probability intervals of lengths \(p_c=m_c/m\) in \([0,1)\). At depth \(l_c=\lceil\log(1/p_c)\rceil+1\), the dyadic interval containing the midpoint is contained in the probability interval, since its length is at most \(p_c/2\). Their binary addresses are prefix-free and in numerical order. This proves the required geometric cost \(O(m[1+H])\) including the group order. Independent applications on disjoint consecutive lists add their costs.

## The density estimate

Use \(B=\lceil\sqrt{ab/R}\rceil\). Divide the occupied rows and columns in order into consecutive blocks of at most \(B\). Denote a cell by \((A,i,D,j)\), where \(A,D\) are its row and column block indices and \(i,j\) are the local indices in their blocks.

1. Change row-major order \((A,i,D,j)\) to \((A,D,i,j)\). Within each row block \(A\), the **reverse** transformation is a stable sort on the local row index \(i\), with at most \(B\) values. After sorting, the retained order within \(i\) is exactly \((D,j)\). The reflected sorts for all row blocks therefore cost \(O(R[1+\log B])\), independently of the number of column blocks.
2. The nonempty coarse rectangles \((A,D)\) are now consecutive packets. Take the complete rectangular transpose on all block pairs and cable each pair by the number of its occupied cells. Give empty pairs width one and delete their dummy strands and stations afterwards. Coarsening a disk end after deleting dummy designations takes a linear collar. The number of coarse pairs is at most
\[
   \lceil a/B\rceil\lceil b/B\rceil
   \le ab/B^2+(a+b)/B+1=O(R),
\]
since \(a,b\le R\). The sum of widths is also \(O(R)\). This gives \((D,A,i,j)\), preserving every cell inside its packet.
3. Inside each nonempty block transpose \((i,j)\) to \((j,i)\) by stably sorting on \(j\). The aggregate cost is \(O(R[1+\log B])\). Finally, inside each column block \(D\), stably sort \((A,j,i)\) on \(j\), obtaining \((j,A,i)\) within that block with the required numerical row order.

All three steps have the specified full end lists. Since \(1+\log B=O(1+\log(ab/R))\), this proves the first bound. The argument also works for a single occupied axis and for incomplete last blocks.

## Degree-adaptive routing

Put \(d_i=|\{j:(i,j)\in E\}|\), \(e_j=|\{i:(i,j)\in E\}|\). For a uniformly sampled cell let
\[
        U=\lfloor\log d_X\rfloor,\qquad V=\lfloor\log e_Y\rfloor .
\]
Let \(a_u,b_v\) be the numbers of rows and columns of the corresponding classes, and let \(m_{uv}\) be the number of occupied cells whose classes are \((u,v)\). Only \(m_{uv}>0\) terms are included below. The more precise bound is
\[
 t(E)=O\left(
 R[1+H(V\mid U)+H(U\mid V)]
 +\sum_{uv}m_{uv}\log\frac{a_u b_v}{m_{uv}}
 \right).
\]

Group entire rows by \(u\), retaining their original order within each class. On the coarse row list use the ordered unary code \(1^u0\) for a class, and cable the resulting port by the individual row degrees. The total coarse word length is at most \(\sum_i(1+\lfloor\log d_i\rfloor)\le\sum_i d_i=R\). The cable and all ordered row contents therefore cost \(O(R)\). Starting from \((u,i,j)\) on the cell list, classify by \(v\) within each \(u\), using the numerical alphabetic code above. This yields \((u,v,i,j)\) with cost \(O(R[1+H(V\mid U)])\).

Now transpose the rectangular grid of *degree classes*. The complete grid has at most \((1+\lfloor\log R\rfloor)^2=O(R)\) cells. Cable by the actual occupancies, using one removable dummy on empty cells. For each occupied \((u,v)\), apply the density estimate to its \(m_{uv}\) records. Their numbers of active axes are at most \(a_u,b_v\). These operations give \((v,u,j,i)\). Reverse the procedures that would obtain this order starting from column-major, at cost \(O(R[1+H(U\mid V)])\) plus the linear cable for the column classes. This proves the displayed estimate. In particular both numerical axis lists can be arbitrarily interleaved among the degree classes in the original input.

To derive the information bound, write \(I=I(X;Y)=H(X)+H(Y)-\log R\). Within a fixed row class the probabilities of any two rows differ by a factor less than two. Thus \(\log a_u\le H(X\mid U=u)+1\), and likewise for columns. Since \(m_{uv}/R=\Pr(U=u,V=v)\),
\[
 \frac1R\sum_{uv}m_{uv}\log\frac{a_u b_v}{m_{uv}}
       \le 2+I-I(U;V).
\]
It remains to control the two conditional entropies of the class indices. Under the uniform edge law \(P\), put \(D=\log(R/(d_X e_Y))\). Its mean is \(I\), and \(2^{-D}\) on an occupied cell is its product-marginal probability divided by its \(P\)-probability. Summing gives \(\mathbb E_P 2^{-D}\le1\), so \(\Pr(D<-s)\le2^{-s}\) for \(s\ge0\). Integrating yields \(\mathbb E|D|\le I+2/\ln 2\). The integer \(S=\lfloor\log R\rfloor-U-V\) differs from \(D\) by at most two. Since \(U\) determines \(V\) given \(S\) and conversely, both \(H(V\mid U)\) and \(H(U\mid V)\) are at most \(H(S)\). For \(L=1+\lceil\mathbb E|S|\rceil\), the trial distribution proportional to \(2^{-|s|/L}\) on the integers has normalizing sum \(1+2/(2^{1/L}-1)=O(L)\). The entropy bound by cross entropy gives \(H(S)\le\log O(L)+\mathbb E|S|/L=O(1+\log(I+2))\). Substitution proves \(t(E)=O(R[1+I])\).

The class-sensitive formula can save an unbounded factor over \(R(1+I)\). For \(h\ge2\) take disjoint diagonal rectangles indexed by \(j=0,\ldots,h-1\) with \(2^{j+1}\) rows and \(2^{h-j}\) columns. Tile each by \(2\)-by-\(2\) cells and choose either diagonal independently in each tile. Each rectangle has \(2^h\) occupied cells and \(R=h2^h\) altogether. In rectangle \(j\) the degree classes are exactly \((h-1-j,j)\), so the two conditional class entropies vanish. The ratio \(a_u b_v/m_{uv}\) in every occupied class is two. Thus all \(2^{R/2}\) distinct supports have exact numerical ports costing \(O(R)\), even under fixed interleavings of the rectangles' rows and columns. On every occupied cell \(d_Xe_Y=2^{h-1}\), which gives \(I=1+\log h\). This separation concerns the cost bound for a structured family. Its actual logarithmic number of choices is \(R/2\).

## All subsets of a product of two factorial libraries

In two disjoint banks of \(q\) letters, take \(\alpha_1,\ldots,\alpha_s\) to be every element of \(S_q\) on the first bank and \(\beta_1,\ldots,\beta_s\) every element on the second, in the enumeration orders of their respective complete catalogues; \(s=q!\). There are joint relative ports for these libraries of size \(O(qs)\). Extending each factor by the identity on the other bank preserves this order of size. A selected product \(\alpha_i\beta_j\) recovers \(i,j\) by restriction to the two banks. The product-of-stars construction needs one row for each selected cell. It cables each complete factor library by the actual multiplicities and carries the occupied row packets between the two library orders using the support port and its reverse. The resulting 4-dimensional handle pairs cancel, with a triangulated \(S^3\) boundary of size \(O(q(R+s)+t(E))\). This application still pays for both complete libraries, including unused entries. [Complete symmetric catalogue and sphere construction](product-star-matching-spheres.md#routing-the-complete-symmetric-group) · [Sparse-support library cabling and unmarked inverse](product-star-sparse-catalogues.md#cable-a-whole-library-with-the-actual-occurrence-counts)

Applying the density estimate with \(a,b\le s\) proves the size bound at the start of the note for every \(1\le R\le s^2\). The sphere recovers the unordered multiset of products up to a single permutation of its \(4q\) columns. Thus the lower count is \(\binom{s^2}{R}/(4q)!\). If the stated size budget is \(B\), some single size has at least this count divided by \(1+\lfloor B\rfloor\). The degree-sensitive estimate can be inserted instead for any specified subclass of supports.

For an intermediate-density regime, choose any \(h(q)\to\infty\) with \(h(q)=o(\log q)\), put \(F=2^{q h(q)}\), and take \(R=\lfloor s^2/F\rfloor\). Here \(R/s\to\infty\) by Stirling's formula. The logarithm of the lower count is \(\Theta(Rq h(q))\), since \(\log(s^2/R)=q h(q)+o(1)\) and \(\log (4q)!=O(q\log q)\). Every support of this size is realized with \(O(Rq h(q))\) tetrahedra, or \(O(h(q))\) per row site. Direct binary sorting on one full factorial axis would cost \(O(Rq\log q)\). The adaptive cost covers all subsets in this regime and reaches the order of their logarithmic count. It does not establish a divergent logarithmic count per tetrahedron.
