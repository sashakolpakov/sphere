# Four complementary cycle systems in the repaired mother action

Let \(T(i)=i+1\pmod k\). For every \(\pi\in S_k\) and every \(\lambda\) on a transposition geodesic from \(1\) to \(T^{-1}\), there is a transitive action of \(M=C_2*C_2*C_2\) on at most \(230(k+3)\) cosets whose filled stabilizer has the exact presentation
\[
 \langle A_0,\ldots,A_{k-1}\mid W(\pi),W(T\pi),W(\lambda^{-1}\pi),W(T\lambda\pi)\rangle .
\]
Here \(W(u)\) contributes the positive product of the successive \(A_i\) on each cycle of \(u\), and function products apply the rightmost function first. All four systems use the same free basis. The two intermediate permutations \(\lambda^{-1}\) and \(T\lambda\) are complementary, with product \((T\lambda)\lambda^{-1}=T\). The original registration is readable with at most exponentially many choices in the final degree by marking the inserted cosets and the finite list of packet roles. This realizes the complementary subfamily of the [four-system test](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md) inside the detached three-involution action.

## A third complete system without guard sites

Start with the [two neutral transports](geodesic-transports-on-the-packed-cosets.md). The old [boundary construction](two-permutation-cycle-families-in-one-mother-action.md) adds the first two systems without touching either transport. Its positive traversal uses \(X_i\) from branch \(z_i\) to junction \(v_{\pi(i)+1}\). Its negative traversal goes backward along \(X_i\), then backward along \(S_i\) to \(v_{i+1}\). At an ordinary junction the cyclic order is
\[
          (a_1,S,a_2,b_2,X,N,b_1),
\]
where the neutral lane \(l\) runs from slot \(a_l\) at numerical position \(j\) to slot \(b_l\) at \(\lambda j\). Numerical position \(j\) refers to \(v_{j+1}\).

Duplicate the negative traversal, taking the second neutral lane after its return to \(v_{i+1}\). At the next negative crossing its owner is \(\pi^{-1}\lambda(i)\). The negative words read in reverse now give \(W(\lambda^{-1}\pi)\). The turns \(S\) to \(a_2\) and \(b_2\) to \(X\) lie inside the old direct \(S\)-to-\(X\) sector. Use the old corner index for each of the five traversed darts after installing the old boundary. At the branch the two parallel \(X\)-to-\(S\) turns are nested by opposite copy orders. The private turns are parallel copies of old paths or the single second-lane turn. This costs ten darts per owner and preserves all old rows, giving the first three complete systems at degree \(228k\). [Three-system array check](verify_third_geodesic_return.py)

## Both intermediate systems

On the same source action call the direct negative and positive systems \(n_0,p_0\). Write \(n_1\) for the displaced negative system just constructed. Use a displaced positive traversal \(p_1\) that takes \(X_i\), the first neutral lane at its packed endpoint, then the reverse of \(N_{T\lambda\pi(i)}\). A positive crossing now leads to the positive crossing at \(T\lambda\pi(i)\). In this step delete the cycle containing index zero in each of \(p_0,p_1\). These are precisely the two cycles which otherwise need to cross from numerical position \(k-1\) around to index zero. The other positive traversals reach their branch on the indicated \(N\) path. The two negative systems are complete.

Here are the slot orders at an ordinary junction. The \(S\) copies occur as \((n_0,n_1)\), the \(X\) copies as \((n_1,n_0,p_1,p_0)\) and the \(N\) copies as \((p_0,p_1)\). Take \(S\) to \(X\) for \(n_0\) and \(X\) to \(N\) for \(p_0\). Take \(S\) to \(a_2\) and \(b_2\) to \(X\) for \(n_1\). Take \(X\) to \(a_1\) and \(b_1\) to \(N\) for \(p_1\). In the displayed seven-slot cyclic order the small \(n_1\) turns nest inside \(n_0\). These and the direct negative turn nest inside the turn from \(a_1\) to \(X\). The two turns at \(N\) lie outside it in their specified order. After reversal along the three subdivided paths, the branch orders at \(S,N,X\) respectively become \((n_1,n_0),(p_1,p_0),(p_0,p_1,n_0,n_1)\). The two negative turns from \(X\) to \(S\) and the two positive turns from \(N\) to \(X\) are nonalternating there too. Missing copies are simply omitted from these orders. This includes the last junction without \(N\) and the distinguished endpoint with only \(N\). At each intervening vertex along a subdivided path, use opposite copy orders on its incoming and outgoing edges. The private vertices of the two transport lanes have a single turn. This verifies compatibility simultaneously for arbitrary coincidences of indices.

The four path lengths per crossing are at most \(3,5,7,9\) respectively for \(n_0,n_1,p_0,p_1\), since \(S,N,X\) have lengths \(2,6,1\) and each numerical transport has length 2. Insert two darts per traversed edge as in the corner construction. The resulting degree is at most \(182k+2(3+5+7+9)k=230k\). Old returns are unchanged, and each installed cycle adds just its word and its inverse. Since the two numerical lanes have trivial labels, this proves the four-system presentation with the two specified cycles deleted. [Complete permutations, vertex orders and signed word check](verify_complementary_geodesic_returns.py)

## Three extra sites recover both deleted cycles

Adjoin sites \(g_0,g_1,g_2\). Their cyclic order is \(g_0,g_1,g_2\), with the old bulk inserted between \(g_2\) and \(g_0\). Place the distinguished numerical origin at \(g_2\), giving the linear order \(g_2,\mathrm{bulk},g_0,g_1\). Extend the two permutations independently on the three new sites by
\[
     \pi_G=(g_1\,g_2),\qquad \lambda_G=(g_0\,g_2\,g_1).
\]
The enlarged \(\lambda\) is still geodesic. Its added reverse three-cycle has nonalternating support with the old cycles on the complementary bulk interval. Equivalently its own cycle count rises by one and the enlarged \(T\lambda\) gains two cycles, giving the required increase of three.

The negative systems give a singleton on \(g_0\) from \(\pi_G\), a singleton on \(g_2\) from \(\lambda_G^{-1}\pi_G\), and the \(\pi_G\) pair row on \(g_1,g_2\). Thus all three new letters die. With the bulk temporarily absent, the positive permutations on the guard circle have cycles \((g_0\,g_1)(g_2)\) for \(T\pi_G\) and \((g_0)(g_1\,g_2)\) for \(T\lambda_G\pi_G\). The cycles deleted at the numerical origin \(g_2\) are therefore internal to the guards. Inserting the bulk joins the other guard cycle in each system to the bulk cycle crossing its own numerical origin. Indeed it interchanges the two successor steps previously taken across the joins in the two independent numerical circles. After the guard letters die, this joined cycle has exactly the full bulk word, in the original order. Each other bulk cycle survives untouched. This proves the four-family statement.
