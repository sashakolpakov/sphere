# Linear words with four-vertex Whitehead components

This gives an exact word test for the growth problem in $\Gamma=A_4*_{C_3}S_3$. Write down **$2N$ nonempty linear words on $2N$ generators with each generator occurring three times** in total, counting either sign. The lengths can vary. Count systems up to permuting words, independently inverting whole words, and signed renaming of generators. The ends of each word are distinguished as a pair. Keep all occurrences, without free reduction.

## Tests

1. Form the Whitehead graph on the $4N$ signed letters using only **internal** adjacencies. For successive letters $u,v$ add an edge $u^{-1},v$. Require every component to be a connected simple graph on four vertices.
2. Each word has two ends at signed vertices, the first letter and the inverse of the last. Form a multigraph $Q$ on the components from step 1 with one edge per word joining the components of its ends. Require $Q$ connected with every edge on exactly one simple cycle. Loops and digons count as cycles. At every component, each cycle through it pairs two ends. On the four signed vertices these pairs must give precisely the missing edges of $K_4$, once each.
3. Regard every occurrence of $u$ as a pair of sites at $u$ and $u^{-1}$, exchanged by $C$. Pair the sites within each four-vertex component by the internal adjacencies and the missing edges of step 2, giving $B$. Require cyclic orders on the three sites of each signed vertex giving an $A$ with $(A^{-1}B)^3=1$ and $CAC=A^{-1}$. This is a finite local choice with binary consistency equations, as explained below.
4. Require the group with the given generators and words as relators to be trivial.

Let $W_N$ count passing systems and $g_N$ the unmarked one-vertex inputs. Then
$$
                       K^{-N}g_N\le W_N\le K^N g_N.            \tag{1}
$$

In particular the [one-vertex reduction](../sphere-reduction.md#starting-from-generalized-face-pairings) gives the unrestricted growth dichotomy here. This uses no cyclic joining inside the Whitehead graph. The [cyclic presentation on $N+1$ letters](../sphere-whitehead-presentations.md) uses different pins.

## From cosets to words

Use the [local forest and spanning tree lemma](short-square-presentations-recover-the-coset-action.md) in the flag mother, with its notation $A,B,C$ and $T,F,E$. Take its $2N$ pinned $B$ pairs. Keeping one letter $t$ per $F$ instead of eliminating it there, the exact equations are
$$
                       b_i=t_i b_{Ci}.
$$
Here $t_i$ denotes $t$ on one $A$ triple in the pair and $t^{-1}$ on its mate. The $b$ letters belong to $B$ pairs and the pins set some to one.

In each alternating circuit of $B,C$, cut at every pinned $B$ pair, leaving the $C$ steps intact. Every circuit meets at least one pin by the spanning tree. From either end of each resulting path read $t_i$ on crossing $i\to Ci$. The intermediate $B$ letters are recovered by substitution, beginning with one pinned value. The final pinned value gives exactly the path word as a relator. No other equations remain. This gives $2N$ nonempty words with three occurrences of each $t$, and reversing a traversal inverts the word.

The signed vertices of the open Whitehead graph are now the $A$ triples themselves. Its edges are precisely the unpinned $B$ pairs. The local forest lemma gives step 1, and the original rows give step 3.

For step 2 expand each $E$ vertex of the pin tree into a cycle through its adjacent $T$ vertices in their circuit order. Each $E$ has distinct neighbours since the pins form a tree. The edges of the expanded cycle are exactly the words cut from that circuit. This expansion gives $Q$. Its cycles meet in the pattern of the original incidence tree, so they are the only simple cycles. For example, root the tree at a $T$ vertex and add each new cycle at its unique parent vertex. Pairing the ends on each cycle puts back exactly the missing $B$ pairs.

## From words to cosets

Use steps 1–3 to build the permutations. The $B$ pairs give the entire $K_4$ in each component. The $A,B$ action is transitive there, with $A^3=B^2=(A^{-1}B)^3=1$. Thus it is regular of order twelve by the presentation of $A_4$. For the order test choose one identification of this $K_4$ with the regular model. There are exactly two compatible orders on its four stars, interchanged by reversing all four. Indeed one star order determines the others since a length-three return must traverse a triangle of $K_4$, fixing the turn at the other stars. Both orders occur by using the regular model and its reversal. The requirement that $C$ reverse the two orders at opposite letters therefore prescribes the sum modulo two of the two component choices, including when both lie in one component. The $A,C$ action on a pair of triples is regular of order six.

Each edge of $Q$ traces a path of $C$ steps and intervening $B$ steps between its components, so the whole action is transitive. The $B,C$ orbits are exactly the cycles of $Q$, because the restored $B$ pairs prescribe the transitions on these cycles. Each vertex has even degree, with a loop contributing two. The cycles give a basis of the cycle space since they are edge-disjoint and include every simple cycle. There are $2N-N+1=N+1$ of them.

The incidence graph of these cycles and the $N$ components has one edge per restored $B$ pair. It is connected with $2N+1$ vertices and $2N$ edges, hence a tree. We can therefore use those pairs as pins and reverse the preceding word elimination. The full quotient of the [mother-group stabilizer](mother-group-permutation-coordinates.md#the-exact-sphere-subset) is exactly the group in step 4. Its triviality gives a sphere, and the $N+1$ edge orbits give one vertex.

Finally the graph of components joined by opposite letters is connected by transitivity. Thus the binary system of step 3 has only two choices on a pass, related by simultaneous reversal. A word system recovers at most two simultaneous conjugacy classes. Conversely the choice of pins costs at most $\binom{6N}{2N}$ per oriented input, since the remaining choices just permute or invert letters and words. This proves (1).

[Permutation and word reconstruction, with arbitrary changes of names and signs](verify_open_whitehead_returns.py)

## A bounded degree version

The growth dichotomy persists on the subclass where the sum of the word lengths on **each cycle of $Q$** is at most 24. Indeed that sum is precisely the length of the corresponding first return of $BC$ before cutting. The [degree bound preserving the number of vertices](../bounded-degree-one-vertex-recoding.md) gives this restriction on replacing $N$ by some $m$ from $N$ to $7N$, with at most $109^m$ inputs per output.

In that version one may count only the abstract bipartite incidence multigraph of the words and generators among successful systems. It is cubic on the generator side with degree at most 24 on the other. Naming an arbitrary representative, the orders and signs of all occurrences together cost at most $(24!)^{2N}2^{6N}$. Thus erasing them changes the count by at most an exponential factor. The group and order tests must hold for at least one choice of the erased data.
