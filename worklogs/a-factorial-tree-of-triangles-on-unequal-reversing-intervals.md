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
The triangle inequality and the preceding bound force equality throughout. Thus (u) is on a shortest path between the two named permutations (M^{-1}) and (z M z^{-1}). At fixed (t,M) its inventory is at most (\operatorname{Cat}(k)), by the noncrossing permutations on the cycles of their difference. This holds independently of the native group test.

[Direct check on the original intervals, including the rational ranks and all permutation identities](verify_shared_triangles_on_the_reversing_intervals.py)

## Any reassignment of odd lengths on the same factorial stock

Keep the same station permutation (s) and numerical (c), and allow all odd lengths independently on its cycles. In every full planar case the native rational rank is at least (g-1), including choices for which the third visible bank becomes nontrivial.

First, for arbitrary station permutations in the unequal-interval construction, let (o) count the orbits of (P,cPc^{-1}), and let (g_v) be the sum of the genera of their permutation maps, choosing orientations so that the face permutation is (v) up to inversion and cyclic change. On a full planar page one has
\[
             b_1(N;\mathbb Q)\ge o-c(s)=\delta(s)-\delta(P)-\tfrac12\delta(v)+g_v .
\]
Indeed contract all primitive (s)-cycles, leaving a graph of free rank (1+\delta(s)). Each (v)-row projects to the signed sum of the (c)-edges traversed by its return. In each orbit of (P,cPc^{-1}) the sum of these rows vanishes: its backwards (c)-edges run from the inverse images of its sites by (c), and the forward (c)-edges run from the same set permuted by (P^{-1}). Thus all (v)-rows together have rank at most (c(v)-o). There are only (c(w)) remaining rows and (c(w)+c(v)=d+1) on (d) stations. The second expression follows by Euler's formula, (2(d-o)+2g_v=2\delta(P)+\delta(v)).

Write (h_r) for the number of three-cycles active in (P) at residue (r), meaning that their lengths give a nonidentity power, and set (h=h_0+h_1+h_2). Hence (\delta(s)=6g,\ \delta(P)=2h). The fixed equation (w^3=1) forces (\delta(v)=4g), giving (b_1\ge4g-2h+g_v).

For the indicated orientation of (A), the (p)-triple at (i) has support (T_i=\{1-2i,2\pi(i),-2\pi(i)\}). Consider just the incidences of the triples (T_i) on the left and (T_j+1) on the right, one edge per shared site. The negative odd site in (T_i) gives an edge to the right vertex (j=\pi(i)). Its negative even site gives a second edge at (j=\pi(i)+1) when this is at most (g). As (\pi^2=1), these two edge lists make the alternating path with consecutive right names (1,2,\ldots,g). The sole additional edge comes from (2g+1=-2g\pmod k), between the left and right vertices both indexed by (\pi(g)). This description allows parallel edges at small widths. The graph thus has cycle rank one, and deleting arbitrary triples on either side cannot increase it. Including the remaining singleton sites as rotation cycles only adds leaves and isolated single-edge components.

In (v_0) the active supports are precisely a subcollection of the left triples from bank 0 and shifted right triples from bank 2. For two permutations (b,d) the deficit (\delta(b)+\delta(d)-\delta(bd)) equals twice the difference between the number of faces and components of their map, plus twice its genus. This is at most twice the cycle rank of its incidence graph by Euler's formula. Hence (\delta(v_0)\ge2h_0+2h_2-2), for any signs of the active triangle rotations. A nonidentity product at either internal seam on a tetra costs exactly two: (p,q) belong to different order-three subgroups of (A_4) and every nonidentity element of its four-point action has defect two. Such a product is nonidentity whenever at least one of its two banks is active. If (B) counts simultaneous activations across the internal seams 01 and 12, the total gives
\[
             4g=\delta(v)\ge4h-2B-2\ge\tfrac83h-2.
\]
The last inequality follows tetra by tetra since three active banks give two simultaneous activations, two active banks give at most one, and one gives zero. Substitution yields (b_1\ge g-\tfrac32), hence at least (g-1) integrally.

## Orienting every triangle independently

Keep the same supports and permit either orientation of (A) on each four-set, as well as arbitrary valid odd lengths. The support of (p=RA) is now (T_i=\{\epsilon_i(2i-1),2\pi(i),-2\pi(i)\}), with independent signs. The original full-register construction still works at its original lengths since its tree used supports only. The bound below also applies to an arbitrary permutation \(\pi\) whenever its page passes, since the signed-support estimate does not use \(\pi^2=1\). At any lengths passing the full planar tests, write (b=b_1(N;\mathbb Q)). Then
\[
                                 9b\ge2g-8 .
\]
In fact finiteness is already impossible for (g\ge5).

In the external incidence graph between active (T_i) and active (T_j+1), direct each edge from the triple whose unshifted site is the odd site, toward the triple using an even site. A shared site uses exactly one odd site, except for the numerical wrap (2g+1=-2g\bmod k), which can give at most one extra edge. Thus away from the wrap every vertex has outdegree at most one. Each component of such a graph has at most one independent circuit. Each circuit uses at least one left and one right vertex, even for two parallel edges. The cycle rank including the wrap is consequently at most ((h_0+h_2)/2+1).

Let (t_{01},t_{12}) count the four-sets on which the two indicated banks have opposite activation status, and (t=t_{01}+t_{12}). The two internal defects sum to (h_0+2h_1+h_2+t) since each touched four-set contributes two. The external estimate using its incidence cycle rank gives (\delta(v_0)\ge h_0+h_2-2). Therefore
\[
                     4g=\delta(v)\ge 2h+t-2,
                     \qquad b\ge4g-2h .
\]
There is a second restriction from the same dihedral amalgam used above. All (w\)-returns still vanish in the amalgam. The internal (v)-cycles, though now allowed to use both (p) and (q), stay in single tetrahedral groups. Kill all vertex stabilizers, initially obtaining the graph with one independent generator at each four-set. For an external (v)-cycle, its (z)-steps stay at the one dihedral vertex. A powered (p)-step enters the tetrahedral vertex along the spoke of the old (R)-orbit and leaves along the spoke of the new (R)-orbit. If both external banks are inactive at a four-set, every such excursion there uses the same spoke on entry and exit. Its graph generator is absent from every relator. Thus (b\ge i), where (i) is the number of four-sets inactive on both external banks.

On each externally active four-set the number of unused banks is at most twice its contribution to (t). This gives (h\ge3(g-i)-2t). Combining with (t\le4g-2h+2) gives (3h\le5g+3i+4). Now (3b\ge12g-6h\ge2g-6i-8), and (i\le b) proves the bound. If (b=0), the bound directly gives (g\le4).
