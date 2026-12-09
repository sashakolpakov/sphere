# Problem 3. Counting gluings fixed by a prescribed cyclic action

Fix $N$ tetrahedra and put $d=12N$. Work on $N$ regular copies of $A_4=\langle a,b\rangle$ on the oriented flags. Pair distinct $\langle a\rangle$-orbits by cyclic-order-reversing bijections to supply the remaining generator $t$. These orbits are the triangular face occurrences. The group $W=A_4\wr S_N$, the centralizer of the prescribed $A_4$ action, changes the identifications by relabelling. The accepted $t$ have transitive $\langle a,b,t\rangle$ and every $\langle b,t\rangle$-orbit compactifies to a sphere.

For each $\ell\mid d$, the Mednykh numerator $C_{N,V,\ell}$ with $V$ vertices equals
$$
 \frac{d}{|W|}\sum_{\substack{\sigma\in W\\|\sigma|=\ell}}
 \#\{t:[t,\sigma]=1,\ t\ \text{accepted with }V\text{ vertices}\}.
$$
An ordinary oriented isomorphism class $T$ gives $|W|/|\operatorname{Aut}^+(T)|$ labelled $t$'s. For each one, the commuting permutations $\sigma$ of order $\ell$ are precisely the automorphisms of that order. Thus the term of $T$ is the number of those automorphisms times $d/|\operatorname{Aut}^+(T)|$, its number of pointed subgroup actions. Summing over $\ell$ and dividing by $d$ gives the ordinary oriented count. The identity column is the rooted count and can also be computed by the [Schreier traversal](schreier_census.cpp). [Mednykh, Theorem 1 and Lemma 2](https://arxiv.org/pdf/math/0403317#page=2)

## Enumerating the fixed matchings

An automorphism of a connected flag action is determined by the image of one flag. All flag cycles of an automorphism of order $\ell$ therefore have length $\ell$. A type of $\sigma$ in the wreath product is specified by the length $k$ of each tetrahedron cycle and the conjugacy class $c$ of its return permutation in $A_4$. Its flag cycle length on that block is $k\,\operatorname{ord}(c)$. Keep exactly the types for which every block has $k\,\operatorname{ord}(c)=\ell$. If $m_c$ blocks have return class $c$ and $k_c=\ell/\operatorname{ord}(c)$, then
$$
 |C_W(\sigma)|=\prod_c m_c!\bigl(k_c|C_{A_4}(c)|\bigr)^{m_c}.
$$
The factor $m_c!$ permutes equal blocks. On one block a commuting map chooses the image of its first tetrahedron and a frame commuting with its return. The other images are forced. It follows that one representative of each type contributes $d/|C_W(\sigma)|$ times its fixed count.

The action of $\sigma$ on face occurrences splits them into cycles. Each has a length $r$ and a phase $s\in\mathbb Z/3$, given by $\sigma^r x=a^s x$ from a flag $x$ on it.

- Two distinct cycles must have the same $r$ and opposite phases. There are $3r$ choices for the image of $x$ on the second cycle. Propagating with $t\sigma=\sigma t$ and $ta=a^{-1}t$ determines the rest.
- One cycle can pair its faces internally if $r$ is even and $s=0$. The partner face is halfway around the cycle. There are three choices for the phase across this pairing. The half-turn is the unique nontrivial commuting involution on a transitive cycle of faces, and applying the propagated pairing twice acts as $\sigma^r$ on flags.

Start with one discovered tetrahedron cycle and process an unpaired face cycle in a discovered block. If the target lies in an undiscovered block of type $c$, choose one representative of each orbit of target flags under the centralizer acting on unused blocks. Relabelling within this orbit fixes every previously paired flag. Each branch gets a factor equal to the number of unused blocks of this type times $k_c|C_{A_4}(c)|$. This recovers labelled counts with integer weights. Once the discovered blocks have no open faces, test transitivity of $a,b,t$ on the flag set. This excludes assemblies that are connected only by including $\sigma$.

With unpaired flags fixed by the partial $t$, the cycles of $b^{-1}t$ trace the boundary of the thickened partial link graph. A band joining two components preserves the sum of their genera. A band within one component adds a handle precisely if the ends lie on different boundary circles. The genus cannot decrease under further bands, so this branch can be rejected. Union by size with rollback tracks the partial components. At a complete pairing their number is $V$.

## Counting cost by the order of the automorphism

Let $M$ be the number of tetrahedron cycles of a fixed $\sigma$ and $F$ its number of face cycles. Each identity return in $A_4$ gives four face cycles. A double transposition or a 3-cycle gives two. Thus $F/2-M$ is exactly the number of identity returns, which is at most $N/\ell$.

On a search prefix let $q$ count pairs of distinct face cycles, $s$ self-pairings, and $h$ discoveries after the initial block. Of those $q$ pairs, $h$ have an undiscovered target and can be branched in at most $4\cdot12$ ways under the centralizer compression. All self-pairings have at most three choices. Other pairs can have $O(N)$ choices. Prune if $F-2q-s<2(M-1-h)$, since each unseen block requires one pair of distinct face cycles to reach it. At a retained prefix,
$$
 q-h\le F/2-M+1\le N/\ell+1.
$$
Specify which of the $O(N)$ steps have large choice sets and multiply the branching bounds. The number of nodes for a type is at most $e^{O(N)}N^{N/\ell}$, absorbing the extra $N$ factor in the exponential. The number of types is polynomial because there are four possible return classes, and $k_c$ is determined by $\ell$. All arithmetic has polynomial bit length. This proves the same bound on the work to evaluate the whole order-$\ell$ column with vertex counts, even without the genus pruning. The bound concerns the computation of contributions to the unrooted count.

## Consequence for large automorphism orders

A class with an orientation-preserving automorphism of order $\ell$ contributes at least one to the order-$\ell$ numerator summed over $V$, because $d/|\operatorname{Aut}^+(T)|$ is a positive integer. The bound above also bounds the numerical numerator. More explicitly, each type has at most $e^{O(N)}N^{F/2}$ labelled equivariant matchings before testing genus. Choosing a partial matching of face cycles costs at most $2^F F^{F/2}$, and the product of the available phase factors is $e^{O(N)}$ since the cycle lengths sum to $4N$. The centralizer denominator is at least $\prod_c m_c!\ge e^{-O(N)}N^M$, using that there are four return classes. Thus each weighted column is at most $e^{O(N)}N^{N/\ell}$. Summing over $\ell\ge4$ shows that at most $e^{O(N)}N^{N/4}$ oriented classes have an orientation-preserving automorphism of order at least four. The orientable [branched-cover lower bound](branched-lower-bound.md) gives $e^{-O(N)}N^{N/3}$ ordinary oriented classes for all sufficiently large $N$. The proportion with such an automorphism is therefore at most $e^{O(N)}N^{-N/12}$.

For the subcase where the intermediate group $K$ itself is torsion-free, the quotient has $N/\ell$ tetrahedra and spherical links by the [support criterion](filtered-subgroups.md). Such a $K$ is free of rank $1+N/\ell$. There are at most $\ell^{1+N/\ell}$ cyclic characters per $K$. Combining this with the [manifold upper bound](upper-bound.md) on the quotient and the polynomial root multiplicity bounds that part of the column by $e^{O(N)}N^{N/(2\ell)}$. Torsion-freeness of $K$ corresponds to the cyclic deck action being free on tetrahedra and on pairs of identified triangular faces.

## Distinguished vertices

To count pairs consisting of a triangulation and a chosen vertex up to oriented isomorphism, multiply the fixed-matching contribution by the number of vertex links preserved by $\sigma$. These are exactly the $\langle b,t\rangle$-orbits it preserves as sets. The denominator and bound on search nodes remain the same. Downstairs, for $H=\ker(K\to C_\ell)$, a base modular component contributes a fixed vertex precisely if its image has order $\ell$. Its lifted vertex orbit then has size one. This distinguishes counting triangulations with $V$ vertices from counting isomorphism classes with a vertex marked. [Support criterion and lifted link count](filtered-subgroups.md)

The [C++ implementation](cyclic_fixed_census.cpp) emits one row per nonzero $(\ell,V)$ contribution. Giving only $N$ computes the nonidentity columns. Giving order 1 selects the identity column. The vertex-pointed option weights by fixed vertices.

~~~sh
c++ -std=c++17 -O3 cyclic_fixed_census.cpp -o /tmp/cyclic_fixed_census
/tmp/cyclic_fixed_census 6
/tmp/cyclic_fixed_census 6 1
/tmp/cyclic_fixed_census 6 --vertex-pointed
~~~

## Verified coefficients

The identity column below comes from the canonical Schreier census. The nonidentity columns were computed both from that census, by extracting automorphism element orders of its representatives, and by starting from the prescribed cyclic actions as above. Both methods agree at every $(V,\ell)$ through eight tetrahedra. These are counts of oriented triangulations up to orientation-preserving combinatorial isomorphism.

| Tetrahedra | Identity numerator | Sum of nonidentity numerators | Oriented classes | Oriented classes with a chosen vertex |
|---:|---:|---:|---:|---:|
| 1 | 27 | 45 | 6 | 6 |
| 2 | 212 | 436 | 27 | 32 |
| 3 | 2,661 | 2,379 | 140 | 166 |
| 4 | 33,778 | 14,462 | 1,005 | 1,252 |
| 5 | 482,225 | 83,275 | 9,425 | 11,862 |
| 6 | 7,036,341 | 502,635 | 104,708 | 134,175 |
| 7 | 107,368,648 | 2,827,172 | 1,311,855 | 1,707,030 |
| 8 | 1,670,468,699 | 16,428,901 | 17,571,850 | 23,260,991 |

At eight tetrahedra the individual nonzero nonidentity columns are given below. Summing the first two numerical columns of the last row above and dividing by 96 gives the ordinary count.

| Order | 2 | 3 | 4 | 6 | 8 | 12 | 16 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| Numerator | 16,418,655 | 6,904 | 2,802 | 24 | 396 | 48 | 72 |

The [Schreier census table](schreier-census.tsv) records the complete breakdown by vertices, automorphism group size and element order. The [Regina calculation](schreier_regina_check.py) independently verifies the ordinary and pointed columns at five and six tetrahedra. Its input is a census indexed by dual face pairings. It also verifies every ordinary cyclic column at seven tetrahedra. It computes automorphisms after forming each accepted triangulation. [Regina output](schreier-regina-results.json) · [Column verifier](verify_cyclic_counts.py)

The Schreier generator separately looks for an orientation-reversing map by comparing odd root frames. At eight tetrahedra, 34,060 of the 17,571,850 oriented classes are fixed by reversal. Therefore $(17{,}571{,}850+34{,}060)/2=8{,}802{,}955$ orientable triangulations remain when orientation is forgotten. This agrees with Burton at every size through eight. The table by vertices includes both oriented and orientation-forgotten columns. [Mirror table](schreier-mirrors.tsv) · [Burton, Theorem 7 and Table 2](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-genus-issac.pdf#page=12)

### Nonidentity terms at nine tetrahedra

The fixed-action run at nine tetrahedra yielded the following nonzero nonidentity columns. Their sum is 91,704,351. These are Burnside numerators and the oriented census also needs the order-one term. [Breakdown by vertex count](cyclic-fixed-n9.tsv)

| Order | 2 | 3 | 6 | 9 | 18 |
|---:|---:|---:|---:|---:|---:|
| Numerator | 91,677,879 | 25,104 | 756 | 504 | 108 |

### Full modular link profiles

Use the link-profiles option to retain the entire list of vertex links. For every link component compute its canonical table by taking the minimum over breadth-first traversals from each flag with generator order $b,t$. Sort the resulting tables, prefix each by its number of flags and concatenate them. The program gives the hexadecimal encoding. This distinguishes links even when their cusp widths, Euler characteristics and numbers of flags coincide. The additional work per leaf is polynomial, so the stated order-dependent bound still holds, including for the refined output. The relative order of traversals is a convention for identifying these tables.

The fixed-action computation and the independent Regina census agree in every full-profile and cyclic-order cell through five tetrahedra. At four tetrahedra there are 902 distinct complete link profiles and 1,390 nonzero profile and order cells. At five tetrahedra there are 9,003 profiles and 11,401 such cells. In both cases a profile is a multiset of canonical oriented vertex links, with repeated links included. [Full-profile verifier](verify_cyclic_profiles.py)

~~~sh
/tmp/cyclic_fixed_census 5 1 --link-profiles
/tmp/cyclic_fixed_census 5 --link-profiles
python3 -B verify_cyclic_counts.py /tmp/cyclic_fixed_census
python3 -B verify_cyclic_profiles.py /tmp/cyclic_fixed_census 1 2 3 4 5
~~~

The last command requires the Regina Python package.

## Orientation-reversing actions

An orientation reverser permutes tetrahedra and acts by an odd vertex permutation at each tetrahedron. Conjugate these actions by the positive wreath product \(W=A_4\wr S_N\). Let \(R_{N,V,\ell}\) denote the fixed-matching numerator defined as for \(C_{N,V,\ell}\), but summed over orientation reversers of order \(\ell\). A reversible oriented class contributes \(12N\) to \(\sum_\ell R_{N,V,\ell}\). Its orientation reversers are a coset of its positive automorphisms, so their number cancels the automorphism factor. Summing and dividing by \(12N\) counts the self-mirror oriented classes. The oriented and self-mirror counts add to twice the count with orientation forgotten.

On a tetrahedron cycle of length \(k\), reframe by even permutations so that all but the last transition are one fixed odd involution \(j=(0\,1)\). The return \(p\in S_4\) has sign \((-1)^k\). A connected automorphism acts freely on complete flags, so \(k|p|\) equals its common order \(\ell\) on every block. There is one return type per admissible \(S_4\) class. The two \(A_4\)-classes of a 3-cycle merge because changing the starting tetrahedron by one step in the even-length cycle conjugates the return by \(j\).

The positive centralizer for one block has size \(k|C_{A_4}(p)|\), except for a 3-cycle return, where its size is \(k|C_{A_4}(p)|/2\). A commuting positive map that shifts the starting position by \(h\) steps needs an element of \(C_{S_4}(p)\) of parity \((-1)^h\). Both parities occur except for a 3-cycle. Equal blocks contribute the usual factorial. During discovery the 3-cycle blocks use representatives at both the first and second tetrahedra, one for each reachable positional parity.

On the positive flag array, \(s\) at a tetrahedron acts by \(u\mapsto su\rho\), with \(\rho=(1\,2)\) fixing the reference corner and its opposite face. The side operation of an odd face gluing \(g\) is \(u\mapsto gu\rho\), so equivariance is still \(t\sigma=\sigma t\). The reversing map inverts the reference rotations and preserves the partition into vertex links. Compare return phases at the actual candidate flags. For self-pairing an even face orbit of length \(r\), let \(h=r/2\) and try the three \(y=a^i\sigma^h x\). Keep exactly those with \(\sigma^h y=a^i x\), which ensures the propagated pairing squares to the identity.

The work to compute an order-\(\ell\) column is \(e^{O(N)}N^{N/\ell}\). The identity, transposition, double transposition, 3-cycle and 4-cycle return types give respectively \(4,3,2,2,1\) face cycles. For each block the contribution to \(F/2-M\) is at most \(1/|p|=k/\ell\). The same search counts vertex-pointed reversers, weighting by their number of fixed vertices.

~~~sh
/tmp/cyclic_fixed_census 9 --reflections
/tmp/cyclic_fixed_census 6 --reflections --vertex-pointed
python3 -B verify_cyclic_counts.py /tmp/cyclic_fixed_census
~~~

The verifier compares self-mirror counts by vertex number with the direct Schreier census through eight tetrahedra. The independent Regina data verify each reversing order at five, six and seven tetrahedra and the fixed-vertex weighting at five and six. The full-profile verifier also agrees with Regina on the reversing columns through five tetrahedra, including all 197 nonzero reversing profile and order cells at size five.

The arithmetic fits the implementation's 128-bit counters at the sizes used here. Ignoring return phases and genus, \(m\) face cycles of length \(r\) have at most \(B_r(m)\) allowed pairings, with \(B_r(0)=1\) and
\[
B_r(m)=3\mathbf1_{2\mid r}B_r(m-1)+3r(m-1)B_r(m-2),
\]
where the second term is zero at \(m=1\). For a type, multiply over \(r\) and weight by \(|W|/|C_W(\sigma)|\). Summing over the types of each order gives bounds below \(2^{110}\) for preserving and \(2^{99}\) for reversing at ten tetrahedra. The pointed option can add at most a factor \(4N\).

At nine tetrahedra the nonzero reversing numerators are as follows. [Breakdown by vertex count](reflection-fixed-n9.tsv)

| Order | 2 | 4 | 6 | 18 |
|---:|---:|---:|---:|---:|
| Numerator | 19,450,770 | 57,834 | 1,452 | 36 |

Their sum is 19,510,092. Dividing by 108 gives **180,649 self-mirror classes**. Burton counts 123,603,770 with orientation forgotten. Therefore there are \(2(123\,603\,770)-180\,649=\mathbf{247\,026\,891}\) oriented classes. Combining this with the positive nonidentity numerator above gives \(108(247\,026\,891)-91\,704\,351=\mathbf{26\,587\,199\,877}\) rooted classes in total. These last two calculations use Burton's count as an input. [Burton, Theorem 7 and Table 2](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-genus-issac.pdf#page=12)

At ten tetrahedra, the reflection numerator is 146,766,480, with the following nonzero columns. [Breakdown by vertex count](reflection-fixed-n10.tsv)

| Order | 2 | 4 | 6 | 10 | 20 |
|---:|---:|---:|---:|---:|---:|
| Numerator | 146,716,356 | 48,276 | 1,320 | 504 | 24 |

There are **1,223,054 self-mirror classes**. Using Burton's orientation-forgotten count of 1,792,348,876 gives **3,583,474,698 oriented classes**. The positive nonidentity sum at this size is 520,248,479, giving \(120(3\,583\,474\,698)-520\,248\,479=\mathbf{429\,496\,715\,281}\) rooted classes. These oriented and rooted totals use Burton's census as input. [Positive columns by vertex count](cyclic-fixed-n10.tsv) · [Burton, Theorem 7 and Table 2](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-genus-issac.pdf#page=12)
