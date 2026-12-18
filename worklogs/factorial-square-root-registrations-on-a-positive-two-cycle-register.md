# Factorial square-root registrations on two commutator cycles

There is a nontriangular family with factorially many distinct registrations satisfying the exact positive commutator count at linear degree. Its remaining group is governed by one five-letter word per site in the numerical order. This particular orientation still has rational abelianization of rank at least \(n/4\).

## The unedited register

Let \(4\mid n\), \(r=2n\), \(g=12n+1\). On \(2g\) sites \(0_i,1_i\), with \(i\) taken modulo \(g\), let \(t\) exchange \(0_i,1_i\) and put
\[
                   v(0_i)=1_{i-1},\qquad v(1_i)=0_{i+1}.
\]
The positive rows are \(x_i x_{i+1}=1\). The group is \(C_2\) since \(g\) is odd. Let \(K=t^{-1}vtv^{-1}\). It advances by \(+2\) on phase 1 and by \(-2\) on phase 0, so \(c(K)=2=2g+2-2g\).

Use \(z\) as a coordinate on either phase, with old physical subscript \(2z\bmod g\). On the phase-1 cycle take the consecutive marked positions in each of \(r\) cells
\[
            A_h=6h,\quad C_h=6h+2,\quad B_h=6h+3
                 \qquad(0\le h<r).
\]
All symbols here are positions in the \(z\) coordinate. Let \(L\) be addition by one on the \(r\) cells and \(H=L^n\). For permutations \(p,s\) of the cells make one [four-site comparison](repairing-positive-returns-at-four-commutator-corners.md#comparing-different-old-columns) per cell \(h\), in order \(a,b\), with physical phase-1 cuts
\[
      i_h=2A_h+2,\qquad j_h=2C_{ph}+1,\qquad k_h=2B_{sh}+1 .
\]
Its \(\alpha,\beta_j,\beta_k\) corners are exactly \(A_h,C_{ph},B_{sh}\) on the phase-1 cycle. Name the opposite corners \(\bar A_h,\bar C_{ph},\bar B_{sh}\). In the physical subscripts the displacement from \(\beta\) to \(\delta\) is \(2\), and from \(\alpha\) to \(\gamma\) it is \(3\). Relative to the two other banks the barred \(A\)'s are therefore shifted by \(+1\) in the physical subscripts. In the \(z\) coordinate this shift is \(6n+1\). It puts \(\bar A_h\) in cell \(Hh\), before its \(C\) and \(B\) positions. In particular all six-corner sets are disjoint. The two marked cycles of \(K\) in their own directions read
\[
 \begin{array}{l}
 A_h\longmapsto C_h\longmapsto B_h\longmapsto A_{Lh},\\
 \bar A_h\longmapsto\bar B_{L^{-1}Hh},\quad
 \bar B_j\longmapsto\bar C_j,\quad
 \bar C_j\longmapsto\bar A_{Hj}.
 \end{array}
\]

## An exact four-term test

Write \(\lambda=sp^{-1}\). The required cycle count after the \(r\) comparisons is equivalent to
\[
 c(\lambda)+c(p)+c(Ls)+
            c\bigl(pH\lambda^{-1}L^{-1}Hs^{-1}\bigr)=2r+2. \tag{1}
\]
To verify it, first apply the comparison transpositions \((\bar B_{sh},\bar C_{ph})\). On the barred \(C\)'s their product with the old clock acts as \(\lambda\). On the remaining barred sites the return to the barred \(A\)'s is \(G=H\lambda^{-1}L^{-1}H\). Next apply all \((A_h,B_{sh},\bar A_h,C_{ph})\). First return to the unbarred sites, followed by the old clock there, acts on their three banks by \(Ls,\ pGs^{-1},\ p^{-1}\), respectively. No other circuits remain. Before the moves the two clocks had two cycles. The number of sites grows by \(4r\) and the number of rows by \(r\), giving the target \(2r+2\).

Write the cells as \(X_j=j,\ Y_j=n+j\). Take \(n/2\) consecutive numerical pairs and let \(T=(0\,1)(2\,3)\cdots(n-2\,\,n-1)\). For **every** square root \(\sigma^2=T\) set
\[
 \lambda(X_j)=Y_{\sigma j},\qquad
 \lambda(Y_j)=X_{\sigma^{-1}j},\qquad
 p=H\lambda H,\qquad s=\lambda p .
\]
The \(p,\lambda\) terms in (1) are both \(n\). The last term equals \(c(Ls)\), by cancellation and conjugacy. The permutation \(s\) acts by \(\sigma^{-2}=T\) on \(X\) and by \(\sigma^2=T\) on \(Y\). Write \(\ell=(0\,1\,\ldots\,n-1)\). Combining the two numerical \(\ell\)-cycles into \(L\) joins two separate cycles of the product, so \(c(Ls)=2c(\ell T)-1=n+1\). Here \(\ell T\) has one long cycle on the even indices and fixes the odd ones. This proves (1).

The \(n/2\) transpositions of \(T\) can be paired arbitrarily. Each pair gives two ways to form the four-cycle of \(\sigma\) on its four names. There are \((n/2-1)!!\,2^{n/4}\) registrations on \(32n+2\) sites. With the four new site types marked one recovers the original pair by bypassing the new sites. The two new two-cycles and the two sites inserted consecutively in an old row recover its \(j,k\) cuts. The old pair is transitive, so specifying one old site's name identifies its sheet labelling up to at most \(2g\) choices. In those names \(p\) recovers \(\sigma\). Discarding all the marks thus loses at most an exponential factor, leaving superexponentially many simultaneous conjugacy classes satisfying (1).

## The remaining nonabelian group

Each comparison changes \(W_{i_h}=x_{i_h}x_{i_h+1}\) to the equation
\[
                        W_{i_h}=u_{B_{sh}}u_{C_{ph}}^{-1},
\]
where the old column letters at \(B_h,C_h\) are \(x_{2B_h+2},x_{2C_h+2}\). Every other old \(W_i\) still equals 1. The two edited rows over \(j\) have ordinary subscripts \(12j+1\) for \(Y\) and \(12j+2\) for \(X\). Set \(y_j=x_{12j+3}\) and \(z_j=x_{12j+2}\). The unchanged rows give alternating inverses along each remaining string. Thus \(x_{12j+1}=\bar y_{j-1}\), where the bar is an inverse only at \(j=0\) because the numerical modulus is odd. Both column letters for \(X_j\) equal \(y_j^{-1}\); both for \(Y_j\) equal \(y_j\).

It follows that
\[
     \bar y_{j-1}z_j=y_{Tj}y_{\sigma j},\qquad
     z_jy_j=y_{Tj}^{-1}y_{\sigma^{-1}j}^{-1}.
\]
Eliminating \(z_j\) gives exactly
\[
       \bar y_{j-1}=y_{Tj}\,y_{\sigma j}\,y_j\,
                           y_{\sigma^{-1}j}\,y_{Tj}.          \tag{2}
\]
These are reversible eliminations. In a further quotient kill the product in descending \(\sigma\)-order around each four-cycle. Its rotations are all conjugate, so this takes one relator per four-cycle. Equation (2) now reduces to \(\bar y_{j-1}=y_{Tj}\). Without the one sign at the wrap these equalities leave \(c(\ell T)=n/2+1\) independent abelian generators. The wrap can cost at most one rational rank and the added four-cycle words cost at most \(n/4\) ranks. Thus even this further quotient has rational abelianization of rank at least \(n/4\). The factorial count here applies to the exact cycle test, before normal generation.
