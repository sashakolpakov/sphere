# Sparse portal merges with a private pair used just once

A variable stable order with log count \(\Omega(r\log d)\) on \(r=2^{d+1}\) entries can use a **single** two-entry interval at each leaf of its binary hierarchy. Until its unique selected interruption the two entries are consecutive on both banks. An unbalanced hierarchy with the same provision has log count \(\Omega(r\log r)\) and just one interior interruption per child of each nontrivial merge. A common free basis bounds the total cost of the interruptions in both families. The cost of the transformed leaf words is still needed to deduce a sphere bound.

## The balanced stock

Put two ordered entries at each of \(m=2^d\) distinctly indexed leaves. At every node put the low child before the high child on the outer bank. On the natural bank interrupt equal numbers \(k\) of interior gaps of the two children and interleave the resulting \(k+1\) runs from each child, starting low and ending high. Every interrupted gap must be the original central gap of a leaf never previously selected. An unselected pair remains adjacent, since the only way to separate its entries is to select that particular gap. Concatenation at \(k=0\) is allowed.

At height \(h\), each child contains \(s=2^{h-1}\) original leaves. Use \(k_h=\lfloor s/(2d)\rfloor\) cuts per child. The number \(a_h\) of available original pairs in any such child is determined by its height. Each previous height used at most a \(1/(2d)\) fraction of the original leaves in that child, even before accounting for rounding. Hence \(a_h\ge s/2\). The count is exactly
\[
               \prod_{h=1}^{d}\binom{a_h}{k_h}^{2m/2^h}.
\]
Indeed the final outer order groups the two occurrences of each named leaf. Projecting the natural word to the leaves of a node and reading its alternating low and high runs recovers the selected gaps there, including the case of concatenation. There is no time or name quotient in this count of variable orders.

At every height with \(s\ge4d\) we have \(k_h\ge s/(4d)\) and \(a_h/k_h\ge d\). The product formula for the binomial coefficient gives \(\binom{a_h}{k_h}\ge(a_h/k_h)^{k_h}\). Each such height therefore contributes at least \(m\log d/(4d)\) log choices. There are \(d-O(\log d)\) such heights, while all heights together use at most \(m/2\) interruptions. This proves the stated entropy on \(r=2m\) entries.

## One large child and one fresh donor

Start with \(n\) named adjacent pairs in the same order on both banks, obtained by plain concatenation. At step \(j\) use the old register as the low child, and a fresh two-entry donor \((b_{j,1},b_{j,2})\) as the high child. Interrupt the middle of an unspent original pair \(i_j\) and the middle of the donor. The updated natural order is the old prefix through the first member of pair \(i_j\), then \(b_{j,1}\), the old suffix, and \(b_{j,2}\). The outer order appends the two donor entries to the old list.

Thus in the final natural order \(b_{j,1}\) occurs between the two members of its chosen original pair, and all the second donor entries form the terminal list \(b_{1,2},\ldots,b_{k,2}\). The outer order names every donor. The exact number of orders after \(k\le n\) steps is \((n)_k\), the falling factorial, with \(r=2n+2k\) total entries. For \(k=\lfloor n/2\rfloor\) its logarithm is \(\Omega(r\log r)\). The geometric target in this case concerns only one selected private pair and the seam at the end of the large child per step. The inverse uses both banks.

## A two-entry basis for all selected interruptions

Give leaf \(l\) independent generators \(y_l,x_l\), actives \(y_l,a_l=y_l^{-1}x_l\), and natural suffix conjugators \(1,a_l\). The second conjugation fixes its own active. The natural half-prefix is \(y_l\), and the full natural and outer products are both \(x_l\). These data give a valid leaf certificate: the actives freely generate its rank-two group. Its weighted word inventory in any common target basis is
\[
                       2|y_l|+4|y_l^{-1}x_l|+|x_l|.
\]

Use the trivial-pivot [sparse merge formulas](sparse-switch-entropy-and-exact-portal-merge-prices.md). A node prefix after \(i\) low and \(j\) high entries is the low prefix followed by the high prefix. It is therefore a product, in leaf order, of \(x_l\) for the full leaves and \(y_l\) for the half leaves. Until a leaf is first interrupted its two suffixes have the form \(W,a_lW\). They start with \(W=1\). Whenever they occur in a common low run they both acquire the same right factor, a prefix of the opposite child. In a high run their suffixes stay unchanged.

Every such opposite-child prefix was taken at the end of a high run, or before the first run. An interior run end is a selected leaf gap, so the only then-unspent half leaf in that prefix was selected in that same earlier merge. Full prefixes have no half-leaf letters. Consequently, just before the first interruption of \(l\), \(W\) only uses full generators and private half letters of earlier interrupted leaves. The prefix \(N_g\) at the current pair gap has exactly one \(y_l\), and its other half letters are from earlier interrupted leaves. Leaves selected at other gaps of the current node are unbroken at this time and cannot contribute half letters to this prefix.

For a low interruption take \(a_lW\) as the new private basis variable, so the next old suffix becomes a unit. For a high interruption take \(W N_g^{-1}\), so the preceding suffix is at distance one from the natural prefix. Each proposed basis variable contains precisely one signed occurrence of \(y_l\) and otherwise uses only generators \(x\) and earlier selected private variables. Fix all \(x\) and the unselected \(y\). Solving for the selected \(y_l\)'s in merge order proves these replacements together are an automorphism. In either case the selected geodesic detour costs at most two by the triangle inequality. First suffixes are trivial at all nodes, and hence initial baseline detours vanish. The merge bound after shared substitution follows by replacing disjoint-factor additivity with subadditivity as in the linked merge proof.

In particular the final word inventory is at most the sum of the displayed transformed leaf costs plus twice the number of interruptions. Substituting for \(y_l\) can lengthen both actives in its own leaf and the older private letters in later substitutions. The one-use property does not bound that sum. In the caterpillar an \(o(\log n)\) mean final geometric price per donor on factorially many distinct choices would suffice. The combinatorial inverse and the bounded detours alone do not give this estimate.

The [one-use verifier](verify_one_use_portal_pairs.py) checks the exact counting recurrence through depth fourteen, all 24 orders and inverses for three donors chosen among four reservoir pairs, the two triangular requests and the final inventory inequality. It also compiles three of the jointly rebased certificates into physical sphere diagrams.

## Exact price from the two ends of one prefix per donor

In the unbalanced construction use an alternative starting certificate. Give the reservoir's 2n entries distinct unit actives. Give donor t two independent unit actives y_t,z_t. Start *all* suffixes empty. Each individual input has identical natural and outer products and its actives form a basis. Write p_t for the selected reservoir pair and put

    G_t = product of y_s over s<t with p_s<p_t, in chronological order,
    H_t = G_t y_t.

For any common free-basis change β on the k letters y, extended by the identity on the other generators, the exact final physical word inventory is

    W_β = 6n+3k + 4 Σ_t |β(y_t)| + Σ_t (|β(G_t)| + |β(H_t)|).

To see this, write P_i for the chronological product over all s with p_s≤i. The suffixes on the first and second members of reservoir pair i are P_(i−1) and P_i. They acquire y_s on the right exactly when they are after the s-th insertion. At the first member of donor t, the suffix is F_t, the chronological product of later y_s with p_s<p_t. It starts empty and acquires exactly these later letters. For i=p_t we have P_(i−1)=G_t F_t and P_i=H_t F_t. Thus the two neutral costs at its selected pair are exactly |β(G_t)| and |β(H_t)|. Every other internal reservoir transition costs zero.

The terminal donor entries have suffixes y_(t+1)…y_k. Including the transition out of the last reservoir pair and the final empty endpoint, the travel here is Σ|β(y_t)|. The active cost is 4n+2k+2Σ|β(y_t)|. The initial suffix is empty and the outer product starts with the 2n private reservoir letters followed by y_1 z_1 … y_k z_k. The private z_t separate the transformed y's, giving baseline 2n+k+Σ|β(y_t)|. This proves the formula, including arbitrary cancellations within the new basis. With β the identity this is 6n+8k plus twice the number of increasing pairs in the list p.

The H_t themselves form a free basis by chronological triangularity. Also y_t=G_t⁻¹H_t, so the variable part of W_β lies between the total length of the 2k prefix endpoints β(G_t),β(H_t) and five times that total. All we need in this chart for the factorial family k=n is an unbounded ratio of log stock size to n plus the optimized endpoint length. This asks how cheaply a basis can lay out the two endpoints of each chronological prefix; there are no further terms from the earlier merges. The optimum of the exact weighted formula is computable by ordinary based Whitehead cuts, giving the original y words weight four and each endpoint weight one. [Based tuple minimization](minimal-portal-fillings-have-two-tree-contours.md)

The [prefix checker](verify_single_use_donor_prefixes.py) compares the exact inventory in two bases with 409 successive native assemblies and compiles twelve disk systems.
