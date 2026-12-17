# Two signed return families on the same generators

Let \(a\) rotate three darts at each of \(2j\) vertices. Choose two involutions \(b,d\) on these \(6j\) darts, allowing fixed ends. Interleave their slots, in that order, around each vertex. Assume this joint map is connected and plane. The two individual edge sets may each be disconnected. A convenient exact test uses two copies of the darts and the permutations
\[
 K(A_i)=B_i,\quad K(B_i)=A_{a i},\qquad
 E(A_i)=A_{b i},\quad E(B_i)=B_{d i}.
\]
The test is transitivity of \(\langle K,E\rangle\) and \(c(K)+c(E)+c(K^{-1}E)=12j+2\).

Pair the triangular cycles of \(a\) by any involution \(p\) with \(pap=a^{-1}\), exchanging different vertices in every pair. Give the two vertices of each pair opposite letters of the same name. Write \(W(b,p)\) for the signed words read around \(bp\). Then the single native table on \(24j\) tetrahedra has group
\[
          \langle x_1,\ldots,x_j\mid W(b,p),\ W(d,a^{-1}p)\rangle .
\]
Indeed, set \(R(A_i)=A_{pi}\), \(R(B_i)=B_{a^{-1}pi}\). Checking a dart of each type gives \(RKR=K^{-1}\) and \(R^2=1\). The cycles of \(K\) are the original vertices with both sets of ports. Applying the [signed return presentation](reversing-cycle-registrations-and-the-remaining-signed-words.md) to \((1,K,E,R)\) therefore leaves one common generator per vertex pair. The remaining permutation \(ER\) restricts to \(bp\) on the first layer and \(da^{-1}p\) on the second. Thus the two normal closures act on the very same free group. A trivial joint presentation gives a sphere by the native criterion. On one fixed joint chart at most \(48\cdot12j=576j\) choices of \(p\) give the same unmarked output, since the image of a root fixes the connected base after assigning colours and shores.

## Independent repairs at one fixed chart

At pair \(i\), write the two vertices as \(u_i,v_i\), each with slots \(0,1,2\) in positive cyclic order. In each edge family match slot zero of \(u_i\) to slot zero of \(v_i\). For \(1\le i<j\), use the first family also to join slot two of \(u_i\) to slot one of \(u_{i+1}\). Leave all remaining ends fixed. This is a connected plane joint chart. After suppressing fixed ends its underlying graph is a path with a pendant double edge at each path vertex. Its only cycles are the disjoint digons. More formally, the backbone edges are bridges and splitting the rotation map at all these bridges gives \(j\) plane digons. Reattaching bridges preserves genus.

At each pair choose a phase \(e_i\in\{0,1,2\}\), so \(p\) sends slot \(k\) to slot \(e_i-k\) at the opposite vertex. The first family kills exactly the generators with phase zero. To check this, superpose the physical transpositions and the pairing transpositions. Path components retrace with opposite signs. A polygon alternates physical and pairing steps. Pairing steps each meet one \(u\) and one \(v\), so the physical edges on a polygon must have equal total numbers of \(u\)-ends and \(v\)-ends. Every backbone edge has two \(u\)-ends and every other physical edge has one end of each kind. Hence every polygon stays on one pendant pair and is a digon precisely at phase zero. This gives the indicated unit relator. The second family's identical pendant test uses the phase \(e_i-1\), giving the unit relator at phase one. Consequently the first quotient is free on the nonzero phases, the second is free on the phases other than one, and the joint quotient is free on the phase-two pairs.

In particular, among the \(3^j\) tested phase registrations, precisely \(2^j\) pass. For even \(j\), \(\binom{j}{j/2}\) pass while each individual quotient is free of rank \(j/2\). The named vertex partners were prescribed throughout. A superexponential bound would require a count gaining from the choice of partners as well. The formula above also applies when \(p\) exchanges vertices in different components of either individual chart.

The [verifier](verify_joint_return_families.py) checks all 1,092 assignments for \(1\le j\le6\), the free presentations of both factors and of the joint quotient, and 39 direct sphere-recognition decisions for \(j\le3\).
