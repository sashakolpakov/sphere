# Free subgroups of the tetrahedral flag amalgam

Let $\Gamma=A_4*_{C_3} S_3$ and let $f_N$ count its free subgroups of index $12N$ individually. Equivalently these are transitive torsion-free $\Gamma$-sets with a distinguished dart up to isomorphism. Indeed, the stabilizer of that dart uniquely determines the pointed action. The number of unpointed transitive actions is the number of conjugacy classes of the same subgroups. For a class represented by $H$, the former number counts $[\Gamma:N_\Gamma(H)]$ roots up to isomorphism, i.e. $12N/|N_\Gamma(H)/H|$.

## Group invariants and the published recurrence

Finite subgroups fix a vertex of the Bass–Serre tree, so $m_\Gamma=\operatorname{lcm}(12,6)=12$. A finite-index subgroup is free exactly when it misses all conjugates of the nonidentity elements of the factors. Every torsion-free index is divisible by $12$, the rational Euler characteristic is $1/12+1/6-1/3=-1/12$, and the rank at index $12N$ is $1+N$. The Krattenthaler–Müller free rank $\mu(\Gamma)=1-m_\Gamma\chi(\Gamma)$ is 2. In their type notation, at divisors $(1,2,3,4,6,12)$ the $\zeta$ values are $(0,0,1,0,0,-1)$. The two edge inclusions have indices $4$ and $2$, giving Proposition 7(iii)$_3$. Equation (7.7), with its initial condition (c), gives exactly
$$
 f_1=27,\qquad f_{N+1}=12(N+1)f_N+\sum_{j=1}^{N-1}f_jf_{N-j}\quad(N\ge1).
$$
In particular $f_2=648$, $f_3=24{,}057$, and $f_4=1{,}189{,}728$. The parity pattern is also explicit in their Corollary 10. The number $f_N$ is odd precisely when $N=2^j-1$ for $j\ge1$. [Krattenthaler–Müller, *Normalising graphs of groups*, Proposition 7 and §7.2](https://arxiv.org/pdf/1608.03538#page=12)

The one-edge finite-amalgam enumeration was already treated by Stothers, and Müller extended it to finite graphs of finite groups. The normalized action count and the logarithmic derivative for connected actions below are equations (2.4)–(2.6) of Krattenthaler–Müller. [Stothers, 1981](https://doi.org/10.1090/S0025-5718-1981-0606522-9) · [Müller, 1991](https://doi.org/10.1112/jlms/s2-44.1.75) · [Krattenthaler–Müller, §2](https://arxiv.org/pdf/1404.1258#page=4)

## Direct derivation, differential equation and determinant

Write $g_N$ for the number of labelled, possibly disconnected actions with free vertex-group restrictions on a $12N$-set, divided by $(12N)!$. A free action of a group of order $h$ on that set consists of $12N/h$ regular orbits and has centralizer of order $D_h=h^{12N/h}(12N/h)!$. There is one isomorphism class of such actions. Restriction of either vertex group to the edge group gives its free action. Fixing the common edge action gives $D_3/D_{12}$ choices for the first extension and $D_3/D_6$ for the second, by conjugation by the edge centralizer. The possible edge actions number $(12N)!/D_3$. Thus
$$
g_N=\frac{D_3}{D_{12}D_6}=\left(\frac3{16}\right)^N\frac{(4N)!}{N!(2N)!},\qquad g_0=1.
$$
The connected-component exponential formula gives
$$
G(z)=\sum_{N\ge0}g_Nz^N
=\exp\left(\sum_{N\ge1}\frac{f_N}{12N}z^N\right).
$$
The mass $1/|\operatorname{Aut}(X)|$ of each connected unpointed class equals its pointed count divided by $12N$. Hence $F(z)=\sum_{N\ge1}f_Nz^{N-1}=12G'(z)/G(z)$. In particular
$$
\sum_{i=1}^{N} f_i g_{N-i}=12N g_N .
$$
Using $g_{N+1}/g_N=12(N+1/4)(N+3/4)/(N+1)$ yields the formal hypergeometric series $\,{}_2F_0(1/4,3/4;;12z)$. It obeys
$$
12z^2G''+(24z-1)G'+(9/4)G=0,
\qquad F=27+24zF+12z^2F'+z^2F^2,
$$
recovering the published quadratic recurrence directly.

An elementary determinant follows without any new enumeration theorem. Form $M_N$ with entries $(M_N)_{ij}=g_{i-j}$ for columns $1\le j<N$, taking $g_{k<0}=0$, and final column $(M_N)_{iN}=i g_i$, $1\le i\le N$. Then
$$
f_N=12\det M_N.
$$
This is Cramer's rule on the Hall convolution above, since its full coefficient matrix is lower unitriangular. It is a determinant for coefficient extraction.

The general negative-Euler-characteristic asymptotic gives
$$
f_N\sim12\sqrt{N/\pi}\,(12N/e)^N.
$$
Here the edge and vertex cardinalities yield the power $N^{1/2}$ and constant $12/\sqrt{\pi}$. Equivalently $f_N\sim12N g_N$, so the labelled probability of transitivity goes to one. [Müller, 1991](https://doi.org/10.1112/jlms/s2-44.1.75) · [Müller–Schlage-Puchta, introduction and explicit general constant](https://www.mathematik.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Struktur/Lehrstuehle/Algebra/papers/freesubgroupcongruences.pdf#page=1)

Replacing the graph orders $(12,6;3)$ by $(4,2;1)$ gives $C_4*C_2$. Its normalized count of permutation actions is $3^{-N}g_N$. Logarithmic differentiation gives $f_N(\Gamma)=3^{N+1}f_N(C_4*C_2)$, the latter taken at index $4N$. Thus the rooted count reduces numerically to the usual rooted $(2,4)$-hypermap count. The equality concerns total rooted counts. The quoted theorems leave the peripheral modular subgroup orbits, the number and genera of vertex links, the number of unrooted classes, and the manifold-filtered counts undetermined. An oriented unrooted pairing corresponds to a conjugacy class in $\Gamma$. Forgetting orientation adds the outer action coming from the full reflection group. Dividing $f_N$ by $12N$ computes the symmetry-weighted mass.

