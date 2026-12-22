# Two maps and at most one exceptional site per cycle in the free mother

Use the [three-map chart](partial_cayley.md), including its four
connected plane conditions and full return rank. The fixed
matchings are $L_1=I,L_2=A,L_3=B$, the varying one is $C$. Put
$P_j=L_j^{-1}C$. Thus the rank test stacks the three matrices
of cycle indicators. Products act rightmost first.

Take any order $d,e,f$ of the three indices. The following
bound uses only the two maps $M_d,M_e$ and charges residual
label collisions only at the sites where comparing the two
maps is unnecessary.

## The bound

Omit any one $P_f$ cycle. Use a set $H$ containing one site per remaining $P_f$ cycle and no other sites, such that
the incidence graph on the $P_d,P_e$ cycles with edges the
sites outside $H$ is a tree. Such a set exists for every input.
For $l=d,e$ give the sites arbitrary vector labels $z_l(i)$
over a field of full rank. In each chart put $Z_l(+i)=Z_l(-Ci)=z_l(i)$.
Provide the following symbols, with total cost $b$ bits.

* For each chart, the $R_l$ increments $Z_l(R_l a)-Z_l(a)$ on
  both its anonymous map and the named darts.
* At the named $+i,-Ci$ for $i\notin H$, the same symbol for
  $z_d(i)-z_e(i)$. At $i\in H$ mark both ends as exceptional,
  without a difference.

Literal symbols suffice, with a consistent interpretation private
to each input. The bit cost includes any delimiters. Put $m_s$ equal
to the number of sites **in $H$** with pair of labels $s$.
At fixed $A,B$ the entire family has size at most
$$
             2^{O(n)}\ \max_{\rm inputs}
                   \min_{H,z,\text{ codes}} 2^b\prod_s m_s! .         \tag{1}
$$
Here and in the minimization the codes must have unambiguous
literal readings, for example with a common prefix alphabet.
This applies also when the retained pair generates the
[natural symmetric group](symmetric-generating-retained-pairs-with-sublinear-overhead.md).
With one common label outside $H$, the second list costs $O(n)$.
No condition on collisions among the other $n-|H|$ labels occurs.

## Why one set works twice

For existence use the [simultaneous forest](a-spanning-forest-for-all-orders-of-the-third-permutation.md).
Take all rows in bank $d$, all but one cycle row
in bank $e$, and all but the designated cycle row in bank $f$.
Their total is $n$. The omitted rows
are recovered using the sum of each bank, hence this matrix is
invertible. Expand along the retained rows of the $f$ bank. A nonzero term
chooses one site per retained cycle there and a nonsingular complementary
minor. Those complementary edges are acyclic by the incidence
matrix criterion and number one less than the vertex count.

Compare two realizations with identical records. As in the
[gradient argument](partial_cayley.md#partial-identification-of-three-sets-of-addresses)
let $\tau=C^{-1}C'$. The positive marks make $H$ the same in
both realizations and the negative marks imply $\tau H=H$.
For $l=d,e$ the difference
$$
                    u_l(i)=z_l(\tau i)-z_l(i)
$$
is a gradient in $U_l'$ of the **second** realization, with
values interpreted entirely in the first. Indeed if $h_l$
takes the second labelled map to the first anonymous one,
then $Z_l(h_l a)-Z_l(a)$ is constant around $R_l$ and its
difference across $+i,-C'i$ is $u_l(i)$.

The two lists of symbols for the differences off $H$ give
$u_d(i)=u_e(i)$ there. Both gradients sum to zero around every
$P_f'$ cycle, each of which has at most one exception. Hence
the equality holds on $H$ too. Now
$U_d'\cap U_e'=0$ by full rank. Thus $\tau$ preserves both
labels on all sites. This justifies ignoring the comparisons
at the exceptional sites.

In particular the possible lists of $C'i$ on $H$ number at
most $\prod_s m_s!$ relative to the first input. For any fixed
list use the tree property in the **second** input. The given
arrows determine $P_d'$ on $H$. Bypass $H$ in its cycles and
make the bypassed sites fixed, obtaining $J$. No full cycle
is bypassed since the complementary tree meets each vertex.
Thus $J(P_d')^{-1}$ is known from the bypassed runs and
their first successors. So too is $J(P_e')^{-1}$ since
$P_d'(P_e')^{-1}=L_d^{-1}L_e$. The incidence graph of
$J,P_e'$ is a forest, adding the bypassed sites back as leaves.
Hence $J$ is one of at most $4^n$ prefixes in transposition
length of the known product, by the simultaneous forest proof.
This determines $P_d'$ and $C'$. The two anonymous maps and
the exceptional marks cost $O(n)$ bits, proving (1).

## An explicit layout criterion

For integer labels use the rational field. On two copies of
the sites take the $P_e,P_f$ arcs on the first and the
$P_d,P_f$ arcs on the second. Add a link between the copies
at each site **outside** $H$. Call this multigraph $J_H$.
A sufficient condition for an exponential bound is a pair
of integer labellings, together denoted by $a$, with
$$
     \sum_{uv\in E(J_H)}\log_2(2+|a_u-a_v|)
                       +\sum_s\log_2(m_s!)=O(n).                      \tag{2}
$$
Indeed the arcs give exactly the $R$ increments up to signs
and indexing, and the extra links give the second list.
Use signed self-delimiting integers. The estimate also allows arbitrary repetitions provided
the last term in (2) is controlled.

This is a bound for a given family. The existence proof for
$H$ does not give (2) for all the resulting pairs of maps.

## The exceptional arrows can really move at a symmetric anchor

On names $0,\ldots,11$ take
$$
\begin{aligned}
 A&=(4\,6\,8\,10\,11\,5\,7\,9),\\
 B&=(0\,6\,2\,8\,10\,4)(1\,7\,3\,9\,11\,5),\\
 C&=(0\,4)(1\,6)(2\,5)(3\,7)(8\,9),\\
 C'&=(0\,7)(1\,5)(2\,6)(3\,4)(8\,9).
\end{aligned}
$$
Here $A,B$ generate $S_{12}$. Indeed they are transitive and
$A^3B^{-2}A^{-1}B^{-2}$ has an eleven-cycle and one fixed site,
giving double transitivity. The fifth power of $A^3B^2$ is
a transposition, so all transpositions occur. Consequently
$C,C'$ give different simultaneous conjugates.

Use $f=1,d=2,e=3$. Both inputs have
$H=\{0,1,2,3,10,11\}$ with omitted cycle $(8\,9)$.
They agree on the image **set** of $H$ and move four of
its arrows. Both pairs of anonymous maps agree even with the
exceptional tags. Conjugate $(A,C)$ by $(0\,3)(1\,2)$ and
$(B,C)$ by $\prod_{j=0}^5(2j\,\,2j+1)$, respectively.
There is no simultaneous conjugation fixing the anchor.
The third map actually distinguishes these two inputs.

For the tree condition, for $C$ the two $P_d$ cycles after
restriction to the complement of $H$ are $(9\,6\,4)$ and
$(8\,7\,5)$. The restricted $P_e$ has sole nonsingleton
$(5\,6)$, joining them. For $C'$ the two lists are
$(5\,8\,7)$ and $(4\,9\,6)$ and the joining pair is $(4\,7)$.
The four plane equalities and connectivity are checked directly
in the linked script.

Both pass the full positive word test. Write $x_i$ for the
letters. Cycles of the moving matching identify paired letters
as inverses and kill $x_{10},x_{11}$. For $C$, singletons of
$P_e$ kill $x_4,x_7$ and hence $x_0,x_3$. The $P_d$ word
$(0\,9\,6\,1\,4)$ now kills $x_9$ since $x_6 x_1=1$.
The $P_e$ words $(2\,11\,9)$ and $(5\,6)$ kill the rest.
For $C'$, singletons kill $x_5,x_6$ and hence $x_1,x_2$.
The $P_d$ word $(2\,4\,3\,9\,6)$ kills $x_9$ since
$x_4 x_3=1$. Now $(3\,10\,8)$ and $(4\,7)$ finish.
Thus equality of the two unlabelled maps and the marked sets
alone cannot substitute for control of the exceptional arrows.

[Checks of the two uses of the same exceptional set](verify_two_map_roots.py)
