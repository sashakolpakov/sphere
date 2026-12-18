# A reflection on the two-half family and the square of its registration

Use the [four complementary cycle systems](four-complementary-positive-cycle-systems-in-the-repaired-mother.md) on the [two-half imprimitive family](two-permutation-cycle-families-in-one-mother-action.md#one-shifted-matching-suffices-on-a-factorial-family). At \(k=4h+2\) sites an admissible reflection turns the two additional systems into an exact free group on
\[
 e(g)+h+1-c(g^2)-c(tg^2)
\]
generators after the elementary pair identifications from the endpoint systems. Here \(g\) is an arbitrary permutation of the first \(h\) addresses, \(e(g)\) counts its even cycles, and \(t=(1\,\cdots\,h)\). One original endpoint system, specified below, still acts on this group. If \(g^2\) is clock-geodesic, there is precisely one remaining independent name for each pair of \(g^2\)-cycles joined by an even cycle of \(g\). The formulas give the actual words represented by all the old names in that case.

## Reading the two complementary returns

Put \(m=2h+1\), with doubled sites \(e_i=2i,o_i=2i+1\) for \(i\in\mathbb Z/m\). The block permutation \(f\) fixes zero and matches the first half \(I=\{1,\ldots,h\}\) bijectively to the second. The site matching \(\pi\) exchanges \(e_i\) with \(o_{f(i)}\). Write \(r(i)=-i\bmod m\). Define \(g=(rf)|_I\), so \(f(i)=r(g(i))\) there, with \(g\) arbitrary. Use the site reflection \(\lambda(v)=1-v\pmod k\). Its transpositions are nested in the numerical circular order. Equivalently \(\lambda\) has \(k/2\) cycles and \(T\lambda\) has \(k/2+1\), which proves the geodesic condition.

Use the \(\pi\) relations and the odd-site cycles of \(T\pi\) to set both doubled letters at \(i\) to \(y_i\), where \(y_0=1\), \(y_i=Y_i\) for \(i\in I\), and \(y_{r(j)}=Y_{g^{-1}(j)}^{-1}\) for \(j\in I\). The unused even-site endpoint rows are the words \(W(T_m f;y)\), with \(T_m(i)=i+1\bmod m\). In the following calculation these are held out until the end.

The permutation \(\lambda\pi\) acts on both parities by \(u=rf\) on block indices. On \(I\) this is \(g\); on the reflected half it is \(rg^{-1}r\). Hence \(W(\lambda\pi)\) gives exactly \(W(g;Y)\), up to cyclic shifts, inverses and repetitions. For \(T\lambda\pi\) the first return to even sites is \(T_mu^2\), with intervening word \(y_i y_{u(i)}\). Write \(Z_i=Y_iY_{g(i)}\) on \(I\). The resulting words are exactly
\[
 W(tg^2;Z)\quad\text{with the cycle containing 1 omitted.}
\]
To verify the omitted row, close the two halves separately for a moment. On the first half the forward permutation is \(P=tg^2\) with weights \(Z_i\). On the second write the physical index as \(r(j)\) and put \(a=g^{-2}(j)\). Its weight is \(Z_a^{-1}\), and its successor on \(a\) is \(g^{-2}t^{-1}=P^{-1}\). In the full clock the first half starts at 1 and ends at \(P^{-1}(1)=g^{-2}(h)\). The second half starts at physical \(r(h)\), hence at \(a=P^{-1}(1)\), and traverses that same cycle in reverse order with inverse weights. The extra zero site contributes the unit. The joined word freely cancels. Every other cycle in either half retains its word or inverse. [Check against all actual site-permutation words](verify_reflected_square_root_returns.py)

## Free generators indexed by even cycles

Consider one \(g\)-cycle, write its \(Y_i\) in cyclic order as \(y_0,\ldots,y_{l-1}\), and let \(z_a=y_a y_{a+1}\). Impose \(y_0\cdots y_{l-1}=1\).

If \(l=2d\), the two cycle words of the \(z\)'s under the square permutation are both trivial: they are the product of the even-indexed \(z\)'s and the product of the odd-indexed \(z\)'s. Conversely, retain \(y_0\) as an independent generator and recover the other \(y\)'s successively by \(y_{a+1}=y_a^{-1}z_a\). After one circuit this gives
\[
 y_{2d}=(z_0z_2\cdots z_{2d-2})^{-1}y_0(z_1z_3\cdots z_{2d-1})=y_0.
\]
The original product relation is the even-indexed product of the \(z\)'s. When \(l=2d+1\), the single square-cycle word is trivial because it is the square of a cyclic reading of the original product. The inverse formulas are \(y_a=(z_{a+1}z_{a+3}\cdots z_{a+2d-1})^{-1}\). The square-cycle word starting at \(a\) verifies \(y_a y_{a+1}=z_a\), and pairing the last \(2d\) letters in the original cyclic word verifies its product relation. This also handles a singleton.

Thus \(W(g;Y)\) in the new coordinates leaves one independent \(y_0\) per even cycle, together with the square-cycle relations \(W(g^2;Z)\). The other installed system contributes \(W(tg^2;Z)\) except at the cycle through 1. The incidence graph of the two systems is connected since their permutations generate the full clock \(t\). Root a spanning tree at the deleted row. Elimination toward the root leaves precisely \(h+1-c(g^2)-c(tg^2)\) independent cotree letters, proving the free-group statement.

If \(g^2\) is geodesic, all \(Z_i\) are trivial. Consequently the original \(Y_i\) alternate between a generator and its inverse on every even \(g\)-cycle, and are trivial on every odd one. For example take \(h=2sl\) and let \(g^2\) consist of \(2s\) reversed cycles on consecutive intervals of length \(l\). Pair those cycles arbitrarily and interleave each matched pair cyclically to form a single even \(g\)-cycle. There are exactly \((2s-1)!!\,l^s\) such choices. A pair's cyclic offset has \(l\) choices, after which squaring specifies the remaining transitions. Every input leaves exactly \(s\) independent generators at this stage. On these names the original even-site words \(W(T_m f;y)\) are still to be imposed. The free-group calculation specifies what remains for those words to kill on this factorial stock.
