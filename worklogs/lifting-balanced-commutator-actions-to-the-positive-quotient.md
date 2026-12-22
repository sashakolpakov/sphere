# Every balanced commutator action lifts to the positive quotient

Work in the [commutator mother](commutator-returns-after-deleting-the-half-turn-forest.md#a-second-mother-with-no-tree-data)
$C_2*\mathbb Z$ on $2q$ names, with transitive $B,V$, where $B$ is
a fixed-point-free involution. Set
$$
   B'=V^{-1}BV,\quad W=BV,\quad d=o(B,B'),\qquad
                        c(V)+c(W)+d=q+3.
$$
Prescribe a root $o$ and omit the $W$ cycle and joint orbit of $B,B'$
at $o$. No normal generation is needed for the following construction.

After adding at most **three pairs** there is a full cycle $A$ on
the new $2Q$ names and a permutation $U$ satisfying
$$
 B=A^Q,\quad V=AU,\quad Uo=Bo,\qquad
                c(U)+c(V)+c(W)=2Q+2,
$$
with $Q$ odd. Here we reuse the symbols $B,V,W,o$ for the enlarged
action and its new root. The $U$ cycles joined by $B$ pairs give a
forest after deleting the root loop. The resulting three-copy positive
quotient is isomorphic to the original stabilizer quotient with the
two omissions. The action including its old root is recoverable with
only polynomial ambiguity from the lift.

We first give an exact existence test without adding pairs.

## The pair permutations

On every orbit of $B,B'$ give the names alternating signs so both
involutions exchange signs. Use the sign making $o$ positive on its
orbit. Write the two names of a $B$ pair $i$ as $i^+,i^-$ and write
$j$ for the pair of $o$. Define permutations $l,p$ of the pairs by
$$
                 B'i^+=(li)^-,\qquad pi=[V i^+]_B .
$$
In particular $[V i^-]_B=p l^{-1}i$, so $p$ is bijective, $c(l)=d$,
and $\langle p,l\rangle$ is transitive. The last assertion follows
since the graph of pairs has the two outgoing edges $p,pl^{-1}$ and
is connected. Let $l_0$ skip $j$ in its cycle and fix $j$.

The necessary and sufficient conditions for a lift at size $q$,
allowing either parity of $q$, are
$$
                       c(W)\text{ odd},\qquad o(p,l_0)=1.           \tag{1}
$$
More precisely all forest lifts are given at these signs by
$$
 \begin{gathered}
  U=(o\,Bo) U_0,\quad U_0=(\sigma,\sigma l^{-1})\ \text{on the
  two signs},\\
  \sigma j=j,\qquad
   |\sigma|+|\sigma^{-1}l|=|l|,\qquad p\sigma^{-1}\text{ full},
  \qquad A=VU^{-1},
 \end{gathered}                                                     \tag{2}
$$
with the oddness requirement in (1). Here $|g|=q-c(g)$.

Indeed given a forest lift, the transposition in (2) splits off the
singleton $o$ by undoing $Uo=Bo$. The root edge becomes an ordinary
leaf and the graph of $U_0$ cycles joined by $B$ pairs consists of trees.
We have $U_0^{-1}BU_0=B'$. Every tree is a single joint orbit
of $B,B'$ by the [leaf suppression argument](the-half-turn-forest-and-its-integral-alternating-matrix.md#counting-from-either-end).
Its vertex bipartition colours names oppositely under $B$ and $B'$,
and $U_0$ preserves either choice of signs. Writing its two actions
as $\sigma,\tau$ gives $\tau^{-1}\sigma=l$. The tree count
$c(\sigma)+c(\tau)=q+d$ is precisely the length equality in (2).
The map $A$ on pairs is $p\sigma^{-1}$. Finally
$c(U)=q+d-1$, so
$$
          \operatorname{sgn} A=(-1)^{c(V)+c(U)}=(-1)^{c(W)} .
$$
An odd permutation commuting with $B$ and inducing a full cycle on
pairs must itself be full. The only other possibility is two cycles
of length $q$, which would give even sign.

Conversely (2) gives $U_0^{-1}BU_0=U^{-1}BU=B'$, hence $A$ commutes
with $B$. The length equality means $\sigma$ is a prefix of a
shortest transposition product for $l$, so it preserves each $l$
cycle. Indeed each step joins two cycles in the growing product.
The two permutations $\sigma,\sigma l^{-1}$ on the pairs generate
a group containing $l$. Hence their incidence graph has precisely
$d$ components, and the cycle count makes it a forest. Joining the
singleton $o$ to the cycle of $Bo$ yields the desired root loop.
Fullness follows from the sign calculation. The commuting involution
is necessarily $A^q$.

To see (1), any such $\sigma$ preserves each $l_0$ cycle since it
fixes $j$. Thus transitivity of $p,l_0$ is necessary. For sufficiency
write a shortest transposition product for $l_0$ and choose a sublist
whose edges make a spanning tree between the $p$ cycles. This exists
since the transpositions connect each $l_0$ cycle. Their ordered
product $\sigma$ is a prefix in length order of $l_0$, hence of $l$.
For the sublist assertion, slide each selected transposition left
across preceding unselected ones, conjugating only the latter. Also
$l$ is obtained from $l_0$ by at most one transposition joining the
singleton $j$. Multiplying $p$ by the selected transpositions in
reverse order merges cycles at every step, as the edges form a tree.
This proves (2).

## Forcing the test by at most three pairs

With $v=Vo$ add a pair $t,t'=Bt$ in either of two ways, leaving other
old arrows unchanged.
$$
\begin{array}{c|ccc}
           & Vo & Vt & Vt'\\ \hline
 \text{first}& t & v & t'\\
 \text{second}&t & t'& v
\end{array}
$$
In the first case $V$ gains a singleton and $W$ inserts $t',t$ after
$o$. In the second case $W$ gains a singleton at $t$ and inserts $t'$
after $o$, while $V$ inserts $t,t'$. In both cases in the joint
matching graph the old $B'$ edge from $o$ to $B'o$ is replaced by
the path with successive colours $B',B,B'$ through $t',t$ in the
first case and $t,t'$ in the second. Thus
$d$ stays fixed and balance persists.

Retain $o$ as root during intermediate insertions. The omitted walks
are still the continuations of the old omitted walks. On the pair
graph the old edge at $o$ is subdivided into two edges with a loop
at the new vertex. The loop alone is the new singleton relation.
Pin the first half of the subdivided edge in addition to the old tree,
using the second half as well if the old edge was pinned. Eliminate
the loop and identify the second half with the old edge. The retained
walk products agree exactly with the old ones. This works in arbitrary
groups.

Use the second insertion once if $c(W)$ was even and zero times
otherwise. Now make one or two first insertions to finish with odd
$Q$. For the **last** first insertion move the root to $t$. It lies
on both of the continued omitted walks. With $o$ previously positive,
take $t$ positive and $t'$ negative. Then $l,p$ both simply insert
the new pair after the old pair of $o$ in their respective cycles.
Skipping the new pair in $l$ restores the old $l$ while the new $p$
still connects that pair to the old ones. Thus (1) holds by the old
transitivity of $p,l$. The required isomorphism now follows from the
[commutator elimination](commutator-returns-after-deleting-the-half-turn-forest.md#eliminating-the-variables).

Marking the at most three inserted pairs, their types and order, and
the old root suffices to undo the operations. Naming by the full $A$
starting at the new root puts the result in the fixed three-copy chart.

Consequently the balanced rooted actions passing normal generation and
the passing positive quotients at odd half-size have the same dichotomy
between exponential and unbounded logarithmic rate. The other direction
uses the [exponential bound on forest choices at fixed action](the-half-turn-forest-and-its-integral-alternating-matrix.md#counting-from-either-end).
This statement concerns the positive quotient. The full independent
exponent group includes additional equations and generators.

The [checker](verify_balanced_commutator_lift.py) verifies the
insertions, the lifted forest equations and the Smith factors before
and after the lift.
