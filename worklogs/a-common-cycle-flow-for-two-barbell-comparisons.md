# A common cycle flow for two barbell comparisons

In the two-clock paired-edge construction the first Betti number bounds both the genus of two registered permutation maps and the number of redundant joins between their components. This holds for unequal gate permutations and over every field. [Native equations and six face defects](two-barbell-returns-on-the-same-sheet-heights.md)

Write \(X,J\) for the clocks, \(Y,Y'\) for the gates and \(W=Y^{-1}Y'\), all on \(d\) sites. For a family of permutations write \(c(\cdot)\) for its number of joint orbits. Define
\[
 V=XY^{-1}XYX^{-1},\quad A=J(Y')^{-1}JY'J^{-1},\quad
 P=(V,A),\quad T=(Y,Y'),\quad C=(V,A,Y,Y').
\]
The genera \(g(P),g(T)\) sum the genera of the oriented bipartite maps whose rotations are the first permutation and the inverse of the second. Their face counts are \(c(AV^{-1}),c(W)\). Put
\[
 \ell_X=c(Y,V)-c(Y,X),\qquad \ell_J=c(Y',A)-c(Y',J).
\]
For a connected planar source the native group satisfies
\[
 \dim H^1(\Pi;F)\ \ge\ \ell_X+\ell_J-c(C)+1+g(P)+g(T),
 \qquad \ell_X+\ell_J\ge c(C)-1. \tag{1}
\]
Thus a sphere requires two planar registered maps and \(\ell_X+\ell_J=c(C)-1\). If one chooses trees joining the registered components inside each clock component, the resulting joins between \(C\)-components form a tree. The theorem allows permutation ambiguity inside a single clock component.

## The transpose of the native equations

Take the graph \(H_X=(Y,V)\) with one edge \(i\) from the \(Y\)-cycle of \(i\) to its \(V\)-cycle. Define \(B_X=(Y,X)\) similarly. The permutation \(XY^{-1}\) conjugates \(X\) to \(V\), giving a vertex bijection from \(H_X\) to \(B_X\) with the \(Y\)-vertices fixed. Map an oriented edge \(i\) of \(H_X\) to the path in \(B_X\)
\[
               f_X(i)= i\, (X^{-1}i)^{-1}\, (YX^{-1}i).
\]
The middle edge is traversed backwards. The path starts at the correct \(Y\)-vertex and ends at the \(X\)-vertex of \(YX^{-1}i\), as required. The image of an edge chain \(\beta\) has coefficient
\[
          (f_{X*}\beta)_j=\beta_j-\beta_{Xj}+\beta_{XY^{-1}j}. \tag{2}
\]
The native equation abelianizes to \(h_{Y^{-1}XYj}-h_{Y^{-1}Xj}-h_j=0\). Substituting \(h_i=\beta_{Yi}\) makes its left side the negative of (2) at \(Yj\). The second gate reads \(h'_i=h_{Wi}=\beta_{Y'i}\), so the same substitution converts its equations to \(f_{J*}\beta=0\) using \(Y',A\). In particular \(H^1(\Pi;F)\) is the simultaneous kernel of these two edge-chain maps on \(F^d\).

For a partition \(D\), let \(K_D\) consist of vectors summing to zero on each class. A bipartite incidence graph with the two vertex partitions \(D,E\) has cycle space \(K_D\cap K_E\). Write
\[
 Z_X=K_Y\cap K_V,\qquad Z_J=K_{Y'}\cap K_A .
\]
Here a permutation denotes its cycle partition and a family its joint orbit partition. The spaces sum into \(K_P\cap K_T\) since the respective individual cycle partitions refine these orbit partitions. Counting vertices, edges and components, using \(c(V)=c(X)\) and \(c(A)=c(J)\), gives
\[
 \dim H_1(B_X;F)=\dim Z_X-\ell_X,\qquad
 \dim H_1(B_J;F)=\dim Z_J-\ell_J.
\]

The six face defects for a connected planar source, with \(\delta(S)=d-c(S)\), satisfy
\[
 \delta(V)+\delta(A)+\delta(AV^{-1})+
 \delta(Y)+\delta(Y')+\delta(W)=2(d-1).
\]
Indeed the long-face permutation is conjugate to \(AV^{-1}\) by the factorization in the native equations. Applying Euler's formula to the first three and the last three terms separately gives \(c(P)+c(T)=d+1+g(P)+g(T)\). Hence
\[
 \dim(K_P\cap K_T)=d-c(P)-c(T)+c(C)=c(C)-1-g(P)-g(T).
\]
On \(Z_X\cap Z_J\) the two chain maps land in their respective cycle spaces. Subtracting the sum of the two target dimensions from the dimension of the intersection proves the first inequality in (1). For the second, start with the \(c(C)\) classes. Adjoining \(X\) can join at most \(\ell_X\), by adjoining a forest on the \((Y,V)\)-orbits, one tree per \((Y,X)\)-orbit. Adjoining \(J\) costs at most \(\ell_J\) joins. The connected source forces \(\langle X,J,Y,Y'\rangle\) transitive. Equality for a sphere also gives \(Z_X+Z_J=K_P\cap K_T\) and an isomorphism
\[
    (f_{X*},f_{J*}): Z_X\cap Z_J\longrightarrow H_1(B_X;F)\oplus H_1(B_J;F).
\]
The native claim (1) assumes a connected source. For \(o\) separate planar source components the face-defect sum is \(2(d-o)\), and replacing the components by cones or installing connectors requires its own group bookkeeping.

## A five-role family with arbitrary orders

Take \(Y=(0\,1\,4\,2)\) separately at each of \(k\) copies of five roles, fixing role 3. For any cell permutation \(\sigma\), let \(X_\sigma\) exchange \(0_i\) with \(1_{\sigma i}\), and \(2_i\) with \(3_{\sigma^2 i}\), and fix \(4_i\). Substitution gives \(V=(1\,3)(2\,4)\) at every cell, independently of \(\sigma\). The two clocks can therefore be given independently chosen cell permutations, with prescribed \(V=A\) and \(Y=Y'\).

The two edges \(2_i,4_i\) have the same endpoints in \(H_X=H_J\). Give them coefficients \(+1,-1\) and all other edges zero. In (2) their contributions cancel identically for every cell permutation. Thus the displayed common height equations have at least \(k\) independent characters for any two orders. Each change to a bounded number of rows can remove at most that many independent characters. In this raw example the contracted source also has the fixed sites \(4_i\). More generally, whenever both clocks lift the same visible cycle to a chain of degree zero in unicyclic clock incidence graphs, (2) makes its coefficients a common character.

[Executable checks](verify_two_clock_cycle_flows.py)
