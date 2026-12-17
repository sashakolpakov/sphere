# Three packet transports over the quaternion barbell

The full numerical clock \(X=(012)\) and \(Y=X^{-1}\) give \(Z=Y\), \(XZ=1\) and \(T=X^{-1}Y=X\). Their three height rows reduce to \(a=bab,\ b=aba\). The two generators invert each other under conjugation, so their squares are central involutions or units. The commutator is both \(a^{-2}\) and \(b^2\), giving \(a^2=b^2\). These laws give at most eight elements, and quaternion units realize all eight. This is a guard-free planar seed with native group \(Q_8\). [Native rows and tetrahedron table](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md)

Take packet lifts of this three-role action in which the second permutation still has order three. It then has no fixed sites. Its registered conjugate \(Z\) has trivial return around each old triple, so identify the packets at each role using \(Z\). Write
\[
 Z(r,i)=(r-1,i),\quad X(r,i)=(r+1,w_ri),\quad
 T(r,i)=(r+1,t_r i)
\]
on three copies of \([d]\), taking role indices modulo three. Since \(Y=XT\), the condition \(Z=T^{-1}YT\) is exactly
\[
             t_{r+1}=w_{r+1}t_r t_{r-1}.
\]
Conversely any three \(t_r\) give the \(w_r\) this way, and reconstruct an order-three \(Y\). Write \(\delta(v)=d-c(v)\) for transposition length. The exact full-clock and planarity conditions say
\[
 w_2w_1w_0\text{ is full},\qquad
 \delta(w_0)+\delta(w_1)+\delta(w_2)=d-1.
\]
Indeed \(ZX\) acts on each role by \(w_r\), and \(Z\) has \(d\) cycles. Thus the visible registers form a tree of cycles of three permutations. Their action can be noncyclic.

The genuine height equations are
\[
              h_{r-1,i}=h_{r,i}h_{r+1,t_r i}.
\]
They surject onto \(Q_8\) by the constant role assignment. If the group is finite, each pair of packet permutations \(t_r,t_{r+1}\) must be transitive. Use the real sign module of \(Q_8\) with signs \((-1,-1,1)\) at the roles. A crossed homomorphism is given by the linear rows \(F_{r-1,i}=F_{r,i}+s_rF_{r+1,t_r i}\). Setting \(F_2=0\) and \(F_0=F_1\) equal to any function constant on the orbits of \(\langle t_0,t_2\rangle\) satisfies the rows. For a finite group, averaging a crossed homomorphism over the group gives a coboundary, and these coboundaries have dimension one. Rotating the roles gives all three assertions.

## One involutive packet transport

Even before the height test, there are only \(\exp(O(d))\) rooted full planar lifts if some \(t_r^2=1\). Rotate roles so that \(a=t_0\) is an involution and put \(b=t_1,\ W=w_2,\ V=w_1,\ p=ab^{-1}\). The packet equations give
\[
       p^2=w_0W,\qquad a(pW^{-1})a=pV.
\]
The product \(Vp^2\) is full. Equality in the triangle inequality for \(w_0W\) gives \(\delta(V)+\delta(p^2)=d-1\). In a minimal transposition decomposition of \(w_0W\), every transposition stays within a cycle of the product. In particular \(W\) preserves every \(p^2\)-cycle and every \(p\)-cycle, and its restrictions are cyclically noncrossing factors.

Let \(g\) be the genus of the connected bipartite map \((p,V)\). The tree identity for \((p^2,V)\) gives
\[
    c(pV)=1+c(p^2)-c(p)-2g
          =1+\#\{\text{even }p\text{-cycles}\}-2g.
\]
The same cycle count occurs in \(K=pW^{-1}\) by the displayed conjugacy. As \(K\) preserves the \(p\)-cycles, \(c(K)\ge c(p)\). Consequently \(2g\le1-\#\{\text{odd }p\text{-cycles}\}\). The map \((p,V)\) is planar and the \(K\)-cycles refine the \(p\)-cycles with at most one additional part.

Record the rooted map \((p,V)\) and the noncrossing factors \(W\) inside the \(p^2\)-cycles. These have exponential inventory. The pair \((K,L=pV)\) has at most two orbits, because \((p,L)\) is transitive and the only change to its orbit joins is one split of one \(p\)-cycle. The involution \(a\) exchanges \(K,L\) under conjugation, so one dart image per orbit reconstructs it. Then \(b=p^{-1}a\) and \(t_2=Wba\) follow. The full visible packet clock determines the original based order up to the choice of a start.

## A normal cyclic square

The same exponential conclusion holds when \(t_r^2=z\) generates a cyclic normal subgroup of the transitive packet group. Normality and transitivity imply all \(z\)-cycles have the same length \(L\). They are blocks for the full packet clock \(S=w_2w_1w_0\), so on that clock they are the residue classes modulo \(d/L\). For any packet permutation preserving the blocks, its defect is at least \(L\) times its block defect, since each block cycle lifts to at most \(L\) cycles. The visible defect sum and the full block product now force the quotient to be planar with full clock. Its corresponding transport is involutive.

At fixed \(S\) there are at most \(L\varphi(L)^2\) choices for \(z\) for each fixed \(L\). Indeed \(SzS^{-1}=z^q\) gives at most \(\varphi(L)\) choices of exponent and determines all block restrictions from the first. The full \(L\)-cycle \(S^{d/L}\) on the first block normalizes the cyclic group of its unknown \(L\)-cycle \(z_0\). Double-count the ordered pairs of full cycles \((z_0,s)\) with \(s\) normalizing \(\langle z_0\rangle\). The number of \(z_0\) at fixed \(s\) is at most the normalizer size \(L\varphi(L)\). Once the quotient action and \(z\) are known, each packet generator has at most \(\varphi(L)L^{d/L}\) lifts normalizing \(\langle z\rangle\): record its exponent and one initial dart image in each block. These bounds, summed over \(L\mid d\), preserve exponential inventory.

These transport conditions concern the packet resolution of a fixed-point-free cubic original \(Y\). The [near-involutive bound](an-exponential-bound-near-involutive-full-cycle-barbell-readings.md) instead counts original sites on long cycles; here every original site lies on such a cycle.

[Executable packet and genus identities](verify_cubic_seed_packet_equations.py)
