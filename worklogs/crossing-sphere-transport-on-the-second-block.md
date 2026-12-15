# A crossing rescued by motion on the other block

Use two blocks of \(e\) sheets each. Let \(R,V^{-1}\) be the rotations of a bipartite tree on \(e\) edges. Put \(C=R^{-1}V\), a full cycle. On the two blocks use \(R'=(R,1)\) and \(V':x_{\rm old}\mapsto x_{\rm new},\ x_{\rm new}\mapsto(Vx)_{\rm old}\). The two-block registration \(T'=(A,B)\) lets the old and new sites move independently. The four rows are \((R',T'V',1,T')\). These are the [two possible ramified return stars](two-return-stars-in-one-imprimitive-parent-suffice.md). The black shore is a tree. The white shore is a tree for every \(B\) when the one-block white pair for \(A\) is a tree. All new red stars are leaves and deleting them gives the old rotation pair \(R,AVA^{-1}\).

## Exact answer when only the new layer moves

Set \(A=1\). The 013 link is one connected surface. Normalizing by colour 3 gives the three rows \(P=(R,B^{-1}), V',1\). The pair is transitive, since on the old block one can use \(P|_{\rm old}=R\) and \((V')^2|_{\rm old}=V\), and \(V'\) reaches every new sheet. The three cycle counts for its Euler characteristic are \(c(R)+c(B),c(V),c(BC)\). The last comes from the alternating word \(P^{-1}V'\), taking its two-step return on the new block. The identity \(c(R)+c(V)=e+1\) therefore makes this link's genus
\[
                 g_C(B)=\frac{e+1-c(B)-c(BC)}{2}.
\]
A sphere requires \(B\) to be a noncrossing permutation for \(C^{-1}\).

Conversely use the four positive cycle families for \(T',T'V',T'R'^{-1},T'V'R'^{-1}\). The \(T'\)-singletons kill every old-block letter. Reading first returns to the new block leaves exactly the families \(\mathcal W(B),\mathcal W(BV),\mathcal W(BC)\), with \(\mathcal W(B)\) repeated. The first and last present the closed orientable surface group of genus \(g_C(B)\) since their relative permutation is the full cycle \(C\). At zero genus they already kill the whole group. Thus precisely \(\operatorname{Cat}_e\) of the \(e!\) new-block permutations give \(S^3\). [Positive words and the surface proof](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation)

## How much crossing the first block can pay for

Allow arbitrary \(A\) and write \(o(R,A)\) for the number of joint orbits. Let
\[
              h=e-c(A)-c(R)+o(R,A).
\]
This is the cycle rank of the bipartite incidence graph between \(A\)-cycles and \(R\)-cycles with one edge per old sheet. Write \(o_{013}\) for the number of link components in the 013 residue of the doubled table. Every sphere satisfies
\[
                        g_C(B)+o_{013}-1\le h.
\]
Indeed the 023 links on the old block must be spheres, giving \(c(A)+c(R)+c(A^{-1}R)-e=2o(R,A)\). In the normalized 013 table replace \(P\) above by \((A^{-1}R,B^{-1})\). Its Euler sum must be \(2o_{013}\), hence
\[
               2o_{013}=c(A^{-1}R)+c(B)+c(V)+c(BR^{-1}AV)-2e .
\]
Replacing \(A\) by 1 inside the last cycle count changes it by at most \(e-c(A)\), since that many transpositions suffice and each changes the cycle count by one. Insert both identities in the definition of \(g_C\) to obtain the bound. In particular a forest on the first block precludes all positive \(g_C(B)\) regardless of the number of moved sheets.

## The active block changes the noncrossing order

Two more constraints for a fixed \(A\) come from counting components before \(B\) moves. They distinguish a crossing in the original face order from a crossing that persists after that order changes.

For 013 put \(U=A^{-1}R\), and for 123 put \(U=A^{-1}\). For either link the three normalized rows are \(P=(U,B^{-1}), V',1\), up to a permutation of colours. Write \(D=U^{-1}V\), \(k=o(U,V)\), and let \(k_B\) be the number of components of this link. At \(B=1\) there are exactly \(k\) components. The new sheet over each old sheet lies in its component, and the first returns to the old sheets generate \(U,V\). At general \(B\), the moves \(U\) and \(V\) still act on the old block, and extra moves may join components. The Euler sum is
\[
         \chi_B=c(U)+c(B)+c(V)+c(BD)-2e
               =\chi_1-\delta,\qquad
         \delta=e+c(D)-c(B)-c(BD)\ge0 .
\]
Nonnegativity is the triangle inequality for transposition distance. For a sphere, \(\chi_B=2k_B\), and always \(\chi_1\le 2k\). Thus \(\delta\le2(k-k_B)\).

In particular when \(k=1\), every successful \(B\) has \(\delta=0\). It is a geodesic permutation from the identity to \(D^{-1}\). Its cycles preserve each cycle of \(D\) and are noncrossing there in the inverse cyclic order. To see the separation into cycles, concatenate shortest transposition words from \(1\) to \(B\) and from \(B\) to \(D^{-1}\). Every step of the resulting shortest word merges two cycles, so it only merges within a final cycle. The number of candidates is the product of the Catalan numbers of the cycle lengths of \(D\), at most \(4^e\).

More generally, fix a full cycle \(F\) obtained by joining the cycles of \(D\) with \(c(D)-1\) transpositions. Then
\[
      e+1-c(B)-c(BF)\le\delta\le 2(k-1).
\]
The first inequality uses \(c(BD)-c(BF)\le c(D)-1\). In the original face order the preceding section bounded the genus by \(h\). In each of the two orders \(F\) it is bounded by the corresponding \(k-1\). Hence for a fixed \(A\) at most \(\exp(O(e))(4s)!\) choices of \(B\) can give spheres, where
\[
            s=\min\{h,\ o(A^{-1}R,V)-1,\ o(A,V)-1\}.
\]
Indeed for any one fixed full cycle the number of permutations of genus at most \(s\) has this bound. Deleting a spanning tree in the corresponding one-face map leaves \(2g\) edges whose \(4g\) ends are restored from corner positions and a pairing. The fixed face cycle fixes the labels up to a root choice. [Counting proof](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation)

Consequently obtaining \(\exp(e f(e))\) successful choices of the second layer over **one** first-layer registration with \(f(e)\to\infty\) requires \(s=\Omega(e f(e)/\log e)\), since \(s\le e\). The threshold applies separately to the cycle rank and both component counts.

## An actual rescued crossing

In zero-based image-list notation take
\[
 R=(0,2,1,6,5,4,3),\quad V=(1,3,2,0,6,5,4),\quad A=(3,2,5,4,0,6,1).
\]
The fixed active block has \(h=2\). Both shore graphs are trees. Running independent sphere recognition on every one of the \(7!=5{,}040\) choices of \(B\) gives

| \(g_C(B)\) | Candidates | Spheres at \(A=1\) | Spheres at the displayed \(A\) |
|---:|---:|---:|---:|
|0|429|429|4|
|1|2,310|0|1|
|2|2,121|0|0|
|3|180|0|0|

The five spheres at the displayed \(A\) have five different unoriented Regina isomorphism signatures. The unique positive-genus winner has \(B=(6,1,2,3,4,0,5)\), the three-cycle \((0\ 6\ 5)\). It has five cycles and \(BC\) has one, hence \(g_C(B)=1\). The shifted 013 submap on the old sheets is connected, and its new face permutation is \(D=(0\ 1\ 5\ 3\ 6)(2\ 4)\). The rescued three-cycle is noncrossing in the inverse order of the five-cycle. Thus this crossing detects a change of face order, with an exponential ceiling for this slice.

Here is a certificate of spherehood directly in the four positive-word families, using labels 0 through 6 on the old block and 7 through 13 on the new one. The \(T'\)-singletons kill \(8,9,10,11\). The \(T'V'\) word \((3,10)\) and the \(T'R'^{-1}\) singleton \((2)\) then kill 3 and 2. Among the reduced relators are
\[
(1,5),\ (0,1,5),\ (0,4),\ (0,13),\ (1,4),\ (5,7),\ (4,6),\ (6,12).
\]
The first two imply that generator 0 vanishes. The others successively kill \(4,13,1,5,7,6,12\). This establishes triviality in the full group and certifies the crossing sphere independently of Regina. The [census and certificate verifier](verify_crossing_sphere_on_second_block.py) calculates the genera and checks recognition on both complete slices.
