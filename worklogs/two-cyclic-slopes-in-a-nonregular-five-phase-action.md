# A nonregular five-phase family with a power splitting

Use the [imprimitive phase action](imprimitive-phase-actions-and-the-unreduced-schreier-group.md) with width five and phase permutation \(\tau=(1\ 3)(2\ 4)\), fixing zero. Let \(C\) be the inverse numerical block clock on \(m\) sites. At phases \(0,1,2,3,4\) prescribe the block permutations
\[
                C,\quad f,\quad 1,\quad f^{-1},\quad C^{-1}
\]
at the second port return. Its phase permutation reverses the five phases. Every outer pair joins the last site of one block to the first of the next block. Deleting these boundary chords and the fixed middle sites leaves pairs from slot 1 in block \(i\) to slot 3 in block \(fi\). Tracing the two sides of these pairs gives \(c(f)\) and \(c(d)\) regions, where \(d=f^{-1}C\) and \(c\) counts cycles. Thus planarity is exactly
\[
                         c(f)+c(d)=m+1 .
\]
The permutations \(f,d\) generate a transitive action since \(fd=C\). Their two-colour incidence graph, with one edge per block, is consequently a tree. The effective comparison action can be nonregular.

All successful finite groups in this sector together allow at most \(\exp(O(m))\) tables with the numerical clock fixed. The proof also gives a graph-of-spaces model of the entire group.

## Eliminating the phase letters

The nonidentity comparison words in the original free letters are
\[
 a_4^{-1}a_1,\quad a_3^{-1}a_4a_1,\quad
 a_1^{-1}a_2a_3,\quad a_3a_4 .
\]
Introduce comparison letters for \(C,f\), setting their edges to one in the lifted group. Give the other two comparison letters their prescribed inverse names. This substitution preserves the native presentation, because each compared edge was set to one on every sheet. The first, fourth and third equations eliminate \(a_1,a_3,a_2\) in that order. With \(b=a_4 C=a_1\) the second equation is
\[
                           f=b^2 C^{-1}b .
\]
Equivalently one may use the two free letters \(f,y=f^{-1}b\). In those letters
\[
                d=y^2 f y,\qquad C=fd,\qquad b=fy .
\]
These are exact eliminations of the based graph presentation before lifting. Marking the two comparison generators as zero-edge paths is preserved. Replacing the comparison basis \((C,f)\) by \((f,d)\) also preserves the zero-edge equations on every sheet.

In the transitive \((f,d)\) comparison graph its monochromatic circuits generate the fundamental group with paths to the base point. Indeed their incidence graph is the tree just computed. The native group is therefore obtained from the stabilizer in the free group on \(f,y\) by killing all first returns of \(f\) and of \(d\), at every orbit of each permutation. For this statement only, replacing a peripheral word by a conjugate preserves the normal subgroup generated in the stabilizer. Its based return loops are in bijection by sliding the starting sheet along that conjugating path. In particular we may replace \(d\) by \(y d y^{-1}=y^3 f\).

## The relative group

Put \(Y=y^3\). Split the free group as the amalgam
\[
           \langle f,Y\rangle *_{\langle Y\rangle}\langle y\rangle ,
           \qquad Y=y^3 .
\]
On each orbit of \(\langle f,Y\rangle\) one may use an oriented pair of pants with boundary words \(f,(Yf)^{-1},Y\), up to conjugacy. Lifting it to that orbit and filling the returns of the first two words gives a compact oriented surface. Its remaining boundary circles correspond to the cycles of \(Y\) in that orbit. For every \(y\)-cycle attach its own circle. Join each remaining boundary circle to the corresponding \(y\)-circle by the cyclic edge mapping cylinder. If the length of that \(y\)-cycle is \(s\), the covering degree of the attachment is \(3/\gcd(s,3)\). This follows directly from taking one full \(Y\)-return. Van Kampen's theorem, or the lifted amalgam presentation, identifies the resulting fundamental group with the native group.

Let \(t\) be the number of \(\langle f,Y\rangle\)-orbits, and \(g\) the sum of the genera of these surfaces. The incidence graph of the pieces has \(t+c(y)\) vertices and \(c(Y)\) edges and is connected. The surfaces have total Euler characteristic
\[
                  -m+c(f)+c(Yf)=1 .
\]
Here \(Yf=y d y^{-1}\) has the same cycle count as \(d\). Consequently \(2t-2g-c(Y)=1\). In rational homology every surface handle and every independent incidence-graph cycle gives an independent class, because all edge attachments run along boundary circles. Finiteness thus implies
\[
              g=0,\quad c(Y)=t+c(y)-1,\quad t=c(y).
\]
For example the number of \(y\)-cycles of length prime to three must exceed the number with length divisible by three by exactly one.

## Exact finite criterion

Write \(v\) for the number of \(y\)-cycles with length prime to three, and \(u\) for the number divisible by three. Every one of the former binding circles attaches only through the third power of its generator. Sending that generator to its own order-three generator and every surface group, graph letter and other binding circle to one gives a surjection onto the free product of \(v\) copies of \(C_3\). The identities above give \(v=u+1\) in the finite case, and this free product forces \(v=1,u=0\). Conversely if \(y\) has just one cycle and \(3\nmid m\), its cube is transitive, the one surface has one boundary component and Euler characteristic one, and it is a disk. Attaching that disk with degree three gives precisely \(C_3\).

Thus on the passing planar comparisons the group is finite exactly when \(y\) is a full cycle with \(3\nmid m\). There are at most \(m\operatorname{Cat}(m)\) such tables. Normalize the full \(Y\)-cycle, which determines \(y\) as its unique cube root. The rotations \(f,(Yf)^{-1}\) give a plane bipartite tree with face cycle determined by \(Y\). Its choice of \(f\) is a noncrossing permutation in this contour order up to reversing the order. Recover \(C,b\) and all other permutations algebraically, then name the original \(C\)-cycle in at most \(m\) ways.

## Counting more general power attachments

The two rotations \(f,(Yf)^{-1}\) on each orbit form a connected oriented planar bipartite map, with one edge per sheet. Rooted planar maps admit an exponential encoding by edge count. A direct code takes a rooted plane spanning tree, records the attachment slots for both ends of every remaining edge on the contour of its neighbourhood, and records their noncrossing pairing in the complementary disk. The slots with multiplicities form a weak composition of linear size.

Root the incidence tree of all pieces. At each planar piece mark its incoming circle and enumerate the other boundary cycles by a rooted map traversal. At a \(y\)-piece there are either one or three incident circles and only constantly many ways to order them. A child boundary attachment needs a cyclic origin on its two sides, bounded by the participating cycle lengths. Equivalently, joining three \(Y\)-cycles of length \(j\) into one cube root costs at most \(2j^2\) choices, and the one-cycle root is unique when it is required. Across the tree these marks and shifts cost \(\exp(O(m))\), since the sum of the \(Y\)-cycle lengths is \(m\). The ordered tree itself has \(O(m)\) vertices, and the distributed map sizes form a composition of \(m\). This describes \(f,Y,y\), hence \(b,C\) and all the phase permutations, up to simultaneous renaming. The fixed numerical full cycle \(C\) permits at most \(m\) renamings. This proves the stated bound, including nonregular comparison actions.

The same splitting argument works for any fixed exponent \(e\) and comparing primitive peripheral words \(f,y^e f\) whose original individual return circuits exhaust the comparison stabilizer. The number of incident circles and the contribution of their cyclic shifts are then bounded in terms of \(e\) and their lengths.

This covers the entire width-five sector above in which the second port return is an involution, even without initially requiring its outer block permutation \(C\) to be full. Indeed the outer \(0,4\) chords cut the disk into regions. The interval from 0 to 4 *within* block \(i\) lies in the region obtained by tracing such intervals through the \(C\)-cycle of \(i\). Distinct cycles give distinct such regions. Every inner \(1,3\) chord lies in one region, so \(f\) preserves each \(C\)-cycle. On a transitive block component the exact Schreier free factor therefore excludes two or more \(C\)-cycles. If there are several block components, each of their groups surjects onto \(C_3\) by sending every remaining \(b\)-edge letter to the same generator, since each row contains three positive occurrences. Their free product is infinite. Thus finiteness forces a single outer cycle, whose noncrossing chords force the inverse numerical block order.

[Literal phase and homology verifier](verify_two_cyclic_five_phase_slopes.py)

## Counted nonregular successes

Take \(m=3t+1\) and normalize \(Y\) to the ascending cycle on \(0,\ldots,3t\). Its cube root is \(y=Y^{2t+1}\), so \(y^2\) is translation by \(t+1\). Choose any even subset of the interval \([t+1,2t-1]\), of size \(2j\), and write its sites in order
\[
                    u_1<v_1<u_2<v_2<\cdots<u_j<v_j .
\]
Let \(a_i=u_i-(t+1)\). Define the involution \(f\) by matching \(a_i\) to \(v_{j+1-i}\), fixing all other sites. The original chords are nested. Their \(y^2\)-translates join the \(u_i\) to the sites \(v_{j+1-i}+t+1\) of the third interval and are nested as well. All \(4j\) endpoints of these two families are distinct. An original chord ending at \(v_i\) crosses a translated chord beginning at \(u_k\) exactly when \(k\le i\).

Put \(f'=y^2 f y^{-2}\). The cyclic permutation \(C=f y^2 f y=f f'Y\) has one cycle. To check this, attach one untwisted band to a disk along each of the \(2j\) chords of \(f,f'\), with boundary marks in \(Y\)-order. Its boundary components are the cycles of \(f f'Y\). The core loops of the bands give a basis for the first homology over \(\mathbb F_2\). The two diagonal blocks of their intersection matrix vanish, and the two off-diagonal blocks are a lower unitriangular matrix and its transpose by the crossing calculation. The radical has dimension zero, which is one less than the number of boundary components of a connected orientable surface. This also proves the assertion for the empty subset.

The involution \(f\) is noncrossing on the \(Y\)-circle, so \(c(f)+c(Yf)=m+1\). With \(d=y^{-1}(Yf)y\) and the full \(C=fd\), the required five-phase diagram is planar. Restore the inverse numerical order using this \(C\). The exact criterion gives material group \(C_3\) for every subset. A nonempty subset makes the transitive comparison action nonregular since \(f\) is nonidentity and has fixed sites. The rooted \(Y\)-clock and \(f\) read back the subset. Its centralizer in the permutation group has size \(m\) for the clock alone, so there are at least
\[
                       \frac{2^{t-2}-1}{m}
\]
simultaneous conjugacy classes of successful nonregular block actions for \(t\ge2\). This is a count of actions with the phase data, before transfer to unmarked triangulations.
