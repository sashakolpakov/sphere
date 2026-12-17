# Long conjugates in the original natural symmetric sphere sum

On \(d\) sheets take \(a(i)=i-1\bmod d\) and \(b=(d-2\ d-1)\). In the original four-colour table with side matchings \(1,a,b,x\), the retained pair is the same \((a,b)\) for every \(x\in S_d\). It generates \(S_d\), and its common centralizer is trivial for \(d\ge3\). Its \(d!\) candidate conjugate pairs \((x^{-1}ax,x^{-1}bx)\) are distinct.

**Exactly \(\operatorname{Cat}_d\) candidates give spheres.** Among them, the number for which every word for \(x^{-1}ax\) in \(a,b\) uses at least \(c d^2/\log d\) copies of \(b\) has \(d\)-th root tending to 4, for an absolute \(c>0\). Arbitrary powers of \(a\) cost zero in this length measure. There are also exponentially many candidates requiring \(\Omega(d^2)\) copies. These are native natural-symmetric actions with \(2d\) tetrahedra. At fixed \(a,b\) an unmarked triangulation accounts for at most 48 partners, by propagation of the four corner colours and the choice of shore. This count is in the original [symmetric conjugate sum](a-two-colour-return-on-the-blocks-of-the-universal-mother.md).

## The sphere test and the length estimate

The connected three-colour residues on \(1,a,b\) and \(1,a,x\) are spheres exactly when \(b,x\) are each noncrossing on the \(a\)-circle, with cycles oriented as \(a\). Both include the same \(1,a\) disk because \(a\) is a full cycle. When both tests hold, their filled two-complexes have simply connected union; the remaining relators then preserve triviality. Conversely spherehood requires planar residues. Thus all noncrossing \(x\), independently of the fixed noncrossing \(b\), give precisely the \(\operatorname{Cat}_d\) successes. [Native two-residue proof](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

Let \(\rho\) denote distance on the cyclically ordered sites and put
\[
 E(u)=\min_z\sum_s\rho(u(s),s+z).
\]
A word containing \(\ell\) occurrences of \(b\), interspersed with arbitrary powers of \(a\), has \(E(u)\le 2\ell\). Move all the rotations to one end. Each conjugated \(b\) swaps a pair of cyclic neighbours, giving total displacement two. Total displacement from the identity is subadditive under composition. The final rotation is free in \(E\).

Take \(1\le k\le d/24\) and \(t=\lfloor d/2\rfloor\). For \(0\le i<k\) force the transposition of \(A_i=2i\) with \(C_i=t+k-1-i\) in \(x\), keeping \(B_i=2i+1\) fixed. Also fix the last \(k+1\) sites. Independently choose any noncrossing permutation on \([2k,t)\) and on \([t+k,d-k-1)\). The forced transpositions nest, the first interval is inside all of them, and the second is outside. All
\[
          \operatorname{Cat}_{t-2k}\operatorname{Cat}_{d-t-2k-1}
                  \ \ge\ 4^{d-4k-1}/d^{O(1)}
\]
choices are distinct successes.

For \(u=x^{-1}ax\) one has \(u(B_i)=C_i\), while \(a(B_i)=A_i\) has cyclic distance at least \(d/4\) from \(C_i\). On \(k\) of the last fixed sites \(u(s)=s-1\), since the immediately preceding site is fixed too. Relative to translation by \(-1\), changing the comparison translation to \(z\) can save at most \(k\,\rho(z,-1)\) on the \(B_i\), and costs exactly this much on those last \(k\) sites. Thus \(E(u)\ge kd/4\), and every word requires at least \(kd/8\) copies of \(b\). Taking \(k=\lfloor d/(24+\log d)\rfloor\) proves the full exponential rate by comparison with the exact upper count \(\operatorname{Cat}_d\). Fixed small positive \(k/d\) gives the quadratic length bound.

This computes the growth of successful long words under a particular fixed pair. The partners still have \(O(d)\)-bit noncrossing descriptions. For arbitrary sphere inputs a [separate imprimitive realization](one-sparse-fixed-pair-for-all-long-sphere-conjugates.md) transfers the full problem into long conjugates with a common pair independent of the two additional pages.

The same family has a long sum of individual Schreier paths for the conjugate arrows, even when each arrow uses its own shortest word. The undirected Schreier graph of \(a,b\) is the numerical cycle with a duplicate adjacent edge and loops. Thus on the \(k\) selected arrows alone the sum of shortest lengths from \(B_i\) to \(u(B_i)=C_i\) is at least \(kd/4-k\). The [checker](verify_long_wreath_conjugates.py) also runs direct sphere recognition on all 870 native tables for \(3\le d\le6\), giving successive counts 5, 14, 42, and 132, and checks the displacement inequalities on larger conjugates through \(d=384\).
