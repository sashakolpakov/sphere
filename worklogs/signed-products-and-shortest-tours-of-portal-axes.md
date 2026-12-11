# Shortening sphere fillings by powers of the active words

Fix a certified order with outer active words A_i, natural factors C_i=Q_i⁻¹ A_i Q_i and common product Y in their respective orders. There is one new choice at each entry, even after the basis and both ordered lists of factors have been fixed. Replace Q_i by A_i raised to any integral power times Q_i. Both products remain unchanged. The active words and all the suffixes still generate the same group since each old suffix can be obtained from its new suffix and its active. This gives a sphere certificate with the same order, and potentially a different handlebody kernel. [Two-face proof and native cost](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md)

In a basis in which each A_i is a single letter, the minimum weighted word cost among all these choices is exactly

    r + max over signs ε_i of |Y⁻¹ C_1^(ε_1) … C_r^(ε_r)|.

Here r is the number of active entries. The two endpoints of the cost, including the baseline Y⁻¹, matter. A tree algorithm produces both a minimizing certificate and maximizing signs, with no enumeration over the signs. The formula measures the worst free reduction of the signed products, so a uniform length estimate can replace a series of separate estimates on historical conjugators.

## The ordered axes

Use the Cayley tree with d(p,q)=|p q⁻¹|. Right translations are isometries. Let L_i be the axis of right translation by C_i. Start at s=Y⁻¹ and end at 1. The unweighted neutral and baseline cost of a chosen tuple is the length of the route from s through Q_1,…,Q_r to 1. Each A_i is nontrivial and is not a proper power. Indeed the r active abelianization vectors span the free abelian group of rank r by normal generation, hence form an integral basis. In the single-letter case this also makes the underlying generator names distinct.

Let D be the minimum length of a walk visiting L_1,…,L_r in order with the two prescribed endpoints. Project the current point p to L_i at each successive step. This nearest point g is a gate: the geodesic from p to any point of L_i goes through g. A competing walk may visit g before its chosen stopping point on L_i and may then shortcut that stop. Induction proves that these projections, followed by the final trip to 1, achieve D. If p C_i p⁻¹ freely reduces to t u t⁻¹ with u cyclically reduced, the gate is t⁻¹p. It is on the axis, and its distance from p is half the difference between the displacement of p and the cyclic length of C_i.

Equivalently, for each edge of the tree ignore all visited axes that cross that edge. Read the two endpoints and the remaining axes in order, recording their sides. Then D is the sum over tree edges of the number of changes of forced side. A gate projection crosses an edge precisely when the next set lies entirely on its opposite side. If the next set meets both sides it contains the edge and the gate is on the starting side. This proves simultaneous attainment of all the per-edge lower bounds.

When A_i is a single letter, every vertex on L_i is a permitted suffix A_i^k Q_i. Indeed these are the consecutive vertices of the axis, with step one. Thus the minimizing gates themselves give a valid sphere certificate of exact cost 2r+D.

One may instead pin selected Q_i exactly, replacing those axes by singleton stops. The same projection and per-edge formulas apply, and the rounding estimate below uses only the unpinned stops. This applies after the common triangular basis change in the [sparse binary stock](sparse-switch-entropy-and-exact-portal-merge-prices.md). In each leaf pin its first suffix, the preceding event's suffix at each designated high interruption, and the following event's suffix at each designated low interruption, wherever those events originated. Optimize the other leaf suffixes independently. All natural prefixes in all subtrees stay exactly fixed. Indeed multiplying each leaf suffix on the left by a power of its active commutes with the right multiplications in every merge. Thus each designated endpoint remains fixed, as does the first suffix of every subtree. All the verified interruption bounds survive. This gives a shorter permissible leaf inventory whenever the free choices of conjugator help, while still charging every transformed active.

## A signed product which reads the whole walk

Write p_i for the successive gates. On L_i let h_i be the last point before crossing to p_(i+1), or to 1 for the final axis. More explicitly h_i is the projection of that next point onto L_i. A nonempty bridge h_i to p_(i+1) leaves and enters the two axes transversely. The initial and final bridges have the corresponding one-sided property. If two consecutive axes meet, the bridge is empty. This follows from the unique paths in a tree and the choice of the gates.

For unit actives write h_i=A_i^(j_i) p_i. In the word s times the ordered signed product, the i-th middle segment between incoming and outgoing bridges is

    p_i C_i^(ε_i) h_i⁻¹ = A_i^(ε_i−j_i).

Choose ε_i opposite in sign to j_i, choosing either sign for j_i=0. Each segment then has length 1+|j_i|. It cannot cancel at a nonempty bridge. If the bridge is empty the two nonempty segments belong to different generator names. The resulting freely reduced length is D+r. Conversely, use the minimizing suffixes as conjugators in any signed product. The triangle inequality gives length at most D+r. This proves the formula.

## Allowing any common free basis

There is a constant-factor version when the A_i have arbitrary reduced lengths. Set S=Σ|A_i|, let l_i be their cyclic lengths and L=Σl_i. For a fixed basis write W for the least physical word cost under all the independent powers. Put

    M = max |Y⁻¹ C_1^(k_1) … C_r^(k_r)| over integers with Σ |k_i| l_i ≤ 5L.

Then

    W ≤ M + 3S,                 M ≤ W + 3S.

For the second inequality insert any minimizing tuple of suffixes into the product. Its travel costs W−2S. Write A_i=t_i u_i t_i⁻¹ in cyclically reduced form. Each nonzero power adds at most 2|t_i|+|k_i|l_i. The total is at most S−L+5L ≤ 5S. This gives the stated bound.

For the first inequality, any axis gate is at distance at most |t_i|+floor(l_i/2) from a permitted suffix. In fact u_i^k t_i⁻¹Q_i are points of its axis spaced l_i apart, and left multiplication of each by t_i gives A_i^k Q_i. Rounding the gate at each stop therefore adds at most S to the entire walk, so W ≤ D+3S.

It remains to prove D ≤ M. Set b_i=l_i+l_(i+1) for 1≤i<r and b_0=b_r=0. Take magnitudes k_i=1+floor((b_(i−1)+b_i)/l_i). They satisfy Σ k_i l_i ≤ L+2Σ b_i ≤5L. Pick each sign so the segment p_i C_i^(±k_i) h_i⁻¹ has length d(p_i,h_i)+k_i l_i. The two directions along an axis permit exactly this choice. These middle segments are subwords of the cyclically periodic words of their respective axes, in the chosen directions. At a nonempty bridge there is no cancellation. At an empty bridge the cancellation has length at most b_i. To check the latter bound, two periodic strings of periods a,b that agree on a+b consecutive positions have a common periodic extension. The first a positions in the common block can all be compared with their translates by b inside that block. Thus the a-periodic string has period b as well and a full matching b-block determines the other string. Such an overlap for neighbouring active words would make nonzero powers conjugate up to inversion, contradicting independence of their abelianizations. Apply this argument also to an inverse string when comparing the cancelling segments. Since k_i l_i exceeds the two adjacent cancellation budgets combined, a piece of each middle segment survives. There is no further cascade. The final length is at least D+Σk_i l_i−2Σb_i ≥ D, as required.

In particular one may search directly for a basis having small S and small M. A family with log count growing faster than r+S+M gives the required sphere growth through the native compiler and its polynomial inverse. Equivalently, for fixed factor data this test loses only a universal constant against the best cost obtainable by changing the basis and the independent powers. A bound on just the all-positive product would hold automatically, since that product is Y.

The [verifier](verify_portal_axis_tours.py) checks every sign vector in a unit basis through rank five. It constructs the maximizing signs, rounds the tours in triangular bases with unequal cyclic lengths and conjugating tails, and compiles all 306 resulting sphere certificates. These finite checks exercise the formulas; the growth estimate on a large stock remains open.
