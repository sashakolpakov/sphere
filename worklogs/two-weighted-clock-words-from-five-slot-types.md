# Two weighted clock words on the same free basis

Let \(a:i\mapsto i+1\) modulo \(n\), and let \(b\) be any other full cycle. Read letters as successive steps from left to right, with \(A=a^{-1}\), \(B=b^{-1}\). Give every \(a\)-edge weight one. Give the \(b\)-edge from \(i\) to \(ib\) the free generator \(x_i\), and use its inverse for the reverse traversal. For a word \(w\), one relator per cycle of its sheet permutation reads these weights until the cycle closes.

**Two-word construction.** There is a four-positive-system registration on \(10n+16\) sites whose filled stabilizer is exactly the group on \(x_0,\ldots,x_{n-1}\) with the weighted first returns of

\[
                         w=BAbbA,\qquad v=Ba.
\]

In the point stabilizer of the two free clocks, this presentation fills \(a^n\) and the indicated returns. The product of all \(b\)-edge weights around the full \(b\)-clock survives as a free-basis coordinate before the two systems are imposed. Equivalently \(v=b^{-1}a\) and \(w\) is cyclically \(b^{-2}v^{-1}b v^{-1}\) after substituting \(a=bv\). When \(v\) is an involution on the sheets, its latter permutation reads \(b^{-2}(v b v)\). The two words have exponent vectors \((-2,1)\) and \((1,-1)\) in the actual traversal convention.

The four-positive registration gives a linear-size three-involution mother action with the same filled stabilizer. Fixing the known slot types and guard coordinates reads the original \(b\) from the partner permutation. Equivalently the direct four-side diagrams give sphere triangulations with at most polynomially many readings per output when the quotient is trivial. Thus a superexponential count of full cycles passing this explicit two-word test suffices. [Independent systems in the mother action](independent-positive-systems-on-packed-and-tree-transports.md) · [Direct four-side transfer](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md)

### The site permutations

Choose the unique \(\sigma\) with \(\sigma(0)=n-1\) and \(\sigma(ib)=\sigma(i)+1\bmod n\). There are five slot types \(j=0,\ldots,4\) on each shore. The partner \(\pi\) exchanges source slot \((j,i)\) and target slot \((j,\sigma(i))\). On each shore independently and at each physical index, the even page exchanges slot pairs \((0,1),(2,3)\), and the odd page exchanges \((1,2),(3,4)\). The numerical clock \(T\) uses the following cyclic list of runs. Within a run, visit the indices in the indicated direction and list the slot types in the written order at each index. Positive order is \(0,\ldots,n-1\) and negative order is its reverse.

| Run | Shore | Slot types | Direction |
|---|---|---|---|
| 0 | source | 0,1 | − |
| 1 | source | 2 | + |
| 2 | source | 3,4 | − |
| 3 | empty | | |
| 4 | target | 4,0 | − |
| 5 | target | 1 | + |
| 6 | target | 2 | − |
| 7 | target | 3 | + |

Put two guards \(u_r,v_r\) after each run and let \(\pi\) exchange \(u_r,v_{r-1}\), with cyclic run indices. Thus \(T\pi\), on reaching \(u_r\), continues at the first slot of run \(r\). In the empty run \(u_3\) is a singleton of \(T\pi\). All the \(v_r\)'s make one additional guard-only cycle.

Use the following two guard operations in a page. Pinning run \(r\) exchanges \(v_{r-1},u_r\). Joining \(r<s\) exchanges both \(u_r,v_{s-1}\) and \(v_{r-1},u_s\). The even page pins 0 and joins \((6,7)\). The odd page pins 2 and 3 and joins \((0,1),(4,7),(5,6)\). On the even page also pair source slot \((4,0)\) with \(v_2\) and target slot \((4,n-1)\) with \(u_3\). Fix the remaining unpaired sites of the pages.

Both pages are noncrossing involutions. For bulk pairs joining distinct runs, the two index orders are opposite. In the source, the even page joins runs 1 and 2, the odd page runs 0 and 1. In the target, the even page joins 4 to 5 and 6 to 7. The odd page joins 4 to 7 outside the bundle from 5 to 6. A bulk pair with both ends in a run is adjacent within its packet. A guard join takes the inner and outer sides of its corresponding bundle, and a pin encloses a run with no external bulk edge of that page. The two extra even pairs are local at the empty run, joining the last slot in run 2 to the second following guard and the first slot in run 4 to the second preceding guard. The intervening guards are unused on this page. Thus nested or disjoint pairs suffice in both pages for every \(n\).

### Exact reduction

The first three systems are \(W(\pi),W(\mathrm{even}\,\pi),W(\mathrm{odd}\,\pi)\), applying the partner first. The pages commute with the partner, so these rows all have length one or two. A partner pair has opposite letters. A bulk page pair and its partner on the opposite shore identify the two source names. The four adjacent slot-type pairs identify all five names at a source index \(i\) with \(Y_i\). Write the letter at \(u_r\) as \(H_r\). A pin gives \(H_r=1\) and a join gives \(H_r=H_s^{-1}\). Therefore

\[
 H_0=H_1=H_2=H_3=1,\qquad (H_4,H_5,H_6,H_7)=(Z^{-1}, Z, Z^{-1}, Z).
\]

The two extra even pairs identify \(Y_0\) with the already trivial name at \(v_2\). These exhaust all short rows, leaving a free group on \(Z\) and the \(n-1\) other \(Y_i\)'s. The guard-only \(T\pi\) words are trivial by the displayed values.

Read \(T\pi\) from one source slot to the next. The target successor moves by \(b\) or \(B\) exactly at the end of its within-index slot list. The source successor likewise moves by \(a\) or \(A\). The source slot types have two orbits. Starting from type 0 they are \((0,3,4,1)\) and, starting from type 2, \((2)\). Their nonstationary steps, in order, are respectively \(BAbbA\) and \(Ba\). An ordinary \(b\)-edge contributes \(Y_i Y_{ib}^{-1}\). The wrap from target coordinate \(n-1\) to 0 inserts \(Z\) between these two letters, by the guards above. A backward step gives the inverse of its corresponding forward word. An \(a\)-step costs no letter. Set

\[
                x_i=Y_i Z^{[\sigma(i)=n-1]}Y_{ib}^{-1}.
\]

These \(n\) words form a free basis. Their cyclic product starting at \(i=0\) is \(Z\), and the ordinary edges in the \(b\)-cycle form a spanning path along which to recover all \(Y_i\)'s from \(Y_0=1\). This proves the stated presentation without a seam exception. The permutations, both geodesic equalities, the signed short-row reduction and every final cyclic word are tested directly. [Verifier for both programs](verify_braid_word_four_returns.py)

### A related single-word construction

For comparison, take source runs \((3,4)^+,(2)^-,(0,1)^+\), followed by target runs \((0)^+,(1,2,3)^-,(4)^+\), numbered 0 through 5. Normalize \(\sigma(n-1)=n-1\). Keep the same partner and bulk page rules. Pin 0 and 3 on the odd page and 2 on the even page. Join \((1,2),(4,5)\) on the odd page and \((3,4)\) on the even page. Pair source slot \((4,n-1)\) to \(u_0\) and target slot \((4,n-1)\) to \(v_5\) on the even page. All guards and \(Y_{n-1}\) die by the same pin and join rules. The five source types form the single orbit \((0,1,2,4,3)\), with clock word \(bAbaBa\). Here the \(b\)-edge weights are the rooted gradients \(Y_iY_{ib}^{-1}\), so the \(b^n\) return is filled as well. Cyclic shift and reversal identify the single word with \(ABaBAb\), whose identity is the braid relation between \(a\) and \(b^{-1}\). This uses \(10n+12\) sites. The independent second word and surviving \(b\)-holonomy in the first construction change the stabilizer test. [Single-word obstruction](the-ambient-abelian-quotient-for-fully-cyclic-schreier-moves.md)
