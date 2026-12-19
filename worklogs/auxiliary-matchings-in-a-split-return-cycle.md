# Auxiliary matchings in a split return cycle

In the [split return test](splitting-one-return-cycle-in-the-three-bank-action.md), an abstract fixed triple of permutations can encode an unknown involution $\pi$ and any fixed list of auxiliary involutions $G$. The only remaining relations in the compressed group are the edge identifications of $\pi$ and the positive cycle words of $\pi G$. All four projected permutation pairs can satisfy their componentwise Euler equalities. The fixed third return has two cycles. A cycle count below shows that every realization giving a pass would need surplus generators in the native filled stabilizer.

Products act on the rightmost argument first. Write $c(U)$ for the number of cycles, including fixed points. For a permutation $U$ carrying labels $l_i$, let $W(U;l)$ impose $l_{i_s}\cdots l_{i_1}=1$ for each cycle $(i_1,\ldots,i_s)$. A pair of rotations $(U^{-1},V)$ is *plane* when $c(U)+c(V)+c(U^{-1}V)$ equals the number of letters plus twice the number of joint orbits. The permutation Euler inequality gives this equality componentwise whenever it holds in total.

## The fixed table and the variable order

Let $T$ be a full cycle on $n$ names, $f$ a prescribed name and $\pi$ an involution fixing $f$. For each sign $\epsilon=+1,-1$, fix permutations $G_1^\epsilon,\ldots,G_d^\epsilon$ on the names, with $G_1^\epsilon=G_d^\epsilon=1$. There are $4dn$ marks $A_i^{\epsilon,h},B_i^{\epsilon,h}$. In the positive list use the indices $Tf,T^2 f,\ldots,f$. In the negative list use their exact reverse. At index $i$ place the block
$$
 A_i^{\epsilon,1},B_{\pi i}^{\epsilon,1},\ldots,
 A_i^{\epsilon,d},B_{\pi i}^{\epsilon,d}.
$$
The concatenation is the full cycle $S$.

For each $i$, let $p$ cycle its $2d$ copies of $A_i$ in reverse occurrence order and fix all $B$ sites. Define $q$ in the same way on the copies of $B_i$. The order *within* these copies is always the forward layer order in each sign, irrespective of $\pi$. Thus $p,q$ are fixed. In the restriction to either bank the two lists of index blocks are reversed. Different names are nested or disjoint, proving $c(p)+c(Sp)=c(q)+c(Sq)=4dn+1$.

Suppress the sign on the right below. Define the fixed permutation $r$ within each sign by
$$
\begin{aligned}
 r(B_i^{1})&=A_i^1, &r(A_i^1)&=B_{T^{-\epsilon}i}^{d},\\
 r(B_i^{h})&=A_{G_h i}^{h},&
 r(A_i^{h})&=B_{G_h^{-1} i}^{h-1} &&(h\ge2).
\end{aligned}
$$
The square of $r$ on the $B$ sites descends one layer, transporting the index identically except for $T^{-\epsilon}$ at the wrap. Thus $r$ is a full cycle in each sign and $\langle p,q,r\rangle$ is transitive. The $\langle p,q\rangle$-orbits give $2n$ letters $a_i,b_i$. Set $a_f=1$.

## Reading the nonabelian relations

Put $V=Sr$. By cyclic regrouping, the split return presentation reads $W(V;x_{rd}x_d^{-1})$, where $x_d$ is the letter of the orbit containing the dart $d$. First close each sign list separately. The wrap rows on the $A^1$ sites give the pair and singleton words of $\pi$ with labels $b_i a_{T^\epsilon i}^{-1}$, using $A_{T^\epsilon i}^1$ as dart $i$. On the two $B^1$ lists the words have labels $a_i b_i^{-1}$ and permutation $\pi$. Since those cycles have length one or two, these words are equivalent to the ones with inverse labels $b_i a_i^{-1}$.

Joining the sign lists interchanges the two arrivals $A_{Tf}^{+,1}$ and $A_f^{-,1}$. They previously belonged to separate cycles, so just these two words merge. Write $d_i=a_{Ti}a_i^{-1}$. At a pair $i,j=\pi i$, a base and a shifted word imply
$$
 a_j=b_i a_i^{-1}b_j,\qquad
 a_{T^\epsilon j}=b_i a_{T^\epsilon i}^{-1}b_j.
$$
For $\epsilon=+1$ this makes $d_j$ conjugate to $d_i^{-1}$. For $\epsilon=-1$ it makes $d_{T^{-1}j}$ conjugate to $d_{T^{-1}i}^{-1}$. At a singleton of the corresponding matching the base and shifted words instead give $d=1$.

Either of the following hypotheses kills every $d_i$, even after discarding the merged word.

* If $f$ is the unique fixed point and $\pi,T^{-1}\pi T$ form one alternating path, the merge removes the pin and the incident edge at the endpoint $f$. The other endpoint $T^{-1}f$ pins the entire remaining path.
* For an arbitrary involution on $m\ge1$ original names, insert $m+1$ fixed filler names in $T$, separating successive originals and including two consecutive fillers $f,Tf$. Every $i$ is fixed by $\pi$ or has $Ti$ fixed by $\pi$. Hence every $d_i$ has a singleton pin, with only $d_f$ affected by the merge.

In either case the cyclic telescoping product of all differences gives the last $d_f=1$. All $a_i$ equal one. The base words now impose precisely $b_{\pi i}=b_i^{-1}$ on pairs and $b_i=1$ on fixed points. Both words used in the merge follow separately from these relations.

For a layer $h\ge2$ write $G=G_h^\epsilon$. Its $B$ component reads $W(\pi G;b_i^{-1})$. On its $A$ component the permutation is $\pi G^{-1}$ with labels $b_{G^{-1}i}$. Rename the darts by $G^{-1}$. The permutation becomes $G^{-1}\pi=(\pi G)^{-1}$, and reversing and inverting its cycle word gives the $B$ word. Therefore the entire compressed group has presentation
$$
 \left\langle b_i\ \middle|\
 b_{\pi i}=b_i^{-1}\ (i\ne\pi i),\quad b_i=1\ (i=\pi i),
 \quad W(\pi G_h^\epsilon;b_i^{-1})\ (\epsilon=\pm1,\ h\ge2)
 \right\rangle .                                                   \tag{1}
$$
Extend the $G$'s by the identity on fillers and those names disappear from (1).

## The other two projected Euler tests

In an actual split action the full pairs can be written with rotations $(A^{-1},F')$ and $(B^{-1},F')$. Delete the edges outside the marked set in their bipartite rotation systems. The surviving rotations are first returns and taking inverses commutes with taking first returns. Edge deletion preserves planarity in every remaining component. Thus $((Sq)^{-1},V)$ and $((Sp)^{-1},V)$ must be plane.

For $h\ge2$, $Sq$ pairs $A_i^h$ with $B_{\pi i}^h$. After identifying these two lists by their digons, the two $V$ rotations are $(G_h\pi)^{-1}$ and $G_h\pi$. They are inverse, so this entire sector is plane. For $Sp$, the private digons instead pair $A_i^h$ with $B_{\pi i}^{h-1}$. The two rotations become
$$
                (G_h\pi)^{-1},\qquad G_{h-1}\pi .                  \tag{2}
$$
In either calculation a digon system exchanges the two copies of the sites. The cycles of its product with $V$ are in bijection with those of the product of the two displayed rotations, by first return to one copy. Its Euler test is therefore exactly the Euler test on the single copy. Consecutive nonidentity layers may be separated by identities. Then (2) is plane exactly when $\pi,G_h$ are plane on their joint orbits, by comparing the three cycle counts and orbits. For an auxiliary involution this always holds since a component is an alternating path or cycle, with common fixed points and repeated edges allowed.

The wrap sector for each sign together with its join to the opposite sign has the original one-layer diagram. Its $Sq$ sites are $A^1,B^1$. Its $Sp$ sites are $A^1,B^d$, identifying the latter with the original $B^1$ since $G_d=1$. Write $f_0$ for the number of fixed points of $\pi$. On those $4n$ marks each wrap chart has first rotation count $n+1$, second rotation count $4c(\pi)-1$, and product count $n$. For the last count, the circuits of $q^{-1}r$ in the one-layer chart are
$$
 (B_i^+,A_i^+,B_{T^{-1}i}^-,A_{T^{-1}i}^-) .
$$
The $Sq$ steps between these circuits generate precisely $i\sim\pi i$ and $Ti\sim T\pi i$. These are already supplied by the two sets of $A$ steps and the $B$ steps give the same equivalences. The two swapped seam arrivals belong to the very same four-cycle. For $p^{-1}r$ the circuits are $(B_i^+,A_i^-,B_{Ti}^-,A_{Ti}^+)$, and $Sp$ gives $i\sim\pi i$ and $T^{-1}i\sim T^{-1}\pi i$, with the seam again in one circuit. The two wrap charts consequently have the same number of components. Their Euler characteristic is $2f_0$. The union of the matchings $\pi,T^{-1}\pi T$ has $n-f_0$ edges on $n$ vertices, counting repeated edges twice, so these charts are plane exactly when that union is a forest. Both hypotheses used for (1) satisfy this condition, including the fillers where the two supports are disjoint.

## The missing native generators

There are $j=2n$ packet letters before normalization, and transitivity of the fixed triple forces $h=1$ in any realization. The exact return count is
$$
 c(Sr)=4c(\pi)-1+
        2\sum_{\epsilon=\pm1}\sum_{h'=2}^d c(\pi G_{h'}^\epsilon).
                                                                    \tag{3}
$$
Indeed the join merges two of the original four $\pi$ cycle systems. Each further layer contributes twice its indicated cycle count. In particular (3) is odd. A trivial compressed group needs $c(Sr)\ge j$ by the zero sum of its abelianized rows. Oddness raises this to $j+1$.

For a native realization write $k=c(F)-1$ and let $u$ count the cycles of $F'$ avoiding all marks. Connected full chart equality gives $c(F)=c(F')=c(Sr)+u$. Thus the surplus over the forest value $j-1$ is exactly
$$
 k-(j-1)=2f_0-1+
        2\sum_{\epsilon=\pm1}\sum_{h'=2}^d c(\pi G_{h'}^\epsilon)+u.           \tag{4}
$$
The filler construction incurs this surplus even when (1) is trivial. In particular the exact forest transfer of the split-return theorem cannot apply. For a fixed native split table both $u$ and $k$ are fixed, so only one value of (3) can occur among passes. No native realization or elimination of the surplus generators follows from these projected tests.

There is also a restriction already on (1) with a single distinct nonidentity auxiliary permutation $G$. In a joint $\langle\pi,G\rangle$-orbit with $m_0$ moved pairs, the abelianized cycle rows have zero sum, as each pair letter occurs once in each sign. Triviality forces $c(\pi G)\ge m_0+1$ there. The permutation Euler inequality, using $c(\pi)=|O|-m_0$, gives $c(G)=1$ and equality in that orbit. Hence $\pi$ preserves each cycle of the fixed $G$ and is noncrossing there. There are at most $4^n$ choices. Formula (1) allows genuinely different auxiliary matchings while preserving every projected plane condition.

For comparison, when there are no auxiliary permutations the first hypothesis gives factorially many orders, with compressed group free of rank $(n-1)/2$. To see the count let $n=2m+1$, with the two fixed matchings $(2i+1,2i+2)$ and $(2i,2i+1)$ for $0\le i<m$. For every involution $\lambda$ on $0,\ldots,m-1$, the permutation
$$
 2i\longmapsto2\lambda(i)+1,\qquad
 2i+1\longmapsto2\lambda(i)+2,\qquad 2m\longmapsto0
$$
conjugates the second matching to the first. It is a full cycle, as its first return on the even sites is their numerical successor. The ordered matching pair has trivial centralizer because the fixed endpoint and the alternating path determine every site. Conjugate each such full cycle to one numerical $T$ with the first matching's fixed endpoint at the prescribed $f$. This gives a distinct $\pi$ for each $\lambda$, since the second matching then equals $T^{-1}\pi T$. The order $S$ reads $\pi$ on named marks. Forgetting those names costs at most $4dn$ through the centralizer of the transitive fixed triple. This multiplicity precedes the extra relations and the native surplus test.

The [component tree](the-component-tree-for-marked-permutation-returns.md) gives the compatibility condition with a fixed cut table. [Aligning two completions](aligning-the-two-completed-returns-in-the-cubic-mother.md) realizes the other three orders while allowing the first return of $F$ to vary. The group then needs to be checked on the actual $F$ cycles. [Cycle counts and free words](verify_auxiliary_split_return_matchings.py)
