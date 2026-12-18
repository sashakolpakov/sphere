# Testing an unknown bipartite matching with prescribed permutation transports

Consider the word-identity version of the [point stabilizer test in the flag mother](factorial-fixed-bijections-around-a-shared-row-in-the-flag-mother.md#a-finite-test-using-a-lifted-numerical-action). Distinguish a numerical permutation on the sites from a transport that acts on sites and auxiliary sheets. Call a transport *pure* if it changes only the site. In this model a fixed set of prescribed permutations suffices to write one equation admitting all $q!$ bipartite matchings and killing every unknown sheet label. We give the word and an intrinsic lower bound on the length of any word that reconstructs the numerical matching as a pure transport. This comparison concerns word identities. To use them for the sphere count one would have to realize their relations and size in a native flag action.

Take two numerical banks $A_1,\ldots,A_q$ and $B_1,\ldots,B_q$. A matching $H$ interchanges $A_j$ and $B_{\pi j}$, acting trivially on any extra numerical sites. Its variable lift $X$ sends $(i,z)$ to $(Hi,zx_i)$ for an arbitrary independently assigned group element $x_i$ at each site, including extra sites. We allow $X^{-1}$ as the actual inverse and do not assume $X^2=1$. All prescribed coefficient permutations are pure. Products of permutations compose right to left.

## A test for one entry

Use private sites $\gamma,a,b,c,d,e,f$ off the active banks, and put
$$
 g=X(A_j\,\gamma)X^{-1},\qquad
 u=(B_i\,a\,b),\qquad v=(B_i\,c\,d).
$$
The support of $g$ projects to $\{B_{\pi j},\gamma\}$. Outside these two sites its action on the sheets cancels exactly. If $i\ne\pi j$, then $gug^{-1}=u$. If $i=\pi j$, the support of $gug^{-1}$ projects to $\{\gamma,a,b\}$, so $gug^{-1}$ commutes with $v$, even with arbitrary sheet labels. With $[s,t]=sts^{-1}t^{-1}$ the word
$$
                      E_{ij}=[u,v]\,[gug^{-1},v]^{-1}
$$
is pure in both cases. It equals the known three-cycle $[u,v]$ precisely on a successful test and the identity otherwise. Indeed $[u,v]=(B_i\,a\,c)$ in the stated conventions.

By conjugating this word by two prescribed permutations, their product on success can be made $(A_j\,B_i)(e\,f)$: for distinct $a',b',c',d'$, the product $(a'\,c'\,b')(a'\,c'\,d')$ is $(a'\,b')(c'\,d')$. On failure both conjugates are identity. Multiply these double transposition tests over all $i,j$ in any fixed order and multiply once by $(e\,f)^q$. The resulting word $W(X)$ is **the pure matching $H$** for every one of the $q!$ orders and every collection of sheet labels. Exactly one test succeeds per $j$ and their active pairs are disjoint. Thus the single word identity $X^{-1}W(X)=1$, tested at every site, kills *all* $x_i$ simultaneously. One full cycle and one adjacent swap generate all the prescribed numerical coefficients. Expanding the construction uses $O(q^2)$ calls to $X^{\pm1}$ before counting the lengths of the prescribed coefficients.

## A simultaneous set test

Allocate one private $\gamma_j$ per $A_j$ and four private sites $a_i,b_i,c_i,d_i$ per $B_i$. For any fixed subset $S$ of source indices use
$$
  g=X\prod_{j\in S}(A_j\,\gamma_j)X^{-1},\quad
  u=\prod_i(B_i\,a_i\,b_i),\quad v=\prod_i(B_i\,c_i\,d_i).
$$
In $gug^{-1}$ exactly the centers of the target triples whose sources belong to $S$ move to the corresponding private $\gamma_j$. Every target test has disjoint support from the other target tests, with or without this replacement. Thus $[u,v][gug^{-1},v]^{-1}$ applies the same known pure three-cycle at precisely the targets $\pi(S)$. The word uses a constant number of calls to $X^{\pm1}$ and $O(q)$ sites. In contrast to the [dihedral coefficient example](factorial-dihedral-relative-actions-and-the-cost-of-common-laws.md), prescribed permutations with small support can read individual entries without long common laws.

## A lower bound for pure reconstruction

Let a fixed word have $l$ calls to the variable and its inverse, with $l+1$ fixed coefficients between or outside the calls. Assume that for every matching under consideration and every choice of sheet labels it always acts purely. For each initial site $i$ its destination then belongs to a single set of at most $2^{l+1}$ sites, independent of the matching.

For the proof take all $x_i$ as free generators. Follow the numerical trajectory from $i$, recording $x_j$ for a forward traversal $j\to Hj$ and $x_j^{-1}$ for the reverse traversal of the same directed edge. The label word reduces to the empty word. Choose a noncrossing free-cancellation pairing, for example from the usual stack reduction. At each outermost pair the *same* numerical edge is crossed in opposite directions. The entire segment between the start of the first crossing and the end of the second therefore has the same two endpoints. Delete these disjoint closed segments. Only a subsequence of the $l+1$ prescribed permutations remains, in its original order. There are at most $2^{l+1}$ such subsequences.

Reconstructing the pure matching $H$ on all $q!$ orders hence requires $l\ge\log_2 q-1$, regardless of the number or supports of available coefficients or the number of scratch sites. The argument works for several unknown permutations if the independent free generators distinguish both the permutation used and the site. Actual ordinal charts may place the *same* free generator at different occurrences. In that case cancellation need not delete a closed numerical segment. The estimate also does not bound the length of general normally generating systems of relations.

[Verifier of the per-entry tests, the simultaneous set test and reconstruction with independent free sheet labels](verify_pure_matching_transport.py)
