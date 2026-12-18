# A three-site repair for overlapping cyclic channel returns

In the [eight-word wheel](eight-wheel-words-for-the-mother-group-sphere-count.md), \(d\ge2\) phase channels and \(k\ge d\) packets give a fixed prefix pair \(A,C\) on \(2kd\) sites. For \(d\mid k\), at least
\[
                  \frac{(k-1)!}{(k/d-1)!\,((k/d)!)^{d-1}}
\]
distinct full packet orders occur in successful moving rows. Before the repair, the stabilizer quotient in this family is exactly \(C_d\). Changing three images kills it. The new return traverses every forest generator once; other returns can overlap it multiple times.

Use left permutations on sites \(R(i,z),P(i,z)\), with \(i\in\mathbb Z/k\), \(z\in\mathbb Z/d\). Let \(f\) advance the root sites by one in packet order, moving from the last phase of one packet to the first phase of the next. On private sites it sends \(P(i,z)\) to \(P(i,z-1)\). Let \(s_0\) exchange the banks without moving the coordinates, and let \(g\) send \(R(i,0)\) to \(R(i-1,0)\), fixing every other site. Set \(A=s_0g, C=fA\). The pair is transitive since \(A\) connects the root \(f\)-cycle to every private packet. The \(A\)-cycles comprise one zero-phase cycle and \(k(d-1)\) digons. All \(C\)-cycles are digons: its square on the root first applies \(g\), then its inverse. Together with the \(k+1\) cycles of \(f\), these counts sum to \(2kd+2\). Thus the pair is planar and admits a [common full clock](spanning-trees-count-the-common-clocks-in-two-packet-actions.md).

### The packet orders

For a full packet permutation \(\pi\) and shifts \(r_i\) modulo \(d\), put
\[
 s:R(i,z)\longleftrightarrow P(\pi i,z+r_i),\qquad B=A^{-1}s,
 \qquad K(i,z)=(\pi i,z+r_i).
\]
Choose shifts summing to 1 and for which the first return of \(K\) on the zero-phase sites sends \(i\) to \(i-1\). Then \(K\) forms one cycle of length \(kd\). To exhibit these choices, divide the target list \(0,k-1,k-2,\ldots,1\) into \(d\) consecutive nonempty chunks. Shuffle the chunks, retaining their internal orders and putting 0 first. This gives \(\pi\) in cycle notation. If site \(i\) is in chunk \(j\) (from zero), prescribe its phase on lap zero to be \(-j\). Take successive differences for the shifts, adding 1 at the wrap to site 0. On lap \(j\) exactly the items of chunk \(j\) appear at phase zero. Equal chunk sizes give the displayed count; balanced chunk sizes give the corresponding multinomial for all \(k\).

### The stabilizer before the repair

The wheel reduces to \(W(B), W(AB), W(CB)\), with one positive product in permutation order per cycle. Here \(AB=s, CB=fs\). These latter rows form a connected planar permutation map: \(s\) has \(kd\) transpositions, and \((fs)^2\) on the root fixes the nonzero phases and advances the zero-phase packet index by one. Thus \(c(fs)=k(d-1)+1\), giving the planar Euler count with the \(k+1\) cycles of \(f\).

For any replacement \(s'\) preserving connectedness and the planar Euler count, the group of \(W(s'),W(fs')\) is free on the private packet symbols \(t_i\). Assign potential 1 to the root \(f\)-cycle and \(t_i\) to the private \(f\)-cycle of \(P(\pi i,*)\). With \(p(j)\) the potential at a site, its letter is
\[
                          x_j=p(j)^{-1}p(s'j).
\]
Indeed the dual of the connected planar permutation map has a vertex for each \(f\)-face. Edge \(j\) runs from its face to the face of \(s'j\), also that of \(fs'j\). Its two polygon families give exactly the specified cycle words, reversing the orientation of one family. The polygons furnish a simply connected complex before all the face vertices are identified. Identification leaves freely independent nonroot face potentials, giving the formula and the entire quotient.

Initially the root letter at \((i,z)\) is \(t_i\), and the private letter at \((j,z)\) is \(t_{\pi^{-1}j}^{-1}\). The private part of \(B\) acts by \(K^{-1}\); its word is a cyclic inverse of \(w^d\), for the full packet word \(w\) in \(\pi\)-order. Its root part acts by \(g^{-1}K\). Its cycles are the \(k\) arcs of \(K\) from one zero site to the next, excluding the terminal site. The normal quotient is \(C_d\). In detail, view the letters as arrows along the \(\pi\)-cycle; a spanning path gives a free basis consisting of \(w\) and \(k-1\) vertex potentials. Each arc reads the initial potential inverted, a power of \(w\) counting the passages through the cut, and the terminal potential. Delete any one root arc row. The other arcs form a spanning path of the zero-site order and express every noninitial potential in \(w\). The omitted row then imposes \(w^d=1\), since the concatenated arcs cover \(d\) packet laps. The private row imposes the same power.

### Cutting out one complete lap

Choose a packet \(i\) and set \(u=R(i,0)\), \(u^*=s(u)=P(\pi i,r_i)\), \(v=f(u^*)=P(\pi i,r_i-1)\). Replace \(s\) by \(s'=s(u\ v\ u^*)\) and take \(B'=A^{-1}s'\). Two transpositions become a three-cycle and a fixed point, preserving \(c(s)\). The sites \(u,v\) lie on the long \(fs\)-cycle, with \(fs(u)=v\). The site \(u^*\) is on the distinct digon containing \(R(i,1)\). Multiplying by \((u\ v)(v\ u^*)\) first splits and then joins a cycle of \(fs\). Hence \(c(fs')=c(fs)\). The three-cycle still connects the affected private packet to the root; connectivity and the face-potential calculation persist. Only \(x_u,x_{u^*}\) change, both to 1.

All root arc cycles except the one containing \(u\) are unchanged. In \(B'=B(u\ v\ u^*)\), the private site \(v\) moves to \(B(u^*)=P(i,0)\), then the old private rule \(K^{-1}\) runs until it reaches \(v\). In coordinates \(K^k(i,-1)=(i,0)\), so \(K^{-(k-1)}(i,0)=K(i,-1)\), the coordinate of \(v\). Thus this private cycle has precisely \(k\) sites, one over each packet. It misses \(u^*\), a different lift of the sole packet \(\pi i\) on that cycle. Its word is a cyclic inverse of \(w\) itself. With \(w=1\), the \(k-1\) unchanged root arcs identify every vertex potential along a spanning path. All generators die.

In every root packet, some root site still maps under \(s'\) to its designated private packet (in the repaired packet take phase \(-1\)). Thus \(s'\) recovers \(\pi\) in fixed coordinates. Simultaneous conjugacy with the fixed numerical clock costs at most \(2kd\) readings. The [eight-word regression](verify_cyclic_channel_repair.py) checks the old torsion and full new stabilizer quotient on 46 shuffled orders, with two independent positions for the repair. The logarithm of this shuffle count is at most \(k\log d\) on \(2kd\) sites.
