# The height ribbon and private three-cycle returns

Let permutations act on the right in the [height-clock table](a-hidden-full-root-with-one-height-per-clock-cycle.md). Assume that \(V,K\) commute, \(F\) is the numerical full cycle, \(D^2=VF\), \(A=D(VK)^{-1}\), and \(B=1\). The planar placement uses a noncrossing \(K\) in \(F\) order. The following calculation also applies when \(D\) has many cycles.

## The ribbon on one ordinary band type

Bypass ports and the zero letters 3 and 7 as in the [mixed height-bank construction](folded-chords-in-the-mixed-height-banks.md). Retain the bands at square 2, slot 1. Give the two ends the signs \(+,-\) on the first and second chart, respectively. Index a band of sheet \(i\) by the ordinary height address \(x=iA\). Traversing from its negative end gives the word \(h_x\). Write \(M=VK\) and \(J=FK^{-1}\).

The first-return rotation on these band ends is
\[
     -_x\longmapsto +_{xM^{-1}},\qquad
     +_x\longmapsto -_{xMJ}.
\]
Indeed on the first side take the previous occurrence before switching by xor 1. On the second side switch by xor 3 before taking the next occurrence. Switch chart when bypassing a port or one of the two zero letters. Starting at square 2, slot 1 on the first side takes 42 steps to the other side, with raw sheet word \(AKD^2K^{-1}A^{-1}\). Starting on the second takes 15 steps to the first with word \(AD^{-1}\). Conjugating both by the address change \(i\mapsto iA\) gives the displayed maps. The verifier traces these two words on the original fifteen square types.

In particular the disks supporting these bands are indexed by the \(J\)-cycles. In the cyclic order of such a cycle put the successive port pairs \((-_x,+_{xM^{-1}})\). The positive-height edge from \(-_x\) to \(+_x\) runs from the disk at \(x\) to the disk at \(xM\). When \(K\) rotates consecutive blocks, the last sites of all blocks form one numerical \(J\)-cycle. Every other site is a fixed point of \(J\) and contributes a two-port disk to this ribbon. Thus an \(M\)-orbit missing the last sites yields a private circuit with its height product as an actual attaching word. On orbits that meet those sites, the paths between visits have both endpoints on the numerical disk. Their compatibility is tested by their actual cyclic positions there.

## A factorial family

Take odd \(k\) and any \(\sigma\in S_k\). Use \(3k\) numerical blocks in order \(A_i,Q_i,R_i\) for \(i=0,\ldots,k-1\). Each block has three consecutive sheets numbered \(0,1,2\), cyclically permuted by \(K\). Let \(\pi\) be the product of the triples \((A_i,Q_i,R_{\sigma(i)})\) and put \(V(j,l)=(\pi j,l-1)\), with the second coordinate modulo three. Thus \(M\) acts by \(\pi\) at each phase. On phases 1 and 2, \(VF\) likewise acts by \(\pi\). On phase 0 it acts by \(S(j)=\pi(j)+1\) modulo the number of blocks. This gives
\[
       A_i\longmapsto R_i\longmapsto Q_{\sigma^{-1}(i)}
             \longmapsto A_{i+1},
\]
so the phase-zero action is a full cycle for every input. Use the unique square root within each odd cycle of \(VF\). In particular \(D=\pi^2\) on the two internal phases.

On each of the two fixed-site phases of \(J\) take each three-step private height circuit. They give \(h_{A_i} h_{Q_i}h_{R_{\sigma(i)}}=1\). On the numerical disk take the single-band circuit for \(h_{A_i}\) at the last site of each \(A_i\) block. Its ends occupy the consecutive \(A_i,Q_i\) slots, so these \(k\) circuits are disjoint. All three batches together cost \(7k\) traversals. Distinguishing the fixed square types, the numerical origin and the three block roles recovers \(\sigma\) from the original incidence, since \(K,A,D\) recover \(V\) and \(F\). These choices have at most exponential marking cost.

Write \(x_i=h_{Q_i}\). The successful height rows say \(h_{A_i}=1\) and \(h_{R_{\sigma(i)}}=x_i^{-1}\). On each internal phase the native relations \(z_j^{-1}=h_{jD}z_{jD}\) become exactly
\[
 z_{A_i}=y_i x_i,\qquad z_{Q_i}=x_i^{-1}y_i,\qquad
 z_{R_{\sigma(i)}}=y_i,\qquad y_i^2=1.
\]
The second phase supplies an independent \(v_i\) in place of \(y_i\). Eliminating the three states around their native cycle gives these formulas reversibly.

On the outer \(S\)-orbit let its positions be \(j\) modulo \(b=3k\), take \(L_0=1\), and use \(L_{j+1}=L_j h_{j+1}\). These values are periodic because each contiguous triple along the \(S\)-orbit contributes \(1,x_{\sigma^{-1}(i)}^{-1},x_{\sigma^{-1}(i)}\). Put \(\delta=(b+1)/2\). The outer solution is
\[
                       z_j=L_j^{-1}t L_{j+\delta-1},\qquad t^2=1.
\]
Indeed the native step sends \(L_j z_j L_{j+\delta-1}^{-1}\) to its inverse because \(2\delta=1\bmod b\). The single orbit has odd length. Hence the exact group after these disjoint caps is \(F_k * (\mathop{*}_{2k+1}C_2)\).

At \(k=7\), \(\sigma=(1,4,5,6,0,2,3)\) in image-list notation, seven additional disjoint two-band curves normally kill all seven free letters. The certificate checks their individual words in this free product, including signs and conjugacy, and their simultaneous disk turns. It gives the free product of fifteen involutions for this input. The geometric construction and free-product calculation apply to every permutation. The seven final positions are a certificate for the specified input.

[Symbolic ribbon trace, native group substitutions and simultaneous cap certificate](verify_private_triple_height_ribbon.py)
