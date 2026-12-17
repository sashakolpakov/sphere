# Two adjacent shared sites in the natural symmetric sphere sum

For \(m\ge3,\ h\ge1,\ n=m+h\) fix
\[
 A=(0,1,\ldots,m-1),\qquad B=(0,m,m+1,\ldots,m+h-1,1).
\]
All \(n!\) third permutations are admitted to the sphere test. Each of the three retained differences has more than one cycle. In particular \(A^{-1}B\) has lengths \(h+1,m-1\). Write \(E_\ell(h)=\frac{\ell+1}{2h+\ell+1}\binom{2h+\ell+1}{h}\). The exact number of sphere connectors is
\[
 H_{m,h}=\sum_{s=2}^{m}
 \frac{s-1}{2m-s-1}\binom{2m-s-1}{m-s}
 \left(\operatorname{Cat}_{h+1}+(s-1)E_s(h)\right).
\]
If \(m\) is even and \(h\ge3\), these are all distinct natural \(S_n\) classes. Along \(h=m\) even, the count is asymptotic to \(4^{2m}/(2\pi m)\). This exceeds the Catalan completion count of a full-cycle retained pair at the same degree by a factor asymptotic to \(\sqrt{2m/\pi}\). The [integer counter](count_two_overlapping_retained_cycles.py) also computes the exact sign split in polynomial time.

## The face of the shared sites

Use the [face-partition formula](face-partitions-for-the-symmetric-conjugator-sum.md). On the \(m\) core sheets the black page is \(b=(0,1)\). All new stubs lie consecutively in the face of \(cb^{-1}\) containing 1. Call its number of white corners \(\ell\). A face with no new stubs has a unique extension.

Let \(T(x,t)\) count noncrossing partitions by size and number of blocks. Splitting at the block of the first site gives \(W=T-1=x(1+W)(t+W)\). For \(h\) consecutive stubs followed by \(\ell\) anchors the weighted extension count is
\[
        E_\ell(h,t)=[x^h]\,T(x,t)\big(1+(T(x,t)-1)/t\big)^\ell.
\]
A partition of the stubs is a sequence of outer blocks with their enclosed gaps. The single-component series is \(P=1-1/T\). Choose \(k\) outer blocks to attach to \(k\) of the \(\ell\) anchors. Their assignment is forced by order. The selected blocks lose their root factor \(t\), and the gaps between the selected components are arbitrary sequences. This gives \(\binom{\ell}{k} T^{k+1}(P/t)^k\). At \(t=1\) summing in \(k\) gives the coefficient of the ordinary Catalan series to power \(\ell+1\), hence \(E_\ell(h)\).

If 0 and 1 lie in the same core block of size \(s\), then \(c(0)=1\) so \(\ell=1\). There are \(s-1\) free intervals between successive block members, the remaining interval being empty by adjacency of 0 and 1. If they lie in different blocks, join the blocks along the boundary interval from 0 to 1. This produces the same type of single distinguished noncrossing block of some size \(s\). Conversely there are \(s-1\) cuts separating 0 and 1 into two noncrossing blocks, one per choice of the other cut gap. Multiplication by \((0,1)\) joins the two cycles of \(c\), giving \(\ell=s\). The polynomial counting white cycles is therefore
\[
 \sum_{s=2}^m [z^{m-s}] T(z,t)^{s-1}
 \big(t E_1(h,t)+(s-1)t^2 E_s(h,t)\big).
\]
Lagrange inversion at \(t=1\) gives the displayed binomial sum. Evaluating at \(t=\pm1\) gives the sign split after multiplying the second evaluation by \((-1)^n\). Lagrange inversion computes each term at either value by one binomial convolution.

## Full image without a relabelling loss

The two supports meet in \(\{0,1\}\), so the retained group is transitive. In a proper block system a cycle either has its support in one fixed block or its support is a union of moved blocks. If one support is in a fixed block, that block meets the other support and also contains a point outside it. The other generator cannot move the block, and its entire support must be in the same block. This puts all sheets there. Otherwise both supports are unions of whole blocks. Their intersection then forces \(\{0,1\}\) to be a block, whose \(A\)-image overlaps it properly. Thus the action is primitive.

When \(h\ge3\) or \(m\ge5\), one retained cycle fixes at least three points, so the retained group contains \(A_n\). Get the full \(S_n\) count by keeping all connectors if \(m\) or \(h\) is even, or just the odd connectors otherwise. A simultaneous centralizer must preserve the two common sites. On the \(A\)-circle of length at least three only the identity rotation preserves this adjacent pair. Transitivity then forces the entire centralizer to be trivial. These are exact simultaneous classes with colours and shores retained, and forgetting those costs at most 48 per unmarked sphere type. [Jones, Theorem 1.2](https://arxiv.org/pdf/1209.5169)

## The square-root gain at equal sizes

Set \(h=m\). The first summand in parentheses contributes \(O(4^{2m}/m^3)\): its gap counts sum to at most \(\operatorname{Cat}_m\), and it is multiplied by \(\operatorname{Cat}_{m+1}\). For the second summand let \(s/\sqrt m\) vary on a fixed compact subinterval of \((0,\infty)\). Stirling's formula on the two binomials gives its uniform equivalent
\[
        \frac{4^{2m}}{4\pi m^3}\,s^3\,e^{-s^2/(2m)}.
\]
The powers \(2^{s+1}\) and \(2^{-s-1}\) from the two binomial sizes cancel. The same summand is bounded for every \(2\le s\le m\) by \(C\,4^{2m}(1+s)^3m^{-3}e^{-c s^2/m}\). For this bound divide each binomial by its central coefficient and take the product of successive ratios away from the centre; it is at most \(C e^{-c s^2/m}\), and the central coefficient is \(O(2^k/\sqrt{k})\) at a size \(k\) comparable with \(m\). Summing on the \(\sqrt m\) scale gives the constant since \(\int_0^\infty x^3e^{-x^2/2}\,dx=2\).

At \(m=h=4\) there are 1,875 full symmetric classes out of \(8!\) possible third permutations, and at \(m=h=6\) there are 335,356 out of \(12!\). At \(m=h=5\) the two retained cycles are even, and the odd connectors give 12,336 full symmetric classes out of 24,614 sphere completions. These bounds concern one retained pair per degree. The [universal inverse-conjugate slice](the-inverse-conjugate-slice-contains-every-sphere.md) has many nontrivial cycles in each retained difference.
