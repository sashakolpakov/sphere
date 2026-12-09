# Full reflection-group counts of tetrahedral gluings

Let $W=[3,3,\infty]=S_4*_{S_3}(S_3\times C_2)$. A transitive action of $W$ on $24N$ flags with both finite factors acting freely gives a connected gluing of $N$ unlabelled tetrahedra up to arbitrary simplicial relabellings. Faces are paired in distinct occurrences. All six vertex bijections are allowed for each pair. This convention includes nonorientable gluings, edges identified with themselves in reverse, and non-spherical vertex links. At the subgroup level it counts conjugacy classes of free subgroups of index $24N$.

| Tetrahedra $N$ | All classes, including disconnected | Connected classes |
|---:|---:|---:|
| 1 | 11 | 11 |
| 2 | 239 | 173 |
| 3 | 8,118 | 5,929 |
| 4 | 498,296 | 405,607 |
| 5 | 45,211,752 | 39,115,002 |
| 6 | 5,325,561,647 | 4,765,745,964 |
| 7 | 760,650,981,777 | 695,215,827,826 |

The [counting script](full_group_counts.py) produces the table with the command below. The optional direct check assigns all six face maps to each face pair in a representative of every connected dual face pairing and canonicalizes by rooting at every ordered tetrahedron. This independent computation gives 11 one-tetrahedron classes, of which four are orientable, and 173 two-tetrahedron classes, of which 35 are orientable. Here each orientable class is counted up to orientation reversal.

~~~sh
python3 full_group_counts.py 7 --brute-check
~~~

## Double cosets and the local cycle indices

Fix the common free $S_3$ action on $24N$ flags. Its centralizer is $Z=S_3\wr S_{4N}$. The extensions to the vertex groups form transitive $Z$-sets with stabilizers $A=S_4\wr S_N$ and $B=(S_3\times C_2)\wr S_{2N}$. The diagonal $Z$-orbits of these choices are exactly $A\backslash Z/B$, covering disconnected as well as connected actions. Write $p_{j,e},p_{j,t},p_{j,c}$ for a length-$j$ permutation cycle of the common $S_3$-orbits with return map in the identity, transposition, or $3$-cycle class of $S_3$. The centralizer sizes in $S_3$ are respectively $6,2,3$.

Write $E=p_{j,e}$, $T=p_{j,t}$, $C=p_{j,c}$ and use $E_r=p_{rj,e}$, $C_r=p_{rj,c}$. For one outer cycle the tetrahedron and face-pair factors have average monomials
$$
a_j=(E^4+6T^2E_2+3E_2^2+8CE_3+6E_4)/24,\qquad
b_j=(E^2+3T^2+2C^2+4E_2+2C_2)/12 .
$$
For $a_j$, a transposition of the four face cosets fixes two, on which the return maps are both transpositions, and interchanges the other two with identity return. A double transposition gives two two-cycles with identity return. A $3$-cycle gives one fixed coset with a $3$-cycle return and one three-cycle with identity return. A $4$-cycle has identity return on its single cycle. For $b_j$, a member $(g,1)$ acts on both cosets with class $[g]$. A member $(g,\mathrm{swap})$ gives one doubled cycle with class $[g^2]$. There are four choices of $g$ squaring to the identity and two squaring to a $3$-cycle. Outer length $j$ multiplies every resulting length by $j$.

Taking disjoint outer cycles gives
$$
A_N=[x^N]\exp\sum_{j\ge1}a_jx^j/j,\qquad
B_N=[y^{2N}]\exp\sum_{j\ge1}b_jy^j/j .
$$
These polynomials record the normalized conjugacy-class distributions of $A,B$ in $Z$. Define an inner product diagonal on monomials with
$$
\left\langle\prod p_{j,h}^{m_{j,h}},\prod p_{j,h}^{m_{j,h}}\right\rangle
=\prod_{j,h}(j\,|C_{S_3}(h)|)^{m_{j,h}}m_{j,h}!.
$$
This is the centralizer size of that type in $Z$. Burnside’s lemma on $Z$ under left $A$ and right $B$ translations gives the all-class count $U_N=\langle A_N,B_N\rangle$. For representatives of the same $Z$-type, the number of elements of $Z$ conjugating one to the other is the displayed centralizer size. It is zero for distinct types. Unique decomposition into connected components gives the connected counts $C_N$ by
$$
1+\sum_{N\ge1}U_Nz^N=\prod_{N\ge1}(1-z^N)^{-C_N}.
$$

## Orientability among rooted gluings

The group has $m_W=24$, $\chi(W)=-1/24$, and the normalized labelled count at index $24N$ is
$$
g_N(W)=\frac{6^{4N}(4N)!}{24^NN!\,12^{2N}(2N)!}
      =2^N g_N(W^+).
$$
For $W^+=A_4*_{C_3}S_3$ the usual index is $12N$. Taking the logarithmic derivative multiplies coefficients by the index scale. Consequently $f_N(W)=2^{N+1} f_N(W^+)$ for the counts of individual free subgroups. A connected full action is orientable precisely when its stabilizer belongs to $W^+$ as a subgroup. Thus the exact proportion of orientable rooted gluings is $2^{-(N+1)}$. Equivalently, the parities of the $2N$ independent face maps on the connected dual graph determine an obstruction in its $(N+1)$-dimensional first cohomology over $\mathbb F_2$. Uniformly chosen parities give uniform obstruction, and the zero class is orientable. [Normalized action counts for finite graphs of finite groups](https://arxiv.org/pdf/1404.1258#page=4)


## Closed-manifold cross-check

The [independent face-pairing check](full_manifold_check.py) allows all six maps, rejects an edge identified to itself in reverse, and computes every vertex link's Euler characteristic. Connected closed links of Euler characteristic two are spheres. It counts ordinary combinatorial isomorphism classes with orientation forgotten.

| Tetrahedra | All connected gluings | Orientable manifolds | Nonorientable manifolds | All closed manifolds |
|---:|---:|---:|---:|---:|
| 1 | 11 | 4 | 0 | 4 |
| 2 | 173 | 16 | 1 | 17 |
| 3 | 5,929 | 76 | 5 | 81 |

The manifold columns agree with Burton's unrestricted census. At three tetrahedra the 76 orientable cases split as 58, 15, 2, 1 with respectively one, two, three and four vertices. Each of the five nonorientable cases has one vertex. [Burton, Theorem 7 and Table 2](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-genus-issac.pdf#page=12)

The [linear-time recognizer](recognize.py) accepts a JSON list on standard input. Record number $4t+f$ is a pair consisting of the target tetrahedron and the four images of the source vertices in order. The target face is opposite the image of $f$. The output includes the number of components, edge count, link Euler characteristics, and one representative for each reversed edge. The manifold flag allows a disjoint union. For the connected census one also requires a single component. The algorithm visits each corner and each edge occurrence a bounded number of times, giving linear time and space in the number of tetrahedra on an explicit face-pairing list.
