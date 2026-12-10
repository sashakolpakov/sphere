# A wire ball that charges only the sites changing tracks

In the [fixed-width sparse-run construction](two-bank-lids-and-kreweras-complement-splices.md#perturbations-with-a-controlled-number-of-inherited-cuts), take the perturbations in the positive direction. Choosing any of $s/2$ positive offsets instead of any of $s$ noncentral offsets costs only $k\log 2$ in the logarithm of the count on a fixed set of $k$ switches. There is an actual sphere realization of each contracted record with

$$
                     O(hd+r+M)
$$

tetrahedra. Here $h=2^d$ is the number of leaf letters, $r$ is the number of final monochromatic runs, and $M$ counts changes of track made by retained representatives of those runs, with multiplicity. A representative can pass any number of active switches on its own track without contributing to $M$. More generally $hd$ can be replaced by the size of any prepared ball carrying the ordered tracks and the specified framed connections between them. All costs in the theorem include the intervening three-dimensional regions.

## Exchanges of two equal half-packets

Put $w=3s/2$. A central switch sends four length-$w$ pieces from $A_0 A_1,B_0 B_1$ to $A_0,B_0,A_1,B_1$. Keeping this central permutation in the track addresses, an offset larger by $\delta>0$ changes only $U=A_1$ and $V=B_0$. In their new slots the lists become

$$
 U'=U[\delta:]\,V[w-\delta:],\qquad
 V'=U[:\delta]\,V[:w-\delta].
$$

The prefix from $U$ and the suffix from $V$ cross to the other track, each in its original order. Constant levels act by a fixed permutation of whole half-packets. In a frame following those whole tracks there are $2h$ paths and $hd/2$ possible connections. At stage $j$ one connection exchanges the two adjacent address bits $01$ and $10$ and fixes all the other bits. The ordered input and output terminals and the chronological socket chains have a ball of size $O(hd)$. [Track scaffold and terminal registration](sparse-switch-product-routing.md#a-fixed-wire-scaffold-with-chronological-gate-sockets)

## One disk for a wire's entire history

Represent a length-$w$ list on a circle, with unit sites at half-integers, integer cut positions and a current origin $\theta$. Ignore all the sites that were never selected as representatives. The full integer coordinates still specify exactly which ones move. Measuring angle from a fixed frame on the circle, change the two origins by

$$
                  \theta_{U'}=\theta_U+\delta,\qquad
                  \theta_{V'}=\theta_V-\delta \pmod w .
$$

Every site staying on its wire keeps its angle. At the time of a gate, remove a small horizontal slit neighbourhood from each participating wire annulus. The slit spans the angular interval between the old and new origins in the indicated direction. It is an embedded interval even when it wraps past the numerical zero. A site entering or leaving the wire has an endpoint on the upper or lower lip. Between such events its path is vertical. These paths are disjoint. The slit endpoints are integer cuts and the sites lie strictly between cuts.

There is a chain of disjoint seam arcs from the initial boundary circle through the holes in time order to the final boundary circle. Between gates it runs at the current origin. It arrives at one endpoint of the next slit and resumes at its other endpoint, now the new origin. At an intervening gate its two arc ends are distinct. All the seam arcs avoid the site trajectories. On an annulus with $t$ holes, these $t+1$ arcs connect all $t+2$ boundary components in a tree. Cutting along them gives a disk. The remaining portions of the trajectories are disjoint proper arcs of that disk. Their ordered endpoints and pairing therefore suffice to triangulate them, independently of the distances between successive gates. Draw the noncrossing chords with private subdivisions as needed and fan each remaining polygon. With $m$ arc endpoints this takes $O(1+t+m)$ triangles. Reglue the two copies of each seam.

Each gate cuff has two consecutive groups. In one cyclic convention the $U$ cuff lists the departing prefix increasingly and the arriving suffix decreasingly. The $V$ cuff lists the departing suffix increasingly and the arriving prefix decreasingly. The transfer map reverses the two cuff orders, including when only one group is represented or their sizes differ. The corresponding two groups of strands fit through a single product tube at cost linear in their total size plus one. Equivalently, use two parallel rectangular bundles and mate the two marked sides of the tube; reversing a packet diameter if required is a fixed half-turn. No independent permutation of its sites is required.

## Keeping the actual exterior

Take regular neighbourhoods of the disjoint track paths in the prepared ball. A track neighbourhood is a ball with two end disks and one side disk for each incident gate. In the old boundary minus these disks retain the chain of seam arcs in chronological order, with the two ends on each side disk framed for its actual bridge tube. Such a chain uses linear total old mesh in the scaffold. On a path segment it is a product seam. At a vertex with a side socket it uses two disjoint seams in a three-holed sphere. The new chart has the same chain and the same cuff frames.

To reconcile the two spherical charts, put a rectangular curtain over each seam and an annular curtain over each cuff. After cutting the punctured sides along their respective chains, the remaining surface on each side is **one disk**. Fill the prism between these two disks by coning its triangulated boundary sphere, and identify the paired seam rectangles. Its size is linear in the two disk meshes and their perimeters. The matching frames fix the cuff maps. The interior of this prism has no prescribed strands. For each socket disk use a separate sleeve carrying its terminal points in the specified order. The new sites can be inserted on the inside of a private socket disk while retaining its old outer rim. Two ordered rows of sites can be carried through the sleeve by ordered product strips with a linear collar. The gate tubes and terminal collars use these same prepared disks.

The trajectory arcs lie on the new punctured side, a surface internal to the track ball after the collar is attached. Connect their ends to the outside through the socket sleeves, and cone the new inner sphere to finish the ball. Thus the outside of the track and tube neighbourhoods keeps its physical gluings. The construction prescribes the full set of trajectories in advance and replaces each track interior once.

Retaining $r$ complete trajectories with $M$ transfers cuts them into exactly $r+M$ in-wire segments. The sum of the new disk sizes, the socket sleeves and the gate tubes is therefore $O(h+k+r+M)$. The old exterior and its seams cost $O(hd)$. Attaching a star ball to the adjacent input half-packets of each letter and reading the output diameter gives the marked partition in a ball. Coning its boundary gives $S^3$. One may choose the representative independently in each final run to minimize its number of transfers.

## What the price can distinguish

There is an exact check on using this particular price to count words. Fix the gate locations and directions. Give the initial $2h$ half-packets their retained multiplicities. At a gate it suffices to record two nonnegative integers, the numbers leaving the front of $U$ and the back of $V$. The two displayed list operations then determine the next retained lists, even if many original sites were discarded. The total of all these integers is $M$. With at most $m$ transfers and exactly $r$ retained sites there are at most

$$
             \binom{r+2h-1}{2h-1}\binom{m+2k}{2k}
$$

possible resulting lists. This comparison is for the fixed temporal schedule and the per-site price above. For example, the large fixed-support source with $k=\lfloor n/\sqrt{\log d}\rfloor$, $s=d$, $r=O(h+k)$ and $\exp((1-o(1))k\log d)$ contracted records cannot retain that count with $m=o(k\log d)$. The second binomial would then have logarithm $O(k\log(1+m/k)+k)=o(k\log d)$. A construction preserving a transferred interval as a single piece through later splits would have a different price.

The [disk verifier](verify_half_packet_slit_ports.py) traces the actual lists independently of the noncrossing test, checks the cuff reversal and reconstructs the transferred endpoints. It covers 34,464 retained-subset certificates, including phase wraps and unequal transfer counts. Its tests concern the disk certificates. The three-dimensional filling uses the disk-prism and ball constructions above.
