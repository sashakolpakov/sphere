# The opposite full return on the odd reversing-layer clock

Let \(L\ge3\) be odd. In the [odd reversing-layer clock](arbitrary-three-cycle-choices-with-planar-two-registers.md#complete-finite-classification-when-the-second-return-is-trivial) the two station words are
\[
                  w=s c^{-1}s^{-1}c^{-1},\qquad
                  r=c s^{-L}c^{-1}s^{-L}.
\]
Consider the endpoint where \(w\) fixes all \(d\) stations and \(r\) is full. **Every such action gives a finite native group of order \(8Ld\)**. The possible groups, distinguished by their abelianizations, are
\[
                 Q_{8E}\times C_{LA},\qquad
                 AE=d,\qquad \gcd(E,AL)=1.
\]
Here \(d\) must be odd, and \(Q_{8E}\) denotes the binary dihedral group of order \(8E\). For every odd \(d\) there are exactly \(2^{\omega(d)-\omega(\gcd(d,L))}\) simultaneous conjugacy classes of these station actions. The opposite endpoint with \(w\) full and \(r\) fixing all stations has finite native group only at \(d=1\). [Odd-layer stabilizer presentation](arbitrary-three-cycle-choices-with-planar-two-registers.md#complete-finite-classification-when-the-second-return-is-trivial)

## Station subgroups and fullness

The outer-layer Schreier tree identifies all reversing arrows by the \(L-1\) stationary rows. The remaining branch \(w=1\) supplies its relation at every station, giving the Klein bottle mother
\[
                    B=\langle s,c\mid scs^{-1}=c^{-1}\rangle.
\]
The other return becomes \(r=c^2s^{-2L}\) because \(L\) is odd. The first visible permutation fixes every packet, and the second traverses all layers and has full return \(r\) on layer zero. Thus the original page is full and planar. The native group at a station with stabilizer \(H\) is exactly \(H/\langle\!\langle r^d\rangle\!\rangle_H\). All choices of start on the sole nontrivial circuit are cyclic conjugates. The permutation \(r\) is even, giving the parity of \(d\).

Project \(B\) onto \(\mathbb Z\) by the exponent of \(s\). Let \(E\) be the index of the image of \(H\), and write \(H\cap\langle c\rangle=\langle c^A\rangle\). Then \(AE=d\) and for some \(t\bmod A\)
\[
          H=\langle x=c^A,\ y=c^t s^E\mid yxy^{-1}=x^{-1}\rangle.
\]
Indeed the parity of \(E\) makes \(y\) act by inversion, and the unique forms \(x^i y^j\) follow by projecting to \(\mathbb Z\) and then using the cyclic kernel. Conjugating by \(c^k\) replaces \(t\) by \(t+2k\), so all \(t\) give conjugate subgroups since \(A\) is odd.

The power \(r^k=c^{2k}s^{-2Lk}\) lies in \(H\) precisely when \(A\mid k\) and \(E\mid Lk\). In fact if \(E\mid 2Lk\), the necessary power of \(y\) is even and has no \(c\)-component. The orbit length of a station under \(r\) is therefore \(\operatorname{lcm}(A,E/\gcd(E,L))\). It equals the full degree \(AE\) precisely under the displayed coprimality condition. Conversely every such subgroup gives a full station action. Thus each prime power dividing \(d\) must go entirely to \(A\) or \(E\), and those whose primes divide \(L\) must go to \(A\). This gives the exact class count.

## Native groups

In the stabilizer the only further row is \(x^{2E}=y^{2LA}\). Conjugating by \(y\) gives \(x^{4E}=1\). Normal forms with \(0\le i<4E\) and \(0\le j<2LA\) now bound the order by \(8Ld\). Take generators \(q,j\) of \(Q_{8E}\) with \(q\) of order \(4E\), \(j^2=q^{2E}\), and \(jqj^{-1}=q^{-1}\). For a generator \(g\) of \(C_{LA}\), send \(x\) to \((q,1)\) and \(y\) to \((j,g)\). The row holds since \(LA\) is odd. The images generate both factors since \(y^4\) generates the cyclic factor. This attains the order bound, proving the isomorphism. Its abelianization has order \(4LA\) and recovers \(A\) at fixed \(L,d\).

This counts finite native fillings of the odd-layer clock. Its exact dependence on \(d\) is subexponential. The same Klein subgroup arithmetic on a different cell produces groups \(Q_{8E}\times C_{7A}\). [Order-56 two-face construction](two-branch-faces-on-the-order-56-quaternion-cell.md)
