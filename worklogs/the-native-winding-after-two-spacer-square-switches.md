# The native winding after two spacer square switches

Use the [fifteen-square height table](a-hidden-full-root-with-one-height-per-clock-cycle.md) with right actions. Fix \(m\) station numbers. In numerical order put the three blocks
\[
 (g_i,Q_i,A_i)\quad(0\le i<m),
 \qquad (g_{m+i},R_i)\quad(0\le i<m).
\]
Here each ordinary block \(A_i,Q_i,R_i\) has three consecutive sites with phases \(0,1,2\); each spacer \(g_l\) has one. The permutation \(F\) advances one numerical site. The clock \(K\) rotates each ordinary block and sends \(g_l\) to \(g_{l+1}\) modulo \(2m\). The permutation \(M\) acts by \((A_i,Q_i,R_i)\) preserving phase and sends \(g_l\) to \(g_{l+m}\).

Choose \(m=2(n+256)\). Pair the first and second halves of the station numbers by a bijection \(p\), preserving position on the first and last 128 entries of each half and acting arbitrarily on the \(n\) interior entries. Write \(\tau\) for the resulting involution on all \(m\) indices. In formulas below \(i\) is in the first half and \(j=\tau(i)\) in the second. Take \(D=M^{-1}\) on phases 1 and 2. On phase zero fix \(A_i\) and use the cycles
\[
        (Q_i,R_j,g_{m+i+1},g_{j+1}),\qquad
        (Q_j,R_i,g_{m+j+1},g_{i+1}).
\]
Spacer subscripts are cyclic. Direct multiplication gives \(D^2=K^{-1}MF\). Set the table transport \(A_{\rm tab}=DM^{-1}\) and \(B=1\).

For each pair exchange slots 2 and 3 of square 1 at **both** sites \(R_j\) of phase zero and \(g_{i+1}\). The former lies on the first displayed \(D\)-cycle, the latter on the second. At each altered row the equation \(8=z\) becomes \(8=z^{-1}\). The following result concerns the native boundary ports of the switched table.

**Winding lemma.** On all \(n\) interior pairs there are simultaneous disjoint native cap curves, with linear total material, that impose the two private product rows for each index, the \(A\)-height units, and these three rows for each pair:
\[
 x_i h_j x_j^{-1} h_{m+i}=1,\qquad
 h_i h_{m+i}=1,\qquad h_j h_{m+j}=1.
\]
Here \(h_l\) is the spacer height at \(g_l\), and \(x_i\) is the ordinary \(Q_i\)-height. In particular the first equation is available with the two *locally named* spacer letters. The \(K\)-rows also identify all spacer heights with one \(H\), and the equations imply \(H^2=1,\ x_i=H x_j H\).

## The actual four disk orders

The positive directed end of a height at true sheet \(x\) is the side-one end of square 2, slot 1 at sheet \(x A_{\rm tab}^{-1}\); traversing its band reads the positive ordinary height at \(x\). The other end has the negative sign. For a private phase \(f=0,1\), the disks containing the height ends at each \(u=i,j\) have pairs
\[
 (A_u^+,R_u^-),\quad(Q_u^+,A_u^-),\quad(R_u^+,Q_u^-).
\]
Each signed end in this display has phase \(f\). These disks give the three-band product \(h_{A_u}h_{Q_u}h_{R_u}=1\). Write \(G_u=g_u,\ G'_u=g_{m+u}\). The four remaining disk orders are
\[
\begin{array}{c|l}
 &\text{successive height ends}\\\hline
 1 & Q_i^+,A_i^-,A_i^+,R_i^-,G_i^+,{G'_i}^-\\
 2 & R_i^+,Q_i^-,G_j^+,{G'_j}^-\\
 3 & Q_j^+,A_j^-,A_j^+,R_j^-,{G'_i}^+,G_i^-\\
 4 & R_j^+,Q_j^-,{G'_j}^+,G_j^-
\end{array}
\]
Ordinary ends here have phase 2. Thus \(A_i^+,A_j^+\) give individual unit curves, and \(h_{R_u}=x_u^{-1}\).

For reproducibility the [symbolic native return computation](verify_twisted_spacer_height_winding.py) verifies every consecutive pair in these lists. It uses the actual old generator rotations sorted by (slot, square), and conjugates by the two indicated slot switches. On side zero a step takes the predecessor and then slot xor 1. On side one it takes slot xor 3 and then the successor. At ports or trivial bands 3 and 7 it changes side. Other ordinary slots are passed in their disk. The computation stops upon the next visit to the height flag. It keeps the numerical step and the arbitrary bank bijection as separate formal letters, cancelling only a letter against its inverse. The longest return has 55 old steps; any one step changes the numerical spacer position by at most two apart from evaluating \(p\) or its inverse in the indices relative to each bank. The guard entries are fixed by this relative permutation. Starting at an interior index, or at its previous position for the following-site convention, cannot reach a bank seam in a return. The symbolic identities therefore hold under every specialization in the stated family. The 44 ends are distinct; the four displayed disks and the twelve private two-end disks cannot belong to other interior pairs.

## Curves and material

Take the directed circuit \(Q_i,G_j,R_j,G'_i\) and the two circuits \(G_i,G'_i\) and \(G_j,G'_j\). Give each shared band \(G_j,G'_i\) two parallel lanes. In increasing disk order at its positive foot put the winding lane first and the two-band lane second, reversing the order at its negative foot. The four disk lists show that every disk arc then connects adjacent selected ends. The two \(A\)-units and all private curves use the remaining indicated turns. Distinct pairs use separate disks and strips. Each disk interval traverses at most a fixed number of the bounded first returns, so all curves and their cap sectors require \(O(n)\) incidences. Multiplying the four oriented bands gives the stated first row. The other two directed circuits give the local spacer rows with their displayed positive signs.

## The two even state returns

After the native \(K\)-equalities write all spacer heights as \(H\). The raw step \(z_{dD}=h_{dD}^{-1}z_d^{\epsilon_d}\) has \(\epsilon_d=1\) on the two switched sites and \(-1\) elsewhere. On the first four-cycle let \(Z_i=z_{Q_i}\). Successive substitution starting with \(z_{R_j}=x_j Z_i^{-1}\) gives
\[
            (Z_iH)^2=x_i^{-1}H x_jH .
\]
The switch at the last site of the second cycle gives \((Z_jH)^2=x_j^{-1}H x_iH\). The winding and spacer equations set both right sides to one. These substitutions alone leave one freely variable height per interior pair after the other height is expressed using the winding. The lemma supplies the native band equations and finite state powers. A count of unmarked spheres requires a numerical readout that remains valid with that free height.
