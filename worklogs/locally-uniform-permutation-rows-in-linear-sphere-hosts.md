# Locally uniform permutation rows in linear-size sphere hosts

Put $k=2^h$ and $n=kh$. A row has $h$ input sites and $h$ output sites. Keep their orders fixed and concatenate the $k$ rows at each bank. For every fixed integer $d\ge3$ and all sufficiently large $h$ there is a probability distribution on these row-preserving permutations of $n$ sites with the following simultaneous properties.

* **Every sample has a registered ball with at most $C_d n$ tetrahedra.** Each can also be read exactly from an unbased expanding action of the two-generator free group, with full symmetric image and a linear-size triangulated sphere host. [Expanding action and inverse](two-generator-expanding-sphere-hosts-with-permutation-readout.md)
* On any prescribed set of at most $s=\lfloor c_d k/(\log h)^{d/(d-2)}\rfloor$ rows the permutations are exactly independent and uniform in $S_h$.
* Put $r=\lfloor b_d k/\log h\rfloor$. For any set of at most $r$ rows its law **contains** the independent uniform law with mixture weight at least $1-\exp(-\Omega_d(s))$. In particular this gives a multiplicative lower bound for every event on those rows, however rare. The same bound holds for the probability of each transcript of an adaptive procedure reading at most $r$ entire rows.

One can also simultaneously exclude a different forbidden fraction of size $O_d(1/\log h)$ at every one of the $k$ rows with positive controlled probability, as quantified below. The same conclusions hold when $\log k=\Theta(h)$ with fixed comparison constants. The distribution has $\exp(\Theta_d(n))$ distinct possible arrays. It gives linear-cost sphere hosts for a law with many nearly uniform observations. The outstanding target is a family whose *total* logarithmic count grows faster than its cost.

## Compiling the geometric lookup tables

Set $\ell=\lceil\log h\rceil$ and $M=\lceil k/\ell\rceil$. Use $d$ arrays of $M$ independent uniform permutations $g_{j,a}\in S_h$ and maps $H_j:[k]\to[M]$. The permutation in row $i$ is
$$
 p_i=g_{d,H_d(i)}\cdots g_{1,H_1(i)} .
$$
At stage $j$ group rows by their key and apply each requested permutation simultaneously to its occurrences, then restore the row order. The repeated-row construction gives
$$
 O\!\left(kh+k\log(M+1)+M h\log(2+h)\right)=O(n)
$$
tetrahedra per stage for **every** choice of the maps and the permutations. It groups the $k$ packets by sorting their indices, cables the completed sorter, and pays once for each geometrically distinct lookup entry. Each entry has a generic $O(h\log(2+h))$ relative port. All stages compose along the prescribed banks. An arbitrary permutation of the row indices in all $H_j$ still satisfies this estimate. Thus the choice or randomization of the maps needs no separate spatial incidence graph. [Repeated-row construction](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) · [Prepared composition and cabling](prepared-strands-for-composition-and-cabling.md)

A nonempty set $T$ of rows is called a stopping set if, in every bank $j$, every key used by $T$ there is used at least twice. A set $S$ is peelable if it contains no nonempty stopping set. The output on a peelable $S$ is uniform on $(S_h)^S$. Indeed choose a row with a key unique among the current rows. Conditional on the other key permutations its output is $L g R$ for fixed $L,R$ and a fresh uniform $g$. This row is independent of all the other current outputs. Delete it and repeat. This argument uses associativity and bijectivity of group translations and works for noncommuting keys. The unique-neighbour principle is familiar from tabulation hashing. Here the outputs are actual ordered transports in one triangulated ball. [Siegel's unique-neighbour criterion in Thorup, §1](https://arxiv.org/abs/1311.3121)

## One fixed set of maps suffices, up to renaming the rows

Independently in each bank, place the $k$ rows by a uniform random bijection into $k$ slots distributed as evenly as possible among the $M$ keys. Every key then occurs at most $\ell$ times. For a prescribed $t$-set of rows, $2\le t\le M$, each bank of a stopping set occupies at most $u=\lfloor t/2\rfloor$ keys. For a fixed set of $u$ keys the probability all $t$ rows lie there is at most $(u\ell/k)^t$ by sampling without replacement. Since $M\ell/k\le2$ for large $h$, the probability that some such set contains all the rows is at most
$$
 \binom{M}{u}(u\ell/k)^t\le (C t/M)^{t/2}.
$$
For example the binomial bound $\binom{M}{u}\le(eM/u)^u$ gives the inequality directly since $u\le t/2$. Choices in different banks are independent. The expected number of stopping sets of size $t$ lying in a specified $m$-set of rows is therefore at most
$$
 \left[C_d\,(m/M)(t/M)^{d/2-1}\right]^t.                 \tag{1}
$$
A single row always has a unique key. Take $m=k$ and choose $c_d$ small enough to make the bracket at most $1/4$ for $2\le t\le s$. The sum of (1) is less than $1/2$. With probability at least $1/2$ the maps have no stopping set of size at most $s$ anywhere.

Now put $m=r$ and choose $b_d>0$ small enough that the bracket is at most $1/4$ throughout $2\le t\le r$. For a prescribed $r$-set, the probability of containing a stopping set of size greater than $s$ is at most $\sum_{t>s}4^{-t}$. Conditioning on the preceding global good event multiplies this upper bound by at most two. Averaging over the $r$-sets gives **fixed** maps with every $s$-set peelable and with at most $\delta=\exp(-\Omega_d(s))$ of their $r$-sets nonpeelable.

Choose a uniform relabelling of these fixed maps' $k$ row indices, independently of all the key permutations. Every specified $r$-set is peelable with probability at least $1-\delta$. Given any relabelling for which it is peelable, its joint law is exactly uniform. This proves the stated mixture property and, by marginalization, its version for fewer than $r$ rows. Smaller sets of size at most $s$ are peelable for every relabelling. For an adaptive deterministic query rule, a consistent transcript fixes both the queried rows and their returned values. Its probability is the cylinder probability for those distinct rows. Summing the pointwise lower bounds gives them for any transcript event, and conditioning handles randomized rules.

The support contains at least $(h!)^r$ arrays since all specifications on any one $r$-set occur. Its size is at most $k!(h!)^{dM}$ because only a row relabelling and the key permutations are random. Their logarithms give the stated order $\Theta_d(kh)$. Taking $d$ large and fixed gives exact independence for $\Omega_\varepsilon(k/(\log h)^{1+\varepsilon})$ rows for any fixed $\varepsilon>0$. The multiplicative comparison through $\Theta_d(k/\log h)$ rows makes no independence assertion about the remaining rows. In particular multiplying separate localized event probabilities across the entire array still requires a joint argument.


## Simultaneous restrictions in all rows

Fix arbitrary row-specific forbidden sets $B_i\subseteq S_h$ and write $p_i^*=|B_i|/h!$. Conditional on *any* relabelling of the fixed maps, these are the exact single-row failure probabilities. Each failure event uses $d$ independent table entries, and each entry occurs at most $\ell$ times. It is therefore independent of the joint collection of non-neighbour events in a dependency graph of degree at most $D=d(\ell-1)$. If $p=\max_i p_i^*\le 1/[4(D+1)]$, put $x=2p$. Then $x(1-x)^D\ge p$, by $(1-x)^D\ge 1-Dx$. The local lemma gives the positive lower bound
$$
 \Pr(p_i\notin B_i\text{ for all }i)\ \ge\ (1-2p)^k .
$$
It holds after averaging over the relabelling. In the nonuniform version choose $0\le x_i<1$ satisfying $p_i^*\le x_i\prod_{j\sim i}(1-x_j)$ for the fixed dependency graph; the bound is $\prod_i(1-x_i)$. One may use the same statement for forbidden events on several rows when their supports are peelable, using their uniform probabilities and the overlap graph of their actual table entries. [Asymmetric local lemma and its product bound, Theorem 6.1.9](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec_full.pdf)

There is a version in which **all** the row outputs are full $h$-cycles and the comparison law is the independent uniform law on those cycles. In each row write the cycles of its output with their maxima first, order the words by increasing maxima, and flatten into one cyclic word. Each full cycle has exactly $h$ preimages, one for each cut of its cyclic word, by splitting before left-to-right record maxima. The correction on its output bank cycles the maxima in numerical order. All $k$ corrections have total cost $O(kh)$ by stable extraction, a one-place shift, and reinsertion in each consecutive row. Pushing forward the mixture of laws preserves its stated weight. Dependency degrees also stay the same. These joint ports can be installed into the common ball of the fixed necklace exterior, to prescribe the orders of its local cycles. The resulting arbitrary orders need not describe matchings by original cube edges. [Full-cycle weld](local-adjacent-pair-normalization-and-permutation-fibres.md#a-degree-preserving-foata-weld) · [Necklace exterior and common replacement ball](necklace-clocks-with-one-fixed-cabled-exterior.md)

## One perturbation for an arbitrary input family

Let $\mathcal E\subseteq(S_h)^k$ be any family of joint input tables, with possible dependence among its rows. For fixed $A\in\mathcal E$, left-multiplying its rows by the random field above gives the same single-row uniform probabilities and the same dependency bound conditional on the maps. Averaging the all-row estimate over $A$ gives **one** mask $P$ of cost $O_d(n)$ such that
$$
 \#\{A\in\mathcal E:\ P_i A_i\notin B_i\text{ for every }i\}
 \ \ge\ (1-2p)^k |\mathcal E| .
$$
Right translations of the row variables also preserve the uniform part of the $r$-row mixture. Hence for any event $F$ on at most $r$ rows, including an event of arbitrarily small uniform probability $\mu(F)$, a common mask retains at least $(1-\delta)\mu(F)|\mathcal E|$ inputs in $F$. The common mask can depend on the family and event. Its left action is injective on all inputs. Geometrically it stacks after the existing joint ball, at additive $O_d(n)$ cost in the fixed charts. For $p=O_d(1/\log h)$ the all-row count thus loses only $O_d(k/\log h)=o(n)$ in its logarithm, even for a rare and internally correlated input library. The same averaging applies to nonnegative input weights.

If full row cycles are required, pull back the forbidden sets under the equal-fibre weld before applying the all-row estimate. Their forbidden fractions are unchanged. After welding the successful rows the additional inverse multiplicity for the whole table is at most $h^k$, with $k\log h=o(n)$. The construction transfers logarithmic count already present in the input. Obtaining superlinear logarithmic count at linear cost is still open.

For translated one-cycle and three-Hamiltonian-return conditions, a different positive integration rule attains the exact uniform product even when every row is tested. [Exact Hamiltonian-return fractions](exact-positive-transfer-for-hamiltonian-return-fractions.md)
