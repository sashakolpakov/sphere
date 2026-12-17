# Adjacent private heights give four-band caps for every perfect matching

Let \(p\) be positive and even and take \(k=2p+1\) in the original private-triple table. Label the first \(2p\) addresses \(u_i=2i,\ v_i=2i+1\) with \(0\le i<p\). The last address is unused. For any fixed-point-free involution \(\alpha\) of the \(p\) indices set
\[
     \sigma(u_i)=u_i,\qquad \sigma(v_i)=v_{\alpha(i)},\qquad
     \sigma(2p)=2p .
\]
After the private product and singleton caps, put \(\delta_i=x_{v_i}^{-1}x_{u_i}\). There are disjoint actual four-band caps of total material size \(O(p)\) with precisely the additional based relations
\[
                 \delta_i\delta_{\alpha(i)}=1
                 \qquad(i<\alpha(i)).
\]
The constants are uniform over all \((p-1)!!\) input matchings.

## Two systems of adjacent arcs

Use the punctured disk \(F\) in the [literal private-band return](private-meridian-disks-and-their-protected-crossings.md). After putting back the \(k\) selected bands, it has a rectangle \(e_j\) from the \(j\)-th hole to outer slot \(B_{\sigma(j)}\), oriented to read \(x_j\). The inner foot lies in the packet of \(A_j\). The outer slot \(B_s\) lies in the packet of \(A_{s+1}\), cyclically. In particular the two systems have their own numerical order. The old disk \(U\) reaches both feet. Every path in \(F\) between such feet has empty voltage under their \(U\)-framings. Indeed the added bypass strip at each hole runs across two genuine bands with equal \(U\)-to-sector voltage. Its return around the hole therefore has trivial word. These \(k\) returns generate \(\pi_1(F)\).

On the outer circle join \(B_{u_i}\) to \(B_{v_i}\) by an arc just inside the boundary interval between these consecutive slots. These intervals are disjoint. The cut-off strips contain no holes. On the remaining side join the inner feet on holes \(u_i,v_i\) for each \(i\). To see the size bound, use a rim collar of the old disk \(U\) divided at the ends of its 51-slot packets. At a given packet the private hole is formed by a strip with two feet in that same packet and by bounded sectors of its three private disks. It can be reached from the inner rim of the collar through its own packet. The outer arcs can be drawn in arbitrarily narrow boundary strips first. Those strips only truncate the outer sides of the affected packets; a corridor from each hole to the inner rim still lies in its packet. Join the two successive corridors on the inner rim. Distinct pairs use disjoint rim intervals and disjoint corridors. Subdivide the sectors, strips and new arcs in each packet. There are boundedly many old slots and new pieces per packet. This constructs all of the arcs with \(O(p)\) old and new incidences. The one-packet offset of the two numerical orders does not require any longer arc.

Traverse \(e_{u_i}\) positively. The outer arc reaches the outer foot of \(e_{v_{\alpha(i)}}\), which is traversed negatively. Its inner arc reaches \(e_{u_{\alpha(i)}}\), traversed positively. The other outer arc reaches \(e_{v_i}\), traversed negatively, and the inner arc returns to the start. Distinct two-cycles use different bands and different arcs. The oriented four-band word is
\[
        x_{u_i}x_{v_{\alpha(i)}}^{-1}x_{u_{\alpha(i)}}x_{v_i}^{-1}.
\]
Its cyclic rotation gives the stated attaching word. The construction uses the old side unchanged, including its protected state arms.

## Simultaneous units on the even heights

All the extra equations \(x_{u_i}=1\) can be imposed together with the four-band circuits. Take a second parallel lane of \(e_{u_i}\). At \(B_{u_i}\) choose the side of the first lane that opens into the main punctured disk after cutting off the narrow \(B_{u_i},B_{v_i}\) strip. This fixes the side on which the second lane arrives at \(S_{u_i}\). Both sides at this latter foot are accessible in the two-hole patch: the arc \(S_{u_i},S_{v_i}\) joins *different* holes, and cutting a connected planar two-hole patch along this arc leaves it connected. The target \(B_{u_i}\) lies in packet \(A_{u_i+1}=A_{v_i}\). The truncated patch across packets \(A_{u_i},A_{v_i}\) therefore contains both new endpoints. Join them on its main side, avoiding the four-band arcs. The patches for different pairs have disjoint interiors. The new closure uses a bounded number of sectors, has zero voltage in \(F\), and gives exactly the even unit.

## Residual group and the readout condition

The change from the \(x_{u_i},x_{v_i}\) to the \(x_{v_i},\delta_i\) is a free basis change. In the height factor the cap relations remove one \(\delta\) per two-cycle, leaving free rank \(2p+1-p/2\). The original independent involution factors survive. In particular,
\(\delta_i=\delta_j^{-1}\) for distinct indices holds exactly when \(j=\alpha(i)\). This algebraic test distinguishes the input matchings as labelled height presentations.

With the simultaneous even units, the additional relations on the active odd heights become \(x_{v_i}=x_{v_{\alpha(i)}}^{-1}\). They leave one free generator per two-cycle, together with the unused last height and the old independent involutions. This also gives the exact converse to the odd-height inverse test.

To count unmarked spheres one needs a linear-size simply connected register which makes this two-step test readable at the named addresses. On the original one-pole signed roster the \(Q_j\) slots expose \(x_j\), while \(R_{\sigma(j)}\) exposes \(x_j^{-1}\). The first negative factors in \(\delta_i\) and \(\delta_{\alpha(i)}^{-1}\) thus start in the same numerical \(R\)-pair. The algebraic inverse test alone does not identify their indices in a single such roster. The statement above supplies the native four-band relations independently of this registration requirement.

The [trace and matching check](verify_adjacent_private_height_pairs.py) checks the original symbolic packet return and follows both arc systems for all 10,395 perfect matchings on twelve pair indices.
