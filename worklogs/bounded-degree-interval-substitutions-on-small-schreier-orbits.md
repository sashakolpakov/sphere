# Bounded-degree interval substitutions on small Schreier orbits

In the [paired-path action of the flag mother](interval-differences-for-a-conjugated-matching.md), let \(P(t)=t^d+\sum_{j<d}c_jt^j\) be a binary polynomial of fixed degree \(d\ge1\). First assume \(P(1)=1\). The permutations
\[
        W_j=Y^jXY^{-j},\qquad K=\langle W_1,\ldots,W_{d-1}\rangle
\]
are all available from the unnamed plane pair \((X,Y)\). For \(d=1\) take the trivial subgroup. Let the sizes of the \(K\)-orbits in decreasing order be \(q_1,\ldots,q_u\), and let \(r=\operatorname{rank}P(T)\) on the original binary increment space.

The number of bits sufficient to register a passing assignment is
\[
 O_d\!\left(s+\sum_i q_i\log(1+q_i)
       + \log(2s)\sum_{i=1}^{\min(r,u)}q_i\right).
\]
In particular any uniformly bounded \(K\)-orbit size and \(r=O(s/\log(2s))\) give an exponential bound, with arbitrary interval lengths. One can sum over varying orbit profiles obeying the same bounds, since the decoder obtains the actual orbits from \((X,Y)\). If \(P(1)=0\), divide out all factors of \(t+1\); they preserve the rank on a pass because \(T+I\) is then invertible. For a constant polynomial the rank is immediate.

## Telescoping at the level of sites

Use subsets of the \(2s+1\) sites as binary vectors. For a subset \(F\) of source \(M\)-pairs let \(E_F\) be their endpoint sites and let \(v\) be the vector of their assigned output letters. Let \(S_i\) be the union of the \(Z\)-pairs representing the increment vector \(T^iv\). Thus \(S_0=YE_F\), and \(S_1=I(F)\) is the symmetric difference of the numerical intervals of \(F\). At each step
\[
              S_{i+1}\triangle Y^{-1}S_i
                      \quad\hbox{is a union of full \(X\)-pairs}.
\]
Indeed both terms have the same station parities by the definition of the substitution, and their even cardinalities exclude the \(X\)-singleton from the difference.

Quotient the site vector space by all edge vectors of \(W_1,\ldots,W_{d-1}\). This quotient records just the parity on each \(K\)-orbit. For the leading term reduce \(Y^{d-1}S_d\) one step at a time until it reaches \(S_1\). Every difference discarded at exponent \(j\), for \(1\le j<d\), is a union of \(W_j\)-pairs. For each lower term \(Y^{d-1}S_i\), \(i<d\), the reductions reach \(Y^{d-1-i}S_0=Y^{d-i}E_F\) while all discarded edges still have a positive exponent. It follows that the orbit parities of
\[
              J(F)=I(F)\triangle
                    \mathop{\triangle}_{0\le i<d:\ c_i=1}Y^{d-i}E_F
\]
are those of \(Y^{d-1} S_{P(T)v}\), where the last site set represents \(P(T)v\) by a union of \(Z\)-pairs. In particular the parity matrix for any collection of inputs has rank at most \(r\).

## Recovering the intervals

Use the [four auxiliary trees and their circuit decoder](the-binary-rank-of-two-interval-substitutions.md#an-auxiliary-tree-for-each-class). Every tree node uses its incident edges as \(F\). A physical site belongs to at most two of the sets \(I(F)\), and to at most two endpoint sets under each of the \(d\) known powers of \(Y\). Thus the column for a \(K\)-orbit of size \(q\) has at most \(2(d+1)q\) nonzero entries. A column basis gives \(O_d(\sum_{i\le\min(r,u)}q_i)\) exceptional nodes in each tree.

At any ordinary node split \(J(F)\) into arbitrary pairs inside its \(K\)-orbits, possible by the parity test. Attach an occurrence at each endpoint \(p\) to its station and to the station of \(Y^{d-i}p\) for each \(c_i=1\). Projecting \(I(F)\) to station parities gives exactly the endpoint stations. Thus, after adding the edges from the selected pairs, every station has even degree. Each endpoint occurrence has odd degree because \(P(1)=1\). Pair remaining germs at stations to make paths matching the occurrences. A step across a selected pair from a physical site specifies a destination among at most \(q\) sites of its known orbit. These steps need no list of auxiliary-node names. Over the tree they use each physical site at most \(2(d+1)\) times, costing \(O_d(\sum q_i\log(1+q_i))\) bits. All station and endpoint steps use \(O_d(s)\) bits.

As in the two-substitution proof, only linearly many paths in the number of exceptional nodes have to be closed with a named end. The resulting circuits recover all the true pairs by noncrossing matchings. This gives the stated code, including the \(O(s)\)-bit record of the connected plane rotation \((X,Y)\). The [cubic cut bound](cubic-interval-identities-on-an-expanding-quotient-of-the-path.md) gives an alternative for large orbits in degree three.

The [orbit verifier](verify_bounded_degree_interval_orbits.py) checks the parity identity on arbitrary permutations through degree eight, before any numerical or group filter.
