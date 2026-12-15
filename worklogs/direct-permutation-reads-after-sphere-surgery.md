# Reading a permutation directly on the cut-and-capped sphere

A cross between the source and target copies of two data edges can survive the [cut on the small spheres](two-and-four-face-spheres-in-paired-permutation-fills.md). It gives an alternative to counting all pairings of the caps. The operation below performs the cut on the original tetrahedron numbers, so the two sides of each mark can be checked independently in the final sphere.

## Surgery in the face table

Let a closed orientable triangulated three-manifold have a collection of embedded two-sided face spheres. Different spheres meet only at vertices, where their traces in the vertex link are disjoint simple circles. Fix an orientation for each sphere. Open all its triangles and attach, on each bank, one cone over the original sphere. Pair the side faces of the cone tetrahedra using the sphere edge gluings. If the spheres have a total of $F$ triangles, this uses exactly $2F$ new tetrahedra and retains every old tetrahedron with its corner flags. Repeated endpoints elsewhere in the three-manifold do not require subdivisions of their stars.

To see the effect at a shared vertex, first remove a small open star. Its spherical link is divided into planar regions by the trace circles. Each region belongs to a separate vertex of the open table, as can be seen by following the surviving link triangle adjacencies. The cap cones attach one disk to each cuff of that region. The resulting vertex link is a sphere. No gluing across a different cuff is used to form any one of these disks. This agrees with first separating the surfaces inside the removed ball and then cutting and capping: inserting one properly embedded disk per trace circle cuts the old ball into balls corresponding to those same regions. Their incidence graph is the dual tree of the circles in the link sphere. After the cap disks have been supplied, either construction fills the corresponding spherical interfaces by balls. Away from the shared vertices the face operation is ordinary surgery on disjoint spheres. In particular, a complete system cutting off the $S^1\times S^2$ factors gives a genuine three-sphere if the remaining closed factor is $S^3$.

In the paired terminal sweeps every singleton contributes two faces, and every two-label job contributes four. Thus $F=2n$ regardless of the number of pairs. The size after the operation is **exactly $36n+2$** from the $32n+2$-tetrahedron closed table.

## The surviving readings

The guarded stock has one oriented reference edge and two ordered subsequences of sectors on that edge. A sector reads a genuine data edge. All the original tetrahedra around the reference edge retain their relative order: none of the triangles opened by the surgery contains the reference edge. A fixed palette can distinguish the two subsequences and which side edge of each triangle to read, even when an old vertex splits. Write $s_i$ for the edge at source position $i$, and $t_{\pi(i)}$ for the corresponding edge at its target position in the original permutation. They can become two distinct edges in the sphere.

For a singleton, the sphere on label $i$ has two triangles with vertices $W_i,H,D$ and base the data edge. In the cut table the two banks can therefore have separate material copies of $W_i$, each with a triangle on its own descendant of the base edge. The exterior sector flags determine which of these descendants are $s_i$ and $t_{\pi(i)}$. If a surviving marked path edge joins the source copy at $i$ to the target copy at $j$, its two adjacent data triangles read the pair $(i,\pi(j))$ directly on the sphere. The reverse orientation gives $(j,\pi(i))$. A secondary data triangle $W_iHD$ on the rim of $j$ can supply the same information, by reading the copy of $W_i$ and the actual rim in the final table. Each such claim requires comparing the true faces and edges after surgery.

Suppose $j$ is prescribed from $i$ on the source register, for instance the other position of a designated consecutive pair. Then a surviving cross identifies an entry of $\pi$. In particular the secondary pairing itself can be completely predetermined. If $P_n$ input permutations produce spheres of size at most $Cn$ with at least $b$ distinct entries recovered in this fashion, then
\[
           \sum_{N\le Cn} S_N\ \ge\
           \frac{P_n}{\exp(O(n))(n-b)!}.
\]
Here the two rooted readings and the associations of their sectors with the path ends or secondary triangles must be recoverable with a fixed palette. For a matching of distinct private tips, mark the physical edges, the tip roles, and one adjacent primary or secondary data face as required. Each tip participates in at most one selected match; a path can use two alternating match colours. Given a flagged output, choose any deterministic $b$ of its identified entries. Their completions number at most $(n-b)!$. This proof never reconstructs the closed connected sum.

There is a block version. Use $k$ constant-size source and target packets, preserving their within-packet layout, and vary the permutation of the packets. One cross per identifiable packet can determine its target packet. If a subfamily of size $k!\exp(-O(k))$ gives $b\gg k/\log k$ distinct direct packet reads at $O(k)$ total size, the formula with $k$ in place of $n$ gives a superexponential lower bound. The free choices required here are the packet permutation alone.

## A sphere with two cross readings

The [direct surgery verifier](verify_direct_scar_surgery.py) cuts the [chronological five-label table](reading-a-second-order-from-pendant-meridian-transfers.md), changing 180 tetrahedra to 200. It walks both old sector lists at the actual reference edge in the new table and checks the data triangles at both copies of each cap tip. In the table below the order of endpoints is the chronological orientation. The input target positions and labels are numbered from zero.

| Chronological edge | Ends of the surviving edge | Ordered exterior positions recovered |
| --- | --- | --- |
| $1,3$ | source, source | source 1 and source 3 |
| $3,2$ | source, source | source 3 and source 2 |
| $2,0$ | source, target | source 2 and target 0 |
| $0,4$ | target, source | target 0 and source 4 |

The two mixed edges in this fixture touch the same target entry. They certify that both orientations occur; they cannot be counted as two independent target assignments. Regina recognizes the resulting table as $S^3$. The asymptotic issue is to force sufficiently many **distinct** mixed readings on a family with enough independent input choices.

## Four complete packet reads on one sphere

The [322-tetrahedron face table and its finite markings](four-crossed-permutation-blocks.json) store the final sphere alone. Group consecutive positions into two-letter packets in each of its two marked exterior orders. The eight marked receipt faces carry one marked corner each. Grouping them by the **true vertex** of that corner gives four pairs of faces, without a supplied pairing. In each pair the edge opposite that corner in one face occurs in the source order and the opposite edge in the other face occurs in the target order. The machine-readable markings contain no packet numbers and no permutation. Two starting flags and the senses of the two orders fix their numerical origins.

The standalone decoder reads the packet permutation $(1,3,2,0)$ and verifies that the underlying unmarked triangulation is $S^3$. Before taking packet indices, the underlying matching used source jobs $0,2,4,6$ with their fixed successors. All four receipts cross. Reversing the role of source and target at a receipt still identifies the same two packets. The instance arose from a stock with within-packet order reversed at the donor and external label permutation $(3,2,7,6,5,4,1,0)$. This verifies that several simultaneous crossings can directly encode an entire packet permutation in a genuine sphere. It does not give the count of packet permutations realizable at growing widths.
