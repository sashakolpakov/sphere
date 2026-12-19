# Exact matching count over the fourteen-site cyclic action

The two extensions in [the long-circuit construction](long-alternating-circuits-by-cyclic-lifts.md) exhaust the numerical solutions with their fixed set. This holds even if a matching may mix the fourteen types and send different copies of the same type to different types. In particular the linear comparison defect in that example coexists with exactly two passing extensions on the prescribed support.

More generally let \(s\) be any permutation of a nonempty finite index set \(I\), and write \(u_i\) for site \(u\) in copy \(i\). Use functions composed rightmost first. Within each copy put
\[
 Z=(0\,1\,2)(3\,4\,5)(6\,7\,8)(9\,10\,11)(12\,13).
\]
Let \(Y\) exchange \(0_i\) and \(5_{s i}\), and within each copy take its other pairs to be \((1,4),(2,13),(3,7),(8,10),(9,11)\). There are exactly \(2^{c(s)}\) involutions \(M\) such that
\[
             M Z M=Y M Z,\qquad
             \operatorname{Fix}M=\{0_i,3_i:i\in I\}.
\]
Here \(c(s)\) counts all cycles, including fixed points. Each cycle of \(s\) independently takes the entire first or second matching of the long-circuit construction with its prescribed copy shifts.

## The forced sets

The equation says that \(MZ\) conjugates \(M\) to \(Y\). In particular it sends each matched pair to a \(Y\) pair and the fixed set onto the fixed set. Write \(U=\{1_i,4_i\}\), \(V=\{6_i,12_i\}\), and \(E=\{8_i,13_i\}\), with \(i\) ranging throughout \(I\). Then \(Z\operatorname{Fix}M=U\) and \(\operatorname{Fix}Y=V\), so \(M\) exchanges \(U,V\). Denote its bijection from \(V\) to \(U\) by \(F\).

The equivalent identity \(M Y M=Z M Z^{-1}\) gives \(M(E)=E\): on an input in \(V\) its left side lies in \(V\) because \(Y\) preserves \(U\), and \(Z^{-1}V=E\). It follows that \(M\) preserves the six remaining types. Name them
\[
              (a,b,c)=(2,5,7),\qquad (d,e,f)=(9,10,11).
\]
Evaluating \(M Y M=Z M Z^{-1}\) at \(0_i,3_i\) gives
\[
               M b_{s i}=Z M a_i,\qquad M c_i=Z M b_i.
\]
Hence \(M a_{s^{-1}i},M b_i,M c_i\) are three successive \(Z\)-images, all among the six remaining types. Each of \(a,b,c\) immediately leaves these types under \(Z\). The three images must therefore run once around the \((d,e,f)\) cycle of a single copy. In particular \(M\) exchanges the two triples of types. Write \(G=M|_{\{a_i,b_i,c_i\}}\), and write \(Z_R\) for \(Z\) on the right-hand types \(d,e,f\). Then
\[
      G^{-1} Z_R G = \prod_{i\in I}(a_{s^{-1}i}\,b_i\,c_i).
\]
The original matching equation at \(c_i\) now gives \(a_{s^{-1}i}=M Z M c_i=Y M 8_i\). Thus \(M8_i=13_{s^{-1}i}\). This pair is sent by \(MZ\) to the pair \(F6_i,F12_{s^{-1}i}\) of \(Y\), so those two images are \(1_j,4_j\) in some order for a single \(j\).

## Two local choices and their compatibility

Write \(\ell(1_j)=a_j,\ \ell(4_j)=b_j\). Sending the pairs at \(6_i\) and \(12_i\) through \(MZ\) gives, respectively,
\[
       G\ell(F6_i)=Y G c_i,\qquad
       G\ell(F12_i)= e_{s i}.
\]
Indeed \(Z6_i=c_i\), while \(M Z12_i=M13_i=8_{s i}\) and \(Y8_{s i}=e_{s i}\).

Since the first left side lies on the right-hand types, \(G c_i\) is either \(d\) or \(f\) in its copy. There \(Y\) pairs \(d,f\). The preimage of its partner under \(G\) must belong to the same left triple as \(c_i\), hence is either \(a_{s^{-1}i}\) or \(b_i\). The only possibilities are
\[
  F6_i=1_{s^{-1}i}\quad\text{or}\quad F6_i=4_i.
\]
Let \(\tau_i=1\) in the first case and zero in the second. The source pairs \(\{6_i,12_{s^{-1}i}\}\) map bijectively onto the target pairs \(\{1_j,4_j\}\). The number of source pairs mapping to the target at \(j\) is \((1-\tau_j)+\tau_{s j}\). Thus \(\tau_{s j}=\tau_j\), including on a singleton orbit where the two options still use different types.

Within each orbit the following table lists all forced values. The last three columns are the images of one oriented left triple.

| Choice | \(F6_i\) | \(F12_i\) | \(G a_{s^{-1}i}\) | \(G b_i\) | \(G c_i\) |
|---|---|---|---|---|---|
| \(\tau=1\) | \(1_{s^{-1}i}\) | \(4_i\) | \(d_{s i}\) | \(e_{s i}\) | \(f_{s i}\) |
| \(\tau=0\) | \(4_i\) | \(1_{s i}\) | \(e_{s^{-1}i}\) | \(f_{s^{-1}i}\) | \(d_{s^{-1}i}\) |

For the first row the equation at \(12_i\) fixes \(G b_i=e_{s i}\). For the second it fixes \(G a_{s i}=e_{s i}\), hence \(G a_{s^{-1}i}=e_{s^{-1}i}\). The cyclic order of \(Z_R\) determines the other two entries in either row. Together with the forced matching on \(E\) and the fixed sites, the table determines \(M\) everywhere.

Conversely these tables on each orbit are the two explicit lifted solutions from [the cyclic construction](long-alternating-circuits-by-cyclic-lifts.md#one-cyclic-coefficient-action-for-both-extensions), with \(s\) as its unit shift. That verification works for every orbit length, and operations on distinct orbits are disjoint. The two possibilities differ at \(6_i\) even on an orbit of length one, proving the exact count. The same construction proves triviality of the signed group on each orbit.

## The four markers

Take the cyclic case and insert the four markers after \(0_0\) in its \(Z\) cycle as in the symmetric construction. Prescribe the enlarged fixed set consisting of the old fixed sites and all four markers. Write \(Z_0\) for the old permutation extended by four fixed points, and \(X=(0_0\,m_1\,m_2\,m_3\,m_4)\). The new permutation is \(Z_+=Z_0 X\). Every candidate fixes all five entries of \(X\), so
\[
                    Z_+ M Z_+^{-1}= Z_0 M Z_0^{-1}.
\]
The other side \(M Y M\) also fixes the new sites. Thus restriction and extension by fixed points give inverse bijections between candidate solutions before and after the insertion. For the prescribed full symmetric action at \(14p+4\), \(p>3\) prime, exactly the same two extensions pass on this fixed set.
