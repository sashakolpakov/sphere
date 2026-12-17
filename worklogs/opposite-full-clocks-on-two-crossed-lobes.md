# Opposite full clocks on two crossed lobes

There are at most exponentially many sphere actions in the following entire two-lobe family, up to simultaneous renaming. Each lobe has its own full numerical cycle in a different pair of colours. The other permutation inside each lobe and the matching between lobes can vary arbitrarily.

Use \(m\) black and \(m\) white sites on each of \(L,R\). Normalize colour \(B\) to the identity, and put
\[
 A=(U,Q),\qquad C=(P,V),\qquad 0(L_i)=R_i,\qquad 0(R_i)=L_{M(i)} .
\]
Here \(P,Q\) are full \(m\)-cycles and \(U,V,M\in S_m\). The names on the right of a matching are white. Any cross-shore colour 0 takes this form after identifying its first bijection. The \(BC\) and \(AB\) numerical cycles are in different lobes. Use ordinary right-to-left function composition and write \(|X|=m-c(X)\) for transposition length. We write \(X\le Y\) if \(|X|+|X^{-1}Y|=|Y|\).

**Claim.** On every sphere in this family,
\[
  U\le P,\quad U\le Q^{-1},\quad
  V\le Q,\quad V\le P^{-1},\quad M\le Q,\quad M\le P,
  \qquad \langle U,V,M\rangle\text{ transitive}.
\]
Consequently the number of sphere actions at this size is at most \(m\operatorname{Cat}(m)^6\) up to simultaneous relabelling respecting the lobes and named colours.

The Euler formula for a permutation surface reads \(c(X)+c(Y)+c(X^{-1}Y)=d+2o(X,Y)\) when planar in every component on \(d\) darts. The two components of the \(ABC\) residue are planar, giving \(c(U^{-1}P)=a+1\) and \(c(Q^{-1}V)=b+1\), where \(a=|U|, b=|V|\). This gives \(U\le P, V\le Q\). The \(0BA\) and \(0BC\) residues are connected because \(Q,P\) are full, respectively. With \(f=c(M)\), their Euler equations give
\[
 c(0^{-1}A)=m+1+a-f,\qquad c(0^{-1}C)=m+1+b-f.
\]
The permutations on the left interchange shores. Their squares restricted to \(L\) are \(Q M^{-1}U\) and \(V M^{-1}P\). Each square restriction has the same cycle count as its parent permutation. The fourth planar residue gives, with \(d=o(0^{-1}A,0^{-1}C)-1\),
\[
 f=1+a+b-d,\qquad |QM^{-1}U|=b-d,\qquad |VM^{-1}P|=a-d .
\]
Indeed the third cycle count in that residue is \(c(A^{-1}C)=a+b+2\).

The triangle inequalities now realize exact geodesics:
\[
 m-1-a\ \le\ |UQ|\ \le\ |M|+|M^{-1}UQ|=m-1-a .
\]
Here \(M^{-1}UQ\) is conjugate to \(QM^{-1}U\). This gives \(U\le Q^{-1}\), and also \(M\le UQ\le Q\). The second inequality in the latter chain follows from \(|(UQ)^{-1}Q|=a\). Similarly \(|PV|=m-1-b\), giving \(V\le P^{-1}\) and \(M\le PV\le P\).

For transitivity, contract in the six-word Schreier complex all edges in colour 0, all \(U\)-edges on \(L\) and all \(V\)-edges on \(R\). This gives a quotient of its fundamental group, since each contracted connected subgraph is path-connected. The resulting vertices are precisely the \(r\) orbits of \(\langle M,U,V\rangle\). The surviving edges consist of the \(Q\)- and \(P\)-arrows. No relator uses both types. The pure words and the \(0A,0C\) returns use at most one, while the \(AC\) returns stay in one lobe. Thus the quotient decomposes into two connected complexes meeting in exactly \(r\) vertices. Each is connected because its clock is full. Trivial relators may be placed on either side. The union maps onto the graph with two vertices and \(r\) edges between them on fundamental groups, for example by thickening each common vertex to a connecting interval and collapsing each chamber. Hence the native group surjects onto \(F_{r-1}\), proving transitivity for spheres.

In the cyclic \(Q\)-order each of \(U^{-1},V,M\) is a noncrossing permutation. In the cyclic \(P\)-order the three noncrossing permutations are \(U,V^{-1},M\). Record their six noncrossing partitions with arbitrary fixed origins for the two cyclic orders. The block orientations are determined by the respective forward orders. The two recorded triples now determine \(U,V,M\) on both numerical lists. Their transitivity means the correspondence between those lists is determined by the image of one site. This gives the stated count. More generally with \(r\) orbits there are at most \(3^m r!\) candidate alignments for each set of six lists: match components and choose one site image per component, whose product of sizes is exponential in \(m\). [Exhaustive permutation check](verify_opposite_clocks_on_two_lobes.py)

The topology enters essentially in the transitivity step. For \(m=2k\), name the sites \(E_i,O_i\). Set \(M=1\), \(U=V\) interchanging \(E_i,O_i\), and
\[
 Q(E_i)=O_i,\quad Q(O_i)=E_{i+1},\qquad
 P(E_i)=O_i,\quad P(O_i)=E_{p(i)}
\]
for any full \(k\)-cycle \(p\). Here \(QU\) cycles the even sites and fixes the odd sites, while \(UP\) fixes the even sites and cycles the odd sites. The fourth residue has two components: on the left shore its two-step permutations generate \(\langle QU,UP\rangle\), since the other two two-step products are their product and the identity. The Euler equations give planarity in all four residues. The arbitrary order survives modulo at most the \(2k\) rotations of the \(Q\)-list. The native group is exactly \(F_{k-1}\). Contract the pure 0-return disks to identify each left-right pair of corresponding sites. The one-site \(AC\) returns and the two-step \(0A,0C\) returns identify the \(E_i\)-to-\(O_i\) transitions on both lists with their copies from the matching. Contract those private edges, one per \(i\). The remaining edges on the \(k\) vertices are the numerical and \(p\) cycles with one disk on each. The remaining long relations simply repeat those cycle words. Two filled polygons meeting at \(k\) vertices give the asserted free group. This realizes factorially many normal surface-link registrations while retaining exactly the rank detected by the orbit obstruction.
