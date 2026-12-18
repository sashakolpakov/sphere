# Independent positive systems on packed and tree transports

Let \(T(i)=i+1\pmod k\). Choose \(\pi\in S_k\) arbitrarily, and independently choose \(\lambda,\mu\) on transposition geodesics from the identity to \(T^{-1}\). There is a registered action of \(\langle e,t,rt\rangle=C_2*C_2*C_2\) of degree at most \(262(k+2)-8\) whose filled point stabilizer has precisely the presentation
\[
   \big\langle A_0,\ldots,A_{k-1}\mid
   W(\pi), W(T\pi), W(\lambda^{-1}\pi), W(\mu^{-1}\pi)\big\rangle .
\]
Here function products apply the rightmost permutation first. Each cycle contributes its successive positive word on the indicated named generators. Recovering the original registration costs at most exponentially many marked readings in the final degree. Thus the algebraic question of simultaneous normal generation in these four independent systems can be studied directly on the repaired three-involution chart.

## Two transports at the same registered junction

Start on the degree-\(182k\) chart with the [packed geodesic transport](geodesic-transports-on-the-packed-cosets.md) for \(\lambda\). Its group is \(F(A_0,\ldots,A_{k-1})\). On the old numerical junction the cyclic order is \((a_1,S,a_2,b_2,X,N,b_1)\). In particular the starting and ending ports of the second packed lane are in the forward sector from \(S\) to \(N\), together with the incoming charged arrow.

Apply the [transposition-tree construction](a-transposition-tree-of-neutral-schreier-transports.md) to the \(8k\)-edge numerical spine. Retain the same station at the first dart of each \(S_i\). For the initial factors, take each block of \(\mu\), with elements \(q_1<\dots<q_d\), and use the chronological transpositions
\[
    (q_1,q_2),(q_2,q_3),\ldots,(q_{d-1},q_d).
\]
A geodesic block cycles in decreasing numerical order, so these factors realize \(\mu\) and have its transposition length. Indeed, a shortest transposition path from a long cycle to the identity splits a cycle into its two cyclic intervals at each step. Every resulting cycle inherits its parent's cyclic order. Complete this prefix by a shortest factorization from \(\mu\) to \(T^{-1}\). The full list has \(k-1\) factors. All its new signed names die by leaf elimination. The exposed junction \(H_i\) contains every old dart strictly within the old forward sector, hence the full second packed lane survives on those vertices.

For each descending step \(q_h\to q_{h-1}\), use the new spoke directed from the positive zero-arm slot at its source to the negative one-arm slot at its target. The remaining step \(q_1\to q_d\) takes the unused parallel edges up the entire chain. This accounts for just \(2(d-1)\) steps per block. At an interior station the later factor is incident with the upper neighbour and precedes the lower factor around the exposed side. Each factor exposes its negative slot followed by its positive slot. Thus the four exposed ends read
\[
        \beta_{\rm upper},\alpha_{\rm upper},\beta_{\rm lower},\alpha_{\rm lower}.
\]
Turn the upward path between the middle two ends. The outer ends give the effective incoming and outgoing \(\mu\)-ports, in that order. Completion factors are unused. At a singleton block omit the neutral detour entirely.

For the surviving stem \(S'_i\), the reverse darts are the old reverse-stem darts in their previous order. For the surviving back path \(N'_i\), take the inserted incoming slot of each old forward back-path dart. Indeed the contour insertion at a selected incidence separates the two sectors on either side, and the old reverse dart and new incoming dart follow the two respective exposed sides of the incident edge. The sector at the branch containing its charged arrow is between the \(N_i\) start and the reversed \(S_i\) end. At the junction the selected sector contains the charged arrow between \(S_i\) and the next \(N\) end. Following these sides along the degree-two subdivisions gives exactly the stated copies of both paths. They are neutral, and the branch rotation is still \((S',N',X)\). At the ordinary junction the effective cyclic order, with unused incidences suppressed, is now
\[
                (S',a_\lambda,b_\lambda,X,N',b_\mu,a_\mu).
\]
At the last junction omit \(N'\). Both independent neutral lanes are on the very same vertices as the charged ends.

## Simultaneous word insertion

Use three negative traversals, numbered \(0,1,2\), and one positive traversal \(p\). After crossing \(X_i\) negatively, take the reverse stem to \(H_i\). Continue directly for traversal 0, along the packed \(\lambda\)-lane for 1, and along the tree \(\mu\)-lane for 2. The next owner is respectively \(\pi^{-1}i,\pi^{-1}\lambda i,\pi^{-1}\mu i\). Reversing the negative cycle words gives the three positive systems in the statement. For traversal \(p\), follow \(X_i\) positively and reverse the back path at the next owner \(T\pi i\). Temporarily omit the positive cycle through site zero to avoid the end of the linear spine.

Order the copies of an oriented \(S'\) dart by \((2,0,1)\) and of an oriented positive \(X\) dart by \((p,2,0,1)\). Their reversed darts use the reversed orders. At an ordinary junction connect \(S'\) to \(X\) for 0, \(S'\) to \(a_\lambda\) and \(b_\lambda\) to \(X\) for 1, \(S'\) to \(a_\mu\) and \(b_\mu\) to \(X\) for 2, and \(X\) to \(N'\) for the positive system. Substitution into the displayed rotation makes all turns nested or disjoint. The through-turns on the interior sites of the ascending \(\mu\)-chain use consecutive active ports. At a fixed site of \(\mu\) its direct negative turn nests on the other side of the undeformed negative turn. At the branch, the three negative copies join the reverse orders on \(X,S'\), and the positive copy joins \(N',X\) outside them. Deleting the missing positive visits preserves compatibility.

The three negative systems spend respectively at most \(3k,5k,5k\) steps. The positive system spends at most \(7k\). Two inserted darts per step give the degree bound \(222k-8+40k\) before guards. Every old first return persists and the added returns supply just the stated words and their inverses. The finite roles, the two types of newly inserted slots and constant-size factor units suffice to recover the old chart by marking and suppression. [Full coset arrays, signed words, and vertex orders](verify_independent_port_tree_returns.py)

To restore the deleted bulk positive cycle, order two guard sites and the bulk around the enlarged clock as \(g_2,\mathrm{bulk},g_1\), with origin \(g_2\). On the guards let \(\pi,\lambda\) both exchange the two sites and let \(\mu\) fix them. The enlarged auxiliary permutations remain geodesic. Both guard letters die from singleton rows of \(W(\lambda^{-1}\pi)\). The removed \(T\pi\)-cycle consists only of \(g_2\). The other positive guard site \(g_1\) subdivides the bulk step which crosses the numerical origin; after deletion of its letter this gives the complete former bulk cycle. All bulk generators and all four bulk permutations thereby occur exactly as claimed.
