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

A different count applies if **both** ends are readable only in the target order. For $n=2k$, pair the source positions in a fixed matching, and allow arbitrary donor permutations. Suppose a flagged sphere exhibits $b$ disjoint target pairs, each the image of a different source pair. Their individual source identities can be completely lost. Given these target pairs in their numerical order, there are at most $(k)_b$ ways to choose their distinct source pairs in order, $2^b$ possible orientations, and $(2k-2b)!$ ways to complete the permutation. Here $(k)_b=k!/(k-b)!$. Thus a stock of $(2k)!\exp(-O(k))$ inputs of linear output size yields at least
\[
       \exp(-O(k))\frac{(2k)!}{(k)_b\,2^b\,(2k-2b)!}
       =\exp(-O(k))\prod_{a=0}^{b-1}(2k-2a-1)
\]
unmarked spheres summed over these sizes. Uniformly for $0\le b\le k$, the logarithm of the product is $b\log(2k)+O(k)$. In particular $b\gg k/\log k$ suffices here as well. The required geometric incidence is a target-to-target read for a **source-prescribed** pair, on a family with sufficient freedom in the target matching. In the fixed two-letter packet example below the target pairs themselves are prescribed, so its information is instead in the crossed packet identities.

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

## Finishing a partially written stock without a lookup path

Here are sufficient hypotheses for stopping the secondary writes early. Work in the guarded stock whose $n$ bank meridians form a complete disk system of its initial handlebody. The completed transfers must have attached their ordinary meridians up to homeomorphism relative to the remaining curves. In particular this holds for the ordinary separated punctured-torus transfers and for additions factored into [pendant lunes](reading-a-second-order-from-pendant-meridian-transfers.md) outside the unused protected bank intervals. Require the earlier small face spheres and their dual loops to persist. For each unused label, the original two distinct $QHD$ faces still have the same true $QH,QD$ and the same material rim $e_i$. Their two germs bound the protected interval at either pole; no other pending germ is inside these intervals. The unused loops represent the remaining disjoint bank meridians. There is no hypothesis that a common lookup edge sees the endpoints.

For each unused pair, open its two panels and cone their banks to a fresh $W$. There are four new tetrahedra. Pair over the material edge of each panel separately; even though both panels have the same material rim, their banks remain distinguished. In the link of $Q$ this compresses the indicated two-edge loop. Equivalently, radially truncate at $Q$ and resolve the two turns of the loop through their protected intervals. The attachment caps its annular neighbourhood by the two meridian disks. The other pairs are intact: a split at a shared direction puts both ends of any other protected interval on one daughter, and the four new sectors do not enter that interval. This realizes the remaining meridian attachments in any order. Their joint compression leaves a sphere boundary because the original curves are a complete meridian system; capping it yields the handlebody double $\#^n(S^1\times S^2)$.

The two new $WHD$ faces have the same three true sides. Their two-triangle sphere has a dual loop from the two $QW$ spokes, as the two directions to $Q$ are on opposite sides of its bigon in the spherical link of $W$. Later direct caps do not touch these spokes or any earlier private tip. They change no tetrahedral sector around an already written data edge. Thus the direct face surgery applies to all the old and new spheres together. The dual loops give independence, and prime decomposition gives $S^3$ after the cuts. If the partially written table has $T$ tetrahedra and $m$ unwritten labels, the final size is $T+4m+2F$, where $F$ is the total area of the full face-sphere system. In the singleton construction $F=2n$. Direct crossed reads from the written part persist, because their edge rotations and the faces at their private tips are unchanged.

In the chronological fixture, stopping after the fourth job and filling the fifth by this rule gives a recognized 192-tetrahedron sphere. The edge from source 2 to target 0 still exists in that sphere. Consequently the counting criterion above only needs a sufficiently large readable **prefix** whenever the untouched pairs satisfy these hypotheses.

## A complete matching on a single numerical circle

The [394-tetrahedron sphere](five-pairs-on-one-sphere-register.json) carries just one marked numerical register. Its ten marked receipt faces have no supplied pairing or source names. Grouping the faces by their marked material vertex and reading their opposite edges on the register gives
\[
              (0,7),\quad(1,6),\quad(2,4),\quad(3,8),\quad(5,9).
\]
The [decoder](verify_direct_scar_surgery.py) checks that every position occurs once and Regina recognizes the closed triangulation as a sphere. In particular the three chords $(1,6),(3,8),(5,9)$ interleave pairwise. Two noncrossing classes of chords cannot accommodate this matching in the displayed order. In the construction the source pairs were fixed consecutive pairs. The different positions in this read are all target positions. The certificate supplies one complete matching and leaves its growth with size to be determined.

## Pricing an ambiguous read in two independent orders

A short list of possible partners can also suffice. Consider two permutations $\sigma,\tau$ of $k$ symbols on distinct marked target subsequences. Suppose a stock realizes at least $(k!)^2\exp(-\delta_k)$ such pairs in marked handlebodies of at most $T=O(k)$ tetrahedra, with a linear-size boundary meridian chart as in the [handlebody inventory bound](amplifying-handlebody-inventories-with-short-boundary-meridians.md). Suppose the genus is $r=2k-1-s$ for $0\le s\le k$. From each output recover $\sigma$ and all but $s$ entries of $\tau$ exactly. For each of those remaining entries let $L_i$ be a set of candidate target positions read from the output. The actual partner must belong to it. Allow the set of unresolved indices to depend on the output.

The inverse multiplicity of one marked output is at most $\min(s!,\prod_i |L_i|)$. Indeed the missing positions form a known $s$-element set, and every completion is both a bijection onto it and a choice of one candidate per list. Let $A$ bound the logarithm of this minimum uniformly over the outputs. If the sphere counts have a fixed exponential upper bound, there is a constant $C$ such that
\[
       (s+1)\log k-\delta_k-A\le Ck .
\]
This follows by comparing the input stock with $\exp(O(T))(2r-1)!!$ times the inverse multiplicity. Here $2\log(k!)-\log((2r-1)!!)=(s+1)\log k+O(k)$ uniformly in this genus range. Thus lists can yield the superexponential conclusion even when no missing entry is identified exactly. For example, when $s$ is a positive fraction of $k$ and $\delta_k=O(k)$, a uniform bound $|L_i|\le k/f(k)$ with $f(k)\to\infty$ suffices. The lists must be calculable from finite marks on the output. A presumed correspondence between old tetrahedron numbers in the two input orders does not supply them.
