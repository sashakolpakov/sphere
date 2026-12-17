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
