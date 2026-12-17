# Counting lifts above an intermediate flag stabilizer

Use the flag mother \(\Gamma=A_4*_{C_3}S_3\) and the edge word \(p=b^{-1}t\) in its [flag coordinates](mother-group-permutation-coordinates.md). For each finite-index subgroup \(L\le\Gamma\) set
\[
   R(L)=\left\langle L\cap g\langle p\rangle g^{-1}:g\in\Gamma\right\rangle,
   \qquad Q(L)=L/R(L).
\]
Conjugating by \(L\) permutes the indicated cyclic subgroups. Their generators are precisely the based first returns, with all choices of access path allowed. A connected flag table with both finite factors acting freely represents a sphere exactly when \(H=R(H)\) for its point stabilizer \(H\). The same arguments apply to a list of peripheral words in any mother.

## The intermediate normal subgroup is forced

Let \(K\) stabilize a block containing the root and \(H\) the root itself. Write \(b=[\Gamma:K]\), \(k=[K:H]\). There is a homomorphism \(Q(H)\to Q(K)\). Its image is \(HR(K)/R(K)\), of index \([K:HR(K)]\) dividing \(k\). Thus a fixed finite upstairs group \(\Pi\) forces \(Q(K)\) to have a subgroup that is a quotient of \(\Pi\) and has index dividing \(k\). This follows immediately from \(R(H)\le R(K)\).

For a sphere upstairs this gives
\[
       H\ \le\ R(K)\ \triangleleft\ K,\qquad
       q=|Q(K)|\mid k,\qquad [R(K):H]=s=k/q.
\]
Moreover \(R(R(K))=R(K)\). Each peripheral cyclic intersection generating \(R(K)\) already lies in \(R(K)\). Thus the intermediate action on its cosets satisfies the full return normal-generation identity. It satisfies flag admissibility whenever \(K\) does. Over a block quotient with infinite \(Q(K)\) there are no finite-degree sphere lifts.

Let \(T\) be the image of \(K\) acting on its \(k\) cosets modulo \(H\), and \(J\) the normal closure in \(T\) of the induced block returns. The preimage of \(J\) equals \(R(K)\), because the kernel of the coset action lies in \(H\le R(K)\). Its \(J\)-orbits have size \(s\), and \(T/J\) acts regularly on the \(q\) orbits. If this relative action is primitive, either \(Q(K)=1\), or \(H=R(K)\) is normal and the relative action is regular cyclic of prime degree. Indeed primitivity precludes a strict intermediate subgroup. In the normal case every subgroup of \(K/H\) would also yield an intermediate subgroup.

The general finite-index image estimate and the return subgroup as a sphere refinement also appear in the earlier [block descent](fixed-manifold-quotients-through-every-block-of-the-flag-action.md#what-passes-to-refinements-of-a-three-layer-table) and [primitive-action recovery](recovering-primitive-permutation-actions-from-their-sphere-subgroups.md) arguments. The count below uses the degree left above this refinement.

## Counting the remaining choices

For a specified rooted block action with stabilizer \(K\), the number of rooted sphere stabilizers \(H\) of relative index \(k\) is at most
\[
                   s(s!)^{2bq},\qquad s=k/q,
\]
when \(q\) is finite and divides \(k\). Indeed \(R(K)\) has index \(bq\) in a three-generated mother, so a spanning tree of its Schreier graph gives at most \(1+2bq\) generators. A group on \(d\) generators has at most \(s(s!)^{d-1}\) subgroups of index \(s\). Label the transitive action with its root fixed and divide the maximum number of generator tuples by \((s-1)!\). If \(K\) is torsion-free then \(R(K)\) is free of rank \(1+bq/12\). Its quotient of the Bass–Serre tree has \(bq/3\) edges and \(bq/12+bq/6\) vertices. Then the exponent in the lift bound improves to \(bq/12\). For \(s=1\) there is just one candidate, \(H=R(K)\). Flag admissibility still requires the two finite factors to act freely.

Fix constants \(s_0\) and \(c>0\). Among all flag actions of degree \(n\) with a sphere stabilizer, those admitting **some** block system with
\[
            k\ge c\log(b+1),\qquad k/|Q(K)|\le s_0
\]
have at most \(\exp(O_{c,s_0}(n))\) conjugacy classes. The number of rooted degree-\(b\) block actions is at most \(b(b!)^2\). Its logarithm is \(O(b\log(b+1))=O_c(n)\). The lift bound has logarithm \(O_{s_0}(bq)=O_{s_0}(n)\). Sum over the divisors \(b\) of \(n\) and forget the root. Multiple block systems for an action only enlarge this upper estimate. Thus large blocks contribute only exponentially when the order of the forced block quotient consumes a fixed fraction of the block size and the indicated size inequality holds.

For \(K=\Gamma\), imposing the edge word gives \(b=t\) in the mother presentation. This kills the two elements of coprime orders, then kills \(a\) by its order-two and order-three relations. Hence \(Q(\Gamma)=1\), and this count gives no general saving on primitive actions. Also the flag permutations \(a,b,t\) are even: the first two have order three and the last has \(6N\) transpositions on \(12N\) flags. The full natural symmetric action encoding all spheres occurs in the [one-sheet promotion in the free mother](the-inverse-conjugate-slice-contains-every-sphere.md). Its conjugacy count retains the original inputs with the explicitly specified marking factor.

## A sharper count allowing singular block charts

Let \(U(n;b,k,q)\) count conjugacy classes of admissible sphere stabilizers of index \(n=bk\) admitting the indicated block data in the flag mother. With an absolute implied constant,
\[
      \log(1+U(n;b,k,q)) \le \tfrac{b}{12}\log b+\tfrac{n}{12}\log(k/q)+O(n).       \tag{1}
\]
Only the upstairs actions need be free on the two factors. If the common order-three subgroup fixes exactly \(f\) blocks, the log of the upper bound for the count itself saves a further \((f/3)\log b\).

First count all degree-\(b\) block actions. For each compatible pair of isomorphism types of \(A_4\)- and \(S_3\)-sets, the sum of reciprocal automorphism orders over gluings is
\[
     \frac{|\operatorname{Aut}_{C_3}|}
          {|\operatorname{Aut}_{A_4}|\,|\operatorname{Aut}_{S_3}|}.
\]
This is orbit-stabilizer on the identifications of the two restrictions. Multiplication by \(b\) bounds the rooted connected count. There are polynomially many pairs of types, since both groups are fixed. For an action of a fixed finite group with \(j\) orbits its log automorphism order is \(j\log b+O(b)\), uniformly in type. Indeed the automorphisms permute the copies of each transitive type and act within each orbit by a group of bounded order. The factorial estimate follows from the multinomial bound for a fixed number of types and \(j=\Theta(b)\).

Write \(j_A,j_S\) for the two orbit counts. The common order-three group has \((b+2f)/3\) orbits. One has
\[
        j_A\ge b/12+2f/3,\qquad j_S\ge b/6+f/3.
\]
On each transitive \(A_4\)-orbit the possible (size, fixed-site count) pairs are \((12,0),(6,0),(4,1),(3,0),(1,1)\), from the point stabilizers \(1,C_2,C_3,V_4,A_4\). For \(S_3\) the pairs are \((6,0),(3,0),(2,2),(1,1)\). The displayed inequalities follow orbit by orbit. Hence the coefficient of \(\log b\) in the base count is at most \(b/12-f/3\).

For a fixed \(K\), let \(L=R(K)\), of index \(u=bq\) in \(\Gamma\). Take its quotient of the Bass–Serre tree and give each vertex of the quotient graph a labelled fibre of size \(s=k/q\). For a vertex group \(J\) the action on its fibre must be free. This requires \(|J|\mid s\). There are \(s!/c_s(J)\) such actions, where
\[
                c_s(J)=|J|^{s/|J|}(s/|J|)! .
\]
At each edge one can identify the restricted free actions in \(c_s(J_e)\) ways. Divide by the relabelling group of order \(s!\) per vertex. The orbit mass is \(\prod_e c_s(J_e)/\prod_v c_s(J_v)\). To see that this counts the actions of \(L\), identify fibres along a maximal tree. The other edge identifications supply exactly the stable letters with their edge intertwining relations. Rooted transitive lifts contribute their number divided by \(s\) to this mass. Every admissible sphere lift occurs among the free lifts counted here.

All local groups have order at most 12. Uniformly, \(\log c_s(J)=(s/|J|)\log s+O(s/|J|)\). The sums of \(1/|J|\) over edge groups, first-factor vertex groups and second-factor vertex groups are respectively \(u/3,u/12,u/6\), by summing orbit sizes of the three finite groups on the \(u\) cosets. The log lift count is at most \((us/12)\log s+O(us)=(n/12)\log s+O(n)\). This proves (1). The same local mass in the cubic mother uses different finite factors. [Cubic lift count](partial-holomorph-towers-in-the-universal-cubic-slice.md)
