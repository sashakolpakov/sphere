# Two prescribed reflections leave one permutation in the exact wreath sphere count

For prime \(p\equiv3\pmod4\), use the numerical clock \(t:j\mapsto j+1\) on \(\mathbb Z/p\). Fix both
\[
                C(j)=-j,\qquad T(j)=-j-1=Ct(j).
\]
Each has one fixed site and \((p-1)/2\) transpositions. The sole moving permutation is \(A\); set \(B=ATA^{-1}\). Then \(C^{-1}A^{-1}BA=t\) identically. Let \(E_p\) count the named \(A\)'s in the [exact wreath test](one-parity-constrained-wreath-group-for-the-full-sphere-count.md) for which the filled stabilizer is trivial, the doubled image is the full equal-sign group \(W_p\), and \(A((p-1)/2)=0\). One may further require that the cycle of \(A\) through zero have length three, all its other cycles having even lengths prime to three. The following bounds hold with this further restriction as well.

Let \(P(N)\) be the least prime congruent to three modulo four greater than \(64N+11\). Then
\[
              S_N\le\exp(O(N))E_{P(N)},\qquad E_p\le48 S_{2p}.
\]
Here \(P(N)=O(N)\) by the prime number theorem in the fixed arithmetic progression; doubling the threshold interval supplies a prime for all sufficiently large \(N\). [Prime number theorem in arithmetic progressions](https://kskedlaya.org/ant/chap-primes-in-ap.html)

## Preparing the four-colour input

Write its matchings after reference normalization as \((I,L,M,N_1)\), with \(s\) indices. The circuit \(v=L^{-1}N_1M\) follows four alternating colours \(m,0,n,l\). Each chamber has two turn phases, using disjoint pairs of colours. The [two-site chamber substitution](two-variable-colours-over-two-pure-triple-slots-encode-every-sphere.md#joining-all-circuits-before-doubling) therefore can exchange both phases at any chamber. The visit incidence of all circuits and chambers is connected, since every colour edge is used. At most \(s-1\) disjoint chamber replacements join all circuits into one, preserving the native group. Marking their centres reverses the operation in linearly many bits.

Begin with the rank-flag table on \(12N\) indices, assigning \(L\) the rank-zero/one comparison, which has three-cycles. Under a chamber patch, the two-colour circuit for the reference and \(L\) either acquires one site, or is unchanged with a new separate fixed site. A nontrivial cycle persists. After joining \(v\), we have at most \(24N-1\) indices. Choose \(i_0\) on a nontrivial \(L\)-cycle.

For a fresh site fixing \(L\), insert it simultaneously into the two arrows of \(M,N_1\) with target \(i_0\). This is exactly the white chamber substitution with the reference and \(L\) in one part, \(M,N_1\) in the other. Repeat four times. The fresh sites form a common chain \(x_1,x_2,x_3,x_4,i_0\) after the old incoming arrows, with all four \(x_j\) fixed by \(L\). An even chain keeps \(v\) full. The old \(M\)-arrival gets its own continuation after traversing the even-indexed sites in its expanded \(v\)-arrow. The old \(N_1\)-arrival gets its continuation via the odd-indexed sites. If these two arrivals occurred in a single old \(v\)-arrow, the two subpaths concatenate. In particular all new sites are used, and the old cyclic order survives.

Every \(x_j\) is fixed by \(N_1^{-1}M\). For each cycle of that comparison whose length is divisible by three, insert one site into an \(M\)-arrow on that cycle, fixing the other matchings there. This single-arrow melon stretches precisely the designated comparison cycle and an arrow of \(v\), in which \(M\) occurs once. The number of sites now is at most \((24N+3)+\lfloor(24N+3)/3\rfloor=32N+4\). For \(p=P(N)\) the target \(h=(p-1)/2\) is at least this large. Put all remaining sites as \(M\)-only arrow insertions at \(x_1,x_2\), choosing the two increments to sum to the required amount and each to be zero or one modulo three. This is possible for every amount: give the second site one precisely for total residue two. Now all cycles of \(N_1^{-1}M\) have lengths prime to three. Still
\[
               Mx_4=N_1x_4=i_0,\qquad Lx_4=x_4,\qquad Li_0\ne i_0 .
\]
All single-arrow padding can be removed using one bitmap. The four common insertions can likewise be skipped in both rows at their marked sites.

## Doubling, opening one alternating polygon and obtaining the exact image

On two layers of \(h\) sites let \(d\) exchange layers, \(s=(L,L^{-1})\) and \(u=(M,N_1^{-1})\). The [two-slot group identity](two-variable-colours-over-two-pure-triple-slots-encode-every-sphere.md#exact-group) equates the six-return group of \((I,d,s,u)\) to the input group. Use \(d\) as the new reference and order the other three normalized matchings as
\[
                     A_0=du,\qquad B_0=d,\qquad C_0=ds .
\]
Both \(B_0,C_0\) are fixed-point-free involutions. Their required product \(C_0A_0^{-1}B_0A_0=dsu^{-1}du\) on layer zero is \(L^{-1}N_1M=v\), a full \(h\)-cycle. On layer one it is conjugate to the inverse, also because each component of the union of the two perfect matchings \(C_0\) and \(T_0=A_0^{-1}B_0A_0\) has two inverse product orbits. Each of these matchings exchanges layers. Thus their union is a single alternating polygon.

Let \(x=(x_4,0)\), \(y=(i_0,1)\). The move \(A_0\) exchanges \(x,y\). Insert one new site \(z\) into its arrow from \(x\) to \(y\), letting \(B_0,C_0\) fix \(z\). Denote the result by \(A,B,C\). The new \(T=A^{-1}BA\) comes from \(T_0\) extended by the fixed \(z\), conjugated by \((x\ z)\): in the polygon its edge at \(x\) now ends at \(z\) instead. This opens a connected alternating path with endpoints \(x,z\), so \(w=CT\) is a full \(p\)-cycle. In its numerical order starting at \(z\), \(C\) fixes zero and conjugates \(w\) to \(w^{-1}\). Therefore \(C(j)=-j\), \(T(j)=-j-1\), and \(A((p-1)/2)=0\) since \(T\) fixes \(x\).

Each old \(A_0\)-cycle had length twice a cycle length of \(N_1^{-1}M\). Therefore only the new cycle \((x,z,y)\) has length divisible by three. An appropriate power of \(A\) is a single three-cycle. The row group is primitive by the full prime clock, and contains \(A_p\) by the conjugate-three-cycle argument. Both \(B,C\) are odd because \(p\equiv3\pmod4\), so the group is \(S_p\).

The equal-sign block kernel in the final wreath doubling projects onto both symmetric groups. The only alternative to the full kernel is a graph of an inner automorphism, by the [subdirect product proof](one-parity-constrained-wreath-group-for-the-full-sphere-count.md#the-exact-imprimitive-image). Here \(B,C\) have the same cycle type. However an inducing permutation \(g\) would interchange \(B,C\), invert \(A\), and thus fix their common unique fixed site \(z\). It would exchange \(A^{-1}z=x\) with \(Az=y\). This is impossible: the joint \(B,C\)-orbits of the old sites have twice their \(L\)-orbit lengths, since \(B_0C_0=s\) and \(B_0=d\). Their sizes at \(x,y\) are two and strictly larger than two. Interchanging \(B,C\) preserves these sizes. This proves the exact \(W_p\) claim.

For recovery, delete \(z\) from the cycle of \(A\) and remove its fixed \(B,C\) actions. Before the opening all three moves exchange the original two layers. Their joint graph is connected since the two old full product orbits are exchanged by \(B_0\), so the bipartition is unique up to reversal. Then \(B_0=d\) identifies layers and the displayed formulas recover \(L,M,N_1\) up to simultaneous renaming. The padding bitmaps and old chamber-centre marks recover the original flag table at exponential loss. Conversely each success yields the undoubled four-colour sphere with \(2p\) tetrahedra. Its colours and black shore have at most 48 readings. The unique fixed point of \(C\) determines the clock origin, so no sheet factor remains.

## An exponential stock with one triple and all remaining cycles transpositions

For any sufficiently large prime \(p\equiv3\pmod4\), put \(b=(p-5)/2\). Take \(L\) the numerical full \(b\)-cycle and let \(M=N_1\) be any noncrossing partial matching on it, viewed as an involution with fixed sites. The duplicate matching rows identify their two sets of moves. The remaining three-colour table \((I,L,M)\) gives a sphere as a two-dimensional map: its three bicolour counts sum to \(b+2\) by noncrossing, and it is connected. Thus the original filled group is trivial and \(v=L^{-1}\) is full.

Use just two common target insertions at \(i_0=0\). They preserve the full clock, fix the two new sites under \(L\), and keep \(M=N_1\). There is no other padding. The same doubling and opening at the last new site give the prescribed reflections and exact group. All old \(A_0\)-cycles now have length two, so \(A\) consists of one triple and transpositions. Before the doubling, the two added sites are intrinsically the fixed sites of \(L\); skip them in all successor lists to recover the partial matching. There are at most two layer choices and \(b\) original numerical origins. Consequently this cycle type alone gives
\[
                 E_p\ge \frac{\operatorname{Motzkin}_b}{2b}.
\]
The Motzkin number counts noncrossing partial matchings by the usual first-site recursion, so this is exponential in \(p\). The unrestricted reduction permits additional even cycle lengths of \(A\). Neither proof controls the success fraction across all its permitted mixed lengths.

[Finite word, fixed-reflection, cycle-length, homology and padding checks](verify_fixed_reflection_wreath_sphere_reduction.py)

## Four explicit return families with a numerical spanning path

For any moving permutation \(A\) in the fixed-reflection test, set \(F=A^{-1}CA\) and let \(X_i\) denote the directed \(A\)-edge at site \(i\). The exact filled stabilizer is
\[
  \left\langle X_i\ \middle|\ W(A;X), W(TA;X), W(CA;X),
          W(FT;\ j\mapsto X_j^{-1}X_{Tj})\right\rangle .
\]
Here a cycle word is read in forward orbit order. This applies to arbitrary cycle lengths of \(A\).

In the four-colour Schreier graph contract the reference edges. Exchange the \(B\)-moves for \(T=A^{-1}BA\)-moves by the invertible path substitution through \(A\). The individual \(B\)-returns impose all \(T\)-returns. Together with the individual \(C\)-returns these equate the two directions on a transposition and kill each stationary loop. The transpositions of \(T,C\) form a spanning path, so their edge weights can all be set to one. The \(A\) and \(C^{-1}A\) returns read their positive \(X\)-words. The comparison \(B^{-1}A=AT\) uses the \(A\)-edge at \(Ti\), so changing the cycle index to \(Ti\) gives \(W(TA;X)\). For the remaining \(CB=CAT A^{-1}\) step start at \(i=Aj\). The negative \(A\)-edge is at \(j\) and the positive one at \(Tj\). The next \(j\)-index is \(FTj\), proving the formula.
