# Independent shifts on separated pivot and packed visits

In the [capped four-role registration](ports-in-the-colour-kernel-of-a-phased-sextuple.md), let the exterior cycle read all the pairs (D_i,\bar D_i) first, then all the quadruples (B_j,C_j,\bar C_j,\bar B_j), in increasing numerical order within each bank. Insert the same three exterior cap sites between each (B_j,C_j) as before. The permutation (\pi) still registers (D_i) to the packed block (j=\pi(i)). In particular the old involution sends (e_{D_i}) to (M_{\bar B_j}), identifying the partner in the marked table.

The mother is (C_2*C_2*C_2) on the involutions (e,t,rt). The old table is the [opposite-rotation cubic chart](adding-corner-returns-in-the-modular-schreier-action.md) with matchings (1,p,x=pu^{-1}). The target site paired by (t) remains (h(i)). At each owner put phase (+1) on (R_{\bar C}), phase (-1) on (M_C) and zero elsewhere. Write (T(i)=i+1\pmod k). **For every (\pi\in S_k) and both independently chosen shifts (a,b\in\mathbb Z/k), one can add (18k) darts, retain the old returns and adjoin just two generators (Z,W).** The new relators are precisely the following cycle products, up to reverse readings:

- ((U_i Z)(U_{T^a\pi(i)}Z)\cdots), on the cycles of (T^a\pi).
- ((V_i W)(V_{\pi^{-1}T^b(i)}W)\cdots), on the cycles of (\pi^{-1}T^b).

Here the original path labels (U_i,V_i) are the signed site words on the following two walks. Use the local site indexing (0,\ldots,27) of [the port table](ports-in-the-colour-kernel-of-a-phased-sextuple.md), and number each positive corner by (3s+c+1). Negative signs traverse the (rt)-reverse.

| Passage | Corner edges |
|---|---|
| Exterior pivot of (i) to long-face packed visit of (\pi(i)) | (-52,67,21) |
| Exterior packed visit of (\pi(i)) to long-face pivot of (i) | (8,68,-54,-24) |

The two walks use distinct private intermediate vertices. These facts are local in the (re)-orbit table. The two long orbits can be followed without a search. On the exterior type-1 orbit the left successor is (u^{-1}). On the long type-2 orbit it is (x^{-1}). At the first exterior index (s) of any pair or quadruple, let (v) be the last exterior index of the preceding pair or quadruple. Then (x(e_s)=L_v, x(L_v)=R_{\bar v}, x(R_{\bar v})=e_{\bar v}). The index (\bar v) starts that preceding block. The cap leaves all three steps intact. Consequently the two banks are intervals in each long orbit and the two numerical orders run oppositely. At all shorter vertices the same two local table rows and the same intermediate rotations apply each time. Planarity of the cubic anchor follows from the original (p,u) map: the (D,\bar D) pairs are consecutive, both (B,\bar B) and (C,\bar C) are nested within each quadruple, and the cap only changes that quadruple. The additional variable (t) registration leaves this anchor fixed.

Insert one slot at each end of each traversed edge, pairing its two slots under (t). Join successive slots by (e) at private intermediate vertices. At each end hub, put one new (r)-orbit of (k) spokes in each of its two disjoint bank intervals. In each orbit use the reverse of the old angular order. This is the [paired-star insertion](a-pair-of-stars-for-shifted-cross-visit-schreier-returns.md) twice with disjoint intervals. Pair the first pair of new rotations under (t) from terminal packed index (j) to initial pivot index (T^a j). Pair the other two from terminal pivot index (i) to initial packed index (T^b i), whose owner is (\pi^{-1}T^b i). These pairings reverse the new rotations, so (trt=r^{-1}) holds for both choices. The old (te)-cycles stay in place. On added darts the successor traverses exactly one displayed passage, reads its star label, and goes to the specified next passage. This accounts for fourteen corner slots and four star arms per owner; all added (te)-cycles occur as the stated reads and their inverses.

For a single packet the old singleton and bigon substitutions leave (A=Y_{14},B=Y_{18},C=Y_{23}) (one-based indices). They give
```
old row   (AB)^3(CA)^3
U         B^-1 C A
V         C B^-1 A^-1
```
The [array verifier](verify_separate_bank_star_shifts.py) checks the reduced words, actual orbit decompositions, signed first returns, Euler equality and separate involutions.

## Rank on a family of imprimitive actions

Let (k=gl) with (g) even, and write the clock position as (r+gj) with (0\le r<g), (j\in\mathbb Z/l). Choose any perfect matching (s) on the (g) residues and an arbitrary (c_r=c_{s(r)}\in\mathbb Z/l) for each pair. Take
```
F(r,j)=(s(r),c_r-j),   π=F,   a=0,   b=−g.
```
Both (F) and (G=T^gF) are fixed-point-free involutions; the two displayed returns now run round the pairs of (F) and (G), respectively, since (\pi^{-1}T^{-g}=G^{-1}=G). There are ((g-1)!!\,l^{g/2}) distinct named registrations. They preserve the partition into (g) residues of size (l).

Assign visit values (0,\lambda_i) to the pivot and packed physical sites of owner (i). Give each original (Y_s) the value at (h(s)) minus that at (s). These define characters of the old group. Indeed, in one packet they assign (1,-1,-1) times (\lambda_i) to (A,B,C). The reduced row has value zero. In the [two-exception tour rule](ports-in-the-colour-kernel-of-a-phased-sextuple.md#same-visit-comparisons-leave-a-chord-obstruction-for-every-phase), a switched packet on its own would give rows reading the single visits separately with values (\pm\lambda_i). Hence this local transition is straight and assembling arbitrarily many packets still makes all old returns zero. Our two new walks read (\lambda_i,-\lambda_i). Writing (z,w) for the star values gives
```
λ_i + λ_F(i) = −2z,       λ_i + λ_G(i) = 2w.
```
Therefore (\lambda_{T^g i}=\lambda_i+2(z+w)). In every torsion-free target this forces (w=-z); every residue has one value and opposite residues sum to (-2z). Conversely these are all constraints on the indicated characters. There are (g/2+1) independent integral outputs: take the local (Y_{14}) on one residue of each matched pair and the star (Z) as independent basis elements and assign the other values as above. This proves an actual quotient onto (\mathbb Z^{g/2+1}) while computing the rank removed on this subsystem. A finite final group would require further rows acting on those generators.
