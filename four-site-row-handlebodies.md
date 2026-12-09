# Handlebody sources for all four-site Hall rows

In the [four-site construction](cyclic-row-hall-ball-covers.md), **every one of the \((m!)^3\) rooted degree-\(4m\) actions has a handlebody as its completed source**. Write \(s\) for cyclic succession of the \(m\) row indices and \(c(p)\) for the number of cycles of a permutation. The genus is
$$r=3m+1-c(\tau\alpha)-c(\beta)-c(\beta^{-1}\tau)-c(s\alpha\beta\alpha^{-1}\beta\alpha). \tag{1}$$
Thus the Euler test is sufficient for a ball throughout this three-parameter family. The number of actual ball subgroups is between \(\operatorname{Cat}(m)\) and \(\operatorname{Cat}(3m)4^m\le256^m\).

## The return disks reduce the source to a graph up to homotopy

Take the full \(a\)-circle with physical sites \(s_i,b_i,e_i,f_i\) in that order for each row \(i\) modulo \(m\), rooted at \(s_0\). For permutations \(\alpha,\beta,\tau\) set
$$ t(s_i)=e_{\alpha i},\quad t(b_i)=b_{\beta i},\quad t(e_i)=s_{\tau i},\quad t(f_i)=f_i. $$
These choices give distinct actual subgroups because the root and the full \(a\)-cycle fix all physical names. The meridians are \(t\) and \(R=at^{-1}ata^{-1}t\). Attach and contract the disjoint disks on all \(t\)-cycles in the exterior covering graph. This gives one vertex per \(t\)-cycle and one directed \(a\)-edge \(A_z\) per site \(z\). Write \(p_i,q_i,r_i,h_i\) for the edges out of \(s_i,b_i,e_i,f_i\), respectively. One disk per \(R\)-cycle attaches along its lifted word after this contraction. The resulting complex is homotopy equivalent to the actual two-handle spine.

Starting at \(x\), put \(z=a^{-1}tx\). One \(R\)-step traverses \(A_z^{-1}A_{tz}A_{t^{-1}atz}\) in chronological order. After cancelling an immediate spur in the third row, this gives the complete table.

| Start | End | Path in chronological order |
| --- | --- | --- |
| \(s_i\) | \(b_{\alpha^{-1}\beta\alpha i}\) | \(q_{\alpha i}^{-1}q_{\beta\alpha i}p_{\alpha^{-1}\beta\alpha i}\) |
| \(b_j\) | \(s_{s\alpha\beta j}\) | \(p_{\beta j}^{-1}r_{\alpha\beta j}h_{\alpha\beta j}\) |
| \(e_i\) | \(f_i\) | \(r_i\) |
| \(f_i\) | \(e_{\beta^{-1}\tau i}\) | \(r_i^{-1}p_{\tau i}q_{\beta^{-1}\tau i}\) |

In the \(e,f\) circuits the \(e_i\) step precedes the \(f_i\) step. After cancelling \(r_i r_i^{-1}\), these boundaries concatenate \(p_{\tau i}q_{\beta^{-1}\tau i}\) along the cycles of \(\beta^{-1}\tau\). Suppress the valence-two \(f_i\), writing \(\ell_i\) for \(r_i h_i\). The other circuits alternate \(s,b\) sites, with two-step permutation \(s\alpha\beta\alpha^{-1}\beta\alpha\) on the \(s\) sites.

First remove the disks of the \(s,b\) circuits. Each contains at least one \(\ell_i\), and each \(\ell_i\) occurs exactly once among all disk boundaries, since \(\alpha\beta\) is bijective. Choose one such edge per disk and remove the corresponding pair. Now each remaining \(e,f\) disk has its own \(q_j\): over those circuits every \(q_j\) occurs once, since \(\beta^{-1}\tau\) is bijective. Remove one such edge together with each disk. In both stages eliminating an edge used exactly once by a single attaching word and nowhere else is a homotopy equivalence. The rest of the boundary supplies a replacement path between the endpoints. This applies to loops and attaching words with repeated vertices. The remaining graph is connected. The completed compact orientable manifold has free fundamental group and \(H_2=0\), so it is a handlebody. [Handlebody criterion](separated-support-hall-ball-covers.md#topology-and-the-euler-test)

There are \(m+c(\beta)+c(\tau\alpha)\) cycles of \(t\). The table gives \(c(R)=c(\beta^{-1}\tau)+c(s\alpha\beta\alpha^{-1}\beta\alpha)\). Substitution in \(r=1+4m-c(t)-c(R)\) proves (1). The topology of every input is determined in linear time by cycle decompositions. For \(\beta=\tau=\alpha^{-1}\) its genus is \(m+1-c(\alpha)-c(s\alpha^{-1})\), with [Jackson's one-face-map genus distribution](separated-support-topology-count.md).

## Counting the ball sources

Put \(g_i=a^{-1}s_i=f_{i-1}\), \(K=ta^{-1}\), and \(B=KtK^{-1}\). As \(K(Rt^{-1})K^{-1}=a\), the Euler test says that \(B^{-1}\) gives the forward rotations of a noncrossing partition in the physical \(a\)-order. Define
$$ \lambda=\beta\alpha,\qquad \mu=\alpha\beta\alpha^{-1},\qquad \nu=\tau\beta^{-1}. $$
One has \(B(g_i)=b_{\lambda i}\), \(B(b_i)=g_{\nu i}\), \(B(e_i)=e_{\mu i}\), and \(B\) fixes the \(s_i\). Thus there are at most \(\operatorname{Cat}(3m)\) choices for the whole \(B\), after suppressing the \(s_i\).

Use only the \(B^{-1}\) edges \(b_{\lambda i}\to g_i\) of the alternating \(g,b\) cycles and keep the separate forward cycles on the \(e\)-sheets. The former edges form a noncrossing perfect matching on the slots \(g_i,b_i\), with one \(e_i\) between a pair and the next. If two darts of a transposition trace the same segment, use that geometric segment once. The inverse of the usual fattening of a noncrossing partition gives the forward permutation \(C=\lambda^{-1}\) on the collapsed red pairs, compatible with \(D=\mu^{-1}\) on the interleaved blue \(e\)-sheets. Indeed each selected matching edge runs from the right slot of row \(j\) to the left slot of row \(\lambda^{-1}j\). Joining each pair of slots along its boundary interval and following the resulting circles reads the forward cycles of \(C\). Those intervals avoid the blue sheets and their chords. [Fattening and interleaved partitions](five-column-cyclic-hall-covers.md#which-triples-pass-the-euler-test)

Consequently \(\operatorname{ind}(CD)=\operatorname{ind} C+\operatorname{ind}D\), where \(\operatorname{ind}(p)=m-c(p)\). In detail, let \(\bar s\) be the \(2m\)-cycle on the interleaved slots and let \(T\) be their two-colour permutation. The noncrossing equality \(\operatorname{ind} T+\operatorname{ind}(T^{-1}\bar s)=2m-1\) gives \(\operatorname{ind} C+\operatorname{ind}D+\operatorname{ind}((CD)^{-1}s)=m-1\) by taking the two-step return of \(T^{-1}\bar s\) on one colour. The triangle inequalities give the desired equality.

For fixed \(B\) put \(u=\alpha^{-1}\). The formulas for \(\lambda,\mu\) give \(u^2D=Cu\). The [fixed-pair forest criterion](five-column-cyclic-hall-covers.md#a-fixed-pair-forest-criterion-for-quadratic-hall-equations) gives at most \(4^m\) solutions under the displayed index equality. In brief \(E=uD=u^{-1}Cu\) and \(D\) have the same total index as \(C,D\), and their generated group contains \(C,D\). The connectedness lower bound on the sum of indices forces the same orbit partition, with a cycle-incidence tree on each orbit for both pairs. Thus \(u=ED^{-1}\) is a full cycle on that orbit and \(D^{-1}\) is noncrossing in its order. Recording this last permutation from the least physical sheet costs at most the Catalan number of the orbit size. Aligning the computed \(CD\)-cycle at that sheet with the prescribed \(CD\)-cycle restores all physical names. Finally \(\alpha=u^{-1},\ \beta=\lambda u,\ \tau=\nu\beta\). This proves the upper bound. The lower bound comes from the [exact Catalan subfamily](cyclic-row-hall-ball-covers.md#row-substitution-and-euler-criterion).

These exponential bounds concern the specified row geometry. The unrestricted fixed-tangle ball-cover count and the growth of all sphere triangulations remain open.
