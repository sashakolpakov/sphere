# Bounded orders for all three words in the commutator mother

Use right actions as in [the cubic commutator reduction](a-cubic-commutator-suffices-in-the-two-generator-mother.md).
In that comparison one can impose the following length bounds
**on every cycle**.
$$
  \max\ell(P)\le 71,\qquad \max\ell(T)\le 144,\qquad \max\ell(F)\le 3 .
$$
Here $\ell$ lists the lengths of the cycles. The commutator $F=P^{-1}TPT^{-1}$ has only fixed points and triples, the latter numbering
$c(P)-1=c(T)-1$. Keep the same normal generation requirement.
Thus both comparisons with $S_N$ still hold with new absolute
constants. One can add both $p^{\operatorname{lcm}(1,\ldots,71)}=1$
and $t^{\operatorname{lcm}(1,\ldots,144)}=1$ to the mother, together
with $f^3=1$. All three powers and their conjugates follow from the
based first returns in the subgroup. The subgroup count is still
by conjugacy classes.

## Periodic positions on the full cycle

Take the bounded [two-registration construction](two-registrations-for-the-unrestricted-mother.md#uniform-cycle-lengths)
and apply its five-slot lift **again**, using its two output pairs as
the first two input pairs, with the third pair the identity. The input
identity, length, connectivity and positive-group conditions hold by
the first lift, and the condition on the support of the last registration
is empty. Write $p,t,b,s$ for the new output on $n$ names, $n\ge25$ a
multiple of five. This costs a factor of five in degree. The new $p,t$
recover the old $p,t$ by first returns to a marked subset. We have
$$
 z=pb\text{ full},\qquad p^{-1}tpt^{-1}=bc,\quad c=s b^{-1}s^{-1},
 \qquad |b|=c(p)-1=c(t)-1,\quad W(t;p)=1 .
$$
Cycle lengths for $p,t,b$ are bounded respectively by $36,18,3$.
In the five-slot coordinates $z$ advances through the phases
$$
                  4,\ 3,\ 0,\ 1,\ 2,\ 4,\ldots .
$$
Every phase 4 site is fixed by $b$ and all its transpositions are
in phase 3. This follows from the identity third pair. Since $s$
interchanges phases 1 and 4, and 2 and 3, every phase 1 site is
fixed by $c$ and all its transpositions are in phase 2.

## Splitting the full cycles

Use rows $0$ through $5$ of $n$ columns. As in the cubic commutator
construction take $P=p$ on row zero, $P=z$ on each other row and $T$
advancing through rows, applying $t$ on the return from five to zero.
Initially $F$ acts by $b,c$ in rows zero and five, respectively, and
fixes rows one through four.

Start the cyclic $z$ list at a phase 4 column. Divide it into
$k=\lfloor n/20\rfloor$ blocks of twenty, extending the last one by
$0,5,10$ or $15$ columns. In each block, starting at offset zero,
choose the insertion columns according to this table.
$$
\begin{array}{c|ccccc}
 j&1&2&3&4&5\\\hline
 \text{offset of }h_j&0&3&6&10&13.
\end{array}
$$
Let $A_j$ be the set of all $k$ choices of $h_j$. For each
$h\in A_j$ insert a new $T$ singleton $e_{j,h}$ immediately before
$(h,j)$ on its $P$ cycle. The sites $(h,j),(h,j-1)$ were fixed by
$F$, since $A_1$ is in phase 4 and $A_5$ in phase 1. The only
change is to give the triple
$$
                    ((h,j),(h,j-1),e_{j,h})
$$
at each insertion. The triples are disjoint.

Now split each long $P$ cycle at these singletons. For each $h\in A_j$
close the segment from $(h,j)$ through the next singleton inclusive by
sending that singleton back to $(h,j)$. This is left multiplication
$P\mapsto L P$ for a permutation $L$ of the singletons. Because $L$
commutes with $T$, the commutator is unchanged. Every new cycle has one
singleton word killing its letter, so the remaining presentation is
$W(t;p)$. Both cycle counts now equal $c(p)+5k$. The action is
transitive because all original columns are visited from row zero,
row zero is joined under $p,t$, and the new slots are attached to
these columns. Here transitivity of $p,t$ follows inductively from
the connected [initial input](four-registrations-for-the-unrestricted-mother.md).
The elementary insertions attach every added site and preserve the
old arrows by first returns. The fivefold subdivision joins the five
positions of each old site by the alternating path from position zero
to four, with the old permutations acting at its two ends. In each
five-slot lift all phases are accessible from phase 2, where the
old pair acts by first returns.

## Pairing the transposition ends

In row one use the cyclic $z$ order with the sites of $A_1,A_2$
bypassed. At $h\in A_1$ climb from row one at column $h z^{-1}$
to row two, take the two horizontal steps to column $h z$ and
return to row one there. For $h\in A_2$ do the same using row
three. In row four bypass $A_5$ using row three and $A_4$ using
row two. In each case use the original vertical arrows as
undirected links and the original horizontal arrows in $z$ order.

These two circuits are simple, disjoint, and visit only $F$ fixed
points. Indeed the three-column neighborhoods of the chosen columns
are pairwise disjoint. In row $i$ for $1\le i\le4$ the forbidden
columns are exactly $A_i\cup A_{i+1}$. Each bypass uses a row where
its middle column is allowed, and nearby columns are all allowed.
The two circuits can use the same intermediate row only in distinct
neighborhoods. Each horizontal step remains an actual $P$ arrow,
since it never enters a column of $A_i$ in row $i$.

For each $b$ transposition select the vertical link from one of its
ends to row one. For each $c$ transposition do the same to row four.
All these arrivals are on the respective circuits, since row one
visits every phase 3 column and row four every phase 2 column.
If the common number $a$ of transpositions is odd, also select the
vertical path joining the two circuits at column $w$ of offset 17
in the first block. This phase 0 column lies outside all the bypass
neighborhoods, and the path has no other point on either circuit.
On each circuit there are now evenly many marked ends of selected
links or paths and they are distinct. In cyclic order pair consecutive
marked ends starting at any one of them and select the intervening
arcs. The selected arrows meet every transposition exactly once and
every touched fixed site twice, with no other sites touched.

Apply the [two arrow replacements](a-cubic-commutator-suffices-in-the-two-generator-mother.md#replacing-each-selected-arrow)
to the selected arrows in decreasing row order, horizontal before
vertical entering the row. Each selected end contributes one new
slot to its $F$ cycle and each selected arrow adds one to both
generator counts $c(P),c(T)$. The trivial positive group, connectivity
and the required first-return readback are preserved. Hence all
$F$ cycles now have length one or three and there are exactly
$c(P)-1$ triples.

## Bounds and recovery

The two circuits have $n+6k$ edges each. At most $2a\le n$ external
links and three extra vertical links are used. The degree is at most
$$
                  6n+5k+2(3n+12k+3)\le14n.
$$
After splitting, each intermediate $P$ cycle contains at most
$35$ columns and one singleton. It gains at most one slot per
column from vertical insertions. The original $p$ cycles stay intact,
and the other new cycles have length at most two. Each old $t$ visit
gives six sites and at most two horizontal insertions, since each
circuit takes just one horizontal step leaving each column. This
proves the claimed bounds. Marking row zero recovers $p,t$ by
first returns, so all extra information needed for recovery still
costs only exponentially many choices.

[Permutation, group and readback checks](verify_bounded_commutator.py).
