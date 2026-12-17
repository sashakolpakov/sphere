# A factorial tree of three-cycle returns on unequal reversing intervals

For (g\ge1), the two-register quaternion page admits at least (\exp((\tfrac12+o(1))g\log g)) nonisomorphic full planar readings of degree (24g+3) with both visible returns active. The numerical pairing can be any involution on (g) names. Their native rational first Betti number is at least (2g). A separate free quotient retains one generator per matched pair of reflection orbits.

Use the [unequal reversing intervals](unequal-reversing-intervals-and-a-short-quaternion-repair.md) with station successor (c), station permutation (s), lengths (L_j) and (Pj=s^{L_j}j). Recall the station returns
\[
           w=s c^{-1}s^{-1}c^{-1},\qquad v=cP^{-1}c^{-1}P^{-1}.
\]
Fullness means that (vw) is one cycle. The planar defect equality is (\delta(w)+\delta(v)=d-1) on (d) stations.

## The registered family

Write (k=4g+1). Take station names (3j+r) for (j\in\mathbb Z/k), (r=0,1,2), with their numerical successor (c). On the inner names let (z(j)=j+1) and (R(j)=-j). Pair the (2g) nontrivial two-cycles of (R) into (g) four-sets. On each four-set let (A) be one three-cycle, leaving the fourth site fixed. The additional singleton of (R) is fixed by (A). Put (p=RA) and (q=pRp). On each four-set (R,A) give the natural action of (A_4), with (R) a double transposition. Thus (p^3=q^3=1), (q^{-1}=RpR), and
\[
                p q^{-1}p=p^{-1}q p^{-1}=R .
\]
For instance (RA,RA^2) project nontrivially to (A_4/V_4), hence have order three, and (q=RA^2). Use (s=(p,q,p)) on the three residues. Give length three to the sites moved by (p) on residues 0,2 and length one everywhere else. This gives (P=(1,q,1)) and (M=3k+12g=24g+3) original packets.

The three steps of (w) from residues 0,1,2, respectively, use (qp^{-1}z^{-1},\ pz^{-1}p^{-1},\ p q^{-1}). Its cube at zero is (Rz^{-1}Rz^{-1}=1), so (c(w)=k). The actions of (v) are (1,q^{-1},q^{-1}) on the three residues. They give (\delta(v)=4g=k-1), exactly the required defect. Substitution gives
\[
                  (vw)^3|_0=q^{-1}z^{-1}p z^{-1}=A z A z^{-1}.
\]
The two factors (A,zAz^{-1}) have total defect (4g=k-1). Thus their product is full precisely when their triples together connect the (k) sites. Indeed cutting each triple into two transpositions then gives a connected graph on (k) vertices and (k-1) edges. Every transposition in their order joins two distinct cycles.

Choose any involution (\pi) on (1,\dots,g). Use the triples
\[
         \{2i-1,-(2i-1),2\pi(i)\},\qquad 1\le i\le g,
\]
with the fourth site ( -2\pi(i)) in that four-set. Orient each triple in the displayed order. To see the connectivity of these triples and their translates by (+1), contract the pairs
\[
 O_i=\{\pm(2i-1)\},\qquad E_i=\{2i,-2(i-1)\}.
\]
These are (2g) disjoint pairs in the triples and their translates. The remaining singleton is (O_{g+1}=\{-2g\}). The edges still needed from packet (i) are (O_i E_{\pi(i)}) and (E_i O_{\pi(i)+1}). Following two edges from (O_i) reaches (O_{\pi^2(i)+1}=O_{i+1}). Thus the contracted graph is a single path, including every (E_i) exactly once. This proves fullness for every input.

On the long (b)-clock mark the interval starts and one of them as the origin. At most (M 2^M) such markings are available on an unmarked transport pair. They recover station labels, (p) from residue 0, (A=Rp), and then the named pairing from its triples. The same argument applies to the square pair: (b^2) determines (b) since (M) is odd and it is full; (a^2) reads (s^2) on each interval and (s=(s^2)^2). Thus forgetting markings costs (\exp(O(g))). The involutions with at most one fixed point already number (g!/(2^{\lfloor g/2\rfloor}\lfloor g/2\rfloor!)).

## Native constraints

Gauge the internal (b)-edges and use the fixed positive-level (U)-returns as in the unequal-interval calculation. This leaves an arrow for each (s)-step and each (c)-step on stations. Contract the two no-wrap (c)-edges over each numerical (j), leaving (k) vertices and (4k) arrows for the three bank actions and the wrap. Impose extra relations killing the primitive loop around every individual bank cycle of (p,q,p), separately on each bank. The resulting graph fundamental group before its remaining returns is free of rank
\[
                    3k+1-2c(p)-c(q)=6g+1.
\]
Indeed each of those primitive loops has an edge used once and used by no other such loop. Every lift of the powered (P)-step on banks 0,2 was a whole primitive loop, including the one-site case. Hence all (v)-returns are already trivial: on residue 0 they are products of transported whole loops and on residues 1,2 the remaining letters go around one (q)-cycle. At most (k=c(w)) first-return relations remain, giving rational rank at least (2g) for this quotient and for the original native group.

A direct free quotient follows from the action of
\[
                  A_4*_{\langle R\rangle}\langle R,z\mid R^2=1,\ RzR=z^{-1}\rangle
\]
on the (k) inner names. Use the same abstract (R,A) on all tetrahedral four-sets, fixing the extra singleton. The left factor acts diagonally in these coordinates, and the second factor acts by the numerical cycle and its reversal. The station edge loops from the three banks and wrap give (p,q,p,z), generating both vertex groups since (R=pq^{-1}p) and (A=Rp). Thus the stabilizer of a site in the free inner mother surjects onto its stabilizer in the amalgam. In the Bass–Serre quotient graph of the latter there is one dihedral vertex, (g+1) tetrahedral vertices and (2g+1) edge-group orbits. Killing its vertex groups leaves a free group of rank (g). Every (w)-return already vanishes by the relation (Rz^{-1}Rz^{-1}=1). Every (v)-return vanishes after killing the vertex groups: remove the conjugated closed (p)-orbit segments from banks 0,2 and only a cyclic (q)-return, or an empty path, remains. This free quotient therefore descends to the native group.

## A complete comparison at the numerical wrap

Another choice makes the first (v)-bank identify two independent live rotations. For any (u^3=1) on (k) names and any (t\in S_k), take the station actions and powered actions
\[
  s=(u,t,z^{-1}uz),\qquad P=(u,M,z^{-1}u^{-1}z).
\]
Use lengths one and five on the two (u)-banks and any valid per-cycle odd lengths on the middle bank, so (M) commutes with (t). Now (v_0=1) as a permutation. Its underlying two powered turns are based on the two different (u)-banks. The other visible actions of (v) are (u^{-1}M^{-1}, M^{-1}z^{-1}uz). From residues 0,1,2 the three steps of (w) are (t z^{-1}u^{-1},z^{-1},u t^{-1}). Direct multiplication shows that (c(w)=c(F), c(vw)=c(G)), where
\[
             F=t^{-1}z^{-1}t z^{-1},\qquad G=t^{-1}M^{-1}z^{-1}M^{-1}t z^{-1}.
\]
Their distance is (\delta(F^{-1}G)=d(M^{-1},z M z^{-1})), with transposition distance (d). If (G) is full, this bounds (c(F)-1) from above. On a planar page the other two banks give exactly
\[
      c(F)-1=\delta(v)=d(u,M^{-1})+d(u,z M z^{-1}).
\]
The reverse triangle inequality in this display's comparison with the preceding bound forces equality throughout. Thus (u) is on a shortest path between the two named permutations (M^{-1}) and (z M z^{-1}). At fixed (t,M) its inventory is at most (\operatorname{Cat}(k)), by the noncrossing permutations on the cycles of their difference. This holds independently of the native group test.

[Direct check on the original intervals, including the rational ranks and all permutation identities](verify_shared_triangles_on_the_reversing_intervals.py)
