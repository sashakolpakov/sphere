# One prefix deadline for every contact on the capped knot banks

Let the fixed-knot construction have two balanced banks of \(j=2^h\) terminal sites in their original rooted orders. Write \(\pi(i)\) for the old target of source \(i\). For every sufficiently large \(j\) and every \(\pi\), the original bank slots can be set before unwelding so that the resulting degree-\(26(4j-2)+4\) sphere determines an order \(\tau\) of the original targets with

\[
          \tau^{-1}(\pi(i))\le \min(j,i+b-1)\quad(1\le i\le j).
\]

Here any fixed \(b/j>0.000469454316719\) suffices asymptotically, in the sense that \(\liminf b/j\) exceeds the displayed number. After the first \(i-1\) partners have been supplied there are at most \(b\) available choices for the next, on **every** row. This holds at the original triangulation size. The order is decoded from a numerical inscription in the sheet action. The geometrically ordered leaves of the two original banks retain their own orders. Forgetting the projection leaves at most \(24q\) readings for a native lift of a fixed \(q\)-tetrahedron knot pair. [Native bank inventory, topology, and projection bound](burst-marks-on-fixed-knot-contact-banks.md)

## Unequal deadlines and their exact coverage

Take any prescribed \(i\le d_i\le j\) with \(d_1\le\cdots\le d_j\). A target order gives the candidate relation consisting of the first \(d_i\) targets in row \(i\). Its number of admitted permutations is exactly

\[
                     P(d)=\prod_{i=1}^j(d_i-i+1).
\]

In increasing source order, all previously chosen targets are already in the current prefix. The mixed-radix digits with radices \(d_i-i+1\) specify the remaining choice among its unused targets and hence every admitted permutation. This works with arbitrary ties among the deadlines. The same formula holds if the chart specifies an arbitrary permutation of the source order as well.

Write \(K(d)\) for the minimum number of target orders that cover all original permutations. Then

\[
       \left\lceil j!/P(d)\right\rceil\le K(d)\le
       \left\lceil (j!/P(d))(1+\log(j!))\right\rceil .                 \tag{1}
\]

The lower bound counts all admitted permutations in all charts. For a fixed input a uniform random target order covers it with probability \(P(d)/j!\). Independent orders of the displayed sample size leave fewer than one uncovered input in expectation. For a fully specified codebook take the lexicographically first covering menu of that size, allowing repetitions. Only its index is input dependent. Both banks and the traversal of the chosen slots are already readable in the sphere. This argument concerns storage, with no time bound on computing the menu. The upper and lower logarithmic prices differ by \(O(\log(2+j))\) uniformly over all deadline schedules.

For \(d_i=\min(j,i+b-1)\), \(P=b^{j-b}b!\). At \(b/j\to c>0\), the log size of the menu per original contact converges to \(-\log c-1+c\). The \(28^{2j-2}\) original inscription states give the claimed constant as the unique root in \((0,1)\) of \(-\log c-1+c=2\log28\). Any fixed ratio below this root cannot cover all inputs with these states, even if each state may choose *both* bank orders. With independent per-row target lists a typical raw prefix here contains order \(j\) names. Their ordering across rows makes the small common queue bound possible.

The physical price for any finite \(j,b\) can be read against the existing terminal-forest catalogue. At even \(s\) additional modules it has

\[
    R(j,s)=28^{2j-2}\frac{14j}{8s+14j}\binom{8s+14j}{s}
\]

states and the native lift costs exactly \(26qs\) extra tetrahedra. The lower bound in (1) is necessary for this inscription convention and the upper bound is sufficient. For \(u=\log(j/b)\to\infty\) the minimum even \(s\) that suffices for every input satisfies

\[
               s=(1+o(1))\frac{ju}{\log(8^8/7^7)}.                    \tag{2}
\]

Indeed \(\log(j!/P)=ju-j+b+O(\log(2+j))\). Set \(\Lambda=8^8/7^7\). One graft alone supplies \(\exp(s\log\Lambda-O(\log(2+s)))\) forest states by Stirling's formula. For an upper bound use \(T=z(1+T)^8\): evaluating the forest series at \(z=\Lambda^{-1}\), where \(1+T=8/7\), bounds the coefficient by \(\Lambda^s(8/7)^{14j}\). Together with the original slots and (1) this proves (2), including for \(b=1\). Rounding to even parity changes the required size by at most an additive constant in the asymptotic estimate.

In particular the deadline \(b=\lceil j\exp(-\log^*j)\rceil\) saves \((1+o(1))j\log^*j\) nats and a flat numerical inscription costs that same order of extra tetrahedra. At linear volume a geometric marking could meet the same bound by exposing *any* pair of bank orders and unequal deadlines covering the input for which \(\sum_i\log(j/(d_i-i+1))\ge c j\log^*j\). The calculation allows arbitrary dependence of the orders and deadlines on the input provided their combined multiplicity per unmarked sphere is \(\exp(O(j))\). For instance a nondecreasing schedule of deadline values in \([j]\) costs at most \(\binom{2j-1}{j}<4^j\) alternatives. The two independent namings of all the contacts cost considerably more if the geometry supplies neither bank registration. The [nested-torus construction](nested-tori-realize-ferrers-linking-with-ordered-ports.md) realizes these dense prefix comparisons by linking numbers in a sphere with \(O(j)\) tetrahedra: interleave targets as longitudes and sources as meridians in radial order, with \(d_i\) targets before source \(i\). It exposes the actual radial orders. Relating them to the original banks is the additional registration required.

## Using all the constraints of an arbitrary marking

Suppose a marked sphere determines two indexed banks and a nonnegative rational matrix \(A\) of preferences between them. Write \(Z=\operatorname{per}(A)>0\). There is a single choice of weak target ranks \(r(i,t)\), with ties ranked at their last position, such that **simultaneously for every** \(\pi\) of positive weight,

\[
        \sum_i\log\frac{j}{r(i,\pi(i))}\ \ge\
        \log\frac{j!\,\prod_i A_{i,\pi(i)}}{Z}.                      \tag{3}
\]

The right side is the log likelihood ratio against a uniform permutation for the distribution proportional to the products of the preferences. With zero-one preferences it is exactly \(\log(j!/P)\) on *every* admitted matching, where \(P\) is the number admitted. Overlapping rectangles or hierarchies of unequal block sizes may assign arbitrary rational preferences determined by the output. Equation (3) uses the joint constraint that the partners form a bijection.

To prove it, discard entries used by no positive-weight permutation. On the doubly stochastic matrices supported by the surviving entries maximize \(\sum_{i,t} x_{it}\log(A_{it}/x_{it})\), setting the continuous zero terms to zero. The feasible set is compact. The uniform average of all supported permutation matrices is strictly positive on every surviving entry, so moving slightly toward it improves any purported optimum with a surviving zero, by the infinite inward slope there. The derivative at the resulting interior optimum annihilates every array of zero row and column sums on this support. The orthogonal complement of this kernel is the span of the row and column sum functionals, even when constraints are redundant. Thus the maximizer is \(D_{it}=u_i A_{it}v_t\) on the support for positive scalars \(u_i,v_t\). The maximizing matrix is unique by strict concavity. Its ranks are determined by \(A\).

Every permutation product is multiplied by the same scalar, so \(\prod_i D_{i,\pi(i)}=\operatorname{per}(D)\prod_i A_{i,\pi(i)}/Z\). A doubly stochastic \(j\)-square matrix has permanent at least \(j!/j^j\). Rank entries in each row of \(D\) from largest to smallest. The row sum is one, giving \(r(i,t)D_{it}\le1\), including ties. Multiplying these inequalities proves (3). An elementary exact decoder for rational input can enumerate families of strict row orders and check (3) after multiplying out the products. Breaking the ties of the proved weak order can only improve the score, so the procedure terminates. [Permanent inequality and proof](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r66)

Thus a linear-size closed marking admitting a fraction \(\exp(-O(j))\) of original inputs with average right side at least \(c j\log^*j\) over those inputs gives the hypotheses of the [exact partner archive](exact-partner-readout-from-relabelled-rank-markings.md), when available at all large dyadic sizes. The average uses one admissible marked record per input. Auxiliary bank names supplied to the decoder must fit its \(O(j)\)-bit allowance. For counting alone, the normalized weights \(\prod_i A_{i,\pi(i)}/Z\) already sum to one and directly bound the number of above-threshold inputs on any fixed report. Equation (3) lets the existing *individual-partner* recovery use that same global saving. For the triangular prefix board \(d_i=i\), ranking all allowed entries equally gives total score \(j\log j-\log(j!)=O(j)\) although only one matching is admitted. The scaled ranking identifies every true partner individually. Physical radial charts realizing this board have only exponentially many binary interleavings, so a population of independently registered orders remains essential for an asymptotic sphere count.

The [finite verifier](verify_deadline_orders_on_knot_banks.py) checks the recursive unused-target counts on every admissible permutation for every nondecreasing feasible schedule through six sites, constructs the covering menus greedily at every uniform width in that range, and tests (3) with integer arithmetic on weighted boards. The boards include ties, decomposable supports, and positive entries in no perfect matching. It reports 196 schedules, 21 covers, and 803 positive weighted matching terms.
