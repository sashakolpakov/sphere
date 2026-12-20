# One registration between two planes in the mother

Use right actions on $n$ names. Call $(p,q)$ plane here when the pair
is transitive and
$$
              c(p)+c(q)+c(pq)=n+2 .
$$
Fix a plane pair and choose any permutation $t$ satisfying
$$
    (p,tqt^{-1})\text{ plane},\qquad
                    c(t)=c(p)+c(q)-1 .                            \tag{1}
$$
Thus $|t|=c(pq)-1$ in transposition length. Two equivalent group
tests are available.

* Give the $p$-cycles letters $a_i$ and the $q$-cycles letters $b_i$,
  constant on the indicated cycles. Pin one $a_h=1$. For each
  $t$-cycle impose $\prod_i b_i a_i^{-1}=1$ in forward order.
  Denote this presentation by $S$.
* Give the $t$-cycles letters $d_i$. For each $p$-cycle impose
  $\prod_i d_i=1$ and for each $q$-cycle impose $\prod_i d_i^{-1}=1$,
  both in forward order. Denote this presentation by $D$.

**Either test for triviality suffices and the two tests agree.**
When the common abelian rank vanishes, the groups are isomorphic.
In particular for fixed $p,q$, changing the cyclic orders within
the classes of $t$ preserves the answer to $S$ whenever (1) still
holds. The second test uses only the partition of the names by $t$.

Let $J_n$ count passing $(p,q,t,h)$ up to simultaneous renaming, keeping
the distinguished name $h$. For every fixed labelled $p,q$ and fixed $h$
the number of passing permutations $t$ is at most $J_n$. We have
$$
               J_n\le 8 S_{2n+1},\qquad
               J_n\le 48 S_{30(2n+1)} .                           \tag{2}
$$
The second inequality uses just the positive commutator transfer.
The first uses its shorter positive word counterpart.

## The single extra name

The construction starts from the two comparisons in (1), a
specialization suggested by the
[alternating identity products](three-identity-products-in-an-imprimitive-action-of-the-mother.md).
Give each name $i$ two copies $U_i,V_i$. Initially let
$$
 A:V_i\mapsto U_i\mapsto V_{it},\qquad
 W:U_i\mapsto U_{ip},\quad V_i\mapsto V_{iq^{-1}} .
$$
On the $U$ and $V$ copies respectively, the restrictions of the pair
$W,AWA^{-1}$ are
$$
                  p,\ tq^{-1}t^{-1}
          \qquad\text{and}\qquad q^{-1},\ p .
$$
The commutator $F=W^{-1}AWA^{-1}$ has $c(pq)$ cycles on each by (1).
Now extend $A$ by one fixed point $o$ and insert $o$ immediately
after $U_h$ in $W$. This keeps $c(W)=c(p)+c(q)$ and gives
$c(A)=c(t)+1=c(W)$. The modified $W,AWA^{-1}$ are transitive.
Indeed $o$ is inserted at $U_h$ on the first rotation and at $V_h$
on the second since $V_h A=U_h$.

For the cycle count first extend both old permutations by a singleton
$o$. In the formula for $F$ insert
$(U_h\ o)(V_h\ o)$ between $W^{-1}$ and $AWA^{-1}$. This is exactly
the modification, as the new first permutation is $(U_h\ o)W$.
Moving these two transpositions to the front conjugates them by
$W^{-1}$ and hence they join a cycle from each old half to the
singleton. Writing $A,W$ henceforth for the enlarged permutations,
$$
            c(W^{-1}AWA^{-1})=2c(pq)-1
                 =(2n+1)+2-2c(W).                                 \tag{3}
$$

## Both readings

Read the $A$ words in letters constant on $W$ cycles. Giving $U_i$
the value $a_i^{-1}$ and $V_i$ the value $b_i$ gives exactly $S$.
The one singleton word pins $a_h$.

Read the $W$ words instead in letters constant on $A$ cycles. The
letter at $o$ occurs just once. Eliminating it removes the $p$ word
containing $h$. The other $p$ words remain, as do the positive words
in reverse $q$ order. Inverting these last words gives the stated
forward negative products.

The missing $p$ word is a consequence of the others. In the connected
bipartite rotation graph of $p,q$, give each edge $i$ opposite
entries $d_i,d_i^{-1}$ at its two ends. Root a spanning tree at the
missing vertex and merge toward the root, deleting the two entries
of each contracted edge and joining the remaining cyclic lists there.
At a child with product one the deleted entry at the parent equals
the remaining child word, so each substitution preserves the parent
product up to conjugacy. After all merges there is one vertex with
a noncrossing pairing of opposite entries. Indeed each merge preserves
the face count, and for one vertex the plane equality is precisely
the noncrossing matching equality. Removing adjacent inverse pairs
proves that the last word is one. This works for repeated edge labels.

The two square exponent matrices before elimination are transposes
up to the sign convention on the $a$ letters. If singular, neither
group is trivial. Otherwise apply the
[transposition identity](two-stars-and-transposition-in-the-four-block-mother.md#transposing-the-two-cycle-systems)
to $W,A$. The pair is transitive by the connected comparison above,
and (3) is exactly the equality required there. Switching between
composition conventions does not affect that count, since the two
commutator readings are conjugate up to inversion. This proves the
group assertion.

## Recovery and count

In an unlabelled ordered pair $A,W$, recover $o$ as the only fixed
point of $A$. Remove it and mark $W^{-1}(o)$ from before removal as
$U_h$. Colour the remaining names by keeping the colour under the
shortened $W$ and exchanging it under $A$. This determines the
two classes uniquely because the original $p,q$ were transitive
together. Identify $V_i$ by $V_i A=U_i$. The two restrictions of the
shortened $W$ recover $p,q^{-1}$ and $A^2$ on $U$ recovers $t$.
Thus the construction is injective up to renaming. With fixed $p,q,h$
any simultaneous automorphism fixing $h$ fixes every name.

For the first inequality in (2), the rotations $W,AW^{-1}A^{-1}$
give the connected plane turn graph by (3), indexed by the $2n+1$
occurrences. Use the inverse reading in the
[positive word transfer](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition).
Each of at most eight readings recovers the oriented plane map,
port pairing and word successor up to naming. They recover $W,A$
as the letter rotation and word successor. There is no labelling
factor. For the second inequality use the
[positive commutator test](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
directly with one joint orbit, $2n+1$ occurrences and the same
commutator count.

[Checks of both rotations, the inverse, word orders and nonabelian tests](verify_one_registration_planes.py)

## Counting cyclic orders with fixed or coarsened classes

Fix the labelled $p,q$ and a partition $\mathcal B$ of the names.
Consider passes for which every $t$-cycle stays in a block $B$.
If there are at most $k_B$ cycles in each such block then the number
of possible $t$ is at most
$$
                    C^n\prod_{B\in\mathcal B}|B|^{k_B} .            \tag{4}
$$
In particular if the $t$-classes themselves are prescribed, their
orders together have at most exponential inventory. The same holds
with arbitrary varying subdivisions whenever
$\sum_B k_B\log |B|=O(n)$.

Use two disjoint sets of stars, the known cycles of $p,q$ with their
given orders and their slots individually named. The second plane
chart pairs the slot $i$ on the $p$ side to $it$ on the $q$ side.
Orient all edges from $p$ to $q$. For each $t$-cycle add its oriented
incidence columns. The resulting column has negative counts at $p$
vertices and positive counts at $q$ vertices, since $t$ only permutes
slots within a class. Delete the row of the pinned vertex. This is the
transpose of the square exponent matrix of $S$, and is invertible.

Expand its determinant multilinearly in the sums defining its columns.
Some choice of one actual edge per class has nonzero reduced incidence
determinant. These edges form a spanning tree, since disconnectedness
would give a row dependence and the edge count is one below the vertex
count. The same argument works on the first chart. No requirement is
made that the two chosen trees use the same representatives.

In the second chart mark the tree ends in the two lists of named
slots, using $2n$ bits. Start at the pinned vertex, taking the first
marked end in the known cyclic order from its named starting point,
and traverse the tree in depth-first order. At an untraversed tree
end in $B$ store its mate by index in the opposite copy of $B$. This
costs one choice from $|B|$ possibilities for each tree edge in $B$,
at most $k_B$ times. The decoder learns the next vertex and its entry
slot immediately. It can therefore follow the traversal without knowing
the $t$-cycles. Finally merge the stars along this tree, keeping the
orders. The unmarked ends form a noncrossing matching in the remaining
order, with at most $4^n$ possibilities. It completes the second chart
and recovers $t$. This proves (4). In the prescribed-class case use
$k_B=1$ and $\sum_B \log|B|\le n$.
