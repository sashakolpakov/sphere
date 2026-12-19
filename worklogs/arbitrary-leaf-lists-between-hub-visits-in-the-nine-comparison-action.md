# Arbitrary leaf lists between hub visits in the nine-comparison action

Use the [common-prefix presentation](two-geodesic-prefixes-in-the-nine-comparison-mother.md) in the flag mother $\Gamma=A_4*_{C_3}S_3$. Write $S=s^{-1}$ and $P=p$, both full, and $Q=S^{-1}P$. Let $S$ alternate $H_i,X_i$ for $i$ in a cyclic order $L$ on $n$ indices. Take $u$ to be the full rotation $L$ on the $H$ sites, fixing all $X$. Let $v$ fix every $H$ and induce an oriented noncrossing partition on the $X$ sites in $S$ order. Call its cycles on $X$ the leaf types, with $c(i)$ the type of $X_i$. Their sizes may differ. Set the hub component letter to one.

Since $u\le P$, the order of the $H$ sites in $P$ is $L$. Between $H_j$ and $H_{Lj}$ place an ordered list of $X$ sites, possibly empty, using each visit once overall. The other prefix condition is exactly that the leaf cycles with their given orientations are noncrossing in this new order of $X$. Define
$$
             \phi(i)=j\quad\text{when }X_i\text{ lies in the list after }H_j .
$$

**Cycle rule.** Take one generator $g_C$ per leaf type. The full group has one positive word
$$
                 g_{c(i_1)}g_{c(i_2)}\cdots g_{c(i_h)}=1
$$
for each directed cycle $(i_1,\ldots,i_h)$ of $\phi$, with a uniform inversion of generators from the original coordinates. In particular, if these words normally generate the free group on the types, every choice of the attached trees and list orders satisfying the two prefixes passes.

Cyclically regroup the original terms $w_{c(i)}^{-1}w_{c(Pi)}$ around each $Q$ cycle, reading the hub value as one. The new term at a site $i$ is $w_{c(Si)}w_{c(i)}^{-1}$ since $Pi=SQi$. At $H_i$ it is $w_{c(i)}$ and at $X_i$ it is the inverse. With $e=\prod_i(H_i\,X_i)$ the cycles of $eQ=L_H^{-1}P$ are the stars consisting of $H_j$ and the successive $X_i$ in its list. Use those cycles as the vertices of a rotation graph and the $e$ pairs as edges. Edge $i$ joins $i$ to $\phi(i)$. Reading towards its $H_i$ end gives $w_{c(i)}$, and reading the other way gives the inverse. Its face words are the $Q$ words by alternating the vertex turn $eQ$ and the reversal $e$. Every component consists of a directed circuit with trees attached. At a tree leaf the face enters and returns on the same edge, so its two letters cancel. Repetition leaves two inverse face words around the circuit, including the cases of a loop or two parallel edges. In the direction of $\phi$ each step ends at an $X$ site and reads $w_{c(i)}^{-1}$. Set $g_C=w_C^{-1}$.

## Recovering the lists from the cyclic visits

Up to a factor exponential in $n$, all the entropy is already present when every hub gap contains **one** visit, allowing nonuniform type sizes. This holds on the named sites.

Let $U$ be the indices on directed cycles of $\phi$. On a pass every leaf type has a visit in $U$, since otherwise its generator occurs in no relation. On $U$ the function $\theta=\phi|_U$ is a permutation. Let $v_U$ be the first return of $v$ to the cyclic visits. It is an oriented noncrossing partition in their induced $S$ order. In the $P$ order there is one cyclic visit in each gap indexed by $U$. On these gaps the induced permutation is $\theta v_U\theta^{-1}$, again noncrossing in the same order. The cycle-rule words are precisely the $\theta$-cycle products on the $v_U$ types.

Given the reduced named data $(v_U,\theta)$ and the original $v$, send the following additional information using $O(n)$ bits.

* Send the mask for $U$, the lengths of all leaf lists in unary, and the mask for the cyclic positions among the $n$ positions in those lists.
* Supply the oriented leaf partition as it appears on those positions in $P$ order. There are at most $\operatorname{Cat}(n)$ possibilities.

For $i\in U$ the unique marked position after $H_{\theta i}$ is now labelled $X_i$. From one such position in each type, follow the given $v$ and the supplied partition in parallel. This names every remaining visit of that type, recovering all lists and $P$. If $v$ varies, its record in $S$ order is also Catalan. Conversely any permutation-core registration is realized by putting $X_i$ alone in the gap after $H_{\theta i}$. The two noncrossing tests and all group words then agree with those of the core.

## Leaf types of size at most two

On $U$, the involution $e_0=v_U$ is a partial matching. Make a graph with vertices the $\theta$-cycles. Each transposition of $e_0$ gives one edge between its two incident cycles. A fixed site of $e_0$ supplies one extra variable incident only at its own cycle. The group is trivial precisely when each component's ordinary edges form a tree and it has **at most one** extra variable, assuming every original leaf type meets $U$.

For necessity work over $\mathbb F_2$. The rows are the $\theta$-cycle words and the columns are the ordinary edges and extra variables. An edge column has ones at its ends, cancelling for a loop. The ordinary columns can be independent only in a forest. A tree on $h$ vertices already has $h-1$ independent columns, and at most one further column can be independent in $h$ rows. Conversely peel the tree towards the vertex with the extra variable, or towards any vertex if there is none. At each leaf its only remaining ordinary edge letter dies. At the final vertex the remaining extra letter, if present, dies. This argument uses the ordered group words.

This criterion bounds the entire doubleton sector by $C^n$ even with empty gaps. Set $e_1=\theta e_0\theta^{-1}$. On every pass $\langle e_0,e_1\rangle$ has the same components as $\langle e_0,\theta\rangle$. First consider a tree without an extra variable. Its darts are reversed by $e_0$, and $\theta$ gives its vertex rotations. Reverse the rotations in one class of its vertex bipartition, obtaining $\rho$. By leaf removal any rotations on a tree give one face, so $e_0\rho$ is a full cycle. On the darts of the class where $\rho=\theta^{-1}$ its square is $e_0\theta e_0\theta^{-1}=e_0e_1$. Those darts belong to a single cycle of the square, and $e_0$ reaches the other parity class. With an extra variable, attach a private degree-one vertex and a reverse dart paired to its site, extending $\theta$ by that fixed dart. On the enlarged tree the alternating $e_0,e_1$ graph is a single circuit. Deleting the private dart leaves a path and gives the original two partial matchings. This also covers a component consisting only of the extra variable.

On a fixed reduced order there are at most $\operatorname{Cat}(|U|)^2$ choices for the two noncrossing partial matchings. Their common orbits give the exact components. On each component $(e_0,\theta)$ up to relabelling is a plane tree with at most one extra dart. The number of such trees is exponential in their number of darts. Identifying its $e_0,e_1$ with the given matchings costs at most the size of the component by transitivity. The product of these bounds is exponential in $|U|$. The reconstruction above extends the count to all original visits.
