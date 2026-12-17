# Two independent height excursions in a paired state cycle

There is a private-height table on \(9k+1\) addresses, for every positive multiple \(k\) of four, with two independent permutation inputs. One permutes the \(k\) original height partners. The other pairs two ordered sets of \(k/4\) four-cycles. Two separate height variables occur on each side of a paired cycle. The native state equations display exactly which ordered height comparisons would survive a filling of its one free state variable.

## The two permutations

Use the [fifteen-square height table](a-hidden-full-root-with-one-height-per-clock-cycle.md) with right actions. Write \(m=k/2\), label the adjacent-pair involution on \(0,\ldots,k-1\) by \(\lambda(i)=i\mathbin{\mathrm{xor}}1\), and choose \(\sigma\in S_k\). The numerical block order has the three successive entries
\[
                   A_i,\quad Q_{\lambda i},\quad R_{\sigma^{-1}i}
\]
at each \(i\). Each block has three consecutive sites in phases \(0,1,2\). Append one singleton guard. Let \(F\) be the numerical successor, let \(K\) advance the phase within each block, and set \(\pi=(A_i,Q_i,R_i)_i\). On the blocks put \(d(A)=d(Q)=0, d(R)=1\). Define
\[
  V(b,f)=(\pi b,f-1+d(\pi b)-d(b)), \qquad M=KV,\qquad X=VF.
\]
Both \(K,V\) fix the guard. They commute, and \(K\) is noncrossing. Any square root \(D\) of \(X\) gives a plane table with phase \(A=DV^{-1}K^{-1}\) and \(B=1\).

The private orbit of \(M\) through \((A_i,0)\) visits \((Q_i,0),(R_i,1)\). It avoids the numerical last phase and gives the product \(h_{A_i}h_{Q_i}h_{R_i}\) on three private two-port disks. The orbit through \((A_i,2)\) visits \((Q_i,2),(R_i,0)\). Its one-band arc from the first visit to the second gives \(h_{A_i}\). On the numerical disk the two \(A,Q\) intervals of each adjacent pair are nested, and different packets have disjoint intervals. The guard supplies its own monogon. These curves are simultaneously available at linear cost by the [height-band return](the-height-ribbon-and-private-three-cycle-returns.md). Write the resulting heights as \(1,x_i,x_i^{-1}\) on \(A_i,Q_i,R_i\), respectively.

In \(X\), the unwrapped internal three-cycle for index \(i\) uses \(A_i^1,Q_i^1,R_i^2\). The four-cycle for packet \(a\), with \(i=2a\) and \(c=i+1\), is
\[
                  (Q_i^0,R_i^1,Q_c^0,R_c^1).
\]
Indeed after \(R_i^1\) the numerical step advances past \(A_i\) to \(Q_{\lambda i}\). On the rest of the sites the four-step path from \(A_i^0\) is
\[
 A_i^0, R_j^0, A_j^2, Q_j^2, A_{\sigma j+1}^0,
                  \qquad j=\sigma^{-1}(\lambda i),
\]
with subscripts modulo \(k\) and one insertion of the guard. Its successor on the \(A^0\) subscripts is \(\lambda i+1\). This fixes each odd subscript and cycles through the \(m\) even ones. Thus there are \(m\) further four-cycles and one orbit of length \(4m+1\). The guard lies on the latter because the numerical step across the last \(R\) block reaches \(A_0\).

Choose any bijection between the first and second halves of the \(m\) packet four-cycles, and any one fixed such bijection on the \(m\) other four-cycles. Use interleaved roots on the paired cycles and the internal odd root elsewhere. The rooted, role-marked ordinary table recovers \(K,A,D\) by its unphased paths and hence \(M,F\). The numerical origin reads \(\sigma\) from \(M\) and the second matching from \(D\). This counts \(k!(k/4)!\) marked inputs of linear size.

## Exact remaining group and the signed rows

The product of the heights in each \(X\)-cycle is 1. On an internal triple it is the private relation. On a packet it cancels in two adjacent pairs. Each of the other four-step segments contributes \(1,x_j^{-1},1,x_j\). The state equations are \(z_i^{-1}=h_{iD}z_{iD}\). Writing the prefixes on each \(D^2\)-cycle after its current site, the change \(Z_i=L_i z_i L_{iD^{-1}}^{-1}\) changes these equations to \(Z_{iD}=Z_i^{-1}\), since \(L_{iD}=L_{iD^{-1}}h_{iD}\). This is an invertible substitution over the free height group. There are \(k\) free heights, \(k/2\) even state cycles and \(k+1\) odd ones. Hence the material group after the private caps is
\[
                             F_{3k/2} * C_2^{*(k+1)} .
\]

For a paired packet write its first cycle as \(P_s\) with the displayed order, and the second as \(T_s\) starting at \(Q_j^0\), with \(e=j+1\). Take \(P_sD=T_{s+1}, T_sD=P_s\). Set
\[
 L=(x_i,1,x_c,1),\qquad H=(x_j,1,x_e,1).
\]
The single free generator \(y\) for this pair occurs as
\[
 z_{P_s}=L_s^{-1}y H_s,\qquad
 z_{T_s}=H_s^{-1}y^{-1}L_{s-1}.
\]
Both cyclic lists are necessary. For instance a unit filling of \(y\) would make \(z_{P_0}=x_i^{-1}x_j\) and \(z_{P_2}=x_c^{-1}x_e\), yielding two distinct edges between the corresponding positive height sheets. These edges use one paired state generator. A different relation, such as \(y=x_i\), gives \(z_{P_2}=x_c^{-1}x_i x_e\), with its explicit middle letter.

The indices \(i,c\) are in the same numerical \(Q\)-packet, as are \(j,e\). Knowing the packet matching can therefore determine the second of the two displayed bridges. A lower count on unmarked spheres requires an actual additional filling, its material diagram and a count of distinct readings after the admissible placements. The input factorials do not provide such a count by themselves.

[Native phase and cap checker](verify_paired_short_height_cycles.py) verifies the literal square root, all private attaching turns, and the signed state equations for every four-index input and twelve larger charts.
