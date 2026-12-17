# Unequal module sizes in the planar permutation sum

Let \(n\) sites have a fixed numerical order. A record is a set partition \(\mathcal P\) of the sites and a permutation \(\sigma\). Put one directed arrow from the block containing \(i\) to the block containing \(\sigma i\) for every site \(i\). Assume the support is planar after forgetting directions, loops and parallel copies. Internal slot orders are unrestricted. Let the \(m\) block sizes be \(k_1,\dots,k_m\), with \(\bar k=n/m\).

Uniformly over the profile, the number of records satisfies
\[
 \#(\mathcal P,\sigma)\ \le\ C^n n!\,
          \exp\left(\sum_{a=1}^{m} k_a\log(k_a/\bar k)\right).       \tag{1}
\]
Equal-size modules therefore permit at most \(C^n n!\), even at growing common size. For \(n=3k\), one size-\(k\) block and \(k\) size-two blocks, a fixed directed wheel shape supports exactly
\[
                            (3k)!\,2^k(k-1)!                       \tag{2}
\]
records for \(k\ge3\). Its excess over \(n!\) has logarithm \(k\log k+O(k)\), attaining (1) to an additive \(O(n)\) in the logarithm. These are combinatorial inputs. Planarity of their module graph alone does not ensure a sphere output.

## Account for repeated arrows

For a fixed partition and directed multiplicity matrix \(p_{ab}\), the number of named permutations is
\[
                     \frac{\prod_a(k_a!)^2}{\prod_{a,b}p_{ab}!}.
\]
Both margins are \(k_a\). Allocate each row's distinct sources among targets and biject each column's arrivals to its target sites.

Write \(m_s\) for the number of size-\(s\) blocks. The partition count is \(n!/(\prod_a k_a!\prod_s m_s!)\). Order the blocks of a fixed partition deterministically. On these named vertices there are at most \(C^n m!\) admissible matrices. A planar support has at most \(3m\) undirected simple edges, hence at most \(7m\) ordered nonzero cells including diagonals. The unlabelled support shapes have exponential count by rooting a plane embedding on each component and encoding an ordered list of rooted maps and isolated vertices. Orientations, two-way marks and loops cost \(C^m\). Naming vertices costs at most \(m!\), and distributing \(n\) arrows over the occupied cells costs at most \(2^n\).

If \(d_a\) is the number of occupied cells in row \(a\), then
\[
 \frac{\prod_a k_a!}{\prod_{a,b}p_{ab}!}\le\prod_a d_a^{k_a}.
\]
Apply weighted arithmetic-geometric means to \(d_a/k_a\) with weights \(k_a/n\). Since \(\sum_a d_a\le7m\), the logarithm of the last product is at most \(n\log 7+\sum_a k_a\log(k_a/\bar k)\). Finally \(m!/\prod_s m_s!\) counts orderings of the size multiset, bounded by the number of compositions of \(n\). Multiplying proves (1).

## A wheel with a single large module

Place one arrow in each direction on each spoke. On the \(k\) leaves put a directed simple cyclic rim. The hub needs \(k\) outgoing and \(k\) incoming slots and each leaf needs two of each. On a fixed partition the hub is intrinsic from its size. There are \((k-1)!\) rim orders. Each matrix has entries zero or one, giving \((k!)^2\,4^k\) permutations. The partition count is \((3k)!/((k!)^2\,2^k)\). This proves (2). The labels come from the numerical roster. Forgetting a cyclic starting site and direction would cost only a polynomial.

If a construction transfers these records to triangulated genus-\(n+O(1)\) handlebodies of size \(O(n)\), with linear-size complete boundary meridian systems and at most \(C^n\) inverse ambiguity, the [sphere amplification inequality](amplifying-handlebody-inventories-with-short-boundary-meridians.md) would imply a superexponential lower bound. Its rank price \((2n-1)!!\) is \(n!\exp(O(n))\); even \(n+c k+O(1)\) handles suffice for each fixed \(c<1\). This is conditional. The slot pairing in the [packet model](two-private-peripheral-subgroups-per-reciprocal-packet.md) has actual incidence constraints. A thickened tree whose paired terminals join by disjoint paths in one planar chart admits only a noncrossing matching in its contour order. When that chart determines both orders at the hub, their bijections cannot be counted independently.

More precisely, let \(p_k\) be the fraction of wheel records transferred, \(D_k\) the maximum inverse multiplicity, and \(r_k\) the handlebody genus, with uniform linear bounds on material and boundary meridian length. At fixed genus the sufficient threshold is
\[
 \log\!\left(\frac{p_k\,(3k)!\,2^k(k-1)!}
                    {D_k(2r_k-1)!!}\right)=\omega(k).
\]
If genus varies below \(r_k\), passing to the most populous genus costs at most \(r_k+1\). For \(r_k=n+\alpha k+O(1)\) and \(-\log p_k+\log D_k\le\beta k\log k+O(k)\), any \(\alpha+\beta<1\) suffices. The logarithmic threshold applies also when the leading coefficients cancel. An exhaustive check of all \(9!\) permutations on one three-leaf partition finds 4,608 accepted for its two possible directed rims, giving 5,806,080 records over all 1,260 such partitions.

## Exact count at each central permutation

Mark a starting leaf on the directed rim, so the leaves are numbered by traversal. Each central site pairs one incoming spoke with one outgoing spoke. These pairs give a permutation \(\lambda\) of the numbered leaves. For every fixed \(\lambda\) there are exactly \(n!\,2^k\) rooted records. With the partition and rooted rim fixed, assign hub sites to outgoing spokes in \(k!\) ways. The incoming assignment is then forced; the leaf assignments still have \(4^k\) choices. Multiply by the partition count and the \(k!\) rooted rim orders. Forgetting the starting leaf costs at most \(k\).

Even a single fixed hub order suffices if at least \(n!e^{-O(n)}\) of its records transfer at linear cost and exponential inverse ambiguity to genus at most \(n-\epsilon k\), for any fixed \(\epsilon>0\), with the stated boundary condition. At genus \(n+O(1)\), retaining \(e^{\omega(k)}\) hub orders suffices with the same per-order population.

If the directed graph has a planar rotation in which incoming/outgoing slot pairs form a noncrossing matching at every vertex, then all size profiles together have at most \(C^n n!\) records. Encode the rooted planar map with directed edges and its local pairings, at most \(\prod_a\operatorname{Cat}_{k_a}\le4^n\) at fixed map. Assign the numerical names to the resulting \(n\) pairs once. Each edge goes from its source slot to its target slot, recovering \(\sigma\). This also applies when the two germs of each slot are consecutive after contracting a common tree. In the wheel exactly one high-degree vertex is sensitive to that distinction.
