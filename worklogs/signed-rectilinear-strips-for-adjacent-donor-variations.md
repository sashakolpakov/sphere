# A signed rectilinear chart for adjacent donor variations

For every permutation (p) on (n) sites the registered construction has a sphere of size (O(n+\sqrt{nC(p)})), where (C(p)) counts proper horizontal-vertical crossings in the drawing below. The chart adds a decreasing preparatory donor at every site. The long variable words on the resulting bands are signed lists of crossings along individual straight segments. The register still recovers (p) with polynomial ambiguity. [Preparatory cost and inverse](decreasing-preparations-for-donor-prefixes.md) · [Annular sector compression](annular-sector-compression-for-donor-cut-trees.md)

Write (x_t=p_t) for the site visited at time (t), and (\tau_i) for the time of site (i), both indexed from one. For (1\le t<n), draw an oriented horizontal segment from ((x_t,t+1/2)) to ((x_{t+1},t+1/2)). For (1\le i<n), draw an oriented vertical segment at (x=i+1/2) from height (\tau_i-1/2) to (\tau_{i+1}-1/2). Count only interior intersections of the two segments in (C(p)).

## From the free-group variation to proper crossings

Set (Z_t=y_1\cdots y_t) for the genuine letters and (Z_0=1), so the genuine generator (y_t) reads (Z_{t-1}^{-1}Z_t). Let (E_i) be the chronological product of genuine letters with time less than (\tau_i) and site less than (i). For adjacent sites put (u=\min(\tau_i,\tau_{i+1})), (v=\max(\tau_i,\tau_{i+1})), and (\delta=\operatorname{sgn}(\tau_{i+1}-\tau_i)). In both directions the two (E)-words have identical initial letters through times (s<u). The remaining difference is exactly

\[
 E_i^{-1}E_{i+1}=\left(\prod_{u\le s<v,\ x_s\le i}^{\text{increasing }s}y_s\right)^{\delta}.
\]

In the new basis each maximal consecutive time run ([a,b]) of that product reads (Z_{a-1}^{-1}Z_b). Distinct runs have different, increasing endpoint indices, so these expressions are reduced after omitting (Z_0). At an internal transition (u\le t<v-1) a surviving letter occurs exactly if (x_t,x_{t+1}) lie on opposite sides of (i+1/2). This is a proper crossing in the displayed drawing. Its sign in the oriented vertical read is (\delta\operatorname{sgn}(x_{t+1}-x_t)). For a downward vertical segment the factors occur in reverse temporal order. There may also be an initial letter at (t=u-1>0) when (x_u\le i), and a final letter at (t=v-1) when (x_{v-1}\le i), with the same inversion convention. Let (F(p)) count these endpoint letters. Thus

\[
 \sum_{i=1}^{n-1}|E_i^{-1}E_{i+1}|=C(p)+F(p),\qquad
 0\le F(p)\le 2(n-1).
\]

The total genuine length is (2n-1). The exact weighted native inventory from the preparatory formula therefore becomes (40n-10+5[C(p)+F(p)]).

## The compressed sphere and the planar reads

In this preparatory chart each genuine site has strict and inclusive words (v_i,v_iy_{\tau_i}) with fresh (v_i). Each preparatory site has empty strict word and inclusive word equal to its preparatory letter. At (i=1) this is just (v_1). At (i>1) it is (v_i E_i^{-1}E_{i-1} v_{i-1}^{-1}). Each such variation uses each individual unsigned (Z_t) at most once. Hence all the actual donor letters and their strict and inclusive words also use each unsigned letter at most once. The other private variables are distinct units. Break the long baseline at the same private separators and donor boundaries as in the annular sector construction. This gives (O(n)) pieces with bounded multiplicity on each blue row. The hard chambers and the genuine-register inverse have the same linear and polynomial bounds as before. The relative sampling estimate applied to (Q=O(n+C(p))) chambers and (O(n)) hard data proves the stated size.

The vertical segments can be joined by short horizontal pieces at their matching endpoint heights to form one simple staircase monotone in (x). The horizontal segments are mutually disjoint, and the successive proper transverse crossings of a fixed horizontal segment with that staircase alternate sides. A proper crossing occurs in a native correction word with the signed read just computed. A perimeter bound for an actual annular disk cut would also have to identify the connections of the copies of these words through the native face disks and their private separators. The square-root estimate uses only bounded multiplicity and the actual band words.

The [verifier](verify_rectilinear_donor_strips.py) checks the signed reduced word against the literal segment drawing on every permutation through size seven, 5,913 layouts. It checks the complete price and per-letter multiplicities on 42 native word tables and compiles 22 physical disk systems.
