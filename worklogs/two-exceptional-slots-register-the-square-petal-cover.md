# Two exceptional slots register the permutation in the height-square cover

Consider the crossed stock on $2m+1$ height addresses $L_i,M,H_i$ with $0\le i<m$. Its pairing is $\pi(L_i)=H_{\mu i}$, $\pi(H_j)=L_{\mu^{-1}j}$, $\pi(M)=M$. Use the fifteen-square table with the shifted middle slot in row 14. In the following calculation assume the private comparisons and the two pins have been imposed, so that the group is free on $u_i=h_{L_i}$. The register is conditional on having those relations in any donor to which it is applied. Its address calculation applies to every $\mu\in S_m$. [Native height table](a-hidden-full-root-with-one-height-per-clock-cycle.md) · [Crossed-bank equations](folded-chords-in-the-mixed-height-banks.md)

Put $H=\langle u_i^2:0\le i<m\rangle$. In the subgroup cover there is one rooted exceptional edge and a different exceptional edge at each $s_i=Hu_i=Hu_i^{-1}$. **Two squares per index, together with the rotation of the root edge, register $\mu$.** This uses a common edge at each satellite. [Schreier calculation of the distinct satellites](signed-height-cosets-and-their-exact-rank-cost.md)

To see the positions, write $E_j,O_j$ for the two sheets at height address $j$. From the based port type $(0,0)$, fixed paths in the ordinary pair of port permutations reach the two exceptional slots of square 8 with the following sheet transports in right-action order.

| Slot | Transport from the based port type | Base address for the copy on $E_{L_i}$ |
| --- | --- | --- |
| $(8,0)$ | $D^{-1}$ | $E_{L_i}D=E_{H_i}$ |
| $(8,2)$ | $D^{-1}AK=V^{-1}$ | $E_{L_i}V=E_{H_{\mu i}}$ |

A port step follows one of the two square matchings to the next flag. At an ordinary flag, cycle to the next occurrence of its letter and repeat the matching step until reaching a port. Each change of ordinary occurrence contributes its starting phase times its ending phase inverse. Applying the same rule to both directions of the port graph gives the two words in the table. The identities on the right follow from the full-clock formulas and $D^{-1}A=V^{-1}K$. Generate the root edge order on the fixed reference port table and carry it across the based port isomorphism. The two lists of marked positions then have the same numerical $E_H$ addresses for all inputs. A choice of origin on that cyclic order costs only a root mark. [Literal port paths and address checker](verify_exceptional_slots_in_the_square_petal_cover.py)

Square 8 has slots $(\star,z_j,\star,z_j^{-1})$. At $j=E_{L_i}$ the state is $z_j=u_i^{-1}$. Take the lift with its slot zero at the root and the lift with its slot two there. Their other exceptional sides lie at $Hz_j^{-1}=s_i$ and $Hz_j=s_i$, respectively. These two occurrences have the addresses in the table. Distinct indices have distinct satellite edges, so the incidence pairs the position of $i$ in the first list with the position of $\mu i$ in the second. It is enough to retain the induced order of the marked germs at the root edge. The discarded germs are unnecessary for decoding.

## Directly filling the individual annuli

The two squares at $i$ form an annulus by joining the two opposite exceptional sides. Its core realizes the free generator $x_i=u_i^2$ of $H$, up to inversion and basing. Across indices these annuli meet only along the root edge and its endpoints. The union has free group on the $x_i$. Each boundary circle of an individual annulus is a two-edge longitude and passes through one endpoint of the root edge, while its other turn is at the satellite.

If one attaches one disk directly along one of these circles for every $i$, the link at the chosen endpoint of the root edge gains a petal. Its two ends occupy precisely the root germ positions giving the registration of $i$. In a plane vertex link the pairs from all disks choosing that endpoint must be noncrossing in the cyclic edge rotation. The other endpoint gives a second noncrossing system. For fixed marked root positions, specifying the page of every germ costs $2^{2m}$ choices, and each page admits at most $2^k$ noncrossing pairings on its $k$ germs. These two pairings recover the permutation. Therefore the directly capped registrations have at most $2^{4m}$ choices for the reference order. This argument applies to the individual longitude disks. Simultaneous fillings that use other native cells require a separate analysis.

## A native transition between satellites

At the high even sheet $E_{H_i}$, the state is $b_i=u_j u_i$ for $j=\mu^{-1}i$. The strip of square 8 from $s_j=Hu_j^{-1}$ reaches $s_i$ when read in its $b_i$ direction. Based at the root by the positive spoke $u_l$ for each satellite $s_l$, its word is $u_j b_i u_i^{-1}=x_j$. Thus the native transition along a $\mu$-orbit has word the ordered product of its $x_j$, up to cyclic shift. This identifies a path and its group element. Applying these transitions to sphere counting requires compatible attaching curves or another certified completion with controlled reconstruction.
