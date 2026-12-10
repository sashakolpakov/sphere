# Exact transfer of Hamiltonian-return fractions in a shared permutation library

Let $h\ge3$ be odd, let $\gamma$ be the numerical $h$-cycle, and put $U_h=\{b\in S_h:b,\gamma^{-1}b\text{ are full cycles}\}$. Take $k\ge 16^h\log(2+h)$ consecutive rows of $h$ sites, with fixed boundary banks for the whole array. If $p(t)$ is the fraction of all $(S_h)^k$ with joint tangle cost at most $t$, and $u(t)$ the fraction of $(U_h)^k$ with the same cost convention, then for an absolute $C$,
$$
                         u(t+Ckh)\ \ge\ p(t).                       \tag{1}
$$
This holds at the same number of rows and letters for arbitrarily rare input families. The lower bound in (1) has **no multiplicative loss**.

More precisely, for any $\mathcal E\subseteq(S_h)^k$, there is one array $P$ of cost $O(kh)$ for which at least
$$
  |\mathcal E|\left(\frac{2}{h(h+1)}\right)^k
$$
inputs $A$ satisfy $P_i A_i\in U_h$ at every row. All those outputs are different. In the associated cubic graph each pair of the three matchings $1,\gamma,P_i A_i$ is a Hamiltonian circle. The ratio $|U_h|/h!=2/[h(h+1)]$ is exactly the uniform fraction. It cancels on dividing the output count by $|U_h|^k$. The proof below also works with row-dependent reference cycles, nonnegative input weights and other products of a bounded number of translated full-cycle tests. [Full-return population](three-full-returns-at-nearly-the-original-schreier-degree.md) · [Same-degree single-row bound](same-degree-three-return-fractions.md)

## A small positive integration rule on the symmetric group

Write $G=S_h$ and let $C(g)$ be the indicator of a full cycle. On the real $(h-1)$-dimensional subspace $V$ of the permutation representation orthogonal to the constant vector, write $R(g)$ for the induced map. If $g$ has at least two cycles then $R(g)$ has eigenvalue one. If $g$ is full, its eigenvalues on $V$ are the nontrivial $h$th roots of unity. Their factors $1-\zeta$ have product $h$, by evaluating $(X^h-1)/(X-1)$ at one. Hence
$$
 C(g)=h^{-1}\det(I-R(g))
     =h^{-1}\sum_{j=0}^{h-1}(-1)^j\operatorname{tr}\bigl(\textstyle\bigwedge^j R(g)\bigr).
$$
The span $W$ of the matrix coefficients of all these exterior powers contains $1$ and is stable under left and right translation. Its dimension is at most
$$
 D=\sum_{j=0}^{h-1}\binom{h-1}{j}^2=\binom{2h-2}{h-1}.
$$
The span $W_l$ of products of at most $l$ of its functions has dimension at most $P=\binom{D+l-1}{l}$, since constants allow padding and products of real-valued functions commute. In particular it contains every product $\prod_j C(a_j g b_j)$ of at most $l$ translated full-cycle tests, and all of its left and right translates.

Choose a basis of $W_l$ including $1$. The uniform average of its evaluation vectors is in their convex hull. Carathéodory's theorem on the affine hyperplane where the constant coordinate is one gives a set $\mathcal D\subseteq G$ of at most $P$ points, with positive weights summing to one, that reproduces the uniform mean of **every** function in $W_l$. Equivalently, one can start with uniform weights and repeatedly use an affine dependence to move weights until one becomes zero, preserving all their moments. This is one fixed library for each $h,l$. The signed determinant identity is used only to bound the dimension; all sampling and counting use positive weights. For $l=2$, $P\le D^2\le16^h$.

## Paying for the entire array

Choose $P_i$ independently from the same weighted library. Whatever the sampled row list, its joint permutation ball has size
$$
 O\!\left(kh+k\log(|\mathcal D|+1)+|\mathcal D|\,h\log(2+h)\right).
$$
The repeated-row construction first groups the $k$ packets by selected library entry. It cables a single actual port for each entry across all its occurrences, and returns the rows to their original order. Each individual entry can use its generic $O(h\log(2+h))$ port. For fixed $l$, $\log P=O_l(h)$ and $k\ge P\log(2+h)$ makes this total $O_l(kh)$, even if $k$ is much larger. The geometry does not require the individual library permutations to be cheap. [Cabling repeated rows](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) · [Prepared relative ports](prepared-strands-for-composition-and-cabling.md)

For a fixed input $A$ and row events $E_i$ with indicators in $W_l$, right translation and the integration rule give
$$
 \Pr(P_i A_i\in E_i)=|E_i|/h!.
$$
The choices in all $k$ rows are independent, so the probability of their simultaneous success is the product of these exact fractions. Average over the input family. Some **single** realization of the mask realizes at least this fraction of the entire family. Left multiplication by that fixed array is injective, and its joint ball stacks after the given input ball at additive $O_l(kh)$ cost, preserving the given filling. Taking every $E_i=U_h$ proves (1). The same argument integrates any nonnegative function in the tensor product of the row spaces, including sums of such products.

This transfer commutes with restricting the input by its geometric cost. Larger positive input weight per tetrahedron would carry through unchanged at the indicated additive cost. Establishing a family with unbounded logarithmic count per tetrahedron is still necessary for a superexponential sphere lower bound. For arbitrary tests on a smaller collection of rows there is a separate law with high joint independence. [Locally uniform rows and their sphere hosts](locally-uniform-permutation-rows-in-linear-sphere-hosts.md)

## Fewer rows

For the specific targets $U_h$ one can trade exact equality for a smaller catalogue. For $0<\varepsilon<1$, a uniformly sampled list of $O(h^3\log(2+h)/\varepsilon^2)$ masks has, with positive probability, relative hit frequency at least $(1-\varepsilon)2/[h(h+1)]$ on **every** left-right translate of $U_h$. Indeed each count is binomial of mean $2P/[h(h+1)]$ for list length $P$. Its multiplicative Chernoff lower tail is at most $\exp(-\varepsilon^2P/[h(h+1)])$, and there are at most $(h!)^2$ translates. The same list can cover the full-cycle class as well, at its larger density $1/h$. Sampling independently from this fixed list gives
$$
 u(t+Ckh)\ge (1-\varepsilon)^k p(t)
$$
when $k\ge C h^3\log^2(2+h)/\varepsilon^2$ and $\log(1/\varepsilon)=O(h)$ with a fixed constant. Lists may have repeated entries. The selector and the distinct-port budget only decrease on merging repetitions.

For a product library $A^k$ the exact product fraction already follows by choosing a single shared mask $g$ with $|gA\cap U_h|\ge |A||U_h|/h!$ and cabling it across all rows. The setup $O(h\log h)$ is absorbed at $k\ge\log(2+h)$. For a general joint family, independent concatenated copies can reach the exact rule's minimum row count in an asymptotic growth transfer. Take the Cartesian power $\mathcal E^a$, with all $a$ choices independent, and concatenate the $a$ balls in one direct sum. This multiplies logarithmic count by $a$ and costs at most $a(t+O(kh))$. It gives (1) at the enlarged degree $akh$. The logarithmic loss from the absolute fraction of three-return rows is $ak\log(h(h+1)/2)=o(akh)$ as $h\to\infty$. This use of amplification does not change the finite-degree hypotheses of (1).

At degrees $h=3^s$ a fixed subgroup consisting entirely of linear-cost ports gives a different single-row guarantee. Every one of its cosets contains an odd number of successful two-return permutations whenever the reference is full. [Ternary-tree coset parity](ternary-tree-cosets-and-the-parity-of-hamiltonian-returns.md)
