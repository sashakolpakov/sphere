# Reading two spatial sites per firing from two marked edges

A marker on a chronological edge can be joined directly to the vertex representing both original spatial sites of a firing. The marker and its connection cost five tetrahedra. This is a local statement about the renewed-axis sphere when the following two true incidence conditions hold. The replay checks them afresh at each firing. [Renewed-axis construction](verify_renewed_axis_original_ears.py) · [Two-edge decoder](verify_renewed_axis_time_markers.py)

Let the time poles of a firing be $r_-,r_+$. Fix the same unused belt edge $AB$ for all firings. Suppose $ABr_-r_+$ is a tetrahedron with distinct corners, and the link of its true edge $r_-r_+$ contains the spatial receipt $P$ once. There can be another edge with the same endpoints. The tetrahedron specifies which edge to use. On the spatial rail $uk$ the vertex $P$ occurs twice, once at each of the original sites.

Subdivide the tetrahedron from a new vertex $X$. This adds three tetrahedra. In the circular link of $AB$, the marker $X$ lies between the two time poles. In the circular link of the specified edge $r_-r_+$, it lies between $A$ and $B$. Use the occurrences of $X$ and $P$ in this second link for a $0\to2$ move. The two added tetrahedra give a degree-two edge $XP$. The move preserves the spatial and chronological rails. Neither operation changes the PL type. Distinct firings use distinct incoming edges.

### Forgetting the markings costs a polynomial

Take $AB$ between the two spare sites, with both guards unused. The seed has one sector at $AB$ from the working edge $mv$. Each renewal bisects the one sector between $m$ and the most recent time pole. The site flips, slit faces and cap curves use only active guards, active tips and poles. None contains these two spare guards. The private axis bisection is supported at the active sites. Thus the same chronological interval at $AB$ is subdivided successively in the order $v,r_0,\ldots,r_{p-1},m$ when read from $v$. This is a statement about adjacent occurrences on the true circular link. Other directions occur after this interval.

In the printed version the interval starts $v,X_0,r_0,X_1,r_1,\ldots$. Take its alternate directions beginning at $X_0$. Each $X_j$ has a unique incident degree-two edge. Its four edges to the corners of the subdivided tetrahedron started with degree three, the pillow increases two of those degrees, and later operations avoid $X_j$. The degree-two edge therefore leads to $P_j$. At the spatial edge $uk$, start from the guard at position zero, use the original orientation, and count positions $1,4,7,\ldots$. The two occurrences of $P_j$ give one position in each bank. This reads both permutations.

There is a second decoder which applies uniformly to the original construction with its two history splits per firing after the first two. These splits occur at active spatial tips and leave the same spare $AB$ interval intact. For each twice-occurring spatial tip $P$, take the **latest** time direction adjacent to $P$ on this interval. The history-split construction proves these directions include its own firing time and exclude every later one. Therefore the two positions and their firing time are read using the face table alone. [History splits and order proof](renewing-the-entire-axis-while-switching-original-sites.md)

Each decoder takes two ordered tetrahedra as flags. The first two corners of a flag specify a true edge. The last two corners specify consecutive link directions and hence its start and orientation. This uses at most $(24N)^2$ choices in a sphere of $N$ tetrahedra. For $p\ge2$, use two banks of $p$ sites, two spare sites, and the history-split construction. All $(p!)^2$ inputs have size
$$
N_p=5p^2+73p+36+8(p-2)=5p^2+81p+20.
$$
On a fixed unmarked sphere each flag pair decodes at most one input. Consequently the number of **unmarked** spheres in this family at $N_p$ is at least $(p!)^2/(24N_p)^2$. This argument does not require the extra incidence test for the five-tetrahedron printer. Its limitation is the cost of renewing the working edge across all future sites.

### Ambient size and reconstruction cost

For two banks of $p$ sites and two spare sites the initial rim length is $6p+6$. The seed has six tetrahedra per rim edge. On a successful replay the firing with zero-based index $j$ adds $6p+6-2j$ tetrahedra for the renewal and 30 for the switch and caps. Including all the markers gives the exact ambient size

$$
6(6p+6)+\sum_{j=0}^{p-1}(6p+6-2j+30+5)
=5p^2+78p+36.
$$

To see the cost in the smaller blue complex, colour the two time poles red and $A,B,X,P$ blue. The stellar subdivision preserves the induced red complex. The $0\to2$ move duplicates one true red edge. On red cellular chains over $\mathbb F_2$, identifying its two copies gives a surjection to the old complex, with kernel one-dimensional in degree one and zero in every other degree. All old red triangles project to their original boundaries. Consequently, when the old red $H_2$ vanishes, the new red $H_2$ vanishes and its first Betti number increases by one. A direct connection in the ambient sphere thus has a measurable price for an inverse using a complete disk system.

| Firings | Seed | Final tetrahedra | Red first Betti number before and after marking |
| ---: | ---: | ---: | ---: |
| 3 | 41 | 315 | 3 to 6 |
| 5 | 7 | 551 | 5 to 10 |
| 7 | 23 | 827 | 7 to 14 |

Each run decoded both ordered input banks and recognised the resulting sphere with Regina. These are individual face-pairing checks. A transfer of both permutation orders to $o(p\log p)$ tetrahedra with $\exp(o(p\log p))$ reconstruction ambiguity would give the desired superexponential lower bound. The quadratic ambient size above does not make that transfer.

~~~sh
python3 worklogs/verify_renewed_axis_time_markers.py --width 7 --seed 23
~~~
