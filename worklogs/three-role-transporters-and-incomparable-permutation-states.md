# Three-role transporters and incomparable permutation states

There is a factorial family of imprimitive actions for which an explicit collection of positive cycle words normally generates the entire fibre presentation. One three-role native action supplies three members of this collection. Supplying every member would give triviality for **every** transporter in the family. The distinction is essential for counting triangulations.

## Three roles and the actual sphere test

Permutations compose from right to left. Write $|u|=p-c(u)$ for transposition length on the $p$ fibre letters. Take $p=2k+1$ and permutations $a,s,r,t,\pi$ with

$$
 a=rt,\qquad |r|+|t|=|a|=|s|=k,\qquad
 \langle a,s\rangle\text{ transitive},\qquad \pi s\pi^{-1}=a^{-1}.
$$

On three cyclically numbered roles of $p$ letters let $R$ preserve the roles and act by $r,s,t$, respectively. Let $V$ advance one role with identity fibre maps. Let $T$ retreat one role with fibre maps $1,\pi,\pi^{-1}$ out of roles $0,1,2$. The coloured table has rows $(R,TV,1,T)$ and $6p$ tetrahedra. The black incidence graph of $R,V$ is connected because $\langle r,s,t\rangle$ is transitive. It has $3p$ edges and $p+c(r)+c(s)+c(t)=3p+1$ vertices, so it is a tree. The four positive cycle families for the exact sphere test are those of $T,TV,TR^{-1},TVR^{-1}$. [Native presentation and group criterion](positive-cycle-presentations-on-tree-shore-maps.md)

Let $X_{[i]}$ be one generator per cycle of $a$; brackets mean the containing cycle. For any permutation $D$, write $W_X(D)$ for one word $X_{[i]}X_{[Di]}\cdots$ per cycle. The sphere test on this actual table is triviality of

$$
 \left\langle (X_C)_{C\in\operatorname{cyc}(a)}\ \middle|\
 W_X(\pi),\ W_X(a^{-1}\pi),\ W_X(\pi r^{-1})\right\rangle .\tag{1}
$$

Indeed, $TV$ fixes the third role pointwise, killing all letters there. Write the remaining letters as $A_i,B_i$ on roles zero and one. The three-step $T$ words give $B_j=A_{\pi j}^{-1}$. Starting from $(0,i)$, the three-step return of $TR^{-1}$ on its first role is $\pi s^{-1}\pi^{-1}t^{-1}r^{-1}=1$. Its word reduces to $A_i A_{t^{-1}r^{-1}i}^{-1}$. Thus $A_i=X_{[i]}$. The two live $TV$ restrictions read $W_X(\pi)$, reversing and reindexing the negative role. The first-role restriction of $TVR^{-1}$ reads $W_X(\pi r^{-1})$. The second-role restriction is $\pi^{-1}s^{-1}$ on the $B$ indices. Reindexing by $\pi$, then reversing the word of inverse letters, gives $W_X(\pi s)=W_X(a^{-1}\pi)$. These are all the original relations.

## Why a single chain of intermediate states loses the genus

The $a$-projection makes $W_X(a^{-1}\pi)$ and $W_X(\pi a^{-1})$ the same word family up to cyclic starts. There is a length-$k$ transposition geodesic from $\pi$ to $\pi a^{-1}$ through $\pi r^{-1}$, since $|ra^{-1}|=|t|$. Set $v=c(\pi)$ and $F=c(\pi a^{-1})$. The transitive permutation pair $(\pi,a^{-1})$ has nonnegative integral defect

$$
                     g=(k+2-v-F)/2 .
$$

This is the usual genus of its orientable permutation map, equivalently the excess number of merges beyond the $v-1$ needed to connect the initial cycles. Transitivity follows since $s=\pi^{-1}a^{-1}\pi$.

At a merge the new exponent-sum row is the sum of the two old ones. At a split the two new rows sum to the old one, so the split increases the span by at most one. There are $(k+F-v)/2$ splits on the entire path. Even if **every state on that path** is supplied, all its projected rows together have rank at most $(k+v+F)/2=k+1-g$ over any field. Presentation (1) has $c(a)=k+1$ generators. Triviality requires $g=0$.

For fixed $a,s$ this leaves at most $\exp(O(p))$ choices of $\pi$, even if the intermediate factorization $r,t$ is allowed to depend on $\pi$. Indeed the transitive pair $(\pi,a^{-1})$ with zero defect is a bipartite plane map on $p$ edges. Such rooted maps have exponential inventory: choose a spanning tree, record its contour and the corners of the cotree half-edges in cyclic order, and use the noncrossing pairing in the complementary disk. There are exponentially many such records. For each abstract map any two dart namings producing the prescribed $a$ and $s=\pi^{-1}a^{-1}\pi$ differ by a simultaneous centralizer of $a,s$. This group has at most $p$ elements by transitivity. The result bounds the number of possible transporters, independent of how the middle state was chosen.

## A factorial stock killed by the full family of states

Now take $a=(1\,2)(3\,4)\cdots(2k-1\,2k)$ and $s=(2\,3)(4\,5)\cdots(2k\,2k+1)$. Their pairings form one alternating path. Every bijection between their $k$ pairs, with either orientation in each pair, and the unique correspondence of the fixed points produces a different transporter. Thus the stock is $2^k k!$. The joint centralizer of the **named** $a,s$ is trivial: the fixed point of $s$ is fixed by every centralizer element, and the action is transitive. On role-preserving, colour-preserving equivalence of the full tables, $V$ forces the same fibre relabelling on all roles, and $R$ forces it to centralize $r,t,s$, hence $a,s$. Thus the varying data do not disappear through independent relabelling on each fibre. Even if roles are forgotten, $R$-invariance and the cyclic $V$-rule make a valid role numbering unique up to an additive shift: the differences of two such numberings are invariant under the transitive $\langle R,V\rangle$. This costs at most three choices before the fixed number of possible colour and shore names.

For each product $b$ of any subset of the disjoint transpositions of $a$, consider the family $W_X(\pi b)$. Then

$$
 \left\langle (X_C)_{C\in\operatorname{cyc}(a)}\ \middle|\
  W_X(\pi b)\text{ for every submatching }b\le a\right\rangle=1.\tag{2}
$$

Form the directed graph with vertices the $a$-orbits and one dart $i$ from $[i]$ to $[\pi i]$, carrying the generator of its starting vertex. Each vertex has equal in- and out-degree, either one or two. The graph is connected because $\langle a,\pi\rangle$ is transitive and hence is strongly connected. The state sending dart $i$ to $b\pi i$ gives directed circuits of this graph. Its word family is $W_X(\pi b)$ because conjugating by $b$ preserves all generator names.

Every directed simple circuit occurs as a cycle in some such state, including a one-edge loop. At every vertex it visits, its incoming dart prescribes just one pairing with an outgoing dart. There are only one or two possible local pairings, exactly the choices given by $b$. Choose either pairing at each unused vertex. Closed directed walks split at repeated vertices, so all closed directed walk words are trivial in (2).

Choose a root vertex and let $P_z$ be the product on a directed path from that root to $z$. This is independent of the path, since both candidate paths can be closed by the same directed path back. Each dart $i$ gives $P_{[\pi i]}=P_{[i]}X_{[i]}$. Thus $P_{[\pi i]}=P_{[\pi a i]}$. The potential on darts $i\mapsto P_{[i]}$ is already constant under $a$ and is now also constant under $\pi a\pi^{-1}$. These generate a transitive group, as seen by conjugating $\langle s,a\rangle$. All potentials agree; the dart equations give $X_C=1$ at every vertex. This proves (2) nonabelianly.

Different $b$ in (2) are individually available as the middle state in (1), with $r=b$ and $t=b^{-1}a$. These choices are different native actions. Equation (2) does not by itself put their relators into one action. To exploit the factorial stock it suffices to realize a jointly killing collection of incomparable states in a single table with logarithmic stock dominating its physical size and mark cost. Even a supply of $o(\log k)$ full states would be quantitatively attractive on factorially many inputs if each were jointly realizable for $O(k)$ additional sites.

[Verifier of native word elimination and simple-circuit coverage](verify_three_role_transporter_states.py)
