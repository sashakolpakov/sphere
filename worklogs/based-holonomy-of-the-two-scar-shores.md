# Based holonomy at the two rear scar shores

In the original mirrored sphere, two meridians of the same knot, reached along the two edges of a rear bigon, give a mod-two class-two invariant. It reads one inversion of the permutation. The 28-face cut separates those two accesses. The opposite-shore loop has a fixed even linking with the knot in the tested fixtures. The alternative comparison against the chronological red lobe also vanishes there.

## The uniform four-loop calculation

Fix a low row $j$ and another low row $i$. Use a basepoint in the star of $t$, disjoint from all the knots. A scar walk has the successive vertices

$$
t,\ R_{j-1},\ P_{j-1},\ w_j,\ h_j,\ R_j,\ t.
$$

The rear edges at the beginning and end are paired by continuation on one side of the oriented disk. Let $g=0,1$ specify the two choices. Choose an initial smoothing $E_g$ disjoint from the knot. Insert a small meridian of $K_j$ on the terminal portion at $h_j$ to obtain $O_g$. Take the interior of the meridian in a ball that misses $K_i$, and use the same local meridian and the same path from $h_j$ to $R_j$ for both choices. This construction in the original sphere allows either initial smoothing.

The loop $U_g=E_g^{-1}O_g$ is the local meridian transported to $t$ along that terminal path and its $g$-edge from $R_j$ to $t$. The other sections cancel as based paths. If $a_0,a_1$ denote the two paths from $t$ to the local meridian and $u$ the meridian, then $U_g=a_gu a_g^{-1}$. Hence $U_0 U_1^{-1}=[a_0a_1^{-1},U_1]$. The common terminal segment cancels in $a_0a_1^{-1}$, leaving the rear bigon $\beta_j$.

Use the upper-unitriangular group $UT_3(\mathbb F_2)$, with horizontal coordinates the two mod-two meridian counts of $(K_i,K_j)$. The knots form an unlink, so such a representation exists. The central entry of a commutator of elements with horizontal pairs $(a,b),(c,d)$ is $ad+bc$. The meridian $U_1$ has pair $(0,1)$. Therefore the answer is $\operatorname{lk}(K_i,\beta_j)\bmod 2$, equal to one precisely when $i<j$ and the height of $i$ exceeds the height of $j$. Changing central lifts, basing gauges or either meridian orientation leaves that bit unchanged. The two-loop version using just the odd smoothings additionally requires the initial loops to have equal group values for the pair. The native checks below verify the stronger fact that their tested even smoothings have identity value. [Rear bigon intersection with the five-sided disks](mirrored-sentinel-ears-have-a-dual-unlink.md#reading-the-permutation-by-integral-linking-in-the-original-sphere)

## The cut and the alternative red component

In the Whitney choice used here the knot is on the target shore of the shifted disk. At both $h_j$ and $P_{j-1}$ that shore contains the outgoing numerical target direction. On the opposite shore a push-off inside the scar collar has a fixed homotopy class relative to the displaced knot. Its middle arc can be moved in the normalized disk onto

$$
R_{j-1},\ h_{j-1},\ m,\ P_j,\ R_j.
$$

This arc avoids every knot vertex and the Whitney patch. The choice of the two incident edges at $m$ is made in the same octagonal component of the normalized link. The disk shore and the disjoint collar of this arc give the same pushed-off loop. In each tested fixture it has own linking zero on the opposite shore. A local meridian insertion is possible on a given shore when its knot strand is accessible there. The opposite-shore insertion used in the original-sphere differential fails this condition after the prescribed Whitney displacement. The other events have disjoint disk direction sets at $m$ and share no points with these two apex segments. [Native scar charts](verify_mirrored_clock_disks.py)

For the red comparison let $C_j$ be the chronological four-cycle on $Z^C_{j-1},Z^C_j,Z^C_{j+1},Z^C_{j+2}$. Fix $i\ne j$. Its linking with $K_i$ is zero. Base the actual $K_j$ at $t$ using the unique spoke to $q_{C+2}$ and return over that spoke. In the tested charts the target scar has mod-two $C_j$ charge one and the opposite scar has charge zero. In the $(K_i,C_j)$ Heisenberg representation, the target scar has exactly the value of this based $K_j$ and the opposite scar has identity value. In particular the central bit of the target scar times the inverse of this comparison loop vanishes. The red calculation takes place in the original sphere. Identifying a red longitude with a surgery-dual core in a different filling requires a separate transfer argument.

## Native verification

Run the following in an environment with Regina and SymPy available.

```sh
python worklogs/verify_based_scar_holonomy.py 2 3 1
```

The verifier builds the full target run exchanges, separates the $k$ vertices, and orients each true dual edge using the two embeddings of its primal triangle. For each knot it solves the mod-two coboundary equations with a unit right side on its primal edges. For a knot pair it solves for the third coordinates on dual edges, imposing identity around each primal edge outside the chosen pair. It verifies all the resulting relators. Test loops follow ordered dual steps in actual tetrahedron corners. A common path in the unpunctured $t$-link attaches every loop to the same tetrahedron flag. Discarding this basing changes some central values for loops of odd horizontal charge.

For each of eight choices of starting edge embeddings and corner ordering, the verifier records the complete group values. It recovers the following sets of earlier higher rows from the two unrestricted odd smoothings. It checks separately that the opposite-shore representative is even and that the two red comparisons vanish. [Native holonomy verifier](verify_based_scar_holonomy.py)

| Heights | Row 4 | Row 8 | Row 12 | Row 16 |
| --- | --- | --- | --- | --- |
| $2,3,1$ | ∅ | ∅ | $4,8$ | |
| $1,3,2$ | ∅ | ∅ | $8$ | |
| $2,1,3$ | ∅ | $4$ | ∅ | |
| $3,2,1,4$ | ∅ | $4$ | $4,8$ | ∅ |
