# Square roots with prescribed sites in the moving third-site packets

Let \(S\) be the numerical successor on packet indices. Fix the two visible permutations \(R,\Theta\) from the three-site barbell, with \(R\) reverse noncrossing and \(\Theta\) reverse noncrossing separately in each \(R\)-block. Write
\[
 T=SR,\qquad A=S\Theta,\qquad E=\operatorname{supp}(T).
\]
There is an exact smaller search for the unknown packet permutation \(\pi\). Choose a subset \(B\) of size \(|E|\), a bijection \(p:E\to B\), and a permutation \(V\) satisfying
\[
             V^2=A(p T p^{-1}),\qquad V(j)=S p(j)\quad(j\in E).
\]
The parenthesized permutation fixes the complement of \(B\). Then \(\pi=S^{-1}V,\ \eta=\pi^2 R^{-1}\) give exactly the desired visible page. Indeed \(\Theta=(\pi S)\eta(\pi S)^{-1}=\pi S\pi\,(\pi T^{-1}\pi^{-1})\). Conversely these equations recover \(V,B,p\) uniquely from a reading. [Packet definitions and the unmarked transfer](moving-the-third-site-in-the-doubled-barbell-packets.md)

In the native group the exact rows become
\[
       b_k b_{Vk}=1\ (k\notin B),\qquad
       b_{p(j)}b_{V p(j)}=b_j^{-1}b_{Tj}\ (j\in E).
\]
Cut the edges \(k\to Vk\) at \(B\). Each remaining path has one independent letter with alternating signs, and each uncut circle has one letter with the additional square relation when its length is odd. Substitute these letters into the \(|E|\) displayed exceptional rows. This is a presentation of the full group by elimination, including when \(E\) meets an uncut circle. In particular the number of cycles of the square root alone does not bound the number of independent letters after cutting.

## A single full square root carrying an arbitrary order

Use \(4m\) packet indices \(r_i\) in order \(0_i,1_i,2_i,3_i\) for \(i\) modulo \(m\), with \(m\ge2\). Within each quartet let \(R\) be the reverse four-cycle and \(\Theta=(1_i\,3_i)\). These give one fixed planar page on \(12m\) sheets. Now \(E=\{0_i\}\), \(T(0_i)=0_{i+1}\), and \(A\) has one circle \(0_i,1_i,0_{i+1},\ldots\) and separate transpositions \((2_i\,3_i)\). Take an arbitrary \(\sigma\in S_m\) and \(p(0_i)=2_{\sigma i}\). The square root is the single \(4m\)-cycle with successive runs
\[
            0_i,\ 3_{\sigma i},\ 1_i,\ 2_{\sigma i},\ 0_{i+1}.
\]
Its square on the first circle is \(A\). On the other sites it sends \(3_{\sigma i}\) to \(2_{\sigma i}\) and \(2_{\sigma i}\) to \(3_{\sigma(i+1)}\), exactly as required. The \(m!\) numbered readings are distinct since \(p=\pi|_E\) recovers \(\sigma\). Forgetting the start on the full physical sheet clock loses at most \(12m\) readings. The intermediate ordering need not be involutive or of bounded order.

The three uncut steps in a run give heights \(a_i,a_i^{-1},a_i,a_i^{-1}\). Its fourth step has relation \(a_i^{-1}a_{i+1}=a_i^{-1}a_{i+1}\). Thus the full native group is exactly \(F_m\) for every ordering. This calculation tests the idea of shifting all the registry into one long cycle to arrange a single repair. In this family the \(m\) independent generators lie at the prescribed sites of that one cycle.
