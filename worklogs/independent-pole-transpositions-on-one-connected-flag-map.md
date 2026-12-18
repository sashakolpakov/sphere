# Exactly exponentially many rigid pole bijections on one connected map

In the [negative-letter reduction of the flag mother](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md), two fixed bijections on one plane map can differ by a single transposition even when both have unique lifts on every sheet set. The moves can be made independently. For every $s\ge1$ the following connected marked map, with $n=6s-1$ in that reduction, has **exactly $2^s$ fixed pole bijections**. All present the trivial group. The choices are distinct up to isomorphisms of unrooted maps preserving the supplied pole types and marked darts.

## The record

At position $i=1,\ldots,s$, name positive occurrences $0_i,\ldots,7_i$. The local columns in their positive orders are $a_i=(0_i,1_i,2_i)$ and $b_i=(3_i,4_i,5_i)$. A shared column $c$ lists $6_1,\ldots,6_s,7_s,\ldots,7_1$. For the identity pole bijection use the following linear rows, preceding each by its negative occurrence as usual:
$$
 a_i:(0_i,4_i),\qquad b_i:(6_i,1_i,5_i),\qquad
 c:(3_1,7_1,2_1,\ldots,3_s,7_s,2_s).
$$
Use the signed turn rotations and edge involution of the negative-letter reduction. There are $8s$ positive occurrences, $2s+1$ letters, $4s+2$ vertices and $10s+1$ edges. The map is connected: at each position the edges through $c$'s incoming or outgoing pole join both local pole pairs to the shared poles. More explicitly, the successors of the darts at the negative $a_i,b_i$ go to the incoming poles of $a_i,c$, respectively; the predecessors of the negative $a_i,b_i$ come from the outgoing pole of $b_i$ in both cases. The transition $1_i\to5_i$ joins outgoing $a_i$ to incoming $b_i$, $6_i\to1_i$ joins outgoing $c$ to incoming $a_i$, and $7_i\to2_i$ joins outgoing $c$ to incoming $a_i$. Also $3_i\to7_i$ joins outgoing $b_i$ to incoming $c$, and the final $R2_s$ reaches $N_c$, joining outgoing $a_s$ to outgoing $c$. These edges connect all poles.

Here is a face count directly from the two permutations. Write $R,L$ for departing and arriving darts, on both positive and negative occurrences, with $a_i,b_i,c$ in dart subscripts denoting their negative occurrences. For brevity in each entry below suppress the position $i$ unless a shifted or boundary position is shown. The three circuits for each $i$ are
$$
       (R1,L4),\qquad (Ra),\qquad (Lb).
$$
For $i<s$ there are three further circuits, where a prime means position $i+1$:
$$
 (L1,R6',L0',L2',R7),\qquad (R2,Rb',L6,L5),\qquad
 (R3,L7',R4',R0',L3',La,R5).
$$
The four boundary circuits are
$$
\begin{aligned}
 &(R0_1,L3_1,L7_1,R4_1),\\
 &(L0_1,L2_1,Lc,La_s,R5_s,R3_s,L6_s,L5_s,R2_s,R6_1),\\
 &(L1_s,R7_s),\qquad (Rb_1,Rc).
\end{aligned}
$$
These follow by stepping across the row edge then around the column rotation; their lengths sum to $20s+2$, the total number of darts. Thus there are $6s+1$ faces and the rotation is planar.

## The fixed bijections and their groups

Only $c$ has multiplicity $2s$; all other multiplicities are three. In particular the $c$ mate is fixed. At each $i$ independently use either the identity or the transposition exchanging the mates of $a_i,b_i$. In the identity phase the two local walks read $a_i b_i$ and $c a_i b_i$, and the part of the $c$ walk in that block reads $b_i c a_i$. In the exchanged phase the walks from $M_{a_i},M_{b_i}$ visit the left ports $(0_i,7_i,2_i)$ and $(6_i,1_i)$, ending at $N_{b_i},N_{a_i}$ as required. The part of the common $c$ walk visits $(3_i,4_i,5_i)$. Its last passage reaches the departing dart $R2_i$, as in the identity phase, so successive parts concatenate in order. All ports are covered once.

In the identity phase the two relations $a_i=a_i b_i$, $b_i=c a_i b_i$ give $b_i=1$ and $a_i=c^{-1}$. In the exchanged phase $a_i=a_i c a_i$, $b_i=c a_i$ give the same conclusions. On making these eliminations every factor of the common $c$ word, either $b_i c a_i$ or $b_i^3$, becomes one. Hence $c=1$ and the full group is trivial.

For exhaustiveness regard any degree-preserving candidate as a permutation $H$ of the local pole names relative to identity. Let $I$ contain those $i$ with $H(a_i)=b_j$, and denote $j$ by $\pi i$, so $\pi:I\to J$ is a bijection onto its image. The $M_{b_i}$ walk runs through $6_i,1_i$ and exits at $N_{a_j}$, forcing $H(b_i)=a_j$. Thus on $I^c$ there are bijections $\alpha,\beta:I^c\to J^c$ with $H(a_i)=a_{\alpha i}$ and $H(b_i)=b_{\beta i}$.

If $i,\pi i\in I$, the $M_{a_i}$ walk visits $0_i,7_{\pi i},2_{\pi i}$ and exits at $N_{b_{\pi^2 i}}$. Hence $\pi^2 i=\pi i$ and $\pi i=i$. If $i,\alpha i\in I^c$, the $M_{b_i}$ walk visits $6_i,1_i,5_{\alpha i}$ and exits at $N_{b_{\beta\alpha i}}$. Therefore $\alpha i=i$. The $M_{a_i}$ walk then exits at $N_{a_{\beta i}}$, forcing $\beta i=i$. It follows by bijectivity that every index in $I\cap J$ or $I^c\cap J^c$ keeps its own local pair. If $I\ne J$, choose $y\in J\setminus I$, put $x=\alpha y\in I\setminus J$, and $z=\pi x\in J\setminus I$. The $M_{a_y}$ walk visits $0_y,4_x,5_z$ and exits at $N_{b_{\beta z}}$, although its prescribed mate is $a_x$. Thus $I=J$, proving there are no other fixed bijections.

Finally the unique incoming pole for $c$ intrinsically supplies a marked dart. A rotation-preserving automorphism of a connected map fixing a dart fixes everything, so these bijections give distinct records even without an extra root. In particular at $s=1$ the departure from one rigid answer to the other has connected two-pole support in the incidence graph. The family provides a fixed exponential base in the number of rigid answers; a superexponential family would require a larger occupancy per site.

[Checks of planarity and the fixed-point equation](verify_independent_pole_transpositions.py).
