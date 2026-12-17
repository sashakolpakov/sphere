# A trivial face-potential quotient on factorially many bounded secondary rims

Fix an odd \(d\ge3\) and let \(h\) tend to infinity through odd integers. Write \(k=dh\). In the [shifted prism construction](a-bounded-face-potential-quotient-on-factorially-many-shifted-rims.md) let \(\rho\) have \(h\) disjoint cycles of length \(d\) on the \(k\) opening addresses, another \(h\) such cycles on the \(k\) closing addresses, and \(k\) fixed dummy addresses. Let \(\pi\) be any bijection between the openings and closings. At every opening \(i\) make the cycle \((i,\pi i,l_i)\) of \(\tau\), where \(l_i\) is a private dummy. Use phase one on the \(A_i\) slots of the openings alone. Require \(\delta=\rho\tau\) to be a single cycle. All secondary rim faces have length \(d\) or one.

For \(3\nmid d\), the group resulting from imposing all face-potential equations is **trivial**. For \(3\mid d\) it is a quotient of \(C_3\). For fixed \(d\), the log count of simultaneous-conjugacy classes satisfying the full-contour condition is at least
\[
                     (1-2/d)k\log k-O_d(k).
\]
The smallest size giving a trivial comparison group is \(d=5\). Realizing enough of its equations by disjoint native returns is a separate step. In particular this is a count of permutation registrations with the indicated group quotient.

## Local group calculation

There is one main rim and one secondary rim per cycle of \(\rho\). Gauge one \(b_s\) to one in each secondary component: its paired sites join that component to the main one. Set the upper main potential to one and let \(T\) be the lower main potential. Give each opening or closing component \(O\) its own upper potential \(E_O\), and write \(e_s=E_O b_s\) for \(s\in O\). The facet equations in the shifted-rim calculation are local and continue to give
\[
 z_i^3=1,\quad [T,z_i]=1,\quad e_i=z_i^{-1},\qquad
 e_{\rho i}=z_i T,\qquad e_{\rho(\pi i)}=e_{\pi i}z_i T.
\]
Explicitly the common relations are \(d_{l_i}=z_i\), \(d_i=z_i^{-1}\), \(d_{\pi i}=T\), \(T=c_{\rho^{-1}s}b_s\), and \(e_{\rho s}=e_s d_{\tau^{-1}s}^{-1}T\). The three shifted \(A_i\) arrows give \(a_i=Tz_i^{-2}\), \(e_i=z_i^2\), \(e_{\rho i}=a_i\). Substituting in the transport law at \(i\) gives \(z_i^3=1\). These use only the common main potentials and the single \(E_O\) for the cycle being followed. Independent bases for connected components of the face graph introduce no group letters.

On an opening cycle the recurrence \(z_{\rho i}=T^{-1}z_i^{-1}\) is an involution on the values. Its odd period gives \(z_i^2=T^{-1}\). Since \(z_i^3=1\), this says \(z_i=T\), so \(T^3=1\). Every closing step has \(e_{\rho j}=e_j T^2\). Its \(d\)-cycle therefore gives \(T^{2d}=1\). Transport away from the gauged \(b=1\) recovers every \(b_s=E_O^{-1}e_s\) as a power of \(T\), without equating the different \(E_O\). Indeed \(E_O\) equals the initial \(e\) at that root, and only the right increments enter the resulting \(b\)'s. The components of length one are already gauged. The displayed middle- and end-arrow equations recover all \(c,d\) as powers of \(T\); unshifted \(a_s=d_s d_{\tau s}\) and the shifted formula recover every \(a\). Thus the group is cyclic of order dividing \(\gcd(3,2d)\), even with the old primary return rows omitted.

In the case \(3\nmid d\) this also proves an integral statement about the old group before any cap. Let \(W\) be the compact orientable truncation of the original face gluing. Graph cycles in the link ribbon read the entire image of its fundamental group, since the remaining link cells are disks. Vanishing of the full face-potential quotient implies that \(H_1(\partial W;\mathbb Z)\to H_1(W;\mathbb Z)\) is onto. Thus \(H_1(W,\partial W;\mathbb Z)\) injects into \(H_0(\partial W;\mathbb Z)\). Duality identifies it with \(H^2(W;\mathbb Z)\), so the universal coefficient theorem implies that \(H_1(W;\mathbb Z)\) is torsion-free.

## Count of full contours

Let \(C,D\) denote the restrictions of \(\rho\) to openings and closings respectively. Removing the dummy positions from \(\rho\tau\) gives a permutation exchanging the two shores, whose square on the openings is \(C\pi^{-1}D\pi\). Its being one cycle on the full set is equivalent to this square being a \(k\)-cycle. For a uniform bijection let \(p_h\) be that probability. For the standard \((k-1)\)-dimensional permutation representation the exterior powers have irreducible hook characters \(\chi_r\) of degrees \(\binom{k-1}{r}\). The full-cycle indicator is \(k^{-1}\det(1-s)\) on this representation. Taking the conjugacy average gives the exact identity
\[
 k p_h=\sum_{r=0}^{k-1}(-1)^r\frac{\chi_r(C)^2}{\binom{k-1}{r}} .
\]
The coefficients of \(\det(1+xC)=(1+x^d)^h/(1+x)\) give \(|\chi_r(C)|=\binom{h-1}{\lfloor r/d\rfloor}\). Both endpoint terms are one because \(k\) is odd. Write \(r=du+v\), \(0\le v<d\). Splitting the \(k-1\) positions into \(d\) banks of \(h-1\) and a bank of \(d-1\) yields
\[
    \binom{k-1}{r}\ge \binom{h-1}{u}^d\binom{d-1}{v} .
\]
For \(1\le u\le h-2\), the absolute contribution summed over \(r\) is \(O_d(1/h)\), by \(d\ge3\) and \(\sum_{u=1}^{h-2}\binom{h-1}{u}^{-1}=O(1/h)\). The remaining non-endpoint terms have \(u=0\) or \(h-1\), hence numerator one and denominator at least \(k-1\). Consequently \(p_h=(2+O_d(1/h))/k\). At most \((d^hh!)^2\) relabelings preserve the two prescribed cycle systems; the dummy partner of every opening is already determined. The quotient of \(p_h k!\) by this number gives the stated entropy by Stirling's formula. Marking the three address roles costs at most exponential in the degree when forgetting them.

There is a second asymptotic in this formula. Set \(h=1\) and let \(d=k\) increase through odd integers coprime to three. There are now just two nonsingleton secondary rims. All hook values have absolute value one. Substituting \(1/(k\binom{k-1}{r})=\int_0^1x^r(1-x)^{k-1-r}\,dx\) and summing the finite geometric progression gives
\[
    p_1=\int_0^1 ((1-x)^k+x^k)\,dx=2/(k+1).
\]
The simultaneous class count is at least \(2k!/((k+1)k^2)\). In the bounded-width case \(d=5\) the coefficient of \(k\log k\) is \(3/5\). In both cases the all-face quotient is trivial. The [checker](verify_bounded_secondary_rim_potentials.py) tests the actual nonabelian potential presentations without primary rows and compares exact contour probabilities to direct enumeration.

## Exact old link components

The original corner ribbon on \(F=ba,q=a^{-1}p\) has one component of genus \(2k-h\) and \(k+h\) spheres. To see the components write \(U_M,L_M\) for the main pole disks and \(U_O,L_O\) for a secondary pair. From the three unshifted roles \(B_s,C_s,D_s\), the upper main disk meets all squares of types \(B,D\); the lower main disk meets every square of types \(B,C\). Their common \(B\) neighbors connect the two main poles. The remaining \(A_s\) squares on an opening cycle meet both its own secondary poles and the main component: the shifted role joins \(U_M\) to \(A_{\rho s}\) and \(A_s\) to \(L_M\). On each other \(\rho\)-cycle of length \(t\) the \(A_s\) squares instead join their two secondary poles and their neighbors \(A_{\rho s}\). This component is the suspended \(t\)-gon with its plane rotation. At each square the two neighbor directions alternate with the two poles, and the upper and lower pole orders on the cycle are opposite. This description includes the length-one dummy cycles with a loop.

There are \(14k+2+4h\) vertex disks and \(36k\) edge bands in total. In the unshifted diagram there are \(24k\) oriented triangular faces. Each shift joins three distinct faces into one in each orientation, and different shifts use disjoint old rows: all the affected rows contain just one opening letter \(a_i\). The new count is \(20k\). The sum of the genera is therefore \(2k-h\), all on the main component. When \(3\nmid d\), the old truncation after filling spherical boundaries is an integral homology handlebody of this genus: the boundary map on first homology is onto as proved above, and its rational rank is half the boundary rank by duality.
