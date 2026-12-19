# Prefix products in the two rooted shuffles

Use the [rooted shuffle presentation](two-rooted-shuffles-and-their-first-differences-in-the-flag-mother.md) with two full numerical orders and two full facial orders on \(n\) names. Write their rooted linear readings as
\[
       X=[\sigma;a],\quad X'=[\sigma';\sigma'd],
       \qquad Y=[F;a],\quad Y'=[F';F'd].
\]
Here \(F=\sigma\alpha,\ F'=\sigma'\beta\) and \(\alpha,\beta\) are fixed-point-free involutions. The numerical pair and the facial pair each preserve the rooted suborders on the **same** two colour sets \(B,C\). A pass means that the full signed first-difference group is trivial. Let \(o\) count the alternating circuits of \((\alpha,\beta)\).

There is a rank obstruction on the registrations of the two colour lists. On each bank put one coordinate at every site. Write down the interval of \(B\) sites that pass each \(C\) site between \(X\) and \(X'\), and do the same between \(Y\) and \(Y'\). Register the columns by the actual \(B\) names and let \(k_B\) be the rank of the stacked interval rows. Let \(k_C\) be the corresponding rank on the other bank. Over every field the filled group satisfies
\[
                 \dim H^1(\mathcal G)\ \ge\ n-k_B-k_C-o+1 .
\]
In particular **a one-circuit pass requires full column rank on each separate bank**. Also, on every pass each site's position relative to some site of the other colour must change in at least one pair of lists. These are necessary tests.

## Nonabelian witness including the roots

Give the sites elements \(w_i\) of any group. Read a prefix by right multiplication, stopping immediately before the specified site. Suppose the total word in each of the four lists is one. Suppose also that at every site \(i\) the two numerical prefix products agree, with value \(T_i\), and the two facial prefix products agree, with value \(H_i\). Put
\[
                             p_i=T_i H_i^{-1}.
\]
The two unprimed lists start at \(a\). Both primed lists end at \(d\) with last letter \(w_d\). Thus \(p_a=p_d=1\), as needed for the exceptional letters. Cyclic integration gives \(T_{\sigma i}=T_iw_i\) and \(H_{Fi}=H_iw_i\). Therefore the actual native first difference is
\[
            g_i=p_{\sigma i}^{-1}p_i= H_{\sigma i}H_{Fi}^{-1}.
\]
The two arguments switch under \(\alpha\), so \(g_i g_{\alpha i}=1\). The same proof on the primed lists gives the \(\beta\) relations. A pass therefore forces \(T_i=H_i\) at all sites for every such weight assignment. If \(o=1\), this forces all \(w_i=1\): the common product after \(i\) equals the common prefix at each of its four successors and hence stays constant across both matchings. The unprimed root prefix is one, so every prefix and every increment is one.

For a group version using just bank \(B\), set the \(C\) weights to one. Each chart starts with a path of \(b=|B|\) oriented edges in its own \(B\)-order and slots \(0,\ldots,b\). Identify the end slots to impose total one. For each \(C\) name identify the two slots counting its preceding \(B\) sites in that chart's two lists. Use one potential per resulting vertex, normalized at slot zero. Form the universal group on the potentials from the two charts with a relation
\[
                         t_i^{-1}t_j=h_k^{-1}h_l
\]
for each pair of registered directed edges \(i\to j\) and \(k\to l\). These edge weights satisfy the prefix hypotheses by construction. On a pass, potentials at corresponding \(B\)-edge tails agree and potentials at both readings of each \(C\) occurrence agree. Registered edge increments then identify the potentials at the edge heads too. Imposing all these forced vertex identifications turns every edge relation into a tautology. Thus this universal group on a pass is free on the resulting vertex classes except the normalized root. For a one-circuit pass all its weights, and consequently all its normalized potentials, are one. This uses all group words rather than just the exponent sums.

## A linear test with arbitrary total

Over a field, allow any total \(l=\sum_i w_i\). Each of the four lists automatically has that total. Let \(W\) be the vector space of weights for which the prefix sums agree within each pair. The same difference \(p_i=T_i-H_i\) has \(p_a=p_d=0\). Its unprimed native row entry is
\[
    g_i=H_{\sigma i}-H_{Fi}
           +l\big(\mathbf 1_{\sigma i=a}-\mathbf 1_{Fi=a}\big).
\]
Its two terms change sign under \(\alpha\). In the primed entry both wrap indicators occur at \(i=d\) and cancel. Thus \(w\mapsto p\) is a linear map into the additive solutions of all the actual rooted rows.

In its kernel let \(R_i=T_i=H_i\) and put \(S_i=R_i+w_i\). Away from a terminal site the sum after that site is the prefix at its successor. Hence \(S\) agrees across every \(\alpha\) edge. This includes the edge between the last sites of \(X,Y\), where both endpoint sums equal \(l\). It also agrees across each \(\beta\) edge except possibly the one containing \(d\). Here \(S_d=l\) and \(S_{\beta d}=0\), since \(F'\beta d=\sigma'd\) is a primed starting site. Deleting a single edge from its alternating circuit leaves the component connected, including a two-edge circuit. Thus \(l=0\). Now \(S\) is constant on each alternating circuit and zero on the circuit through \(d\). The map \(w\mapsto S\) on this kernel is injective: \(R_{\sigma i}=S_i\) and \(w_i=S_i-R_i\). Its dimension is at most \(o-1\).

On the numerical pair, the prefix discrepancy at a \(C\) occurrence is just a signed interval of \(B\) coordinates, since its own \(C\) predecessors agree. The facial pair supplies the other set of such intervals. The same reasoning prices the \(B\) occurrences using just the \(C\) coordinates. Thus \(\dim W=n-k_B-k_C\), which proves the stated bound. Each individual interval rank can be calculated as \(b+1\) minus the number of components of its graph of identified \(B\) slots: replacing the \(B\) weights by their prefix sums with initial sum zero is an invertible change of coordinates. Here slots zero and \(b\) start distinct, since the total is arbitrary. Within either single shuffle pair the two interval ranks on opposite banks agree. Indeed its signed inversion matrix on the whole alphabet is skew-symmetric with zero same-bank blocks, so the two off-diagonal blocks are negatives of each other's transposes.

On a pass no compatible weight can have nonzero total, by the calculation on \(\ker(w\mapsto p)\). In particular an isolated column in the two stacked interval matrices is impossible, since its unit weight would have total one. Two identical columns on one bank are impossible on a one-circuit pass.

## Exact distance of the two bank orders and a counting consequence

For a rooted list \(P\) define its prefix matrix \(A_P\) by \((A_P)_{ij}=\mathbf 1_{j\text{ precedes }i}\). For the two alternative orders \(P,Q\) of bank \(B\) in the numerical and facial charts, \(A_P-A_Q\) is its signed inversion matrix. On a pass, every \(B\)-only weight annihilating the stacked intervals has matching prefixes in all four readings. Thus the entire row space of \(A_P-A_Q\) belongs to the stacked interval space. In particular
\[
             |\bar Q\bar P^{-1}|=\operatorname{rank}(A_P-A_Q)\le k_B ,
\]
where \(\bar P,\bar Q\) attach a single common sentinel at the front and close each list into a cycle. The length counts transpositions. To verify the identity, give the sentinel the weight cancelling the total of all original weights. Integration along \(\bar P\), starting with zero at the sentinel, bijects the \(b\) original weights with arbitrary potentials on the \(b+1\) sites that vanish at the sentinel. The same weights integrate to the same potentials along \(\bar Q\) exactly when those potentials are constant on the cycles of \(\bar Q\bar P^{-1}\). The prefix-matrix kernel therefore has dimension \(c(\bar Q\bar P^{-1})-1\). This argument works in every characteristic, including two.

After naming \(X\) from its root, the four colour strings and choice of roots cost \(\exp(O(n))\). Two registrations of the bank orders specify all four named lists, hence both matchings. For any stratum with \(k_B\le K_B,\ k_C\le K_C\), passing registrations therefore number at most
\[
                 \exp(O(n))(b+1)^{K_B}(|C|+1)^{K_C}.
\]
Indeed a permutation on \(h\) names of transposition length at most \(K\) has at most \(2^h h^K\) choices: delete names in descending order, recording the subset inserted into existing cycles and one predecessor per insertion. This gives exponential inventory when \(K_B\log(b+1)+K_C\log(|C|+1)=O(n)\). For the separate one-circuit lower-bound target the stronger full-column-rank condition applies. It excludes all genuinely small-rank strata, so the counting statement does not bound the high-rank registrations sought there.

The [verifier](verify_rooted_shuffle_prefix_products.py) tests the native additive equations including both wrap cases, the interval and inversion ranks, and the nonabelian prefix products against direct substitutions in the symmetric group on three letters.
