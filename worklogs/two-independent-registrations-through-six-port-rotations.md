# Two independent registrations on the detached action

Let \(T(i)=i+1\pmod k\), and choose arbitrary permutations \(\pi,\sigma\) on the same \(k\) owners. In the three-involution mother \(\langle e,t,rt\rangle\) there is a transitive action on \(210k\) darts with the following two simultaneous families of filled-stabilizer relations:
\[
 W(\pi;U),\qquad W(\sigma^{-1}\pi;V),\qquad
 U_i=B_iA_i^{-1}B_i,\quad V_i=C_i^{-1}B_i^{-1}A_i.
\]
Here \(W(\gamma;H)\) reads the successive \(H_i\)'s around each cycle of \(\gamma\). The underlying three packet letters are actual generators after imposing the local native returns. The remaining native words are given below. Recovering the original \(\pi\)-table and the additional registration \(\sigma\) loses at most an exponential marking factor. The two words \(U_i,V_i\) need further relations before the [translated-matching criterion](verify_registered_permutation_returns.py) can be applied to a common alphabet.

## Changing one paired six-cycle

Start with the [two inserted pivot returns](verify_detached_sextuple_returns.py). Use the role numbers and dart order of that construction. In owner \(i\) the fourteen added darts are numbered \(0,\ldots,13\) relative to the start of its inserted block. Let \(o_c\) be the old positive dart at role 17, colour \(c\); write \(n_c=t_{\rm old}(o_c)\). On this role the positive and negative lists are
\[
 H_i=(o_0,7,o_1,12,4,o_2),\qquad
 K_i=(13,6,n_1,n_2,n_0,5).
\]
The old positive rotation already advances the displayed \(H_i\). Replace the negative rotation by the reverse of \(K_i\), and pair \(H_i[a]\) under \(t\) with \(K_{\sigma i}[a+1]\), with indices modulo six. Give the resulting pair its own signed letter \(C_i\). Keep \(e\), all other rotations and all other pairs. The two new six-cycles are paired in reverse order, hence \(trt=r^{-1}\).

Here is a local verification of planarity and of the new long \(re\)-orbit. Temporarily set the two external \(e\)-ends of each physical visit to fixed points. On an ordinary pivot visit the counts of darts, rotations and local \(re\)-orbits are \((54,16,12)\); the two external ends occur on one 10-cycle at distances six and four. On an ordinary packed visit the counts are \((128,40,25)\), and both ends occur on one 20-cycle at distances six and fourteen. These finite tables use the displayed negative rotation at role 17. At pivot zero the detached singleton gives two connected pieces, with 17 rotations and 13 local orbits in total. The exposed orbits have lengths one and nine. The packed visit of owner zero has 41 rotations and 24 local orbits, still with both ends on its 20-cycle. The Euler count on a visit is the number of rotations minus half its number of nonexternal darts plus its number of local orbits. It gives two on each connected piece. The original external pairs reconnect these pieces along a path, because the split at pivot zero opens the numerical cycle. Each restored pair joins two of the exposed \(re\)-orbits and leaves the Euler count two on the combined component. Their concatenation is a single orbit of length \(30k\). It visits the numerical indices in one direction on one bank and in the opposite direction on the other.

All statements on an ordinary visit are finite checks on the two templates: only its role names and its two external ends are needed. The special changes are restricted to the pivot and packed visits of owner zero. The [permutation verifier](verify_independent_six_port_registration.py) constructs the modified rotations, the angular orders and every return on the resulting action.

## The native six-port words

Temporarily cut the \(t\)-pairings between the two displayed lists. The native \(te\)-cycles avoiding the cuts give the same short substitutions in each packet. They leave independent letters \(A_i,B_i,C_i\) and the detached letter \(E\). In role order \(0,\ldots,27\) the images are
\[
 (A,B,1,A^{-1},A^{-1},1,\quad A,A,1,A^{-1},A^{-1},1,\quad
 A,A,A^{-1},1,1,C,\quad A,A,1,A^{-1},A^{-1},1,\quad 1,1,1,1).
\]
These words can be checked by deleting only singleton rows and length-two rows on distinct remaining letters in the finite packet. The only nonlocal cut segment uses the native external ends; after the local substitutions it has the word in the fifth line below. Use \(+a_i,-a_i\) for elements of \(H_i,K_i\). Starting immediately after the cut, take the \(e\)-step and follow old \(te\) until the next cut. These are all six unoriented segments per owner, with inverses for the reverse traversals.

| Initial port | Final port | Word |
|---|---|---|
| \(+0_i\) | \(-3_i\) | \(A_i^{-1}\) |
| \(-0_i\) | \(-1_i\) | \(1\) |
| \(+1_i\) | \(+3_i\) | \(A_i^{-1}B_i\) |
| \(+2_i\) | \(-4_i\) | \(B_i^{-1}A_iB_i^{-1}A_iB_i^{-1}\) |
| \(-2_i\) | \(+5_{Ti}\) | \(A_{Ti}\), replaced by \(E\) at \(Ti=0\) |
| \(+4_i\) | \(-5_i\) | \(A_i^{-1}\) |

Together with the paired steps \(+a_i\longrightarrow -(a+1)_{\sigma i}\) of weight \(C_i\), this table specifies the complete native presentation for arbitrary registrations. In particular \(\pi\) does not enter these native return words. At \(B_i=A_i\) and \(E=A_0\), give every positive port of owner \(i\) the potential \(A_i\) and every negative port the potential one. Assign \(C_i=A_i^{-1}\). Every listed weight is initial potential inverse times final potential, so the native group maps onto \(F_k\), even for independent choices of the pairing and cyclic phase. Additional returns are essential.

## Two compatible systems of turns

Give each explicit old dart the name \((s,a,c)\), where \(a,c\) are its positive role and colour, and \(s=-\) denotes the image of that positive dart under the *original* paired involution after the two pivot returns. A local integer denotes an inserted dart from the same fourteen-slot block. For a list of corner darts \(L\), its reverse as a directed walk applies the *new* edge involution \(rt\) to the list in reverse order. Put \(j=\sigma i\).

* The first walk starts with \((+,0,1),(+,20,1),4\) at owner \(i\), continues with \((-,17,1)\) at owner \(j\), and ends by reversing the following list at owner \(i\):
  \((+,2,2),(-,1,2),(-,14,2),(+,8,1),(-,1,1),(+,7,0)\).
* The second starts at \((-,17,2)\) of owner \(j\) and reverses \((+,2,2),(+,22,2),(+,1,2)\) of owner \(i\).

The first goes from the backward pivot at index \(i\) to the forward packed visit at index \(\pi i\). Its two visits to the six-port edges read \(C_i,C_i^{-1}\) with a single turn between consecutive corners of the backward pivot at \(j\); the letters cancel. The other steps reduce to \(A_i(A_i^{-1}B_i)^2=U_i\). The second goes from the forward pivot at index \(\sigma i\) to the same packed visit and reads \(V_i\). In the first walk the intermediate pivot uses the same six-port pair as its first crossing, which ensures nonabelian cancellation for arbitrary \(\sigma\).

Join the packed end of each first walk to the backward pivot at the same numerical index; these turns are nested because the two bank orders are reversed. Join each second walk to the forward pivot at its terminal index; the latter turns are local to individual numerical positions. The two walks use one common edge, at positive corner \((+,2,2)\), once apiece. Order the second lane before the first at that corner and reverse the order at its mate. In forward-bank order at each index the second walk's initial corner then precedes the second and first packed ends, in that order. Each short forward turn lies outside the nested long turns. At the backward pivot the intermediate turn uses consecutive corners and excludes the first walk's starting slot. At private vertices the lists displayed above have nonalternating turns with the specified lane assignment. Private turns belong to just one pivot or packed visit, so the check is independent of \(\pi,\sigma\). These orders also apply if two of the participating owner indices coincide.

The [corner extension](adding-corner-returns-in-the-modular-schreier-action.md) now installs both sets of curves. Their lengths are ten and four per owner, with the common edge paid twice. This uses \(28k\) further darts, preserves all original \(te\)-cycles, and gives exactly the new families in the first display and their inverses. Marking the added darts and their two stages costs a constant number of bits per dart. The original packed registration can be read at the other [unchanged matched roles](factorial-registrations-at-three-interior-corners.md); the new paired six-cycles read \(\sigma\). The former negative rotation and pairing at role 17 are prescribed once these roles and owner incidences are marked.

In coordinates \(R_i=A_i^{-1}B_i\), the two installed words are \(A_iR_i^2\) and \(C_i^{-1}R_i^{-1}\). Bounding the resulting groups on a superexponential family requires relations between these two alphabets. Access to the two proposed permutation schedules and equality of their words are distinct requirements in this action.
