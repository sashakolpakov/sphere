# Primitive filling certificates on the factorial full-root stock

The [fifteen-square height construction](a-hidden-full-root-with-one-height-per-clock-cycle.md) retains exactly $2(b-1)!/(b+1)$ full permutations at each odd $b$. Its starting group is free of rank $b+1$. On the single deterministic chart described below, every full input through $b=7$ admits a sequence of primitive relations ending in a solid torus. The largest total number of boundary-band traversals at $b=7$ is 13.

| $b$ | Full input permutations tested | Reached a solid torus | Largest total number of traversals |
| ---: | ---: | ---: | ---: |
| 5 | 8 | 8 | 8 |
| 7 | 180 | 180 | 13 |
| 15 | 1 | 1 | 25 |
| 31 | 1 | 1 | 57 |

The last two rows use the seeded input from the checker. Each successful input has a linear-size sphere extension in the sum of its original size and its traversal count. Input counts in the table refer to role-marked permutations before the forgetting step.

## The native free words on the frontier

Write $h_i,z_i,K,D,A$ as in the full-root construction and put $s=2b$, the fixed $K$-site. Use free generators $z_s$ and one $h_i$ for each two-cycle of $K$. Following the full $D$-orbit starting at $s$ assigns each of the other states by $z_{iD}=h_{iD}^{-1}z_i^{-1}$. The final equation supplies $h_s=z_{sD^{-1}}^{-1}z_s^{-1}$. These are exact words in the displayed free basis.

Let $c$ denote the restored ordinary rotation, including the distinguished cycle. Use one boundary disk for each cycle of $cA_0$ and $cB_0$, with the Klein-square matchings $A_0(j)=j\mathbin{\mathrm{xor}}1$ and $B_0(j)=j\mathbin{\mathrm{xor}}3$. The disk rotations are $(cA_0)^{-1}$ and $cB_0$. Each flag $j$ gives a band from its first disk to its second. In this orientation assign the **inverse** of its ordinary letter to the band. Each frontier face then reads the inverse cyclic square equation. Indeed, starting at flag zero, the underlying ordinary roles in the face occur in order $0,3,2,1$. Alternating the two band directions gives a cyclic conjugate of $(d_0d_1^{-1}d_2d_3^{-1})^{-1}$. This sign matters for the two-letter rows $h_{iA}z_i^{-1}$.

To choose the distinguished cycle, first restore the identity-permutation port model. Start with the inverse first port rotation, denoted $R$, and traverse the edges $i$ of the second rotation $v$ in a fixed seeded order. Whenever $i$ and $v(i)$ lie in different $R$-cycles, swap the outputs $i$ and $Rv(i)$ in $R$. This merges two cycles of $R$ while splitting one face cycle of $Rv$. It produces a plane completion on every joint component. Concatenate the component orders. The verifier transfers this order to the tested model by an explicit isomorphism intertwining both rooted port rotations. It checks the full extent of the main component. This is a choice of labeled completion independent of the later pivot choices.

Contract a spanning forest among the boundary bands having empty free word. Each contraction joins the adjacent parameter disks along one edge. The resulting chart has a common refinement of linear total size with the initial frontier. No voltage changes under these contractions. The cyclic disk orders are read by walking around the forest, retaining the ends of all remaining bands, including its zero-voltage nontree bands.

## The certificate for one input

At each stage take a simple circuit of boundary bands whose cyclically shortened free word has a letter $x$ occurring just once up to inversion. Attach a two-handle along that circuit. Its relation solves $x$ as a word in the other generators, so the fundamental group remains free and its rank drops by one. Transport this exact substitution to the old bands and to the prefix words on both new cap disks. The verifier checks every boundary-face word after each attachment and calculates the total boundary genus directly from the permutations.

When the remaining group is infinite cyclic and the total boundary genus equals one, cap the sphere boundary components. The orientable connected remainder is a solid torus. For example, a boundary-compression disk exists since a torus group cannot inject into a cyclic group. Its essential boundary on the single torus is nonseparating. Cutting on it splits off a free cyclic factor upon reconstruction, leaving a simply connected manifold with spherical boundary. Capping and the Poincaré theorem identify this remainder as a ball. The [linear extension of a triangulated solid torus](a-linear-sphere-extension-for-every-triangulated-solid-torus.md) finishes the sphere. The [adaptive polygonal cost bound](adaptive-compression-cost-on-an-untriangulated-polygon-frontier.md) charges $O(b+\sum |\gamma|)$ tetrahedra overall.

Consequently this particular factorial stock proves the requested asymptotic conclusion if for some $a>0$ and arbitrarily large odd $b$ at least $\exp(a b\log b)$ of its full permutations admit such certificates of length $o(b\log b)$ uniformly on the selected inputs. Role and local marks can be recovered at an exponential cost in the final size. The finite table above does not establish this uniform estimate.

[Verifier for the completed chart, free words, sewn caps, genus and counts](verify_primitive_fills_of_the_full_height_root.py)
