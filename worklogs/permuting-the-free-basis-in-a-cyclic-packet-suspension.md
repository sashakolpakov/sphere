# Permuting the free basis in a cyclic packet suspension

Two changes to the [central packet presentation](the-horizontal-register-in-the-central-split-packet-table.md) realize \(F_n\rtimes_\rho\mathbb Z\) for any \(\rho\in S_n\). The two cap charts also give an upper bound on the number of possible packet permutations when \(\rho\) has small centralizer. Both statements concern the signed material presentation before fillings.

Index packets by \(r\in\mathbb Z/n\) and write \(C(r)=r+1\). In the second odd square at station \(2r+1\), replace \(O_{2r+1}\) by \(O_{2\rho(r)+1}\). Replace the reference digon beginning at \(P_{2r+1}\) by
\[
             (P_{2r+1},P_{2C\rho^{-1}(r)}).
\]
Here the second index is even. Keep all other squares, digons and alternating slot signs from the central presentation.

On the second pole each odd \(L_{2r+1}\) now lies in the same component as \(L_{2C\rho^{-1}(r)}\). The \(O\)-turns and the new \(P\)-digon give this same pair of ends, so these are still \(n\) separate components. The first pole remains connected since each odd \(V\) still meets a pinned even \(U\), and its \(P\)-path reaches an even \(V\), with all even \(V\)'s compared by their digons. The tree consisting of \(U_0\) and all odd \(L\)'s therefore gives the previous gauges. All odd \(P\)'s are trivial, and the rewired digons kill all even \(P\)'s. Thus \(V_{\rm even}=H\), \(L_{\rm even}=H^{-1}\), and \(U_{\rm even}=V_{\rm odd}=L_{\rm odd}=1\). The first odd square at \(r\) defines \(O_{2r+1}=u_r^{-1}\), where \(u_r=U_{2r+1}\). The second gives
\[
                         H^{-1}u_rH=u_{\rho(r)}.
\]
These are the entire residual presentation. In particular one \(n\)-cycle gives \(\langle u,H\mid [u,H^n]=1\rangle\). In this group the two characters assigning \((H,u)=(1,0)\) and \((0,1)\) respectively have absolute value at most one on all original edge labels.

For \(\rho\) with \(k\) cycles, the material group also has the presentation
\[
 \langle H,w_1,\ldots,w_k\mid [w_j,H^{s_j}]=1,\ 1\le j\le k\rangle ,
\]
where \(s_j\) is the length of cycle \(j\). This follows by substituting the conjugates along each individual cycle.

## Registered choices on the first pole

Mark the two comparison paths on the even \(U\)'s and even \(V\)'s, each from its indexed initial end. The \(U_{2i},V_{2i+1}\) digon transfers the numerical address \(i\) to the corresponding odd \(V\). The first pole then carries the following actual paths from an odd \(V\) to an even \(V\).

- Along the split-reference square turns and the rewired \(P\)-digon, odd \(V_{2r+1}\) reaches even \(V_{2C\rho^{-1}(r)}\).
- Along the two \(O\)-turns, odd \(V_{2j+1}\) reaches even \(V_{2C\sigma\rho^{-1}\sigma^{-1}(j)}\).

Marking these two kinds of paths uses bounded incidence colours. On any simultaneously plane table the marked first pole therefore records both \(\rho\) and \(\sigma\rho\sigma^{-1}\). Its linear-size rooted plane maps have at most \(C_0^n\) possibilities, for an absolute \(C_0\). For each recorded pair, all possible \(\sigma\)'s form a coset of the centralizer of \(\rho\), if the pair is conjugate. In particular a full \(\rho\)-cycle leaves at most \(n\) choices per marked plane map. With \(k\) equal cycles of length \(s\), the coset can instead have size \(s^k k!\); the argument alone places no exponential bound on this latter regime.

The half-integral regular level of the \(H\)-character has the same underlying graph as in the central table. Its explicit tree consists of the even-\(V\) comparison path and the first square band of every even station. In the cyclic cover anchor every \(V\)-midpoint at its common lower \(U,V\) vertex at height zero, and every \(L\)-midpoint at the lower first-pole vertex there. Through an even square the change of anchor uses \(U_{2r}^{-1}=U_0^{-1}\). Through the odd square at \(r\) it uses \(u_r^{-1}\). The comparison digons preserve the \(V\)-anchor. Thus, with a common basing, the odd cotree loops map to the signed free basis \(u_r^{-1}\). The return really permutes this based basis.
