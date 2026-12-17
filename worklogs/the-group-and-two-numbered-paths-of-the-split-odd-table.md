# The group and both numbered paths of the split odd table

Let \(\sigma\in S_n\) and \(N=2n\). On \(0,\ldots,N-1\) put \(\pi(2r)=2r\) and \(\pi(2r+1)=2\sigma(r)+1\). For each \(i\) prescribe two square rows, indexed by \(t=0,1\), in the cyclic slot order
\[
   (L_{i+t},U_i,V_{\pi(i)+t},D_{i,t}),
   \qquad D_{i,t}=
   \begin{cases}P_{i+t}&i\text{ even},\\ O_i&i\text{ odd}.\end{cases}
\]
For even \(e=0,2,\ldots,N-4\) include the digons
\((U_e,U_{e+2})\) and \((P_{e+1},P_{e+2})\). For every even \(e=0,2,\ldots,N-2\) include \((V_e,U_e)\) and \((V_{e+1},U_e)\).

Take the first pole pairing on each square to be slots \(0\!-\!1,2\!-\!3\), and the second to be \(1\!-\!2,3\!-\!0\). Both pair the two slots at each digon. One material vertex is used for each connected component on each pole, with the ordinary letter giving the edge between its two components. The calculations below apply to every compatible plane choice of the ordinary cyclic orders.

**Group.** If \(\sigma(n-1)\ne n-1\), the fundamental group is free on precisely the \(n\) odd \(U\)-edges after the spanning tree below is contracted. If \(\sigma(n-1)=n-1\), there is one additional free generator \(V_N\).

On the first pole the \(L,U\) turns form a path through all \(L,U\) names. Every \(V_j\) with \(j<N\) meets that component through a digon. If \(\pi(i)=N-1\), the two \(V,O\) turns at \(i\) connect \(V_N\) to \(V_{N-1}\). All \(P,O\) names now belong to this single component.

On the second pole the \(U,V\) turns form one path through all \(U,V\) names. The other components are the pair \(L_0,P_0\) and one component at each odd \(i\) containing \(L_i,L_{i+1},O_i\) and their incident \(P\)-names. The \(P\)-digons join names already in the same component. Thus \(U_0,L_0,L_1,L_3,\ldots,L_{N-1}\) form a spanning tree of the material vertex graph.

After its contraction, the digons kill every even \(U\), and every \(V_j\) with \(j<N\). The even square rows give \(P_j=L_j\) for \(j<N\). Their digons consequently kill each \(L_{i+1}\) with \(i<N-1\) odd. A square gives the equation
\[
    D_{i,t}=L_{i+t} U_i^{-1} V_{\pi(i)+t}.
\]
At odd \(i\) its first equation gives \(O_i=U_i^{-1}\). If the preimage \(i\) of \(N-1\) differs from \(N-1\), the second equation at that \(i\) gives \(V_N=1\); the second equation at \(N-1\) gives \(L_N=1\). If the preimage is \(N-1\) itself, the terminal equation is \(L_N=U_{N-1}^{-1}V_N^{-1}U_{N-1}\). All remaining equations are identities under these substitutions. In the first case the embedded graph of \(U_0\) and all odd \(U\)-edges is a two-vertex graph inducing an isomorphism on fundamental groups.

**Numerical paths.** On the first pole mark the \(L,U\) square turns. They give the path
\[
 L_0,U_0,L_1,U_1,\ldots,L_{N-1},U_{N-1},L_N.
\]
On the common \(U,V\) pole mark the \(U,V\) square turns. They give
\[
 V_0,U_{\pi^{-1}(0)},V_1,U_{\pi^{-1}(1)},\ldots,
 V_{N-1},U_{\pi^{-1}(N-1)},V_N.
\]
The marks distinguish the original turns from the digons, including parallel turns. Marking the two starting germs gives both numerical directions. The ordinary edge \(U_i\) has one endpoint on each path, at numerical positions \(i\) and \(\pi(i)\). Thus any material construction that preserves the two paths and the correspondence of those endpoints recovers the selected values of \(\pi\) with a fixed finite palette of marks. In a rooted cover the two orientations of this edge are opposite. Connecting its two numbered arms requires the appropriate group equation or a separate material path.
